# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models, tools
from odoo.osv import expression


class AnalyticBudgetRealization(models.Model):
    """Report the realized amount of each analytic budget.

    Read-only SQL view (``_auto = False``) that joins every analytic
    budget with the posted analytic lines of its analytic account and
    of all its descendant analytic accounts, grouped by date, analytic
    account, general account and product. Each row exposes the amount
    realized against the budget, without any date limit.
    """

    _name = "analytic_budget.realization"
    _description = "Analytic Budget Realization"
    _auto = False
    _order = "date"

    budget_id = fields.Many2one(
        string="# Budget",
        comodel_name="analytic_budget.budget",
    )
    company_currency_id = fields.Many2one(
        string="Company Currency",
        comodel_name="res.currency",
    )
    date = fields.Date(
        string="Date",
    )
    analytic_account_id = fields.Many2one(
        string="Account",
        comodel_name="account.analytic.account",
    )
    product_id = fields.Many2one(
        string="Product",
        comodel_name="product.product",
    )
    account_id = fields.Many2one(
        string="Account",
        comodel_name="account.account",
    )
    amount_realized = fields.Monetary(
        string="Amount Realized",
        currency_field="company_currency_id",
    )

    def name_get(self):
        """Build a readable display name, the model has no ``name`` field.

        The name joins the budget, the account and the date.

        :return: list of ``(id, display name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s (%s)" % (
                record.budget_id.name or "/",
                record.account_id.display_name or "/",
                fields.Date.to_string(record.date) or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search the records by the values shown in their display name.

        The model has no ``name`` field, so without this override the
        text typed in a many2one does not filter anything.

        :param name: text typed by the user
        :param args: extra domain restricting the search
        :param operator: comparison operator applied to the text
        :param limit: maximum number of records returned
        :param name_get_uid: user whose access rights are applied
        :return: query or list of matching record ids
        """
        if not name or operator in expression.NEGATIVE_TERM_OPERATORS:
            return super()._name_search(
                name,
                args=args,
                operator=operator,
                limit=limit,
                name_get_uid=name_get_uid,
            )
        domain = [
            "|",
            "|",
            ("budget_id.name", operator, name),
            ("account_id.code", operator, name),
            ("account_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

    def _select(self):
        """Return the ``SELECT`` clause of the view query.

        Pick the budget, its analytic account, date, general account,
        product and the realized amount of each analytic line group.

        :return: SQL ``SELECT`` fragment
        """
        select_str = """
        SELECT  row_number() OVER() as id,
                a.id AS budget_id,
                a.company_currency_id,
                b.account_id AS analytic_account_id,
                b.date as date,
                b.general_account_id AS account_id,
                b.product_id AS product_id,
                b.amount AS amount_realized
        """
        return select_str

    def _from(self):
        """Return the ``FROM`` clause of the view query.

        The budget table is the driving source of the view.

        :return: SQL fragment naming the source table
        """
        from_str = """
        analytic_budget_budget AS a
        """
        return from_str

    def _where(self):
        """Return the ``WHERE`` clause of the view query.

        No extra criteria by default; override to restrict the rows.

        :return: SQL ``WHERE`` fragment
        """
        where_str = """
        WHERE 1 = 1
        """
        return where_str

    def _join(self):
        """Return the ``JOIN`` clause of the view query.

        Join each budget to the analytic lines of its analytic account
        and of the descendant accounts, found through ``parent_path``,
        that belong to a journal entry, summed by account, general
        account, product and date.

        :return: SQL ``JOIN`` fragment
        """
        join_str = """
        JOIN account_analytic_account AS ab ON a.analytic_account_id = ab.id
        JOIN (
            SELECT  b1.account_id,
                    b1.general_account_id,
                    b1.product_id,
                    b1.date,
                    SUM(b1.amount) AS amount
            FROM account_analytic_line AS b1
            WHERE       b1.move_id IS NOT NULL
            GROUP BY    b1.account_id,
                        b1.general_account_id,
                        b1.product_id,
                        b1.date

        ) AS b ON   EXISTS (
            SELECT  1
            FROM    account_analytic_account AS al
            WHERE   al.id = b.account_id AND
                    (
                        al.id = ab.id OR
                        al.parent_path LIKE ab.parent_path || '%'
                    )
        )

        """
        return join_str

    def _group_by(self):
        """Return the ``GROUP BY`` clause of the view query.

        Empty by default because the aggregation is done in the join.

        :return: SQL ``GROUP BY`` fragment
        """
        group_str = """
        """
        return group_str

    def init(self):
        """Recreate the SQL view when the module is installed or updated.

        Drop the view if it exists, then create it from the fragments
        returned by the ``_select``, ``_from``, ``_join``, ``_where``
        and ``_group_by`` methods.
        """
        tools.drop_view_if_exists(self._cr, self._table)
        # pylint: disable=locally-disabled, sql-injection
        self._cr.execute(
            """CREATE or REPLACE VIEW %s as (
            %s
            FROM %s
            %s
            %s
            %s
        )"""
            % (
                self._table,
                self._select(),
                self._from(),
                self._join(),
                self._where(),
                self._group_by(),
            )
        )

# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models, tools
from odoo.osv import expression


class FinancialBudgetAccount(models.Model):
    """SQL view of the accounts allowed for each budget.

    Report model (``_auto = False``) backed by a database view. Each
    row links a budget to one account permitted by the budget type.
    """

    _name = "financial_budget.account"
    _description = "Budget Account"
    _auto = False

    budget_id = fields.Many2one(
        string="# Budget",
        comodel_name="financial_budget.budget",
    )
    account_id = fields.Many2one(
        string="Account",
        comodel_name="account.account",
    )

    def name_get(self):
        """Label each record with budget and account.

        Empty parts are shown as ``/``.

        :return: list of ``(id, name)`` pairs
        :rtype: list
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.budget_id.name or "/",
                record.account_id.display_name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search by budget or account.

        An empty name or a negative operator falls back to the default
        search.

        :param name: text typed by the user
        :param args: additional domain restricting the result
        :param operator: comparison operator applied to the text
        :param limit: maximum number of records returned
        :param name_get_uid: user used to check the access rights
        :return: ids of the matching records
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
        """Return the SELECT clause of the view query.

        Builds one row per budget and account pair; the record id is
        derived from the pair, so it is stable between queries.

        :return: SQL ``SELECT`` fragment
        """
        select_str = """
        SELECT
            (a.id::bigint * 10000000000 + c.account_id::bigint) AS id,
            a.id AS budget_id,
            c.account_id AS account_id
        """
        return select_str

    def _from(self):
        """Return the FROM clause of the view query.

        The source of data is the budget table.

        :return: SQL table expression
        """
        from_str = """
        financial_budget_budget AS a
        """
        return from_str

    def _where(self):
        """Return the WHERE clause of the view query.

        No filtering criteria are applied; every budget is included.

        :return: SQL ``WHERE`` fragment
        """
        where_str = """
        WHERE 1 = 1
        """
        return where_str

    def _join(self):
        """Return the JOIN clauses of the view query.

        Joins each budget to its type and to the accounts allowed
        for that type.

        :return: SQL ``JOIN`` fragment
        """
        join_str = """
        JOIN financial_budget_type AS b ON a.type_id = b.id
        JOIN rel_financial_budget_type_2_account AS c ON b.id = c.type_id
        """
        return join_str

    def _group_by(self):
        """Return the GROUP BY clause of the view query.

        No grouping is applied; the fragment is empty.

        :return: SQL ``GROUP BY`` fragment
        """
        group_str = """
        """
        return group_str

    def init(self):
        """Recreate the database view for this model.

        Drops the view if it exists, then creates it from the
        fragments returned by the ``_select``, ``_from``, ``_join``,
        ``_where`` and ``_group_by`` methods.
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

# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models, tools
from odoo.osv import expression


class FinancialBudgetMoveLineSummary(models.Model):
    """Report the budgeted amount per budget and account.

    Read-only SQL view (``_auto = False``) that sums the amounts of
    ``financial_budget.move_line`` records grouped by budget and
    account.
    """

    _name = "financial_budget.move_line_summary"
    _description = "Financiak Budget Move Line Summary"
    _auto = False

    budget_id = fields.Many2one(
        string="# Budget",
        comodel_name="financial_budget.budget",
    )
    account_id = fields.Many2one(
        string="Account",
        comodel_name="account.account",
    )
    direction = fields.Selection(
        string="Direction",
        selection=[
            ("revenue", "Revenue"),
            ("cost", "Cost"),
        ],
    )
    amount = fields.Float(
        string="Amount",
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
        """Build the ``SELECT`` clause of the view query.

        Returns a row id derived from the budget and account pair plus
        the budget, the account, the direction and the summed amount of
        the budget move lines.
        Extension point: override to add columns.

        :return: SQL ``SELECT`` fragment as a string
        """
        select_str = """
        SELECT
            (a.budget_id::bigint * 10000000000 + a.account_id::bigint) AS id,
            a.budget_id AS budget_id,
            a.account_id AS account_id,
            a.direction AS direction,
            SUM(a.amount) AS amount
        """
        return select_str

    def _from(self):
        """Build the ``FROM`` clause of the view query.

        The data source is the ``financial_budget_move_line`` table.
        Extension point: override to change the source relation.

        :return: SQL fragment naming the source table as a string
        """
        from_str = """
        financial_budget_move_line AS a
        """
        return from_str

    def _where(self):
        """Build the ``WHERE`` clause of the view query.

        Currently applies no filter, so every budget move line is
        included. Extension point: override to add criteria.

        :return: SQL ``WHERE`` fragment as a string
        """
        where_str = """
        WHERE 1 = 1
        """
        return where_str

    def _join(self):
        """Build the ``JOIN`` clauses of the view query.

        Currently empty because the view reads a single table.
        Extension point: override to join additional tables.

        :return: SQL ``JOIN`` fragment as a string
        """
        join_str = """
        """
        return join_str

    def _group_by(self):
        """Build the ``GROUP BY`` clause of the view query.

        Groups the amounts by budget, account and direction.
        Extension point: override together with ``_select``.

        :return: SQL ``GROUP BY`` fragment as a string
        """
        group_str = """
        GROUP BY    a.budget_id,
                    a.account_id,
                    a.direction
        """
        return group_str

    def init(self):
        """Recreate the SQL view backing this model.

        Drops the existing view if any, then creates it again from
        the fragments returned by ``_select``, ``_from``, ``_join``,
        ``_where`` and ``_group_by``.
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

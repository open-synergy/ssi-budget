# Copyright 2022 OpenSynergy Indonesia
# Copyright 2022 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class AnalyticBudgetTypeAccount(models.Model):
    """Account line of an analytic budget type.

    Link an account and a direction (revenue or cost) to a type, with
    optional product and product category restrictions.
    """

    _name = "analytic_budget.type_account"
    _description = "Analytic Budget Type Account"

    type_id = fields.Many2one(
        string="Analytic Budget Type",
        comodel_name="analytic_budget.type",
    )
    direction = fields.Selection(
        string="Direction",
        selection=[
            ("revenue", "Revenue"),
            ("cost", "Cost"),
        ],
    )
    account_id = fields.Many2one(
        string="Account",
        comodel_name="account.account",
        required=True,
    )
    allowed_product_categ_ids = fields.Many2many(
        string="Allowed Product Categories",
        comodel_name="product.category",
        relation="rel_analytic_budget_type_account_2_product_categ",
        column1="type_id",
        column2="category_id",
    )
    allowed_product_ids = fields.Many2many(
        string="Allowed Products",
        comodel_name="product.product",
        relation="rel_analytic_budget_type_account_2_product",
        column1="type_id",
        column2="product_id",
    )

    def name_get(self):
        """Build a readable display name, the model has no ``name`` field.

        The name joins the budget type and the account.

        :return: list of ``(id, display name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.type_id.name or "/",
                record.account_id.display_name or "/",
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
            ("type_id.name", operator, name),
            ("account_id.code", operator, name),
            ("account_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )

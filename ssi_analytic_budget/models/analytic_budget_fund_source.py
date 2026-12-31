# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class AnalyticBudgetFundSource(models.Model):
    """Master data of fund sources of analytic budget lines.

    A fund source tells where the money of a planned revenue or cost
    line comes from. It is informative only: no ceiling and no
    realization is computed per fund source.
    """

    _name = "analytic_budget.fund_source"
    _inherit = ["mixin.master_data"]
    _description = "Fund Source"

    name = fields.Char(
        string="Fund Source",
    )

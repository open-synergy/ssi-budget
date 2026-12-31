# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiAnalyticBudgetFundSource(HttpSavepointCase):
    """UI tour test suite for ``analytic_budget.fund_source``."""

    @classmethod
    def setUpClass(cls):
        """Prepare one fund source per tour starting state.

        Admin holds the configurator group through the module data, so it can
        open the configuration menu.
        """
        super().setUpClass()
        obj_source = cls.env["analytic_budget.fund_source"]
        for name, code in (
            ("TOUR ABF EDIT", "TOURABFE"),
            ("TOUR ABF DELETE", "TOURABFD"),
        ):
            obj_source.create({"name": name, "code": code})

    def test_create(self):
        """Run the create tour.

        IK: docs/analytic_budget_fund_source/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_analytic_budget_analytic_budget_fund_source_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour.

        IK: docs/analytic_budget_fund_source/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_analytic_budget_analytic_budget_fund_source_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour.

        IK: docs/analytic_budget_fund_source/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_analytic_budget_analytic_budget_fund_source_delete",
            login="admin",
        )

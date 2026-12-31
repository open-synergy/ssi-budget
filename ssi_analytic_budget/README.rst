.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

===============
Analytic Budget
===============

The Analytic Budgets list can also be opened as a tree using the
*Hierarchy* view: a budget without a parent is a root row that can be
expanded to show its child budgets. The tree has no total row because
the planned amounts of a parent budget are the ceiling allocated to its
child budgets, so summing them would count the same amount twice. The
profit realization of a parent budget already consolidates the analytic
accounts below it and is not summed either.


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-budget
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *Analytic Budget*
6.  Install the module

.. note::

   The multiplier factors of a budget line need
   ``ssi_product_line_mixin`` 14.0.1.4.0 or newer and
   ``ssi_product_line_price_mixin`` 14.0.1.5.0 or newer. Upgrade both
   modules before, or together with, this module on an existing
   database.

.. note::

   The module depends on ``ssi_state_change_constrain_mixin``, which
   brings the status check and state change constraint features. Install
   it when upgrading an existing database; ``click-odoo-update`` does
   not install a new dependency by itself. Budgets created before the
   upgrade are only constrained after templates are configured and the
   status check templates of those budgets are reloaded.

Work Instruction
================

* `Create Analytic Budget Type <docs/analytic_budget_type/01-create.html>`_
* `Edit Analytic Budget Type <docs/analytic_budget_type/02-edit.html>`_
* `Delete Analytic Budget Type <docs/analytic_budget_type/03-delete.html>`_
* `Deactivate Analytic Budget Type <docs/analytic_budget_type/04-deactivate.html>`_
* `Activate Analytic Budget Type <docs/analytic_budget_type/05-activate.html>`_
* `Create Fund Source <docs/analytic_budget_fund_source/01-create.html>`_
* `Edit Fund Source <docs/analytic_budget_fund_source/02-edit.html>`_
* `Delete Fund Source <docs/analytic_budget_fund_source/03-delete.html>`_
* `Create Analytic Budget <docs/analytic_budget_budget/01-create.html>`_
* `Edit Analytic Budget <docs/analytic_budget_budget/02-edit.html>`_
* `Delete Analytic Budget <docs/analytic_budget_budget/03-delete.html>`_
* `Confirm Analytic Budget <docs/analytic_budget_budget/04-confirm.html>`_
* `Approve Analytic Budget <docs/analytic_budget_budget/05-approve.html>`_
* `Reject Analytic Budget <docs/analytic_budget_budget/06-reject.html>`_
* `Finish Analytic Budget <docs/analytic_budget_budget/09-finish.html>`_
* `Cancel Analytic Budget <docs/analytic_budget_budget/10-cancel.html>`_
* `Terminate Analytic Budget <docs/analytic_budget_budget/11-terminate.html>`_
* `Restart Analytic Budget <docs/analytic_budget_budget/12-restart.html>`_
* `Restart Approval Process of Analytic Budget <docs/analytic_budget_budget/14-restart-approval.html>`_
* `Recompute Realization of Analytic Budget <docs/analytic_budget_budget/15-recompute-realization.html>`_

Credits
=======

Contributors
------------

* Andhitia Rama <andhitia.r@gmail.com>


Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.

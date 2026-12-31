# Confirm Analytic Budget

> **Module:** `ssi_analytic_budget`\
> **Model:** `analytic_budget.budget`\
> **Menu:** Cost Accounting > Budget > Analytic Budgets\
> **Actor:** user in group _Analytic Budget / User_ (`confirm_ok` policy)\
> **State:** `draft` → `confirm`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** If the budget has a **Parent Budget**, every line fits a line of the
  parent budget with the same account and a period holding its period, and the total of
  the child budgets stays inside the lines of the parent budget.
- **Config:** An active `policy.template` for this model grants `confirm_ok` for state
  `draft` to the actor's group.
- **Config:** An active `approval.template` for this model matches this record and has
  at least one approver level.
- **Config:** Optional: when a status check template and a state change constraint
  template are configured for this model, every check item mapped to _Waiting for
  Approval_ is shown as **Passed?** on the **Status Checks** tab (or has been bypassed).
- **Access:** User is in group _Analytic Budget / User_.

## Flow

1. Open the **Cost Accounting > Budget > Analytic Budgets** menu.
2. Open the record to confirm.
3. Click the **Confirm** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Waiting for Approval**.
- Approval records are created for each approver level defined by the approval template.
- If a mapped check item has not passed, the confirmation is rejected with an error
  naming the item, and the budget stays in **Draft**. Correct the budget or have an
  allowed user bypass the item, then confirm again.

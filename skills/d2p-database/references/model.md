# Model and migration decisions

## Record identity

Describe one row in business terms. Identify what can occur zero, once or many times on each side.
Check whether a repeated identifier is unique globally, within a parent or during a specific period.
Use a link table when the relationship is many-to-many. Put facts about the relationship on that link.
Normalize facts around their owner. Document how to refresh any stored copy or derived total.

Match nullability, units, currency, decimal scale, rounding and time zones to the actual business rules.
Specify what happens to dependents on deletion or archival.
Keep the original value, correction, reason, actor, time and revision when audit history matters.
Preserve the applicable policy version or evaluated result when an approval must remain reproducible.

## Rule to evidence

| Business outcome | Enforcement | Test after implementation |
| --- | --- | --- |
| A line number occurs once per order | Unique key on order ID and line number | Reject duplicates within one order. Accept the same number on another order. |
| A line belongs to an existing order | Required foreign key and explicit deletion policy | Reject an orphan. Verify the expected parent deletion behavior. |
| A date range always ends on or after its start | Database `CHECK (end_date >= start_date)` | Accept equal dates. Reject a reversed range. |
| Approval depends on the actor's role and the current policy | Application code evaluates the policy | Test permitted and denied actions against the same record. |
| A delivery cannot exceed the remaining order quantity | Recheck under a shared parent lock or an atomic conditional update | Race two valid requests whose combined quantity exceeds the limit. |
| A policy change leaves previous approvals intact | Save the applied version or decision snapshot | Change the policy and reload the original decision. |

Keep cross-record rules inside the transaction that can enforce them. A single-row check cannot protect a sum across siblings.
Translate constraint failures into useful application responses. Keep policy decisions in application code.

## Migration

Compare the proposed model with existing rows, including duplicates and missing values.
Specify how to resolve ambiguous data before adding a constraint. Do not guess a historical value.
Check which readers and writers overlap during rollout or rollback. Test old snapshots and queued work that can outlive it.
Identify lock risks and how a backfill resumes safely.
Test the migration on representative non-production data. Compare counts, keys, totals and sequences before and after.
For a destructive change, require an approved recovery plan and verified backup before execution.

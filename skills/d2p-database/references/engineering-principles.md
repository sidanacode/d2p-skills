# Engineering principles

Generated from the D2P root engineering-principles.md. Edit the source there.

## Project decisions

Respect the user's scope, project rules and approved decisions. Use project conventions over generic defaults.
If requirements conflict, explain the consequence before asking for a decision. Leave routine implementation choices to the agent.
Use the app map for ownership and Graphify for dependencies when available. Verify against current source.
Run the available checks. Record missing evidence and what each open check needs.

**Craft in the parts users never see.** Give internal work the same care as the visible product.
Make code, schemas, tests, logs and handovers easy to read on first inspection.
Group related logic, use one name for each business concept and remove redundant steps.
Check that a teammate can trace a decision and verify it without the original chat.
For example, when a user accepts one delivery, the schema and operation identify that delivery.
The test proves that the other delivery stays open.

### Resume a feature without the chat

Start at the project's documentation index. Read the feature concept and latest handoff before asking questions.
Check the actual branch and revision against the handoff. Use an app map for ownership only.
Name missing records and sources you could not read. A link alone is not evidence.

Keep one authoritative record for each decision, where the project specifies. Link to it from other locations.
Write in the user's terms. Show who acts, what changes and one observable example.
Keep explicit choices, named components and exclusions with the decision. Link each to the proof it requires.
When an agreement changes, update the original rule and affected examples. Identify what it replaces and what still applies.
Keep proposals and open questions separate.
Mark the feature **Discovery** until explicitly **Approved**. Use **Built** only with an implementation revision.
Saving a document grants no approval. Track verification and deployment separately.

Before pausing or changing agents, refresh the project handoff. Include the status, last decision with its source,
next open question or action, constraints, unread sources, branch, commit and any uncommitted or unpushed work.
Check that a new reader can find the decision and continue without asking it again.
If edits are out of scope, give the handoff text in chat and say what remains unsaved.

## Business requirements

Start with a business example. Establish who acts, what they decide, what changes and what must remain true.
Ask one material question at a time with a short example first.
Use the same approved examples for UI/UX and database design. Both can proceed in parallel.
Reconcile the visible result, API response and persisted facts before implementing the affected behavior.

## Data modeling

Build only what current behavior requires. Separate stable business facts from policies that vary over time.
Use typed policy data for real variations. Avoid hard-coded customer branches and speculative configuration systems.
Define identity, cardinality, lifecycle, required fields, constraints, units, precision and rounding.
Choose primary keys for the workload. Keep existing keys that fit.
For new UUID keys, prefer UUIDv7 when its timestamp prefix can improve B-tree insert locality.
Random bits help avoid collisions. UUIDv7 does not guarantee strict creation order.
By default, let the database generate surrogate keys and set `created_at` and `updated_at` on insert.
On updates and upserts, preserve `created_at` and use database time for `updated_at`.
Use foreign keys and explicit queries. Avoid ORM relationship mappings.
Enforce permanent data constraints in the database. Use a CHECK only when the condition must hold for every valid row.
Keep business rules such as eligibility, permissions and workflow transitions in application code.
Preserve original values, corrections, actors, reasons and revisions when history matters. Keep past approvals reproducible.
Review the relationship diagram and migration impact. Preserve existing data and plan any required backfill and recovery.
Separate temporary support for overlapping versions from lasting access to immutable records and replayable events.
Never edit a deployed migration. Make corrections in a new migration.
After testing the migration, compare the resulting database schema with the application models. Investigate any differences.
Require separate approval for data repair. Keep agent database inspection and migrations off production.

## Transactions and queries

Give each transaction one owner. Only that owner commits on success or rolls back on failure.
Keep related writes atomic. Services and repositories must never commit part of the work independently.
Limit each repository that holds a session to its transaction. Never share its cache across transactions.

Protect competing writes at the database boundary. Recheck mutable totals atomically or under an appropriate lock.
Handle duplicates, stale revisions and uncertain outcomes. Keep transactions short. Release connections before remote calls.
Use bulk operations. Avoid queries per row. Prefer one efficient query when it preserves the correct result.
Compare bounded batches when joins multiply rows. Filter and paginate in the database with stable ordering.
Plan indexes for foreign keys, joins, filters and ordering. Verify hot query plans on representative non-production data.
Measure SQL count, pool acquisition time, connection hold time, peak concurrent checkouts and SQL execution time separately.

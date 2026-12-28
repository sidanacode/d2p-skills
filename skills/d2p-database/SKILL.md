---
name: d2p-database
description: Translate agreed business requirements into a data model alongside UI/UX design. Use for schemas, ERDs, persistence rules, transactions, migrations and query design.
---

# Database design

Apply the [data modeling and query principles](references/engineering-principles.md) to the affected operations.

Start with the same approved business example as the screen or API designer.
Define what one record represents, who owns it and how it changes over time.
For an existing product, inspect models, migrations and callers. Compare with the authorized read-only non-production schema when available.
Label any unverified assumptions. For a new product, justify the database and data access library against the workload.

## Model the business rule

- Identify each entity, business key, relationship, cardinality and lifecycle. Distinguish missing data from zero.
- When a change targets one child record, show which key identifies it. Include a retry in the example.
  Verify that repeating the same request applies the change once and leaves sibling records unchanged after reload.
- Specify primary and foreign keys, uniqueness scope, nullability, checks, precision and units.
- Preserve history for corrections. Separate changing policies from transactions when historical decisions depend on those policies.
- Give each important rule an enforcement mechanism and a test that would catch a violation.

For schema changes, check version overlap, historical records and pending work using [model and migration decisions](references/model.md).
Use [transactions and query design](references/workload.md) for writes, indexes or query performance.

## Reconcile before implementation

Match each visible field, action and total to a source or calculation. Show what survives a reload.
Compare permissions, record counts, retries and conflict behavior with the UI or API contract.
Resolve mismatches before implementation. If the current schema already fits, explain why.

For material changes, present a relationship diagram, affected reads and writes, migration impact and verification plan.
For an interactive entity relationship diagram, prefer the local `archify` skill in `erd` mode.
Follow the project's required format. Use DBML or Mermaid when Archify is unavailable.
Check the rendered keys, uniqueness and cardinality against the schema or proposed model.
Keep proposals distinct from deployed constraints. Keep diagrams local unless publication is authorized.
Get approval before writing application models or migrations. Design work never runs migrations.

---
name: d2p-development
description: Implement approved changes, diagnose defects, convert recurring corrections into checks or audit redundant code. Keep diagnosis and audits read-only unless a fix is authorized.
---

# Development

Check the [approval and implementation rules](references/engineering-principles.md) before editing. For UI changes, follow the approved component and state design.

For a defect, separate the observed failure from the suspected cause. Check the existing defect record and pending fixes.
For changes to stored data, use the agreed data model and its enforcement checks.
Resolve conflicts between the UI, API and database designs before implementing the affected behavior.
Follow the handoff links to the approved choices and exclusions. Check each against the implementation.
If a named component cannot meet the requirement, show the gap and agree on a replacement before substituting it.
Remove superseded paths in scope. Avoid speculative aliases and dual reads.
Handle only the failure covered by an agreed fallback. Surface unexpected errors.
For UI changes, keep selection, evidence, counts and actions in sync. Distinguish pending values from zero.
Restore list context on Back. Preserve edits after validation errors and warn before discarding unsaved work.
For every confirmed defect, triage, cleanup audit or repeated mistake, use [diagnosis and prevention](references/corrections.md).

For each module you change, use `d2p-test-quality` when available. Check existing assertions before adding tests.
Retire a redundant test only after proving the remaining checks catch the same failure.

Apply the Local quality section before handover. Update existing ownership records when responsibilities change.
Leave unrelated cleanup out of the change.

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

## Decision clarity

Let the system handle technical choices through safe defaults. Leave meaningful business decisions with the user.
Make the record, what needs attention, why it matters and the next permitted action clear without help text.
Keep essential evidence beside the decision. Reveal supporting detail on demand.
Remove steps that change nothing. Preserve permissions, safeguards and confirmation for consequential actions.

## Reuse and ownership

Check shared components, framework features, official SDKs and maintained libraries before writing custom code.
Consider licensing, maintenance and runtime cost. Explain the gap a custom solution fills.
Give each business rule one owner in the domain or service layer. Enforce permissions on the server.
Separate workflow state from permission to act. A reader can see a ready record without approval rights.
Use one eligibility definition for totals, lists and exports. Compare matching IDs as well as counts.

## User experience

Start with the closest approved screen, tokens and shared components. Extend a variant before copying a component.
For new products, agree on foundations and reusable controls first. Get approval before changing shared design files.
Keep status, evidence and the primary action visible at laptop width. Use consistent labels, units and toolbar order.
Match loading geometry to the final layout. Consider empty, blocked, stale, error, retry and success states.
Discard stale responses when the selection changes. Distinguish extracted facts, human corrections and generated conclusions.

## Technical contracts

Agree on the API contract before parallel implementation. Generate client types from the schema where supported.
Prefer one current contract. Replace it directly when callers can switch together and existing data and jobs remain usable.
Keep compatibility only for a real consumer, saved format, in-flight job or deployment constraint. Define when temporary support ends.
Use a fallback only for an agreed failure and outcome. Make degraded results distinguishable from success.
Assign ownership of changed files and integration when dividing work.
Give parallel tasks separate ports, test databases and queues when they could interfere.
If isolation is unavailable, run only the conflicting operations one at a time.
For state changes, record actors, inputs, transitions, failure, retry and concurrency decisions in a table.
Use a concise class diagram for module boundaries in a low-level design. Check rendered diagrams against actual owners.
Specify HTTP client creation, reuse, timeouts and cleanup. Keep external calls outside database transactions.
Use shared HTTP client configuration for authentication, timeouts and retry policies.
Assign or reuse a trace ID for each request. Propagate it across calls and logs.
Retry a write only when repeating it cannot duplicate the effect.
After a timeout, check the outcome or reuse an idempotency key the service honors.
Update the affected design, diagrams and API contract in the same change as the code.

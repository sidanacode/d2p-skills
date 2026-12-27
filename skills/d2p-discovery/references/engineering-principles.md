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

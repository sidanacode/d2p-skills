---
name: d2p-discovery
description: Clarify an ambiguous feature request, product decision or workflow. Turn examples into acceptance criteria before design.
---

# Product discovery

Apply the [business requirements and project decisions](references/engineering-principles.md) when clarifying scope.

Read the feature concept and handoff from the project's documentation index. Report any missing or unread sources.
Resume at the first open decision. Check it against the user's goal and current behavior in the owning code.
Use APP-MAP.md for ownership if available. Treat stale entries as leads.

For a screen, start where one role normally begins the task. Identify the first useful action.
Separate business decisions from technical choices the system can make. Identify the evidence the user needs to decide.
For a workflow, show the user the outcome first. Check who acts and what already happens automatically.
For example, a confirmed quantity alone does not require a new confirmation button.
When the user automates one step, preserve the decisions that still require review.
Keep the user's scope. A business exception matters when it changes that outcome.

If a decision is missing, illustrate its effect with one short example. Ask the most consequential question first.
For example, two deliveries share one order. Should accepting one delivery close the entire order?
Use the answer to refine the remaining cases. Leave routine implementation choices to the builder.

Save each agreement, its exclusions and observable examples in the project's feature record as you go.
Record new gaps as open questions. Label recommendations until the user confirms them.
Refresh the handoff before a switch. If edits are restricted, return the unsaved text in chat.
Discovery ends before implementation.

After agreement, give UI/UX design (`d2p-design`) and data modeling (`d2p-database`) the same examples.
Include the actor, action, visible outcome and what must remain true after reload.
The two designs can proceed in parallel. Identify an unaffected side briefly when only one changes.

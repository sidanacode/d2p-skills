---
name: d2p-discovery
description: Clarify an ambiguous feature request, product decision or workflow. Turn examples into acceptance criteria before design.
---

# Product discovery

Apply the [business requirements and project decisions](references/engineering-principles.md) when clarifying scope.

Start with the user's goal and the project's current behavior. Check existing decisions and the owning code before asking questions.
Use the relevant section of APP-MAP.md if available. Treat stale entries as leads.

For a screen, start where one role normally begins the task. Identify the first useful action.
Separate business decisions from technical choices the system can make. Identify the evidence the user needs to decide.
For a workflow, find the actor, the record that changes and the observable outcome.
Keep the user's scope. A business exception matters when it changes that outcome.

If a decision is missing, illustrate its effect with one short example. Ask the most consequential question first.
For example, two deliveries share one order. Should accepting one delivery close the entire order?
Use the answer to refine the remaining cases. Leave routine implementation choices to the builder.

Return the agreed behavior, important exclusions and a few examples with observable results.
Distinguish unresolved decisions from agreed requirements. Discovery ends before implementation.

After agreement, give UI/UX design (`d2p-design`) and data modeling (`d2p-database`) the same examples.
Include the actor, action, visible outcome and what must remain true after reload.
The two designs can proceed in parallel. Identify an unaffected side briefly when only one changes.

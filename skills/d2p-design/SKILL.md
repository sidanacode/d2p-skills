---
name: d2p-design
description: Translate business requirements into UI/UX, screen states, workflow and API contracts. Reconcile the experience with the data model for a technical handover.
---

# UI/UX and technical design

Apply the [engineering principles](references/engineering-principles.md) for the affected screens and contracts.

Start at the project's documentation index. Read the feature concept and handoff. Name missing or unread sources.
Follow the project's approved design and terminology. Trace one agreed business example from input to outcome.
When the feature reads or changes stored data, pair this design with `d2p-database` or the project's equivalent.
Both designs start from the same agreed requirements. Neither needs to wait for the other to start.
Design owns the [screen and workflow map](references/boundaries.md#screen-and-workflow-ownership).
Create missing entries and maintain the affected paths. In read-only work, return proposed entries.

Show what changes at each boundary. Include the owning file or component, inputs, outputs and failure behavior.
For a fallback, show what the user sees and which action remains available.
Explain important trade-offs with the concrete problem they solve.

For critical business rules, state the invariant in the existing contract. Say what must always hold,
when it applies and where the application enforces it. Derive it from the agreed requirement.
For example, retrying the same acceptance request must never create a second receipt.

For a screen, map each action to an existing component or identify the missing variant.
Use the approved design library or the project's component inventory to verify that mapping.
Give the next permitted action visual priority. Surface a single useful action directly when space allows.
Show the reason beside a blocked action. Offer Retry only when another attempt can change the outcome.
For example, a missing file and a file awaiting review need different messages and next steps.

Reconcile each action with its API response and persisted result. Check what the user sees after retry and reload.
If one side models a single item and the other allows many, resolve that decision before implementation.
Use [technical handover notes](references/boundaries.md) for integrations, diagrams or app maps.
When a diagram is requested or needed for a design decision, prefer the local `archify` skill.
Keep routine changes in text. Follow the project's required format.
Reconcile the owning contract with the agreed examples before approval. Link each change to its decision.
For each required component or mechanism, define how to prove its use and the visible result separately.
Update the handoff with the next unresolved question before switching agents or pausing design.
If edits are restricted, provide the unsaved handoff in chat. Get approval before changing application code.

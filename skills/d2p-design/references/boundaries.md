# Technical handover

## When records change

Trace one example through the affected files. State what each step reads, writes and returns.
Mark which steps depend on earlier results and which can run independently.
For a mutable workflow, capture only the decisions that affect correctness.

| Example event | Who can act | Expected state | Commit and retry |
| --- | --- | --- | --- |
| Accept a delivery | Assigned receiver | Open delivery, current revision | Save the receipt once. Return the saved result for a repeat request. |
| Accept an outdated revision | Assigned receiver | Newer revision exists | Leave quantities unchanged. Show the latest revision. |

Distinguish the record state from the actor's permission. Preserve original values where corrections need an audit trail.
Refer to the agreed data model for record identity and enforcement. Trace one response back to the exact record it represents.

## When a service calls another service

Identify the HTTP client owner, creation point, lifetime, timeouts and cleanup.
Specify which failures allow retry and how to reconcile an uncertain result.
Avoid holding a database connection while waiting for a remote service.
For a shared API, agree request and response examples and error behavior before splitting work.
For separate deployments, check both client and server versions during the transition.

## Diagrams for a design decision

Choose the view that answers the question. Use `architecture` for owners and `class` for module boundaries.
Use `workflow` for decisions, `sequence` for calls and retries, or `lifecycle` for state changes.
Use `d2p-database` for the entity relationship diagram.

Trace the same business example through the diagram and the contract. Mark proposed paths separately.
For example, show where a retry returns the existing receipt and which service owns that decision.
Use `archify` locally when available. Otherwise use the project's diagram tool or Mermaid.
Check labels and arrows against the source or proposal. Validate and inspect the rendered result.
Keep draft files outside the repository unless the project stores diagrams there.

## Screen and workflow ownership

Use the project's existing ownership map. If absent, add only the affected screens or workflows
to the project's chosen design record when authorized. Use APP-MAP.md only if the project calls for it.
Trace the route, component, data hook or caller, API and behavior test. Identify role differences and missing coverage.
Verify paths on the selected revision. Keep planned paths visibly separate. Link to decisions in their owning records.
For example, the receiver uses the delivery screen. Other roles can have different permitted actions.

| Screen or workflow | Action | UI owner | API owner | Behavior check |
| --- | --- | --- | --- | --- |
| Delivery detail | Accept | src/delivery/Accept.tsx | api/delivery/accept.py | tests/test_accept.py |

Use repository-relative paths. Update affected rows when ownership moves.
Keep the dependency graph in the existing graph tool.

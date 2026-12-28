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

### Choose work by risk

Use the smallest set of stages that covers the change. State the risk and why any usual stage can be skipped.
For copy or style alone, check the affected view. For a defect, diagnose, agree the fix and verify the regression.
For an enhancement, revisit affected decisions and boundaries. For a new feature, follow the full lifecycle.
Keep mandatory approvals, project checks and release rules at every risk level.

Reassess when scope grows, a dependency changes or a new risk appears. Continue unaffected work.
Resolve routine technical details locally. Obtain approval before changing agreed behavior, scope or contracts.

### Resume a feature without the chat

Start at the project's documentation index. Read the feature concept and latest handoff before asking questions.
Check the actual branch and revision against the handoff. Use an app map for ownership only.
Name unread sources, assumptions and the decisions that depend on them. A link alone is not evidence.
Pause only work that requires the missing evidence. Give the smallest step that would unblock it.

Keep one authoritative record for each decision, where the project specifies. Link to it from other locations.
Write in the user's terms. Show who acts, what changes and one observable example.
Keep explicit choices, named components and exclusions with the decision. Link each to the proof it requires.
When an agreement changes, update the original rule and examples. Identify what it replaces and what still applies.
Trace the impact through design, API, data, code and tests. Notify active owners with the revised link.
Keep prior observations. Mark only affected checks Pending for the new decision and verify them again.
Keep proposals and open questions separate.
Mark the feature **Discovery** until explicitly **Approved**. Use **Built** only with an implementation revision.
Saving a document grants no approval. Track verification and deployment separately.

For each delegation, including remote work, give the repository, branch, exact revision and task boundary.
Link to the approved choices, named components, exclusions, examples and required proof. Identify the integration owner.
Verify the recipient can read that revision. Never assume they have local edits or private notes.

Before pausing or changing agents, refresh the project handoff. Include the status, last decision with its source,
next open question or action, constraints, unread sources, branch, commit and any uncommitted or unpushed work.
Check that a new reader can find the decision and continue without asking it again.
If edits are out of scope, give the handoff text in chat and say what remains unsaved.

## Local quality

Keep unit tests offline and independent of a running database.
Use integration tests with an isolated instance of the actual database engine to verify constraints, transactions and concurrent writes.
Run full project lint and type checks. Run changed and affected tests locally. Follow project exceptions for migrations and shared fixtures.
List the tests run and identify any checks left to CI.
Compare new static findings against the target baseline. Use configured Semgrep and Sonar checks when applicable.
Never weaken assertions to pass. Obtain approval and record the technical reason before suppressing a warning.
Keep secrets, keys, environment files and unrelated changes out of commits.

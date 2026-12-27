# Release evidence

Record the exact build, role, action, expected result, observation and supporting evidence for each environment.
Keep an unavailable prerequisite distinct from an observed failure.

| Check | Local | Deployed | Decision |
| --- | --- | --- | --- |
| Save a corrected lot and reload | UI 18 and API 42 preserve both lots | UI 18 and API 41 still running | Pending API 42 deployment and retest |
| Notify reviewer | Local mail capture succeeded | Test mailbox access unavailable | Delivery blocked |

A local result is still useful when the deployment differs. It cannot clear a required deployed check.

For a project with user acceptance testing, check its required tracker and related open changes.
Inspect relevant open defects and past resolutions. Classify each as solved, partly solved, related or at risk.
Link the evidence to the exact failure and record remaining retests.
A similar title alone cannot establish a fix. Follow the project's tracker permissions.
Only mark a defect ready for testing after the intended test deployment and explicit human confirmation.

For a failed gate, name the revision, impact and next authorized action.
For a rollback or data change, state the recovery plan before acting.

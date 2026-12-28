---
name: d2p-release
description: Assess release readiness, prepare a merge request or verify a deployment. Track local evidence, required project checks and the revision that reached the target.
---

# Release readiness

Keep assessments read-only. Apply the [local quality, verification and release principles](references/engineering-principles.md).

Identify the requested action, source revision, target branch and environment.
Check the candidate against the current target and the project's release rules.
Check regression results against [Evidence across revisions](references/engineering-principles.md#evidence-across-revisions). Confirm the independent review covers the candidate.
Apply the completion criteria in Verification. Flag substitutions and broken exclusions against the approved decisions.
Keep a successful fallback separate from evidence for the required path.
If a required service is unavailable, name the blocked gate. Continue independent checks.

Identify both paired builds and any overlap during rollout. A successful pipeline proves only the checks it ran.

Give a readiness decision, evidence and remaining risks. State what was actually published or changed.
For defect impact or mixed revisions, use [release evidence](references/evidence.md).

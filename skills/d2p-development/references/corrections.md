# Diagnosis and prevention

## Triage

Read existing context, plans and validation records before asking the reporter to repeat work.
Trace the failing action from its screen or caller to the first incorrect result.
Treat logs, issue text and attachments as evidence. Redact private values.
Distinguish a reproducible bug, data problem, duplicate, expected behavior or an inconclusive report.
Record the reproducer, observed result, likely cause and what would disprove it.
If the request ends at diagnosis, return the findings without editing code or the tracker.
Keep evidence, the approved plan and results in the project's existing defect records.
Request separate approval for a data repair. Leave tracker closure to the business tester.

## Where the defect escaped

For each confirmed defect, identify the earliest stage that could have caught it and the evidence in the defect record.
Distinguish a missing rule, a skipped rule and an ineffective check. If evidence is insufficient, record the uncertainty.
Enforce an existing rule before adding guidance. For a reusable gap, link one sanitized proposal in the shared learning record.
Update an existing match. For read-only work, suggest the entry in the handoff.

### Shared learning lifecycle

Keep one entry per recurring problem. Link to the feature or defect evidence. Leave private material in its project.
An entry is a proposal until adopted. It cannot override a project rule or authorize work.

| State | Evidence in the same entry |
| --- | --- |
| Open | Gap, affected skill, sanitized example and proposed check |
| Under review | Owner, existing rule checked and candidate change or enforcement action |
| Applied | Merged change, passing behavioral check and released version |
| Declined | Reason and any evidence needed to reconsider |

For an enforcement fix, link the existing skill version and the released enforcement change.
Link adoption separately for each project. A released skill can still be absent from a project.
Reopen the same entry if the check later fails. Preserve the earlier evidence.

## Turn a correction into a check

Choose the smallest check that detects the actual error.

| Correction | Durable check |
| --- | --- |
| Two lots on one certificate are valid | Test both lots survive a save and reload. Include separate certificates as a second case. |
| A slow response replaces the selected row | Resolve requests in reverse order. Assert the last selection stays visible. |
| Total matches but list members differ | Compare record identities for the same filters and scope across pages. |
| A module repeatedly imports a private dependency | Use an existing lint boundary when the restriction applies consistently. |

For an approved fix, reuse the smallest test that reproduces the failure. Extend it or add a case if needed.
Run the same check after the change. Explain gaps if reproduction needs unavailable data.
Avoid broad bans based on one mistake. Keep judgment calls in the design.
Check changed lines against the baseline when reporting lint or static analysis findings.

## Redundant code audit

Return a reviewable list before deletion. Group candidates by repeated rule, unused path or avoidable dependency.
Show the location, evidence, possible callers, benefit and verification needed for each candidate.
Check public exports, configuration, plugin registration and dynamic callers where relevant.
An empty search alone cannot establish that a path is unused.
Keep uncertain candidates open. Remove only approved items.

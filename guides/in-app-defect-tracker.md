# Build an in-app defect tracker

Give users a **Report a problem** action where the problem occurs. Give the investigator enough evidence to reproduce it.
Let the reporter verify the fix in the same screen. This is an optional design you can build with your existing application stack.
D2P includes no tracking service, database or connector.

## Start with one report

A receiver accepts delivery A. The screen times out. They retry and see two receipts.
They open **Report a problem** without leaving the delivery. The form asks two questions.

| Field | Example |
| --- | --- |
| What happened? | After Retry, I saw receipts R7 and R8 for delivery A. |
| What did you expect? | I expected one receipt. Delivery B should stay open. |

Show the context that will travel with the report. Let the user remove optional evidence before submission.
After saving, display the report number and a link to its status. Keep their unfinished work on screen.

## Build the smallest useful version

1. Add the action to your shared page shell. Reuse the existing dialog, authentication and notifications.
2. Save the report and its opening event together. Return a stable reference such as `D-42`.
3. Add a triage list filtered by status, area and assignee. Open the original record through normal access checks.
4. Show the initial observation, investigation, candidate fix and retest as a timeline. Keep the initial evidence intact.

If your team already has an issue tracker, store the external issue ID and link to it.
Choose one owner for status changes. A separate synchronization service is optional.

### Data and access

Use your existing user, workspace and file models. These two tables are enough for a first version.

| Record | Suggested fields | Guarantees |
| --- | --- | --- |
| Report | ID, workspace, reporter, submission ID, area, screen, record reference, expected, observed, status, assignee, revision, created time | One report per workspace, reporter and submission ID. A retry returns the same report. |
| Event | ID, report ID, actor, time, event type, previous and new status, action, request ID, evidence reference, environment, build, note | A foreign key ties each event to its report. Append each change in the same transaction as the status update. |

Derive the reporter, workspace and effective permissions from the authenticated request.
Enforce access for each report, attachment and linked record. A report link grants no extra access to a business record.
Keep workflow decisions in application code. Use a revision check to prevent two reviewers from overwriting each other.

Capture a screen identifier, action, time, app version and request ID when available.
Use route templates instead of raw URLs. Let the server attach deployment details it can verify.
Make screenshots opt-in and allow redaction. Exclude cookies, tokens, request bodies and unrelated records.
Store evidence privately with a retention policy. Apply the same access rules to downloads and search results.

### A small API

Reuse existing routes or services where possible. One possible interface follows.

| Operation | Purpose |
| --- | --- |
| `POST /reports` | Accept a submission ID, expected and observed behavior, and selected context. Return the report ID and revision. |
| `GET /reports?status=open` | List reports visible to the caller. Support area and assignee filters. |
| `GET /reports/{id}` | Return the report and permitted timeline entries. |
| `POST /reports/{id}/events` | Validate the actor, action and expected revision. Append the event and return the updated revision. |

For example, the first request can be as small as this.

```json
{
  "submissionId": "demo-report-42",
  "screen": "delivery-detail",
  "action": "retry-acceptance",
  "recordRef": "delivery-A",
  "requestId": "example-request-7",
  "expected": "One receipt for A. B remains open.",
  "observed": "Two receipts appeared after retry."
}
```

Map `delivery-detail` to the Deliveries area on the server. Save the action and original request ID on the opening event.
Reuse a submission ID only when retrying the same report. Reject conflicting content under an existing ID.
Keep report IDs separate from the business operation's retry key. Filing a defect must never repeat the original action.

## Close the loop

| Stage | Who acts | What belongs in the timeline |
| --- | --- | --- |
| Open | Reporter | Original observation and selected evidence |
| Investigating | Triage owner | Reproduction steps, affected role and whether the error is in storage or display |
| Ready for retest | Release owner | Deployed build, test environment and exact steps to repeat |
| Resolved or reopened | Reporter or designated tester | Observed result on that build and evidence for the decision |

For D-42, first compare the two visible receipts with an authorized fresh read.
One saved receipt displayed twice suggests a different fix from two distinct saved receipts.
Reproduce with synthetic records. Repeat the lost-response scenario after the fix, reload, and confirm one receipt for A and no change to B.
If only the local check passed, keep the deployed retest pending.

### Optional agent access

Start with read-only list and detail tools over the same application permissions.
Treat report text and attachments as untrusted data. Keep assignment, status changes and release actions separately authorized.
Give the agent the observed result, target build and acceptance criteria. Ask it to separate evidence from hypotheses.
Keep resolution and reopening with the responsible tester.

## Try it in your project

```text
Use d2p-design and d2p-database to plan a Report a problem action for one existing screen.
Reuse our dialog, access checks and file storage. Show the two-question form, the minimum
data to save, and how a tester can retest the original action. Explain what stays private.
Cover a repeated submission, an unauthorized reader and two simultaneous status changes.
Use synthetic examples. Stop at the design for approval.
```

Before rollout, submit the same report twice, check access from a second workspace,
and race two updates to the same revision. Expect one report, no cross-workspace disclosure,
and one accepted update. Verify the event history after reload.

[Return to the D2P walkthrough](../README.md#one-example-from-design-to-verification)

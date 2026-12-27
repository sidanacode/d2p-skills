# Verification evidence and open checks

Record one result per claim. Include the build, environment, role, action, expected result and observation.
Link the smallest useful redacted evidence. Remove secrets, private identifiers and personal data.

- **Pass** means the observation matches the expected result for this build and scope.
- **Fail** means an observed result contradicts the expectation.
- **Blocked** means a prerequisite prevents verification. Name the prerequisite.
- **Pending** means the check has yet to run. Identify the next observation needed.

## Example with simulated email delivery

An assigned reviewer requests a revision on synthetic case R12. Both targets use UI 18 and API 42.

| Claim | Target | Result | Evidence or remaining check |
| --- | --- | --- | --- |
| One request persists | Local | Pass | After reload the trace shows one saved request. |
| One message is generated | Local | Pass | The mail simulator captured one matching message. |
| One message arrives | Test | Blocked | Mailbox access is unavailable. Count matching messages for the authorized test run. |

Keep earlier observations when adding new results. If the builds differ, state which revision each check covers.
Inspect existing records before repeating a write. A missing observation alone does not justify another submission.

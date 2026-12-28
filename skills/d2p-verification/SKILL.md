---
name: d2p-verification
description: Verify application behavior, investigate test evidence or independently review a change. Covers browser, API, accessibility, data and performance checks across environments.
---

# Verify a claim

Apply the [verification principles](references/engineering-principles.md) to set the evidence and independent review requirements.

Start with a falsifiable outcome. Identify the revision, role, target environment and relevant data.
For changed or removed tests, use `d2p-test-quality` when available. Verify which failures the remaining assertions catch.
For specialized checks, read only the relevant section of [verification methods](references/methods.md).
For UI reviews, use the task walkthrough in those methods to assess whether the next action is clear.

For each affected business invariant, try the most plausible way to break it. Reuse an existing check when it covers that risk.
For example, retry after a lost response. Verify that the same receipt ID comes back and only one receipt exists for that request.

For replacements, trace callers, configuration and tests. Flag obsolete paths and compatibility code without a current need.
Check affected older clients, saved records or in-flight jobs against the new version when they must still work.
Simulate failures in isolated tests or isolated environments. Keep shared services available.
Confirm the agreed fallback handles its trigger and unrelated errors remain visible.
For example, verify the requested slides visibly render. HTTP 200 with extracted text proves only text access.

Compare expected and observed behavior. Attach the smallest useful proof, such as a redacted trace, screenshot, measurement or test result.
For a required mechanism, verify both its use and the final user experience. Both must pass.
For example, a native alert with an obsolete error fails even when the correct alert appears.
Separate product defects from suggestions and environment failures.

For feature QA, cover affected behavior, UI, accessibility, latency, API contracts, persistence and static checks.
For independent review, give a fresh reviewer the role, build and acceptance scenarios without the builder's conclusions.
Inspect relevant code for risks the evidence cannot show.

Use the [evidence record](references/handover.md) to mark each claim pass, fail, blocked or pending.

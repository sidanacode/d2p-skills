---
name: d2p-test-quality
description: Use when implementing a change, adding or reviewing tests, or cleaning up a touched module. Decide which regressions need coverage and prove when a test can safely go.
---

# Test quality

Apply [local quality checks](references/engineering-principles.md). Respect the project's approval rules.
Review the affected behavior in every module you change. Keep review-only requests read-only.

## Before writing a test

Identify a plausible wrong result and the assertion that would expose it.
Derive the expected result from the requirement, a known example or an independent invariant.
Read the nearest assertions, including parameterized cases and checks at other layers.

- **Reuse** an existing test that already catches the failure. Run it. Zero new tests is valid.
- **Extend** an existing scenario when a missing assertion or boundary input closes the gap.
- **Add** a separate case when the failure needs different setup, behavior or a real integration boundary.

Choose the smallest reliable check. A refactor that preserves the contract should leave it green.
Avoid mirroring production calculations, asserting mock setup, matching source text or testing each helper by default.
An interaction matters when it is the contract, such as sending a payment once.
For UI work, exercise the user's action and check the visible outcome.
For conditional results, test both agreed branches. Trace a qualifying input from the real producer to the user action.
An injected option can test the button while hiding a service that always returns an empty list.
In this example, also prove that an ineligible input produces no option. Reuse checks that cover the whole path.
If the requirement names a mechanism, also assert its use. A plain message cannot prove a native alert rendered.
When a fallback could hide a regression, check the primary result directly. A status code alone can pass on either path.
Cover old formats only while a supported caller, saved record or migration requires them.
Use coverage to locate gaps. Preserve required checks without adding empty assertions to meet a target.

## Prove the difference

For a bug, reproduce it before the fix and rerun the same check afterward.
For a new check, try a known bad example or a realistic fault in a disposable copy.
Confirm the expected assertion fails. A broken import, timeout or setup failure proves nothing.
Run the correct version and confirm the check passes. Report missing evidence if a safe comparison is unavailable.

## Maintain touched tests

Compare the inputs, roles, boundaries, side effects and assertions before merging or removing cases.
Age, similar names, flaky runs and equal line coverage are insufficient reasons to delete.

- **Duplicate.** Map each guarantee to a surviving test. In isolation, exclude the candidate and replay the relevant failure.
  Verify the survivor fails for the same reason. Keep distinct regression histories and required checks.
- **Retired behavior.** Confirm an approved requirement or contract removed that behavior. Check remaining callers and compatibility obligations.
  Verify the replacement behavior where applicable. A missing code reference alone is insufficient.

During authorized maintenance, remove only proven redundant or obsolete cases in scope.
Keep uncertain cases. Never remove or weaken a failing test to make a build pass.
Run the affected suite before and after cleanup on the same working code. Check which cases actually ran.
Undo your cleanup if any guarantee disappears or the comparison is inconclusive.

Example: accepting one delivery can accidentally close both. A success response misses that failure.
Extend the existing acceptance test to verify the sibling stays open. Keep a separate retry test for duplicate receipts.

Report the decision briefly with the relevant test names, failure evidence, results and any remaining gap.

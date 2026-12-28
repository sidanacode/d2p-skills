# Verification methods

## Browser and UI

Confirm the target backend from the actual browser request. Test the primary action and the most consequential alternate state.
Consider no results, multiple records, slow responses, quick switching, stale updates, retries and loss of focus.
Compare the rendered view with the project's approved screen and components at relevant sizes.
Check laptop and wide desktop layouts, keyboard focus and panels open and closed where applicable.
Tie clipping or layout shift to a screenshot or measurement. Label subjective improvements separately.
Preserve failing assertions when investigating a broken test. Review generated changes for weakened checks.

### Task walkthrough

Start from the usual entry point for one role. Cover the help text.
Identify the record, scope, problem, reason, evidence and next permitted action. Record any guess the user must make.
Count clicks and decisions separately up to the first useful action.
Compare the same task, role and viewport before and after a change. Label an unavailable baseline as unmeasured.
Check that fewer steps preserve required confirmation and access controls.

Try a long identifier with a narrow window and an open panel. Switch records, go back and refresh.
Check filters, selection, scroll, focus and unsaved work. Distinguish missing, pending, empty and failed results.
Report the observed friction with browser evidence and its effect on the decision.

## Accessibility

Check keyboard navigation, visible focus, dialog focus return, accessible names and reduced motion where applicable.
Prefer the project's accessibility suite. The optional [axe runner](../scripts/run-axe.mjs) uses Playwright and axe-core.
It needs Node.js, playwright, @axe-core/playwright and a matching Chromium installation.
The packages must resolve from the script directory. From the skill folder run this against an authorized local page.

```sh
node scripts/run-axe.mjs --url http://localhost:3000/orders --level aa --wait-for main
```

Use `--channel chrome` for an installed Chrome browser. Choose a selector specific to the target view.
Confirm the actual non-production destination. The runner can only reject obvious production names.
Exit 1 indicates a serious or critical violation or a failed scan. Read the output to distinguish them.
Exit 0 can still include lesser violations. Review incomplete results separately.
A clean scan covers automated checks only. Review keyboard and screen-reader behavior independently.

## API and data

Compare the documented response and visible actions for the intended roles using approved fixtures.
After an authorized save, reload and compare values, units, revision, audit history and unchanged sibling records.
When database evidence is required, use approved read-only access to the non-production target.
A fresh API read supports persistence at the API boundary. It cannot prove the underlying schema or audit history.
Compare totals and the exact set of record IDs under identical filters.
Use the agreed data model to test constraints, simultaneous writes and retry outcomes on isolated test records.
Compare the final database state with the user-visible result after reload.

## Performance

Compare the measured result with the agreed target under the specified workload. Report missing baselines or conditions.
Repeat the same action on comparable data and builds. Check timing, payload size and the sequence of requests.
Keep external performance telemetry off for internal URLs. Use a production-like build for absolute results.
Obtain explicit approval before load testing a shared environment.
Separate SQL statement count, acquisition time, connection hold time, peak concurrent checkouts and SQL execution time.
Check whether retries, row multiplication, repeated lookups or waits during a transaction explain the observation.
Report measured changes alongside any trade-offs. Mark unmeasured causes as hypotheses.

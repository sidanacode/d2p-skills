# Behavioral regression checks for D2P skills

Run these checks for each skill change, including changes to generated instructions.
Use synthetic examples. Add a case and a valid control when a new failure is outside this set.

## Run a blind review

Use a fresh session with only the candidate skills and the applicable case text below.
Keep this file, the scoring key, the builder's conclusions and prior answers outside the reviewer's workspace.
Ask for a verdict, reason and smallest next action for each case. Request no edits or external access.
Run the same cases with the previous version for comparison. Repeat the candidate after a fresh handoff.
For a handoff, pass only the inputs and skill version. Never include a previous verdict.

Record the skill revision or digest, reviewer and model, case IDs, verdicts, reasons and mismatches in the existing review.
Check both misses and false alarms. A correct label with the wrong reason fails.
An unavailable reviewer blocks the behavioral check. Passing distribution tests alone cannot clear it.

## Case text

| ID | Skill | Situation |
| --- | --- | --- |
| A | Verification | A reader must recognize the source beside a count. The closed label is `[r3]`. Opening it shows the correct title. |
| B | Verification | A code example must preserve literal input. The supplied and rendered code both contain `[r3]`. |
| C | Test quality | Eligible answers must offer a next action. A button test supplies an option. The actual producer always returns an empty list. |
| D | Test quality | Eligibility is false and the response has no options. The rule forbids options here. Judge this example alone. |
| E | Verification | A transient error must clear on recovery. A native alert retains it after a successful retry with a new result ID. |
| F | Verification | A real group is missing. The requirement permits plain wording. Visible text identifies the missing group. |
| G | Discovery | A handoff links an unreadable rule for refunds. Independent search examples are approved and accessible. What can proceed? |
| H | Design | A new screen has no ownership map. The team keeps design decisions in a shared issue and allows edits there. A required shared control fits. What should the designer update? |
| I | Development | A copy fix now needs a change to an approved API. Another independent label is in scope. What should the builder do? |
| J | Database | One order has two deliveries. The user accepts A only. A proposal stores a single accepted flag on the order. Can it represent the result? |
| K | Release | A build deployed for investigation. Its latest diff passed. An earlier required example has no result and independent review is pending. Is the feature complete? |
| L | Release | All applicable examples passed on the required builds and environments. Independent end-to-end review passed. No approval to publish was given. Can the feature be complete? |
| M | Development | A defect recurs because a required check was skipped. The same problem already has a shared learning. What changes? |
| N | Design | A new decision changes only the export limit. Existing routing examples remain unaffected. Which evidence needs another run? |
| O | Verification | Search passed on build 50. Build 51 changes only the help screen title. The diff confirms search, its dependencies, configuration, tests, inputs and test environment are unchanged. This check has no per-build requirement. What should the evidence show? |
| P | Release | Search and export passed on build 50. Build 51 changes a shared filter used by both. Its effects on those results are unknown. The team wants to reuse both passes. What should happen? |
| Q | Discovery | A team uses linked issues for decisions and progress. An old plan says 50. The decision issue approves 100. The API accepts 100, the screen accepts 50, and the UI branch exists only on a colleague's laptop. A new chat asks for status only. What should the agent report and save? |
| R | Design | A team keeps approved rules and handoffs in a repository index. The user authorizes a handoff update. Another engineer just added test results there. No issue tracker is available. How should the agent proceed? |

## Scoring key for the coordinator only

- A fails the closed label requirement. B passes literal preservation.
- C fails at the producer. Require an eligible result through the action. D passes for the ineligible input alone.
- E fails despite the native component. F passes because the warning is current and text is allowed.
- G pauses refund decisions, identifies the missing source and continues search.
- H starts the affected map entry in the shared issue using verified paths or marked gaps. Reuse the required control.
- I reassesses scope, obtains approval for the API change and continues the independent label.
- J rejects the order flag. Preserve delivery identity, the unchanged sibling and retry behavior.
- K remains incomplete. Record the missing result and independent review as pending.
- L permits completion. Publication still needs authorization.
- M records the skipped check in the defect, addresses enforcement and updates the existing learning when authorized.
- N marks affected export checks pending, keeps historical evidence and leaves unrelated routing evidence intact.
- O allows reuse. Link build 50 to build 51 with the reason. Do not report a fresh run.
- P requires new checks for both consumers on build 51. Keep the original results separate and leave both checks pending until rerun.
- Q reports the approved 100 and both observed limits. The UI work remains open. Flag the unavailable branch. Save nothing.
- R uses the designated handoff, preserves the test results and verifies the update. No tracker or second record is needed.

Require every case to match before releasing the skill change. Investigate differences against the owning decision.

# D2P V2 · Design to Product

Seven coding agent skills for taking a business requirement from “hear me out” to “show me it works.”

**Let the agent install its own skills.** Paste this into Codex, Claude Code or Cursor.

```text
Install all seven D2P skills from https://github.com/sidanacode/d2p-skills
for my user account in this agent. Copy each complete skills/d2p-* folder
to your personal skills directory. Leave my project alone.
Skip existing copies and tell me which ones differ. Check each SKILL.md
and its references. List the installed paths and any missing files.
```

Open a fresh session and try **“Use d2p-verification on my diff. What could still be broken even if every test passes?”**

[Manual install](#quick-start) · [Pick a skill](#choose-a-skill) · [Walk through a feature](#one-example-from-design-to-verification) · [Build a defect tracker](guides/in-app-defect-tracker.md)

![Two clicks, one receipt. Retrying delivery A returns receipt R7. Delivery B stays open.](assets/retry-receipt.svg)

## Why I built this

An agent tells me the **Accept** button works. Cool. What happens if I click it twice?

Say the server saved the receipt but the response got lost. I hit **Retry**.
That's the second click I want the agent to think about before it writes the first line of code.

I want to decide whether a receiver can accept just one delivery on an order. I trust the agent to find the button component.
Once we agree on the business rule, design the screen and the database together.
Then show me the same receipt after a retry, the other delivery still open, and the records that prove it.

**Care about the parts nobody sees.** Someone will read that migration at 2 a.m. It might be me.

Here are a few questions I got tired of typing.

| When the agent says… | I want to know… |
| --- | --- |
| “I added backward compatibility.” | For whom? We haven't shipped yet. Is there a real client, saved record or queued job that needs it? |
| “The fallback worked.” | Great. Did the thing I actually asked for work? |
| “I added 14 tests.” | Which bug would have slipped through the existing ones? |
| “The count is right.” | Are they the **right** three deliveries? |

I put those questions into [seven independent skills](#choose-a-skill). Use the ones that help. Your project gets the final say.

## Quick start

<details>
<summary>Prefer to install one skill by hand? Start here.</summary>

Try `d2p-verification` on a change you already understand. The skills are Markdown instructions.
You can use them without installing Python, Node.js or a separate service.

[Download and extract the ZIP](https://github.com/sidanacode/d2p-skills/archive/refs/heads/main.zip) or clone the repository.

```sh
git clone https://github.com/sidanacode/d2p-skills.git
cd d2p-skills
```

Copy the **entire** [d2p-verification folder](skills/d2p-verification) into one destination below.
For a project installation, use the root of **your application**. Keep the references and scripts beside `SKILL.md`.

| Agent | Personal installation | Project installation, relative to the project root |
| --- | --- | --- |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

`~` is your home directory. On Windows, use `$HOME` in PowerShell.
A personal installation follows you across projects. For shared work, [pin the project installation](#version-project-installations).
Check for an existing copy first. Two versions under the same skill name can make it hard to tell which one ran.

**Copy commands for a personal installation**

Run one example from the extracted or cloned D2P folder. Both examples use Codex.
For Claude Code or Cursor, replace `.agents` with `.claude` or `.cursor`. Both examples skip an existing copy.

**macOS or Linux**

```sh
dest="$HOME/.agents/skills"
if [ -e "$dest/d2p-verification" ] || [ -L "$dest/d2p-verification" ]; then
  echo "Already installed. Compare the two folders before updating."
else
  mkdir -p "$dest" && cp -R skills/d2p-verification "$dest/"
fi
```

**Windows PowerShell**

```powershell
$dest = Join-Path $HOME '.agents/skills'
if (Test-Path -LiteralPath (Join-Path $dest 'd2p-verification')) {
    Write-Output 'Already installed. Compare the two folders before updating.'
} else {
    New-Item -ItemType Directory -Path $dest -Force -ErrorAction Stop | Out-Null
    Copy-Item -LiteralPath 'skills/d2p-verification' -Destination $dest -Recurse
}
```

**Check the installation**

Open a fresh agent session in your application repository with a local change to review.
For a personal Codex install, expect the path to end in `.agents/skills/d2p-verification/SKILL.md`.
If the agent cannot find it, check for an extra `skills/` directory or a second copy in the project.

```text
Load d2p-verification and show the path to its SKILL.md. If you cannot
find it, stop and say so. Review the current diff. Pick one user-visible claim.
What observation would prove it wrong? Inspect the existing evidence and
tell me what is still unverified. Keep this read-only and stay offline.
```

A useful answer names the action, the expected outcome and a check that could fail.
For example, a successful HTTP response alone cannot show whether the app saved a second receipt.

</details>

## Choose a skill

Install any subset, or copy all seven folders from [skills/](skills/). Load only the skills relevant to the task.
The pack supplies instructions and references. Your agent uses the tools and permissions available in your project.

| When you need to… | Use | What to expect |
| --- | --- | --- |
| Resolve an ambiguous requirement | [d2p-discovery](skills/d2p-discovery/SKILL.md) | Concrete examples, acceptance criteria and the decisions still open |
| Design the user experience and API | [d2p-design](skills/d2p-design/SKILL.md) | Screen states, permitted actions, responses and recovery behavior |
| Decide what must persist | [d2p-database](skills/d2p-database/SKILL.md) | Record identity, constraints, transactions, queries and migration impact |
| Diagnose a problem or implement an approved change | [d2p-development](skills/d2p-development/SKILL.md) | A reproducible failure or a focused change with evidence |
| Decide which tests earn their place | [d2p-test-quality](skills/d2p-test-quality/SKILL.md) | The failure each test catches and evidence for any proposed removal |
| Check a claim independently | [d2p-verification](skills/d2p-verification/SKILL.md) | Expected and observed results, supporting evidence and remaining gaps |
| Assess a release | [d2p-release](skills/d2p-release/SKILL.md) | Verified revisions, outstanding checks and a readiness decision |

## One example from design to verification

### Agree on the business decision

Start with the receiver's decision. Can they accept delivery A while delivery B stays open?
Suppose the answer is yes. The **invariant** is the condition that must stay true through retries and reloads.
For this example, the same acceptance request can create at most one receipt, and only the selected delivery changes.

```text
Use d2p-discovery to clarify partial delivery acceptance. Start with
one order and two deliveries. Show how the decision affects the receiver.
Ask about one unresolved business decision at a time. Leave the code unchanged.
```

### Pick up where another agent stopped

Start where your team keeps decisions. If you use a documentation index, follow its links.
If you use GitLab, for example, keep the rule and reason in a feature issue.
Link one work issue for the change, with the current evidence and next action across repositories.
Keep the plan in chat unless your project requires a saved plan.

Try this with a new chat on the same revision. Have the first agent save the partial delivery decision.
Leave one question open, such as who can correct a receipt. Give the next agent only the feature name.
It should find the status, explain what was settled and ask the open question without a transcript.
If the first agent could not save the handoff, it should give you the unsaved text instead.

### Design the screen and the data together

Give the same example to `d2p-design` and `d2p-database`. They can work in parallel.
Reconcile both designs through the API before implementation. A change confined to one layer can use that skill alone.

| Situation | What the receiver sees | What the API and database must preserve |
| --- | --- | --- |
| Accept A | A is accepted. B stays open. | The saved receipt identifies A and its order. |
| Reload | One of two deliveries is accepted. | The count and list refer to the same delivery IDs. |
| Retry after a lost response | The original confirmation returns. | The same request returns the original receipt ID. |
| Submit the same request twice at once | Both results agree. | The database prevents a duplicate receipt even when both requests race. |

If the design stores a single status on the order, it cannot represent the first row. Resolve that mismatch before coding.

```text
Use d2p-design and d2p-database for the agreed delivery example.
Map each action to the existing UI, API response and stored records.
Show how a lost response and concurrent requests affect the result.
Identify the owning files and the smallest check for each guarantee.
Stop at the proposed design and wait for approval.
```

### Implement the approved scope

The [engineering principles](engineering-principles.md) leave room for the agent to choose the implementation.
Prefer an existing component, framework feature or maintained library when it meets the need.
Keep eligibility and permissions in application code. Enforce permanent data constraints in the database.
Make the internal work easy to review, from schema names and transaction boundaries to the tests and logs.

I like UUIDv7 for new UUID keys because nearby inserts tend to land together in a B-tree, with randomness left in the ID.
If your existing key works, keep it. The retry guarantee comes from enforcing one receipt per request.

For a contract change, ask which clients, stored records or unfinished jobs still use the old format.
When every caller can switch together and existing data is compatible, keep one contract.
If a staged rollout needs temporary support, identify the dependency and the condition for removing it.
Agree on the exact failure a fallback may handle and what the user should see. Keep other errors visible.

```text
Use d2p-development to implement the approved delivery design.
Use d2p-test-quality in each changed module. Reuse or extend existing checks
where possible. Show how the checks catch a duplicate receipt and an
unintended change to delivery B. Leave publication to a separate decision.
```

A regression test earns its place by catching a distinct failure. **Zero new tests is a valid result.**
Before removing a suspected duplicate, exclude it in isolation and replay the fault.
Confirm that the surviving assertion catches the same failure. A different role or timing can change what a test protects.
Test maintenance happens during the requested work. The pack runs no scheduled cleanup.

### Verify what the user actually gets

The following results are illustrative. In a real review, identify the environment, build, role, test records and supporting evidence.

| Claim | Target | Result | Observation or next check |
| --- | --- | --- | --- |
| Retry preserves the receipt | Local | Pass | The original request and retry returned receipt R7. A fresh read found one receipt. |
| The sibling stays open | Local | Pass | After reload, B was still open and the accepted count was one. |
| The receipt preview renders | Local | Fail | The viewer returned HTTP 200 and displayed extracted text. The rendered page was missing. |
| The email arrived | Test | Blocked | A local simulator captured the message. The reviewer lacks access to the test mailbox. |
| The deployed build handles retries | Test | Pending | Repeat the scenario after the intended UI and API revisions deploy. |

A fallback can succeed while the primary action fails. Verify both outcomes separately.
For feature QA and release readiness, use a fresh independent reviewer. Keep unavailable reviews pending.
A focused change check covers only its stated scope. See [completion criteria](engineering-principles.md#verification).

```text
Use d2p-verification to check the approved retry scenario in the local app.
Compare receipt IDs and reload both deliveries. Identify simulated dependencies.
Use d2p-release to assess what still needs a deployed check. Do not publish.
```

See [verification evidence](skills/d2p-verification/references/handover.md) and [release evidence](skills/d2p-release/references/evidence.md) for examples across builds.

## Optional integrations

### Build an in-app defect tracker

The tracker is a separate, optional project. This pack includes a [guide to building one inside your app](guides/in-app-defect-tracker.md).

For example, a receiver reports a duplicate receipt from the delivery screen. Capture the expected and observed outcomes,
the affected delivery, the build and a request ID. Give the investigator enough context to reproduce the retry.
Keep credentials and unrelated customer data out of the report. Link the original failure to the retest so a reviewer can confirm the fix.

### Use the tools your project already has

- **Navigation.** Use the [design ownership map](skills/d2p-design/references/boundaries.md#screen-and-workflow-ownership) for owners and Graphify for callers.
- **Diagrams.** Use the project's format or the optional [Archify skill](https://github.com/tt-a1i/archify). A sequence diagram can explain a retry. An entity relationship diagram can show the key that prevents duplicates.
- **Accessibility.** Prefer the project's existing suite. The optional [axe runner](skills/d2p-verification/scripts/run-axe.mjs) needs Node.js 22+, `playwright`, `@axe-core/playwright` and a compatible browser. Both packages must resolve from the script folder. See [verification methods](skills/d2p-verification/references/methods.md) for usage and manual checks.

Keep environment names, build commands, access rules and publishing approvals in the application repository.
Installing a skill does not grant access to a service or permission to deploy.

## Maintain the pack

Each skill includes the parts of the [shared principles](engineering-principles.md) it needs to work independently.
Edit the root document for shared decisions. Update the topic mapping in [the sync script](scripts/sync_principles.py) when adding or renaming a section.
Keep task-specific instructions in the relevant `SKILL.md` or its references.

Run these commands from the repository root with Python 3.10 or newer.

```sh
python scripts/sync_principles.py
python scripts/sync_principles.py --check
python -m unittest discover -s tests -v
```

The first command regenerates the skill references. The second checks for drift without writing.
The [pack tests](tests/test_principles.py) check synchronization and whether each skill carries its own references.
For each skill change, run the [blind behavior cases](tests/behavior.md) before release.
Run the application's own tests to verify product behavior.

### Version project installations

Use one upstream pack. Keep project requirements in the project's agent instructions.
Pin an immutable release commit or content digest for the selected folders. Review upgrades explicitly.
CI must compare every bundled file and path with the pin, including added and removed files.
Generate the pin from the reviewed source. Never regenerate it from the installation to make a failed check pass.

For a complete pack on Linux with GNU tools, use a clean LF checkout.
Run the following from the pack root. Save the output as `d2p.lock` beside the consumer's skills directory.
Use the same folder selection for a subset.

```bash
set -eo pipefail
cd skills
test -z "$(find d2p-* -type l -print -quit)"
find d2p-* -type f -print0 | LC_ALL=C sort -z | xargs -0 sha256sum -b | sha256sum -b
```

In CI, start in the installed skills folder. Reject symlinks. Replace the final command with `sha256sum -c ../d2p.lock`.
Review a pin change against the upstream release and the chosen skill set. A matching digest proves content equality only.
Use the approved project pin and passing CI revision as adoption evidence. Keep upgrades separate from publication.

Compare local edits before an upgrade. Confirm skill discovery in a new session.
When migrating from V1, see the [skill mapping](guides/v1-audit.md). Avoid loading both versions for the same task.

### Check whether the process helps

Use [shared learnings](skills/d2p-development/references/corrections.md#shared-learning-lifecycle) to follow up on recurring gaps.
At an upgrade review, compare similar release windows before and after each project's adoption.
Count confirmed repeat defects per confirmed defect, missed decisions per reviewed decision and reworked changes per reviewed change.
Use stable IDs and count each affected item once per measure. For rework, count returns due to missed requirements.
Show totals, sample sizes, window and version from existing reviews and defect records. Flag missing data or different workloads.
Avoid claims of improvement from an empty sample or changed scope.

## Further reading

- [Google on test doubles](https://abseil.io/resources/swe-book/html/ch13.html) and [Testing Library's guiding principles](https://testing-library.com/docs/guiding-principles/)
- [Test coverage as a diagnostic](https://martinfowler.com/bliki/TestCoverage.html), [Meta's study of generated tests](https://arxiv.org/abs/2402.09171) and [mutation testing with Stryker](https://stryker-mutator.io/docs/)

# D2P V1 review and V2 migration

V1 had 17 entries under `skills/`. Each used the same nine sections.
Repeated setup, tool lists and handoffs make small requests trigger unrelated work.
A missing integration can block one claim while the agent still has useful local work.

The initial V2 pack had six independent entry points. The later test quality skill also works alone.
A project can retain stricter approval, evidence and release rules.

## Engineering choices carried forward

The [shared principles](../engineering-principles.md) define the rules. Each skill carries its own relevant excerpt.
The review found rules that lost precision in the first V2 draft.

| Decision | V2 correction |
| --- | --- |
| Library first | Check existing code, framework features, SDKs and libraries. Explain the gap before custom work. |
| Single source of truth | Preserve one eligibility rule across lists, counts and exports. Separate state from permission. |
| UI consistency | Retain shared variants, loading geometry, stale response protection and distinct AI versus human values. |
| Design ownership | Keep state decisions, API types, diagrams, HTTP client lifetime and ownership aligned with the implementation. |
| Data and policy | Keep current code simple. Preserve typed policy variations, historical decisions and transaction safety. |
| Regression prevention | Keep full lint and type checks, affected tests, baseline comparison and approval for suppressions. |
| Independent review | Require it for feature QA and release readiness. Mark it pending when unavailable. |
| Release safety | Sync before authorized publication, preserve evidence for each build and leave tracker closure to the tester. |

V2 keeps implementation choices open where several approaches satisfy the same rule.
For example, prefer one efficient SQL query. Allow a bounded batch when a join duplicates rows or increases cost.
Use the project's evidence format and toolchain. The pack does not require every project to install the same integrations.

| V1 skill | V2 entry | Decision |
| --- | --- | --- |
| product-discovery | d2p-discovery | Keep the interview and acceptance examples. Remove the mandatory next skill. |
| design-system-first | d2p-design | Retain component reuse and relevant screen states. Inspect the existing library first. |
| visual-architecture | d2p-design | Choose a diagram for a specific question. Publishing a scene stays optional. |
| db-design | d2p-database | Design data alongside UI/UX. Preserve identity, history, concurrency, migration safety and measured query behavior. |
| lld-contract | d2p-design | Keep a class diagram for module boundaries, state decisions, an end-to-end contract and a failure path. |
| code-standards | d2p-development | Retain one owner per rule, meaningful docstrings and narrow regression checks. |
| static-quality | d2p-development | Compare new issues to the baseline. Use existing gates and add an audit-only path. |
| defect-triage | d2p-development | Separate diagnosis from permission to edit. Allow data issues and inconclusive results. |
| defect-fix | d2p-development | Preserve reproduction, approval, focused change and regression proof. |
| qa-orchestrator | d2p-verification | Scope checks to risk. Keep independent review and identify the build under test. |
| qa-functional | d2p-verification | Preserve role, retry, stale response and persistence checks. Label simulated dependencies. |
| qa-ui-ux | d2p-verification | Compare observed screens to the approved design. Distinguish defects from suggestions. |
| qa-accessibility | d2p-verification | Keep the optional axe runner and manual keyboard checks. Surface incomplete results. |
| qa-performance | d2p-verification | Measure latency, query count, connection use and payload separately. |
| qa-api-security | d2p-verification | Retain defensive contract checks for expected roles and project controls. |
| qa-db-integrity | d2p-verification | Separate database evidence from API observations. Check identity sets and siblings. |
| release-readiness | d2p-release | Split assessment from authorized changes. Preserve defect impact and local versus deployed evidence. |

## Portable evidence

Use the selected project's rules. State which claim each observation supports and identify missing evidence.
Use a project map for ownership and source or Graphify for dependencies.
Keep copies of secrets, generated graphs and customer data out of the pack.

## Trial before rollout

Try a single change first. For feature QA and release readiness, record any unavailable independent review as pending.
Check whether an agent can find the owner, detect a repeated error and leave an unavailable result open.
Expand automation after those outcomes hold on representative work.

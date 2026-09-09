# Active Operating Model

Codex owns development from natural-language product intent to a usable result. [Sakura Dev's primary workflow](../skills/sakura-dev/SKILL.md#run-the-primary-workflow) defines project entry, task decomposition, execution, verification, and closure. Stage Skills provide focused guidance inside that workflow.

## Product decisions and execution

Codex generates and maintains the working PRD, acceptance conditions, and development plan. The user may inspect or maintain these records, but never needs to write them to begin or continue work.

Resolve ambiguous product effects and material tradeoffs with the user. Proceed on clear or accepted outcomes, choose ordinary reversible technical details, and apply existing authorization within its scope. Ask for a missing decision or permission only when the next action actually requires it. Internal processes may be shown when useful without transferring their operation to the user.

Develop one primary user-visible workstream at a time, with independent supporting tasks as useful. Complete its applicable frontend, contract, backend, data, and verification path. After acceptance, proceed to the next dependency-ready item within the accepted milestone. Stop at the accepted milestone boundary; place unrequested polish and new scope in the Roadmap.

## Current instructions and project facts

The current workflow is defined by `skills/*/SKILL.md`, this file, and `PROJECT_ARCHITECTURE_AND_VERSIONING.md`. Templates assist record keeping and must not add stricter workflow gates. Files in `archive/` are historical snapshots, available only for historical inspection, not as additional requirements.

Current explicit user decisions determine product intent. The actual repository and current executed behavior determine implementation facts. Record material changes to accepted decisions and mark superseded decisions as such. Preserve current terminology; do not import requirements, identities, or failed approaches from older projects.

## Project records

Project-specific requirements, plans, state, evidence, repair records, handoffs, and summaries belong to that development project in its repository-local `.sakura/` or established equivalent.

For non-trivial development, maintain the accepted scope, decomposed work and dependencies, current acceptance, repair/evidence references, and exact next action before implementation. Existing equivalent records may hold these facts together. A genuinely independent small change may need only an existing work item and its verification result. Do not copy every template, fill unused sections, or demand a separate document for every workflow stage. Read-only requests do not authorize creating or changing project records.

Each fact has one authoritative record:

| Record | Owns |
|---|---|
| `PROJECT.md` | Stable product intent, accepted decisions, canonical terms, technical baseline, run commands |
| `ROADMAP.md` | Accepted milestone, workstream order, dependencies, queue status, deferred scope |
| `CURRENT_WORKSTREAM.md` | Current result, scope, acceptance results, ordered work items and their execution state, repair history, completion decision |
| `STATE.md` | Resume pointers, exact next action, blockers, supporting-context handoff and cleanup ledger |
| `ARCHITECTURE.md` | Current module locations, frontend/backend boundaries, contracts, data ownership, dependency directions |
| `EVIDENCE.md` | Executed checks, tested source or artifact, environment, results, validity, evidence locations |
| `RELEASE.md` | Version policy, increment events, build identity, release artifacts and release history |
| Task brief, when needed | Immutable assignment input; its runtime status belongs to the context ledger |

Other records reference these locations or IDs. Do not duplicate mutable versions, acceptance results, repair counters, architecture changes, or handoff status across files. The current workstream owns proposed changes; after verification, update the stable architecture or project decisions that actually changed.

Update the relevant authoritative record when accepting a requirement change, selecting or completing an item, observing a failure, receiving a review, or handing off the work. Update resume pointers before ending a development turn. After interruption or compaction, check the current item, preserved requirements, failed approaches, and source-bound evidence before editing. Correct stale completion claims against actual facts; do not backfill unobserved verification as if it had run.

On adopting this layout in an existing project, reuse equivalent records. Reconcile conflicting facts with current user decisions and repository evidence. Preserve unresolved differences and historical evidence; do not start a second live record system or delete unique work during migration.

## Delegation and continuity

The project task owns user intent, authorization, integration, and final acceptance. A workstream owns one bounded result; a supporting context owns one assignment.

Use `sakura-delegate` for the opening prompt, native context choice, isolation, and handoff. Delegate useful independent work frequently. One supporting conversation receives one assignment; subsequent tasks use fresh contexts. Resume by checking existing assignments before dispatching more work.

When a result returns, make it recoverable in the parent, acknowledge it, and immediately close the completed subagent or archive the separate task. Final integration never delays cleanup. Record the actual action result in the context ledger; unavailable cleanup is not successful cleanup and does not block continued work after recoverable handoff.

## Verification and recovery

Use a small, complete set of observable acceptance conditions with the relevant executable checks. Let the result determine the number of criteria and steps. Templates do not impose numerical limits.

Record only checks that ran and behaviors that were observed. Bind evidence to its source or artifact and environment. Reverify affected behavior after a relevant change. Distinguish a passing component check, integrated user path, development preview, verified release, and actual publication.

Use [Sakura Fix](../skills/sakura-fix/SKILL.md) for evidence-led recovery, two-failure escalation, and the fallback when a fresh native context is unavailable or not permitted. Stop unsuccessful repair directions, preserve the same problem's history, and continue independent authorized work where useful. Do not silently reduce the accepted user outcome.

## Architecture, versions, and delivery

Use `PROJECT_ARCHITECTURE_AND_VERSIONING.md` for applicable module boundaries and the accepted fixed-width decimal version policy. Preserve the sequence `0.100.00`, `0.100.01`, and so on. For the public Sakura Dev repository, contributors do not increment versions per PR commit; the maintainer records one increment for each formal public release or completed Bug fix and links it to the release commit, Tag, and changelog entry. Keep version accounting in the release record.

Determine whether an external project is a behavioral reference or an authorized reuse base. When the user requires no inherited third-party license, attribution, or notice obligation, use independent requirements and implementation rather than copying or adapting governed material. Follow the provenance checks in `sakura-research`, `sakura-code`, and `sakura-release`; removing required notices does not make reused material independent.

The release process must exclude the current project's `.sakura/` archive and equivalent internal development records from user-facing artifacts, while retaining them with the development project. Inspect the produced artifact itself. An intentionally distributed empty template, schema, or fixture may be included when product functionality requires it and it contains no current project records.

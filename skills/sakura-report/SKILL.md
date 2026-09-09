---
name: sakura-report
description: Generate a development report from the project's authoritative records and actual commits after a milestone or mainline completes, summarizing what was developed, verified, released, and what remains. Use at completion or when the user asks to see or share a summary of what a development phase produced.
---

# Sakura Report

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Produce a development report that tells the developer and other readers what this phase actually produced, based on the project's authoritative records and real history, without inventing results or duplicating live state.

Keep report generation bounded: derive from the existing authoritative records, write one report per completed phase at a meaningful boundary, and keep the report's length proportional to the work. Explain or show the mechanics when useful or requested, but do not make the reader operate the workflow. Lead with what the phase delivered, how it was verified, whether it is usable now, and what remains.

## Generate from authoritative records

- Generate the report from the project's existing records — `.sakura/` or its established equivalent, plus actual commits and release state — rather than from conversation memory. Reuse the records named in [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md): PROJECT, ROADMAP, CURRENT_WORKSTREAM, EVIDENCE, RELEASE, STATE, ARCHITECTURE, and any task briefs.
- Treat the report as a derived snapshot of those records. Reference the authoritative records as source instead of restating mutable facts (versions, acceptance results, state) as if the report were another live record. When a report would need a value the source does not provide, leave the item unresolved rather than inventing one.
- Read the actual records and commits before writing. Do not summarize from memory or from a stale summary when the source is available.
- Prefer an independent review before reporting a completed phase when the work is non-trivial. Use `sakura-review` on the integrated result and include its conclusion in the report.

## Cover the development facts

- Explain what the phase was supposed to deliver (the accepted outcome and milestone), what was actually implemented and completed (by work item), and what remains open.
- Reference the verification and evidence that support completion: executed checks, tested source or artifact, environment, and results from EVIDENCE.md. Distinguish verified, failed, skipped, and unavailable checks. Do not report code written, tests compiled, release-ready, deployed, or published as if they were the same thing.
- Summarize the version and release state from RELEASE.md: display version, machine version, triggering commit or change, and what the release record proves.
- State preserved behavior and known limitations that affect the reader.
- Give the reader the usable result: what can be opened or run now, a short first-use path, and the expected observable outcome. Identify whether it is a development copy or an updated installation.
- Include the exact next action from STATE.md and the next dependency-ready item, so the reader can resume.
- Keep the report proportional to the work. A small change gets a short report; do not generate a full report for every routine edit.

## Choose the audience and keep the boundary

- By default the report is an internal development summary and stays with the project's development records (for example `.sakura/REPORT.md` or the established equivalent). It is not a user-facing product document.
- When the user asks for a report others can read, produce a public report and write it as user documentation: no internal logs, raw evidence dumps, task handoffs, or unreconciled repair history. Follow the project's documentation conventions (for example `docs/DEVELOPMENT_REPORT.md`).
- A public report must not leak development residue, secrets, personal data, or local paths. When publishing is involved, coordinate with [Sakura Release](../sakura-release/SKILL.md) so the report is included in the artifact deliberately, not accidentally.
- `sakura-release` excludes internal development summaries from user-facing artifacts. A report written as an internal development summary is therefore excluded from user-facing delivery by default; a public report follows user-documentation rules instead. Do not override that boundary without a user decision.
- Do not let report generation add a new approval gate to the workflow. Generate the report when a phase completes or when the user asks; it does not change the accepted milestone or block continued work.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when the report includes a full-stack slice, module ownership, or version accounting. Coordinate completion with [Sakura Dev's primary workflow](../sakura-dev/SKILL.md#run-the-primary-workflow) and [Sakura Review](../sakura-review/SKILL.md) so the report reflects the accepted and verified state.

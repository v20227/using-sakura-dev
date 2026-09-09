---
name: sakura-code
description: Implement a confirmed software feature, repair, or refactor within its current scope and architecture. Use when the expected result and verification method are clear enough to change code; do not use for read-only diagnosis or review.
---

# Sakura Code

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Produce the smallest complete and verifiable code change that satisfies the current outcome.

Before editing non-trivial project work, identify the current work item, its accepted and preserved behavior, prerequisites, and verification method. If you own the project and these are absent or stale, use [Sakura Dev's primary workflow](../sakura-dev/SKILL.md#run-the-primary-workflow) to establish the missing contract and decomposition first. Direct invocation of this Skill does not bypass that preparation. For a bounded support assignment, use its supplied item and return gaps to the parent; for a genuinely independent small change, reuse a compact existing item.

Keep code structure, affected files, commands, tests, implementation stages, and tool details concise by default. Explain or show them when useful or requested, but do not require the user to interpret or operate them. Lead with the visible change, how the user can try it, a blocker they can act on, or the next visible result.

## Implement from actual code

- Read the affected call paths, dependencies, public interfaces, project conventions, and nearby tests before editing.
- Preserve unrelated user changes and stable behavior outside the accepted scope.
- When no-inherited-license mode is active, implement only from the independently written product contract and materials the user owns or is authorized to use. Do not copy, translate, port, mechanically rewrite, or adapt external source, tests, comments, documentation, assets, schemas, generated output, or distinctive internal structure.
- Do not remove an external LICENSE, NOTICE, copyright statement, attribution, or license header while any material governed by it remains. Replace governed material independently first, then verify that the notice is no longer required.
- Do not introduce third-party dependencies or bundled assets that conflict with an accepted no-inherited-license release boundary. Return the specific conflict when the outcome genuinely requires one.
- Prefer an end-to-end vertical slice over broad scaffolding.
- Reuse established project structures before introducing dependencies, wrappers, configuration layers, factories, or extension points.
- Put new behavior in its owning frontend feature, backend module, contract, data boundary, or integration layer. Keep root entrypoints and composition files limited to startup, routing, providers, dependency wiring, and assembly.
- Keep frontend and backend implementations separate. Share request, response, validation, error, and event shapes through the project's contract boundary rather than importing the other side's source or duplicating handwritten types.
- Do not turn `shared`, `utils`, `common`, `helpers`, managers, factories, or wrappers into default destinations. Require a stable responsibility and evidenced reuse.
- Create only layers and directories required by the accepted result. Do not generate empty speculative architecture.
- For a new dependency or abstraction, establish what current code cannot reasonably provide. Review complexity added as well as behavior delivered; use `sakura-simplify` when evidenced congestion needs a bounded refactor, not as a mandatory stage for every edit.
- Retain parallel old/new implementations only when compatibility requires them and has a removal condition. After a replacement is verified, remove superseded routes, semantics, and unreachable code within the accepted scope.
- Keep inputs, state transitions, failures, permissions, and sensitive data correct at their real boundaries.
- Add or update focused tests when they provide meaningful feedback for changed behavior.

## Keep the change reviewable

- Run the nearest useful check during implementation.
- Inspect the final diff for unrelated formatting, debug residue, generated files, accidental API changes, and secrets.
- Do not weaken checks, swallow errors, or convert a failure into false success.
- If code evidence invalidates the expected behavior, return to product definition. If it invalidates the implementation approach, revise the plan. If the cause of a failure is unknown, establish a reproducible failure before further repair.
- Apply corrections to the same work item, preserving earlier accepted requirements. Update its state and invalidate affected evidence before continuing; route reproduced failures to `sakura-fix` with the existing repair history.

Record changed files, checks, and remaining verification internally. Do not claim the workstream is complete before verification or ask the user to interpret code-level progress.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when implementing a full-stack feature, creating a new project structure, moving ownership across modules, or repairing architecture congestion.

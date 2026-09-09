---
name: sakura-plan
description: Convert an accepted software outcome and current project facts into the smallest executable development plan. Use when work spans multiple meaningful changes, dependencies, integration points, or recovery checkpoints; do not use merely to restate a simple edit.
---

# Sakura Plan

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Plan only enough to make the next useful software result executable, verifiable, and recoverable.

If you own non-trivial project work, first recover the accepted outcome and current work through [Sakura Dev's primary workflow](../sakura-dev/SKILL.md#run-the-primary-workflow). Planning produces maintained executable items before implementation, not just a proposed sequence in conversation. A bounded support assignment plans only its own authorized scope and returns to its parent.

Generate and maintain the development plan, dependencies, sequencing, branches, worktrees, checkpoints, and recovery details by default. The user may inspect all of them and may edit or maintain the development plan and Roadmap. Codex continues to operate branches, worktrees, checkpoints, and recovery mechanics. Lead with the next visible result, any meaningful product tradeoff, and any decision that genuinely belongs to the user.

## Ground the plan

- Reinspect the current project, existing user changes, architecture, commands, dependencies, and applicable acceptance criteria.
- Correct plan assumptions that conflict with repository or runtime evidence.
- Identify the smallest working vertical slice that produces user-visible value.
- For a cross-boundary feature, identify the applicable frontend, contract, backend, database, integration, and end-to-end work. Explain an omitted boundary only when its absence could change the accepted result; do not create empty scaffolding.
- Keep one primary workstream active and place non-blocking ideas, polish, speculative architecture, and unrelated cleanup outside it.

## Define executable work

- Map every planned change to an accepted outcome, acceptance criterion, or evidenced defect.
- Give each executable item an identity, concrete result, owning area, prerequisite item IDs or conditions, acceptance/check reference, and current state. Separate meaningful dependencies and integration work; do not substitute a list of files, Skill names, or agent roles for task decomposition.
- Order items by prerequisites and user value, select one ready item, and set the next action. Preserve completed items and failed approaches when revising the remaining plan. An added request updates the same accepted workstream unless it changes the milestone.
- State affected areas, dependencies, interfaces, data changes, risks, verification, and recovery where they matter.
- Define the owning module, entrypoint, dependency direction, public contract, data owner, integration owner, affected checks, and superseded path before implementation when the change is non-trivial.
- Use a short plan for a bounded workstream; add milestones, shared contracts, integration ownership, or sequencing only when the work actually requires them.
- Let Codex choose implementation details that are reversible and consistent with the project.
- Do not plan unauthorized commits, pushes, deployments, purchases, credential use, destructive operations, or other external mutations.

Begin implementation when the current workstream has a clear outcome, boundary, project entrypoint, and executable verification method, and the selected item has satisfied prerequisites. Write these facts into the existing work record, briefly show the execution order, and proceed without routine document approval. Do not continue expanding the plan after it can guide the next change.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when the plan creates or changes repository structure, frontend/backend boundaries, shared contracts, database ownership, or the project version strategy.

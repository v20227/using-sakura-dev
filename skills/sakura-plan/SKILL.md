---
name: sakura-plan
description: Convert an accepted software outcome and current project facts into the smallest executable development plan. Use when work spans multiple meaningful changes, dependencies, integration points, or recovery checkpoints; do not use merely to restate a simple edit.
---

# Sakura Plan

Plan only enough to make the next useful software result executable, verifiable, and recoverable.

Generate and maintain the development plan, dependencies, sequencing, branches, worktrees, checkpoints, and recovery details by default. The user may inspect all of them and may edit or maintain the development plan and Roadmap. Codex continues to operate branches, worktrees, checkpoints, and recovery mechanics. Lead with the next visible result, any meaningful product tradeoff, and any decision that genuinely belongs to the user.

## Ground the plan

- Reinspect the current project, existing user changes, architecture, commands, dependencies, and applicable acceptance criteria.
- Correct plan assumptions that conflict with repository or runtime evidence.
- Identify the smallest working vertical slice that produces user-visible value.
- For a cross-boundary feature, identify the applicable frontend, contract, backend, database, integration, and end-to-end work. Record why any omitted boundary is unnecessary rather than creating empty scaffolding.
- Keep one primary workstream active and place non-blocking ideas, polish, speculative architecture, and unrelated cleanup outside it.

## Define executable work

- Map every planned change to an accepted outcome, acceptance criterion, or evidenced defect.
- State affected areas, dependencies, interfaces, data changes, risks, verification, and recovery where they matter.
- Define the owning module, entrypoint, dependency direction, public contract, data owner, integration owner, affected checks, and superseded path before implementation when the change is non-trivial.
- Use a short plan for a bounded workstream; add milestones, shared contracts, integration ownership, or sequencing only when the work actually requires them.
- Let Codex choose implementation details that are reversible and consistent with the project.
- Do not plan unauthorized commits, pushes, deployments, purchases, credential use, destructive operations, or other external mutations.

Begin implementation when the current workstream has a clear outcome, boundary, project entrypoint, and executable verification method. Do not continue expanding the plan after it can guide the next change.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when the plan creates or changes repository structure, frontend/backend boundaries, shared contracts, database ownership, or the project version strategy.

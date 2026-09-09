---
name: sakura-simplify
description: Reduce unnecessary code, duplication, dependencies, and structural complexity while preserving accepted software behavior. Use for requested codebase slimming or evidenced architecture congestion; not for routine feature work or release-file cleanup alone.
---

# Sakura Simplify

Make the affected software easier to understand and change, not merely shorter. Preserve its accepted behavior, public interfaces, data, and security boundaries.

For authorized non-trivial refactoring owned by this project task, use [Sakura Dev's primary workflow](../sakura-dev/SKILL.md#run-the-primary-workflow) to establish or recover the work item, dependencies, and preservation checks before editing. A bounded support assignment uses the parent's item; read-only diagnosis does not create implementation records.

## Find the actual overhead

- Distinguish a request to inspect from authorization to refactor. For an authorized cleanup, choose a bounded, useful structural result and proceed without asking the user to design the architecture.
- Separate handwritten source complexity from generated output, dependencies, assets, caches, and delivery size. A large repository is not proof that its application code needs rewriting.
- Trace the affected frontend routes and features, backend entrypoints and modules, contracts, data access, and runtime registrations. Check manifests, public exports, framework conventions, dynamic loading, and build configuration before treating an unreferenced symbol or file as dead.
- Prefer high-confidence problems: repeated implementations of the same rule, superseded paths, pass-through layers with no remaining responsibility, unnecessary dependencies, or unrelated responsibilities accumulating in one module.
- Establish current checks and representative user behavior before changing them. Where coverage is missing, add a focused characterization check; distinguish existing failures from regressions.
- Choose evidence appropriate to the problem: fewer competing implementations, reduced cross-module coupling, fewer unnecessary runtime dependencies, or a smaller measured artifact. File and line counts can help locate problems but are never deletion quotas or acceptance criteria by themselves.

## Simplify without changing the product

- Keep changes recoverable and reviewable. Preserve unrelated user changes; do not mix in new features, broad formatting, dependency upgrades, or a framework migration.
- Remove redundant behavior before adding abstractions. Merge duplicate rules only when their semantics and ownership really match. Split mixed responsibilities along existing feature and frontend/backend boundaries, not arbitrary file-size limits.
- Do not replace straightforward code with a generic framework, deeper inheritance, another manager, or a new shared utility merely to reduce repeated lines. Retain deliberate separation when it protects ownership or different behavior.
- Remove old implementations only after proving their replacement and affected callers work. No static search result alone proves the absence of dynamic callers or external users; preserve unresolved candidates and state what evidence is missing.
- Preserve validation, permission checks, error handling, transactions, concurrency protection, runtime logging, and migration history. Repetition at different trust boundaries can be necessary.
- Preserve required legal notices, user documentation, and useful tests. Names such as `old`, `log`, `temp`, or `legacy` are clues to inspect, not permission to delete.
- When removing a dependency, check build, test, runtime, and plugin usage, then update the manifest and authoritative lockfile through the established package manager. Change generated assets through their source and generator.
- Treat feature removal, public API changes, data-format changes, and changed compatibility as product decisions, not cleanup details. Resolve a missing decision before that change; continue independent safe simplifications within scope.

## Prove the result and stop

- Rerun checks for the changed boundaries and representative user paths, including dynamic entrypoints or lifecycle behavior affected by the cleanup. Do not weaken tests or drop supported cases to obtain a smaller result.
- Compare the chosen before/after evidence using the same measurement scope. Distinguish code removed from code merely moved; explain a useful responsibility split even if total lines increase.
- Once the scoped overhead is removed and preserved behavior is verified, stop. Do not repeatedly reopen passing modules for subjective polish or expand to a whole-repository rewrite.
- Report what became simpler, what remains intentionally, what behavior was exercised, and unresolved risks. If no justified reduction exists, say so instead of manufacturing deletions.

Keep useful evidence in the project's existing records. Use [Architecture and Versioning](../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md) when changing module ownership or versions and [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) when maintaining continuity. Delivery-only exclusions belong to [Sakura Release](../sakura-release/SKILL.md), not source deletion.

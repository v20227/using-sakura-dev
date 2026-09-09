---
name: sakura-verify
description: Verify software changes through current executable evidence, including targeted tests, type checks, builds, browser behavior, APIs, CLIs, integration, and package checks. Use after implementation, after repair, or when a reported failure must be reproduced.
---

# Sakura Verify

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Determine what the current implementation actually does and whether it satisfies the accepted outcome.

Keep commands, test layers, environment details, Evidence IDs, raw output, and status codes in maintained records. Explain or show them when useful or requested, but do not require the user to interpret test output. Lead with what now works, how it was actually tried, what could not be checked, and any limitation the user will notice.

## Select relevant evidence

- Read the current work item's acceptance and preserved behavior. Map each required condition to an actual check and result; inspect test assertions rather than treating a test name or green aggregate as proof. If acceptance is missing, the project owner establishes it through [Sakura Dev](../sakura-dev/SKILL.md#run-the-primary-workflow); a read-only verifier reports the evidence gap without changing records.
- Start with the fastest check that directly exercises the changed behavior.
- Use the project's existing test and build stack before introducing new verification machinery.
- Run broader type, lint, unit, integration, build, runtime, browser, API, CLI, migration, or package checks according to the affected behavior and risk.
- Exercise the main user path and important failure or boundary behavior when possible. Match evidence to the claimed effect: inspect visual outcomes in the actual interface and lifecycle requirements across the relevant runtime transitions. Source inspection and successful builds alone do not prove those outcomes.
- For a full-stack outcome, verify the applicable contract, backend, data, frontend, integration, and end-to-end path. Separate frontend and backend results do not prove their integration.
- For editing and persistence requirements, compare the relevant content and identities after the requested save/reload, restart, or migration transition. Storage existence, reduced object count, or a visible template alone cannot establish preservation. Exercise interactive requirements through reachable user controls; direct calls into hidden UI prove only the lower-level behavior.
- Verify affected architecture boundaries: no forbidden frontend/backend or database dependency, no business logic added to composition entrypoints, no duplicate contract, and no superseded reachable implementation after replacement.
- Select checks for the actual change and risk. Explain omitted checks when they affect confidence in the accepted result; do not enumerate irrelevant checks merely to mark them not applicable.
- Once the required checks pass on the current source or artifact, finish verification. Expand or repeat checks only when new changes, failures, or a specific unresolved risk justify it; do not rerun passing checks solely to seek more confidence.

## Preserve evidence integrity

- Record only checks that actually ran or behavior that was actually observed.
- Bind a result to the tested code or artifact state and relevant environment.
- Treat failed, skipped, blocked, and unavailable checks accurately; none of them is PASS.
- Invalidate affected evidence after a behavior-changing code, configuration, dependency, schema, migration, integration, fixture, build, or deployment change.
- Rerun the original failed check and affected regressions after repair.
- When work includes a commit, a completed Bug fix, a version change, or a delivery artifact, check the authoritative release record against the fixed-width display version, strict-semver machine mapping, increment event, and associated change. Include fixes discovered during implementation. Reject missing or duplicate increments and self-triggering version-only commits.

On failure, record the exact check, relevant output, expected behavior, actual behavior, reproduction, environment facts, and likely affected boundary internally. On success, record what is proven and what remains unverified. Do not make the final completion decision from source inspection alone.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when verifying version accounting, a full-stack slice, module ownership, or architecture cleanup.

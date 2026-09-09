---
name: sakura-verify
description: Verify software changes through current executable evidence, including targeted tests, type checks, builds, browser behavior, APIs, CLIs, integration, and package checks. Use after implementation, after repair, or when a reported failure must be reproduced.
---

# Sakura Verify

Determine what the current implementation actually does and whether it satisfies the accepted outcome.

Keep commands, test layers, environment details, Evidence IDs, raw output, and status codes in maintained records. Explain or show them when useful or requested, but do not require the user to interpret test output. Lead with what now works, how it was actually tried, what could not be checked, and any limitation the user will notice.

## Select relevant evidence

- Start with the fastest check that directly exercises the changed behavior.
- Use the project's existing test and build stack before introducing new verification machinery.
- Run broader type, lint, unit, integration, build, runtime, browser, API, CLI, migration, or package checks according to the affected behavior and risk.
- Exercise the main user path and important failure or boundary behavior when possible.
- For a full-stack outcome, verify the applicable contract, backend, data, frontend, integration, and end-to-end path. Separate frontend and backend results do not prove their integration.
- Verify affected architecture boundaries: no forbidden frontend/backend or database dependency, no business logic added to composition entrypoints, no duplicate contract, and no superseded reachable implementation after replacement.
- Give a project-fact reason for every check treated as not applicable.

## Preserve evidence integrity

- Record only checks that actually ran or behavior that was actually observed.
- Bind a result to the tested code or artifact state and relevant environment.
- Treat failed, skipped, blocked, and unavailable checks accurately; none of them is PASS.
- Invalidate affected evidence after a behavior-changing code, configuration, dependency, schema, migration, integration, fixture, build, or deployment change.
- Rerun the original failed check and affected regressions after repair.
- Check that the fixed-width display version, strict-semver machine mapping, increment event, and associated commit or completed non-Git Bug fix agree. Reject a duplicate increment for the same Bug-fix commit and a separate version-only commit created solely to record the increment.

On failure, record the exact check, relevant output, expected behavior, actual behavior, reproduction, environment facts, and likely affected boundary internally. On success, record what is proven and what remains unverified. Do not make the final completion decision from source inspection alone.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when verifying version accounting, a full-stack slice, module ownership, or architecture cleanup.

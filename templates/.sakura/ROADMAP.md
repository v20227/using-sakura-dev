# Roadmap

Codex generates and maintains workstream order from user value, dependencies, risk, and the accepted milestone. The user may inspect the entire file and may edit or maintain milestone outcomes, priorities, scope, sequencing, and deferred ideas. Codex operates identifiers, dependency checks, status, versions, and completion evidence. The user is not required to decompose technical tasks. Reconcile user edits with current project evidence.

CODEX-OWNED DEFAULT RECORD. Do not ask the user to fill this file as a prerequisite. Show or link it when useful or requested, and accept edits within the user-maintainable product and planning fields. Never require the user to choose an ID, status, mode, role, stage, evidence value, task boundary, or verification method. Lead with the next visible result or a product choice that belongs to the user.

## Work mode

Mode: GUIDED

Allowed modes:

```text
GUIDED | MILESTONE_AUTOPILOT
```

## Current milestone

Milestone ID:
Milestone name:
User-visible end-to-end outcome:
Target version:
Use the fixed-width display form such as `0.100.00`; Codex maintains the machine-version mapping separately.
Status: PLANNING

Milestone Acceptance:

| ID | Observable end-to-end result | Verification | Status |
|---|---|---|---|
| M-AC-01 |  |  | NOT_RUN |

## Workstream queue

Only one workstream may be ACTIVE. A non-trivial active workstream normally has its own Codex task and returns a concise completion candidate to the project task.

| Priority | Workstream ID | Type | Intended result | Dependencies | Status | Target version |
|---:|---|---|---|---|---|---|
| 1 | W-001 | FEATURE |  | NONE | BACKLOG |  |

Allowed type:

```text
FEATURE | REFACTOR | MIGRATION | RELEASE | AUDIT | DIAGNOSIS | INTEGRATION
```

Allowed status:

```text
BACKLOG | READY | ACTIVE | DONE | BLOCKED | DEFERRED | CANCELLED
```

## Selection rule

Select the next workstream by:

1. required dependency for the core user path;
2. earliest user-visible value;
3. uncertainty reduction;
4. unblock impact;
5. polish and optimization.

## Deferred ideas and cleanup

| ID | Idea / old semantic / cleanup | Why deferred | Revisit condition |
|---|---|---|---|

Deferred items do not enter the current workstream automatically.

## Milestone completion

- End-to-end Evidence IDs:
- Release Candidate:
- Released version:
- Remaining non-blocking items:

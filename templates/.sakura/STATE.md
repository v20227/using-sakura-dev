# Delivery State

AI updates this file after every material state transition.

INTERNAL CODEX RECORD. Never show, quote, link, or ask the user to fill this file by default. Never ask the user to choose an ID, status, mode, role, stage, evidence value, task boundary, or verification method. Translate state into a visible result, meaningful blocker, or user decision.

Project:
Project status: DISCOVERY
Work mode: GUIDED
Current milestone:
Milestone status: PLANNING
Current workstream:
Workstream type: FEATURE | REFACTOR | MIGRATION | RELEASE | AUDIT | DIAGNOSIS | INTEGRATION
Workstream status: DISCUSS

## Authority state

- Project constitution version:
- Canonical Glossary effective version:
- Current milestone contract version:
- Current workstream contract version:
- Pending user product decision: NONE

## Environment state

- Stable branch:
- Working branch / worktree:
- Current development commit:
- Last verified stable commit:
- Development run method:
- Target user environment:

## Current position

- Now:
- Next:
- Blocked by: NONE
- Active failure: NONE
- Repair attempt: 0
- Diagnosis completed: NO
- Recovery decision: NONE

## Context ownership

- Context role: PROJECT | WORKSTREAM | SUPPORT
- Parent task:
- Single owner:
- Project task:
- Current workstream task:
- Active supporting subagents:
- Separate diagnosis task: NONE
- Handoff artifact:
- Handoff status: PENDING | ACKNOWLEDGED
- Context cleanup owner: PARENT
- Context cleanup trigger: HANDOFF_ACKNOWLEDGED
- Context cleanup action: CLOSE_SUBAGENT_THREAD | ARCHIVE_TASK
- Context cleanup result: PENDING | SUCCEEDED | UNAVAILABLE | FAILED
- Context close condition:

### Context ledger

| ID | Role | Objective | Write scope | Context status | Handoff status | Handoff artifact | Cleanup action / result |
|---|---|---|---|---|---|---|---|
|  |  |  | NONE | ACTIVE | PENDING |  |  |

Context status: `ACTIVE | RETURNED | CLOSED | ARCHIVED`. A returned context may reach `CLOSED` or `ARCHIVED` only after handoff is `ACKNOWLEDGED`. Final integration is tracked by the workstream rather than the supporting-context lifecycle.

### Resume reconciliation

Before new work:

- For `RETURNED` plus handoff `PENDING`, retrieve and record a recoverable handoff, then acknowledge it.
- For handoff `ACKNOWLEDGED` plus cleanup `PENDING` or `FAILED`, retry the recorded native cleanup action.
- For cleanup `UNAVAILABLE`, stop reusing that context and continue from the parent record.

### Delegation checkpoints

| Phase | Checked at | Delegated context ID | No-delegation reason | Status |
|---|---|---|---|---|
| WORKSTREAM_START |  |  |  | PENDING |
| BEFORE_IMPLEMENTATION |  |  |  | PENDING |
| AFTER_FIRST_FAILED_REPAIR |  |  |  | NOT_APPLICABLE |
| BEFORE_COMPLETION |  |  |  | PENDING |

## Acceptance progress

- PASS:
- FAIL:
- NOT_RUN:
- Current Evidence IDs:
- Invalidated Evidence IDs:

## Roadmap continuation

- Current workstream priority:
- Dependency-ready next workstream:
- May continue automatically: NO
- Reason if paused:

## Release state

- Version baseline: `0.100.00`
- Display version: `0.100.00`
- Machine version: `0.100.0`
- Build / cache identifier:
- Last counted event ID:
- Last counted commit:
- Pending completed Bug-fix event awaiting commit association: NONE
- Increment trigger: BASELINE | COMMIT | COMPLETED_BUG_FIX
- Triggering commit or non-Git change:
- Last clean released version:
- Current Release Candidate: NONE

## Session handoff

- Completed:
- Remaining:
- Exact next action:
- Files and commands to inspect first:

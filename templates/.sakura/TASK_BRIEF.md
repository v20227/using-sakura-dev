# Task Brief

INTERNAL CODEX RECORD. Never show, quote, link, or ask the user to fill this file by default. Codex generates it before starting a native subagent or separate Codex task. Convert the completed fields into a cohesive opening prompt; do not send this form to the user.

Context type: SUBAGENT | NEW_TASK
Context ID:
Parent project / workstream:
Parent task:
Handoff / integration owner:
Handoff artifact type:
Handoff artifact location:
Handoff source baseline:
Handoff integrity reference:
Handoff status: PENDING | ACKNOWLEDGED
Cleanup owner: PARENT
Cleanup trigger: HANDOFF_ACKNOWLEDGED
Cleanup action: CLOSE_SUBAGENT_THREAD | ARCHIVE_TASK
Cleanup result: PENDING | SUCCEEDED | UNAVAILABLE | FAILED
Reason for clean or supporting context:
Work split from parent:
Project / repository:
Starting baseline:
Worktree / environment:
Wait / integration behavior:
Close condition:
Target lifecycle state: CLOSED | ARCHIVED

## Generated prompt contract

Professional role: You are the [task-specific specialist] for this responsibility.

Relevant expertise and focus:

Exact responsibility:

Single deliverable:

Concrete problem or intended outcome:

Accepted user-visible outcome and decisions to preserve:

Minimum verified context and current source state:

Allowed read scope:

Exclusive write scope: NONE

Exclusions and authority limits:

Required evidence and checks:

Expected concise return:

Exact stop condition:

## Prompt checks

- The role explains a useful specialist perspective and does not add empty prestige.
- The prompt is self-contained and does not assume access to another conversation.
- The prompt does not consist of `continue`, `fix this`, `review this`, a title, issue number, or file path.
- The prompt references durable artifacts and minimum facts instead of copying the full parent conversation.
- A subagent prompt states the work split, wait behavior, and returned summary or artifact.
- A new-task prompt states one deliverable, exact project and baseline, accepted outcome, and handoff or integration owner.
- Before dispatch, all required project, baseline, environment, instruction, and handoff fields contain verified values rather than unresolved placeholders.
- Before cleanup, the parent can retrieve the result from the recorded handoff artifact and has marked handoff `ACKNOWLEDGED`.
- Handoff acknowledgment immediately triggers `CLOSE_SUBAGENT_THREAD` or `ARCHIVE_TASK`; final integration and project acceptance do not delay it.
- The cleanup action and its actual result are recorded. An archived task may remain recoverable and is not described as permanently deleted.
- Cleanup cannot discard unique unintegrated work or expand authority to delete project or external resources.
- The supplied context grants no authority beyond the explicit scope.

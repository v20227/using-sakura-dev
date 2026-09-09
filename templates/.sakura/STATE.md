# Resume State

Keep this file short enough for a new main task to identify where to continue. Codex maintains it; the user may inspect it without managing its fields.

## Resume pointers

- Project: [PROJECT.md](PROJECT.md)
- Milestone and queue: [ROADMAP.md](ROADMAP.md)
- Current workstream: [CURRENT_WORKSTREAM.md](CURRENT_WORKSTREAM.md)
- Architecture: [ARCHITECTURE.md](ARCHITECTURE.md)
- Verification evidence: [EVIDENCE.md](EVIDENCE.md)
- Version and release state: [RELEASE.md](RELEASE.md)
- Working directory / worktree and source baseline:
- Exact next action:
- Blocker requiring action, if any:

Link the authoritative records. Do not repeat their versions, acceptance results, queue status, or repair counters.

## Supporting-context ledger

The parent maintains this single record of assignment identity, recoverable handoff, and cleanup.

| Context ID / native location | Objective and scope | Source / workspace | Status | Handoff | Result / evidence location | Cleanup action / actual result |
|---|---|---|---|---|---|---|
|  |  |  | ACTIVE | PENDING |  |  |

- Context status: ACTIVE, RETURNED, CLOSED, or ARCHIVED.
- Handoff: PENDING or ACKNOWLEDGED.
- Cleanup result: PENDING, SUCCEEDED, UNAVAILABLE, or FAILED.
- The parent owns cleanup. Acknowledged recoverable handoff triggers immediate native close or archive; final integration does not delay it.
- For unique changes, the linked handoff records source baseline, artifact location, and commit, checksum, or equivalent integrity reference.
- Record actual tool outcomes. Do not mark a context closed or archived when that action was unavailable or failed.

## Resume reconciliation

Before editing, read the current work item's scope, preserved requirements, dependencies, repair history, and evidence. Reconcile stale completion labels against the actual source and update the exact next action. A new message, resumed context, or compaction does not reset the accepted milestone.

Check the ledger against native status before dispatching work. Wait for active assignments without resending them. Receive returned results, make their handoff recoverable, and perform available cleanup. Retry previously failed cleanup when relevant; unavailable cleanup does not prevent the parent continuing from its accepted result.

Each supporting conversation receives one assignment. Subsequent work uses a fresh context. Keep old completed rows in project history when they are no longer needed for immediate recovery.

# Release State

AI manages version and release decisions. The user is not required to understand Git or packaging details.

CODEX-OWNED DEFAULT RECORD. Do not ask the user to fill or operate this file. Show or explain release details when useful or requested, without transferring release operations to the user. Lead with what they can run now, what another person can install, and any action that needs their authorization.

## Version policy

Current display version: `0.100.00`
Current machine version: `0.100.0`
Build / cache identifier:
Version scheme: FIXED_WIDTH_DECIMAL

Default recommendation:

```text
0.100.00 -> 0.100.01 -> ... -> 0.100.99 -> 0.101.00
```

- Advance once per Git commit or completed bug-fix change.
- Do not count a bug fix and its recording commit twice.
- Uncommitted edits, autosaves, test reruns, caches, and abandoned attempts do not increment the version.
- Record the triggering commit or completed non-Git change.
- Record one stable event ID for every increment. Associate a later commit with an already-counted completed Bug fix instead of incrementing twice.
- Include a version update in its triggering work commit. Do not create a separate version-only commit.
- Normalize only machine metadata that requires strict semantic versioning; keep the fixed-width display version in user-facing records and artifact names.

Project-specific override:

## Increment ledger

| Event ID | Display version | Machine version | Trigger | Commit / non-Git change | Commit association | Artifact or state | Result |
|---|---|---|---|---|---|---|---|
| V-BASELINE | 0.100.00 | 0.100.0 | BASELINE |  | NOT_APPLICABLE |  | CURRENT |

## Environment definitions

### WORKING

- Branch / worktree:
- Display version:
- Machine version:
- Build / cache identifier:
- Development command:
- Development-only dependencies or configuration:
- Known unstable areas:

### WORKSTREAM_DONE

- Workstream ID:
- Workstream type:
- Verified commit:
- Evidence IDs:
- Integration into stable branch:

### RELEASE_CANDIDATE

- Display version:
- Machine version:
- Exact commit:
- Clean checkout / worktree:
- Build command:
- Production / distribution configuration:
- Artifact path:

### RELEASED

- Display version:
- Machine version:
- Exact commit:
- Artifact:
- Target user environment:
- Verification Evidence:
- Released at:

## Clean release checklist

- [ ] Milestone end-to-end Acceptance is PASS.
- [ ] Release Candidate is built from a clean checkout or worktree.
- [ ] Exact commit and version are recorded.
- [ ] Display version advanced exactly once for its commit or completed non-Git bug fix, with no duplicate increment.
- [ ] The version update is part of the triggering work commit; no separate version-only commit was created.
- [ ] Strict-semver machine metadata maps to the fixed-width display version without changing the user-facing version.
- [ ] Build does not depend on uncommitted files.
- [ ] Secrets, personal data, local absolute paths, caches and temporary files are absent.
- [ ] Development-only logging, mock data and debug configuration are excluded from the distribution artifact.
- [ ] The current project's complete `.sakura/` development archive is absent from the distribution artifact while remaining preserved in the development project.
- [ ] Any intentionally distributed `.sakura` template, schema or fixture is required by product functionality and contains no current project records.
- [ ] Internal PRDs, execution plans, task state, evidence, repair logs, handoffs, reviews, raw diagnostic output and development summaries are absent unless a specific item is intentionally rewritten as user-facing documentation.
- [ ] Required runtime assets and dependencies are included.
- [ ] Archive, installer or package integrity is checked.
- [ ] The produced artifact contents were inspected directly; exclusion configuration alone was not treated as proof.
- [ ] Artifact is opened, installed or run in the intended user environment.
- [ ] Known limitations and upgrade instructions are recorded.

## Release contents

Source repositories may retain tests, fixtures and development documentation. Record what belongs in the user-facing artifact.

Included:

-

Excluded:

-

## Release history

| Version | Type | Milestone | Commit | Artifact | Verification | Status |
|---|---|---|---|---|---|---|

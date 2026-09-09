# Version and Release Record

Codex maintains version accounting and release evidence here. Other records reference this file instead of storing another current version.

## Version policy

- Display version: `0.100.00`
- Machine version: `0.100.0`
- Build / cache identifier:
- Project-specific override, if any:

Default sequence: `0.100.00 -> 0.100.01 -> ... -> 0.100.99 -> 0.101.00`.

Advance once per Git commit or completed bug-fix change unless the project has an explicit release-oriented override. A fix and its recording commit share one increment. Uncommitted edits, autosaves, test reruns, and cache refreshes alone do not increment it. Include a version update in its triggering work commit; never create a self-triggering version-only commit. Normalize only machine metadata that requires strict semantic versioning.

For the public Sakura Dev repository, use the release-oriented override: contributor commits inside a PR do not each change the version; the maintainer increments once per formal public release or completed bug-fix merge, with a matching changelog entry, Git Tag, and GitHub Release.

## Increment ledger

| Event | Display / machine version | Triggering change | Commit association | Recoverable state |
|---|---|---|---|---|
| BASELINE | 0.100.00 / 0.100.0 | Initial baseline |  |  |

Associate a later commit with a previously counted completed fix. Treat amend or rebase replacements as the same logical event, not fresh work.

## Delivery artifact

- Intended user environment and delivery type:
- Exact source commit or recoverable state:
- Display / machine version and build identifier:
- Build method and artifact location:
- Artifact verification references:
- Result: RELEASE_CANDIDATE | RELEASED | DEPLOYED | PUBLISHED
- Known limitations and upgrade instructions:

Each artifact keeps its historical version even after the current version changes.

## Release verification

- Build from known, recoverable source using the real distribution configuration; isolate the build when local-only files could affect it.
- Verify the actual artifact contains required runtime assets and dependencies.
- Exclude the current project's `.sakura/` archive and equivalent internal plans, evidence, logs, task handoffs, and development summaries while retaining them with the development project.
- A required product template, schema, or fixture named `.sakura` may ship only when it contains no current project records.
- Inspect the actual archive or package for development residue, secrets, personal data, and unintended local paths.
- Open, install, or run the artifact in the intended environment when available and verify the critical user path.
- Keep unavailable checks explicit. Claim deployment or publication only after the authorized external action succeeded and was observed.

## Release history

| Version / build | Source | Artifact | Verification | Delivery result |
|---|---|---|---|---|
|  |  |  |  |  |

Use PROJECT.md for development commands, CURRENT_WORKSTREAM.md for implementation acceptance, and EVIDENCE.md for executed checks. Preserve previous releases unless their replacement or removal is authorized.

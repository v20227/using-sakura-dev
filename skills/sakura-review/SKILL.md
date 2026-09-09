---
name: sakura-review
description: Review a software change against the accepted outcome, current code, and actual verification evidence, then recommend or record whether it passes, needs repair, or is blocked according to the current context role. Use before closing a workstream or when the user requests a code or completion review.
---

# Sakura Review

Review the requested behavior, actual diff, current evidence, and delivery target. A supporting reviewer recommends a result; only the project task records final acceptance and closes the workstream.

Keep `RECOMMEND_PASS`, `PASS`, `FIX_REQUIRED`, `BLOCKED`, findings categories, Evidence IDs, and review mechanics concise by default. Explain or show them when useful or requested, but do not ask the user to operate the review system. Lead with whether the requested result is ready to use, still needs work, or needs one specific decision or external action, plus any limitation the user will actually notice.

## Review the real result

- Confirm the review scope and preserve unrelated user changes.
- For a non-trivial workstream, use an independent read-only subagent review when available so completion is not decided only by the implementation context. Record unavailability when an independent review cannot run.
- Inspect the actual diff and relevant surrounding code instead of relying only on summaries.
- Check accepted behavior, important failure paths, regression risk, data integrity, security, privacy, compatibility, integration, and maintainability in proportion to the change.
- Check architecture ownership and congestion in the affected scope: entrypoint business logic, mixed responsibilities, duplicate implementations, deprecated routes or semantics, unreachable code, unused abstractions, unowned files, speculative empty scaffolding, contract duplication, and frontend/backend boundary violations.
- When a full-stack outcome is claimed, require current contract or integration evidence and an end-to-end user path; separate frontend and backend checks alone are insufficient.
- Treat duplicate version increments for the same Bug-fix commit, a version-only self-triggering commit, an incorrect fixed-width carry, or a mismatched strict-semver machine mapping as findings that require repair.
- Check that verification evidence is current for the reviewed implementation and that failures, skips, limitations, and accepted risks are visible.
- When no-inherited-license mode is active, review provenance as a blocking acceptance condition. Check for copied or mechanically transformed external code, tests, comments, documentation, assets, schemas, generated bundles, distinctive internal structure, third-party dependencies, and notices that indicate governed material remains. Removing a notice without independently replacing the governed material is a blocking finding.
- Separate blocking findings from non-blocking improvements.
- Give each finding a concrete location or behavior, evidence, impact, and smallest useful repair direction.

## Decide and stop

- In a `SUPPORT` review, return `RECOMMEND_PASS` when the accepted outcome is verified and no blocker remains, `RECOMMEND_PASS_WITH_NOTES` when all remaining notes are non-blocking, `FINDINGS` when repair is required, or `BLOCKED` when evidence is unavailable.
- In the `PROJECT` task, check the recommendation against the integrated state and current evidence before recording `PASS` or `PASS_WITH_NOTES`; record `FIX_REQUIRED` when implementation, integration, or required evidence prevents acceptance, and `BLOCKED` when a reliable decision requires unavailable code, environment, authority, access, or product direction.
- After a review-driven change, invalidate affected evidence and require re-verification.
- When the workstream passes, establish a recoverable state and stop changing it for unaccepted polish. Put later improvements into separate work.

Do not confuse code written, tests compiled, release ready, deployed, or published with one another. Record the strongest claim the current evidence supports, then translate it into what the user can actually use or still needs.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when reviewing a new project structure, a full-stack boundary change, or reported code congestion.

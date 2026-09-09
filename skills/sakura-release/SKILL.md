---
name: sakura-release
description: Prepare and verify a user-ready software release from a known source state. Use when the user asks for a clean version, distributable archive, installer, release candidate, deployment, publication, or clarification of development versus released versions.
---

# Sakura Release

Produce the exact delivery state requested by the user without confusing a working development environment with a verified release.

Generate and maintain version policy, commit IDs, release states, build configuration, checklists, and artifact audits by default. Explain or show them when useful or requested, but do not require the user to operate release mechanics. Lead with whether the result can currently be previewed only in the development environment or has been prepared as a clean version another person can open or install, how to use it, and any visible limitation.

## Establish the delivery target

- Determine whether the requested result is a prototype, implemented feature, tested build, release candidate, user-ready release, deployment, or publication.
- Inspect the project's established version policy, build process, supported user environment, distribution configuration, and previous release artifacts.
- Recommend a version change when the project has no established rule; preserve any explicit project-specific sequence.
- Use the fixed-width decimal display sequence from `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` as the Sakura Dev default when the project has no established version policy. Keep the exact display version in project and user-facing release records, and normalize only the machine metadata when a package format requires strict semantic versioning.
- Advance the display version once for each Git commit or completed bug-fix change. A bug fix and its recording commit are one increment rather than two; uncommitted edits, autosaves, test reruns, caches, and abandoned attempts do not increment it.
- Include the version update in the same commit as its triggering work. Never create a separate version-only commit after the work, because that commit would trigger another increment.
- Require separate authorization for production deployment, publication, payment, credential use, irreversible migration, or destructive external action.

## Build the release

- Use a known commit or equivalent recoverable source state.
- Build from a clean checkout or isolated worktree when uncommitted or local-only state could affect the artifact.
- Use the real production or distribution configuration and include required runtime assets and dependencies.
- Treat the repository-local project-state `.sakura/` directory as project-specific development state. Keep it with the development project for continuity, but unconditionally exclude it from every user-facing archive, installer, package, source export, deployment bundle, and other release artifact.
- Do not confuse the current project's populated development archive with an intentionally distributed empty template, schema, or test fixture that is part of the product itself. Include such a product asset only when the released functionality requires it and verify that it contains no records from the current development project.
- Exclude equivalent internal development records even when they are stored outside `.sakura/`, including working PRDs not intended as product documentation, execution plans, task state, evidence ledgers, repair logs, raw test or diagnostic output, subagent or task handoffs, internal reviews, and development summaries. Do not exclude user documentation, required legal notices, release notes, or runtime assets merely because they are text files.
- Exclude secrets, personal data, local absolute paths, caches, temporary files, mocks, source maps when inappropriate, debug output, and development-only configuration from the user-facing artifact.
- When no-inherited-license mode is an accepted requirement, audit both source and the built artifact for third-party code, vendored packages, bundled dependencies, generated bundles, models, fonts, media, templates, LICENSE or NOTICE files, copyright and attribution statements, and license headers. Pass only when no delivered material creates an inherited license, attribution, or notice obligation.
- Never delete required legal or provenance notices to force that audit to pass. Replace or remove the governed component itself and rebuild the artifact; if that would remove required functionality, report the exact conflict.
- Preserve the previous release unless replacement or removal is explicitly authorized.

## Verify the artifact

- Check package or archive integrity.
- Inspect the actual artifact contents and fail release verification if the current project's `.sakura/` archive or any internal development record is present. A source-tree exclusion rule, ignore file, or packaging configuration is not proof until the produced artifact itself has been inspected.
- Install, open, or run the actual artifact in the intended user environment when available.
- Verify the critical user path and record the exact version, source state, artifact, environment, result, and known limitations.
- Verify that the display version, machine version, build identifier, triggering commit or non-Git change, artifact name, and release record agree with the project's version policy.
- Use `RELEASE_CANDIDATE` until the user-facing artifact itself has passed the required checks.
- Claim `DEPLOYED` or `PUBLISHED` only after that external action actually occurred and its result was observed.

Finish with a clear distinction between a result that can only be previewed in the current environment and a clean version that another person can directly open, install, or use.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` whenever assigning, incrementing, normalizing, or auditing a version.

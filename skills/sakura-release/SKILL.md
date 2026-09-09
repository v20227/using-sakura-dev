---
name: sakura-release
description: Prepare and verify a user-ready software release from a known source state, including pre-release artifact cleanup. Use for a clean version, distributable archive, installer, release candidate, pre-publication check, deployment, publication, or development-versus-release clarification.
---

# Sakura Release

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Produce the exact delivery state requested by the user without confusing a working development environment with a verified release.

Connect release preparation to the accepted delivery work item and its artifact checks. For non-trivial preparation without an adequate current item, the project owner recovers it through [Sakura Dev's primary workflow](../sakura-dev/SKILL.md#run-the-primary-workflow) before changes. A pre-release inspection remains read-only and reports missing readiness evidence rather than rewriting project status.

Generate and maintain version policy, commit IDs, release states, build configuration, checklists, and artifact audits by default. Explain or show them when useful or requested, but do not require the user to operate release mechanics. Lead with whether the result can currently be previewed only in the development environment or has been prepared as a clean version another person can open or install, how to use it, and any visible limitation.

## Establish the delivery target

- Determine whether the requested result is a prototype, implemented feature, tested build, release candidate, user-ready release, deployment, or publication.
- Inspect the project's established version policy, build process, supported user environment, distribution configuration, and previous release artifacts.
- Recommend a version change when the project has no established rule; preserve any explicit project-specific sequence.
- Use the fixed-width decimal display sequence from `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` as the Sakura Dev default when the project has no established version policy. Keep the exact display version in project and user-facing release records, and normalize only the machine metadata when a package format requires strict semantic versioning.
- Advance the display version once for each Git commit or completed bug-fix change unless the project has an explicit release-oriented override. For the public Sakura Dev repository, contributor commits inside a PR do not each increment the version; the maintainer increments once per formal public release or completed bug-fix merge. A bug fix and its recording release are one increment rather than two; uncommitted edits, autosaves, test reruns, caches, and abandoned attempts do not increment it.
- Include the version update in the same commit as its triggering work. Never create a separate version-only commit after the work, because that commit would trigger another increment.
- Check authorization for production deployment, publication, payment, credential use, irreversible migration, or destructive external action. Reuse existing authorization within its scope; ask only for authority that is actually missing.
- A pre-release inspection is read-only unless preparation or repair is also requested; it does not authorize publication. Apply `sakura-security` when the release has a concrete security concern, a material change to a sensitive boundary, or no trustworthy review baseline for exposed sensitive operations. Keep later reviews focused on changed risks rather than repeating an unchanged full audit.

## Clean the delivery, preserve development

- Classify what belongs in the requested artifact: runtime files and assets for an application, and necessary source, tests, build configuration, and lockfiles for a source distribution. Prefer an explicit packaging include set with targeted exclusions over archiving the entire working folder.
- Fix authorized packaging rules or prepare a fresh staging directory; do not delete the project's `.sakura/`, evidence, user changes, or source history to make an archive look clean. `.gitignore` alone does not define all package formats.
- Inspect likely leakage in nested archives, generated bundles, source maps, configuration, and copied assets as applicable. Do not echo discovered secret values. Preserve required notices, user documentation, runtime logging code, migrations, and product fixtures; filename keywords are not a deletion rule.
- Structural slimming is a separate bounded change when requested or needed to resolve an actual blocker. Do not begin a broad refactor solely because a release is approaching. After an authorized cleanup or repair, rebuild and invalidate the affected artifact checks.

## Build the release

- Use a known commit or equivalent recoverable source state. Maintain version accounting and artifact history in the project's single release record rather than copying mutable versions into other state files.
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
- Check that required runtime files and notices are present as well as that internal or sensitive files are absent. Record the inspected inventory and content digest so the verified candidate is distinguishable from an older or later build; rebuild and recheck if its content changes.
- Install, open, or run the actual artifact in the intended user environment when available.
- Verify the critical user path and record the exact version, source state, artifact, environment, result, and known limitations.
- Verify that the display version, machine version, build identifier, triggering commit or non-Git change, artifact name, and release record agree with the project's version policy.
- Use `RELEASE_CANDIDATE` until the user-facing artifact itself has passed the required checks.
- Claim `DEPLOYED` or `PUBLISHED` only after that external action actually occurred and its result was observed.

Finish with a clear distinction between a result that can only be previewed in the current environment and a clean version that another person can directly open, install, or use.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` whenever assigning, incrementing, normalizing, or auditing a version.

---
name: sakura-security
description: Audit software trust boundaries and release exposure with evidence-backed findings, and verify authorized security repairs. Use for requested security audits, concrete security concerns, or material changes to sensitive boundaries; not for a full audit on every ordinary edit.
---

# Sakura Security

Identify actionable security risks in the actual application and delivery environment. A security audit is read-only unless the user also authorizes repairs; necessary non-mutating local checks and isolated reproductions remain appropriate.

When authorized non-trivial repairs become the project task's responsibility, connect them to [Sakura Dev's primary workflow](../sakura-dev/SKILL.md#run-the-primary-workflow) before implementation. Supporting reviewers return findings to the parent; reading or auditing a project does not authorize changing its work records.

## Scope the review

- Establish the requested source or artifact, supported environment, protected data and operations, likely callers, and authorization for any testing. Distinguish a local prototype, private service, desktop application, and public deployment instead of imposing one web checklist on all projects.
- Reuse an existing trustworthy baseline. For a bounded change, review the affected trust boundaries and callers; widen only when the change or a concrete finding justifies it. For an initial or explicitly broad audit, identify important entrypoints and coverage gaps before choosing the highest-risk paths.
- Trace untrusted input to privileged effects across the applicable frontend, API, IPC, plugin, file, database, shell, and external-service boundaries. Inspect enforcement where the effect happens, not only in the interface or type declarations.
- Follow established project checks and available capabilities. Do not install scanners, connect services, upload source, or access unrelated credentials merely because a security Skill is active.

## Investigate relevant risks

- Verify authentication and authorization separately, including resource ownership, role or tenant boundaries, sensitive state transitions, and enforcement beyond client-side controls.
- Follow input and output handling through file paths and uploads, queries, command execution, rendered content, deserialization, and outbound requests where present. Inspect the real validation and containment logic rather than flagging function names alone.
- Inspect sensitive-data handling in source, configuration, logs, generated clients, bundles, and requested artifacts. Search with redacted output or file/location-only results; never reproduce secret values in reports, commands, or test fixtures. Do not test a discovered credential against a service.
- Review session and cryptographic use, operational permissions, debug/admin exposure, and resource limits only where the application's behavior makes them relevant. Preserve necessary runtime audit logging while checking it for sensitive-data leakage.
- Resolve dependency findings against the actual installed or locked version, runtime/build exposure, and current primary advisories. An automated finding is a lead to triage, not proof of reachability; failed or unavailable scans are coverage gaps, not clean results.
- Use safe local reproductions with synthetic data when they add confidence. Production probing, destructive payloads, external submissions, credential rotation, and history rewriting need their own applicable authorization; a general review does not authorize them.

## Return actionable evidence

- For each finding, provide a concrete location, entrypoint-to-effect path, required conditions, impact and severity reasoning, verification performed, and the smallest useful repair. Distinguish a demonstrated failure, a source-supported risk, and an unverified hypothesis; do not invent a reproduction or claim an exploit ran.
- Separate release blockers from non-blocking hardening and unresolved coverage. Prioritize by credible impact and exposure rather than warning count. An unavailable check that is necessary to judge a high-risk boundary remains unresolved.
- When record updates are authorized, keep findings and redacted evidence in the project's existing workstream or evidence records; otherwise return them to the user or parent without project edits. Avoid creating a second security tracking system for a small review.
- For authorized repairs, retain a regression check that fails for the vulnerable behavior and passes after the fix, while legitimate behavior still works. Recheck the changed boundary and artifact as applicable; stop at the agreed risk reduction rather than escalating into unrelated hardening.
- If secret material has already escaped, removing it from current files is not proof of revocation or removal from history and prior artifacts. Report the remaining exposure without exposing the value and obtain any missing authority for containment actions.
- Finish with the reviewed scope, actionable findings, checks actually run, and remaining uncertainty. No findings in that scope is not a guarantee that the whole product is secure.

Use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) when maintaining project records. [Sakura Release](../sakura-release/SKILL.md) owns clean staging, actual package inspection, and publication status; this audit neither publishes nor implies permission to publish.

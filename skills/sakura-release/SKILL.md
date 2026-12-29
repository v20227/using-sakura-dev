---
name: sakura-release
description: 构建、打包、安装、回退与发布核验。 Deliver software through the requested endpoint and verify the actual package, runtime and release state.
---

# Sakura Release

Apply the [operating model](../../knowledge/OPERATING_MODEL.md). Confirm the authorized endpoint, platform, target version, checks and recovery path. Use the project's own tools. Apply the [distribution contract](references/public-release-boundary.md) only to Sakura Dev itself.

1. Build into a fresh destination. Inspect shipped contents, required runtime assets, notices, exclusions, version and digest. Run the actual packaged entry and one representative action in a clean environment. Stop here for a package-only request.
2. Before an authorized installation, preserve the previous instance and user data. Test recovery in isolation for an upgrade. Check active discovery, loaded path, version and behavior after activation. Report any restart still needed. On failure restore only owned changes and confirm the prior state.
3. Track review against the current change and CI against the current head. Distinguish blocked, waiting, ready, queued and merged. Recheck affected behavior after integration or base changes. Readiness alone grants no permission.
4. Execute pushes, external messages, tags, merges, publication or deployments only within explicit authorization. Read back each actual target and artifact. Record distinct results in the current tracker or [release history](../../templates/full/RELEASE.md) where used.

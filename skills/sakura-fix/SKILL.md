---
name: sakura-fix
description: Diagnose and repair a reproducible software failure without repeating the same unsuccessful patch. Use after a test, build, runtime, integration, package, or review failure has produced concrete evidence.
---

# Sakura Fix

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Turn an observed failure into an evidence-supported root cause, the smallest corrective change, and a successful rerun of the original check.

Attach the failure to the affected work item and acceptance condition before repairing it. A failed condition reopens a completed item and invalidates its affected evidence. If you own connected or repeatedly corrected project work and its mainline is missing, recover it through [Sakura Dev](../sakura-dev/SKILL.md#run-the-primary-workflow) before another implementation change. A bounded support diagnosis retains its assignment and returns findings to the parent.

Keep failure IDs, hypotheses, attempt counts, diagnostic branches, logs, and recovery states concise by default. Explain or show them when useful or requested, but do not require the user to diagnose the failure. Lead with what visible behavior is not working, whether Codex can continue, what different direction it is trying, or the exact product choice or access needed from the user.

## Diagnose before changing

- Reproduce the failure and confirm that its evidence matches the current project state.
- Compare expected and actual behavior and trace the first meaningful divergence.
- Form one root-cause explanation that current evidence can support or reject.
- Inspect only the code, data, configuration, and environment needed to test that explanation.
- Check the same problem's repair history in the current workstream or its established equivalent before applying another change. A fresh conversation does not reset its failed approaches or attempt history.

## Repair and reverify

- Apply the smallest change that addresses the supported cause.
- Do not disable validation, weaken assertions, swallow errors, hide failures, or add unrelated refactoring.
- Rerun the original failed check, then the closest affected regressions.
- Record what new evidence the attempt produced.
- Keep the accepted user outcome unchanged while trying a different implementation. Update the owning item's remaining work and next action; failure recovery does not reset the milestone or erase earlier requirements.
- When the repaired Bug is complete, create or update one version-increment event in the project's release record. If the repair is committed, associate that commit with the same event rather than incrementing again; include the version change in the repair commit and never create a separate self-triggering version-only commit.
- Use an independent diagnosis subagent when it can test a different hypothesis without contaminating the active implementation context. Use [Sakura Delegate](../sakura-delegate/SKILL.md) for supporting diagnosis and its native capability, permission, assignment, and handoff boundaries.

After one unsuccessful repair, do not repeat the same patch or explanation without new evidence. After two failed repairs, stop that unsuccessful repair direction, preserve the reproduction and failed approaches, and move diagnosis to a fresh context when native capabilities and permissions allow it. If that context is unavailable or not permitted, record the limitation and seek materially different evidence within the available authority; do not invent a context tool or require an unauthorized separate task.

Continue independent authorized work that does not depend on the failed result. A new context never resets the same problem's repair history. If one evidence-based alternative still fails, choose a different recovery path: replace the implementation approach while preserving the accepted outcome, restore a recoverable state when appropriate, or request the specific product decision or external prerequisite that prevents progress.

Return repaired work to verification. Never jump directly from a code change to completion.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when the repair completes a counted Bug fix, changes a full-stack boundary, replaces an implementation path, or resolves architecture congestion.

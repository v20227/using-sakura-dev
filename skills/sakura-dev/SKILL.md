---
name: sakura-dev
description: 继续项目、核对现场、组织完整开发交付。 Lead a software project from request or interrupted work to verified delivery. Reconcile stale progress, recover decisions and route connected changes.
---

# Sakura Dev

Apply the [operating model](../../knowledge/OPERATING_MODEL.md). For a question, investigate only what answers it. For a continuation, stale result or handoff, use [recovery](references/continuation.md) and the read-only [project check](scripts/project_check.py). Reuse the active tracker. In a managed project check [gate](scripts/gate.py) status using the [workflow commands](references/workflow.md).

Choose the next skill by the needed result. Load only that skill and its relevant instructions from this installation.

| Need | Stage |
| --- | --- |
| Product choice, example or design | [sakura-scope](../sakura-scope/SKILL.md) |
| Accepted feature, refactor, optimization or UI | [sakura-build](../sakura-build/SKILL.md) |
| Failure, regression or diagnosis | [sakura-fix](../sakura-fix/SKILL.md) |
| Review or validation of a claim | [sakura-audit](../sakura-audit/SKILL.md) |
| Isolated work or fresh independent review | [sakura-delegate](../sakura-delegate/SKILL.md) |
| Package, install, rollback or release | [sakura-release](../sakura-release/SKILL.md) |

After each result compare the current artifact with the whole accepted request. Take the first unmet dependency next. During long work keep the next check, unresolved choices and failed attempts recoverable.

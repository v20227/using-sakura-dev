---
name: sakura-build
description: 实现功能、重构、优化性能、界面还原与真实验收。 Build approved changes and verify the actual user path, including integration and preserved behavior.
---

# Sakura Build

Apply the [operating model](../../knowledge/OPERATING_MODEL.md) even on direct entry. Recover accepted scope and dependencies before editing.

1. For a feature, name the action, output, failure behavior, state owner and affected callers. Choose the smallest complete path. At shared boundaries agree on the data contract first. Keep modules focused and remove redundant routes after migrating their consumers.
2. For a [refactor](references/refactor.md), [performance change](references/performance.md) or [visual comparison](references/visual.md), capture the required baseline before editing. Load [desktop layout](references/desktop-fixed-viewport.md) for fixed panes and [DSH](references/dsh-cordis-plugin.md) for that host only.
3. Run required project checks and drive the real entry through success, failure and a preserved case. For persistence compare actual content after restart. For repeated or multi-step acceptance use [verification](references/verification.md). Route a broken path to sakura-fix. Keep assertions and acceptance thresholds intact.
4. Recheck shared callers and the integrated result. Retain proof with the tested revision and local input identities. Invoke sakura-audit for required review and continue all remaining approved work.

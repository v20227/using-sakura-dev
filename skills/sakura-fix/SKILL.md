---
name: sakura-fix
description: 复现故障、定位根因、处理回归与连续修复失败。 Diagnose and fix defects with per-issue history, runtime evidence and a same-path regression check.
---

# Sakura Fix

Apply the [operating model](../../knowledge/OPERATING_MODEL.md). For diagnosis only, leave source and records untouched.

1. Resume by issue ID, user action, expected result and stable symptom. Confirm runtime, build and data. Preserve the failing input and output. Replay the real path. If it will not trigger, vary one condition or capture a targeted trace. Inspect existing traces as fixed evidence. Flag gaps when the real entry is unavailable.
2. Locate the earliest divergence. Pick an observation that separates likely causes. For a cheap reproduction, run a failing regression test first. Change one supported cause, then repeat the original action. Remove your own discarded experiments without disturbing user changes.
3. Keep attempts and evidence across sessions. Count only failed repairs to this issue. Exclude the initial reproduction and unavailable tools. After one failed repair seek different evidence. After two on the same issue, pause that direction. State the shared premise and a result that would disprove it. Test it directly, using a fresh read-only diagnosis where permitted or an isolated case locally. Resume only with distinct evidence and a revised diagnosis. Keep independent work moving.
4. Recheck the original path, edges, preserved behavior and relevant callers. Keep before and after results. Resolve only the matching issue with current proof. For recurring faults prefer a structural fix or executable guard and prove it detects the original mistake.

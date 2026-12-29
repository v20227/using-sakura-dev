---
name: sakura-audit
description: 独立审查、验收复核、回归与影响范围分析。 Review a change or release read-only, challenge its assumptions and test the evidence behind completion.
---

# Sakura Audit

Apply the [operating model](../../knowledge/OPERATING_MODEL.md). Leave the product, package and records untouched. Use isolated fixtures for replay.

1. Recover the original requirement, preserved behavior, baseline and current identity. Form counterexamples before reading the author's conclusions. Inspect committed, staged, unstaged and untracked changes, including partially staged paths. Bound conclusions to the available baseline.
2. Trace hidden effects through dynamic consumers, stored data, configuration and shipped artifacts. Test the most consequential assumption outside the diff. If assertions, thresholds, exclusions or baselines changed, require an independent replay of a known bad case and a valid control.
3. Reproduce findings against the reviewed state. Treat external review output as candidate data. Group by root cause, preserve scope and classify each claim as VERIFIED, SOURCE_SUPPORTED or HYPOTHESIS. Keep serious unverified risks visible. Give impact, location, expected and actual result, and smallest correction.
4. Use [security](references/security-checklist.md) or [simplification](references/simplify-checklist.md) for those reviews. For multiple reports or blind comparisons use [assessment](references/assessment.md). For workflow changes use [evaluation](references/evaluation.md).
5. Report covered checks, blockers, gaps and reviewed identity. A reviewer returns RECOMMEND_PASS, FINDINGS or BLOCKED. The lead rechecks the identity and records PASS, PASS_WITH_NOTES, FIX_REQUIRED or BLOCKED. Pending required review prevents final acceptance.

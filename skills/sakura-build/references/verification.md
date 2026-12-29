# Verify the product

1. Find the user-facing entry and existing tests. Pick the highest-risk paths. For each define a starting state, action, expected observable result, failure case and evidence. Record which paths remain untested.
2. Check the runtime before driving it. Confirm executable or URL, version, loaded plugin, process ownership, fixture and data directory. Isolate profiles and ports. A stale instance blocks claims about the new build.
3. Exercise public controls or commands. For saves write a unique value, restart the same target, retrieve and compare it. For settings test both transitions. For UI capture the interaction result. Retain the original failure or a known broken fixture to check the driver.
4. For repeated work reuse the project's harness or configure a [local runner](runner.md). Keep selectors and startup details in the project. Inspect the actual output before recording success. Attach the saved result with the `--proof-file` option of `observe` as described in the [workflow commands](../../sakura-dev/references/workflow.md).
5. On drift, distinguish a broken driver, outdated instructions and product regression. Recheck the same scenario after correction. Never rewrite expectations to silence a regression. Remove only resources this run created and keep the evidence needed for review.

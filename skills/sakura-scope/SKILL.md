---
name: sakura-scope
description: 梳理需求、拆解依赖、比较方案与设计参考。 Define product behavior and decide scope when the goal, tradeoff or contract is unclear.
---

# Sakura Scope

Apply the [operating model](../../knowledge/OPERATING_MODEL.md). Read existing decisions before asking. For a complex request, restate the user action, visible result, essential constraints and exclusions in one short description.

1. Separate confirmed, draft and excluded behavior. A continuation keeps unresolved choices pending. Resolve reversible implementation details from the project. Ask only about missing decisions that affect the product, cost, access or irreversible consequences. Continue independent approved work.
2. For real alternatives compare the same use cases, failure modes, ownership and maintenance cost. Use an isolated disposable prototype to settle measurable uncertainty when experimentation is in scope. State what would change the choice. Use [reference intake](references/github-reference-intake.md) for external examples.
3. For connected work define observable outcomes with dependencies, owners, preservation cases and acceptance checks, including integration and first use. Reuse existing records. When needed, adapt [project rules](../../templates/lite/AGENTS.md), [work](../../templates/lite/WORK.md) or [contracts](../../templates/full/ARCHITECTURE.md).
4. A planning request ends with the plan. For authorized implementation start the first ready outcome immediately.

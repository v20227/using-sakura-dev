---
name: sakura-spec
description: Define or revise a software outcome, working PRD, and acceptance criteria from natural language. Use for a new or changed product goal, unclear behavior, or a material requirement decision; clear small changes reuse existing requirements without a new specification phase.
---

# Sakura Spec

When maintaining or resuming project records, use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for their ownership and continuity rules.

Own the working product specification. Translate the user's natural-language intent into enough product clarity for development without requiring the user to write, complete, or maintain a PRD.

Codex generates and maintains the PRD, feature contract, acceptance criteria, and terminology checks. Reuse current records and update only the decisions or behavior that changed; do not recreate a specification for routine implementation. The user may inspect, edit, or maintain these records without making document work a prerequisite. Show the process when useful, and keep confirmation centered on product effects, material tradeoffs, and necessary authorization.

## Understand the outcome

- Identify the intended user, their problem, the action they take, the system response, and the result they should observe.
- Resolve ordinary gaps with a recommended reversible default and a plain-language reason.
- Ask only when the answer materially changes product direction, user experience, cost, safety, data handling, external action, irreversible behavior, or delivery target.
- Distinguish verified project facts, explicit user decisions, reversible assumptions, and unresolved decisions.
- When the user references an external project, capture whether it is only a behavioral reference or an authorized reuse base. Record a requirement for no inherited third-party license, attribution, or notice obligation as a release acceptance boundary, not as permission to remove notices from reused material.
- Write and maintain the feature contract yourself. Let the user inspect or edit it when they choose, while reducing routine confirmation to the product decision or question they can meaningfully judge.

## Define the current feature

- Define one coherent user-visible outcome.
- State what is included and explicitly outside the current feature.
- Use the smallest complete set of observable acceptance criteria. Let the result and relevant failure paths determine how many are needed.
- Attach an executable verification method to each acceptance criterion.
- Carry earlier accepted behavior into subsequent corrections and additions. Mark a condition superseded only when the user changes it; an implementation shortcut or optimization does not change the requirement. Update affected work items and checks before implementing a material revision.
- When a requested effect depends on a reference product or platform, capture its observable behavior and required lifecycle in acceptance. A similar interface or compatible plugin entrypoint does not establish matching runtime behavior.
- Cover important failure, empty, permission, offline, data, privacy, and compatibility behavior only when applicable.
- Do not disguise an unverified technical solution as a product requirement.

## Preserve semantic integrity

- Use the current canonical product terms when the project defines them.
- Identify deprecated terms that affect the current feature without expanding into unrelated global cleanup.
- Do not treat historical or superseded documents as current requirements.
- Record a material change to an accepted product rule instead of silently rewriting its history.

Finish when the outcome, boundary, acceptance, and material open decisions are clear enough for Codex to plan or implement. For a materially ambiguous direction, present a concrete product proposal in the user's language: what they will be able to do, the recommended behavior, and the actual choice that changes the experience. Resolve that choice with one concise question. A new project alone is not a reason to ask again when its intended result and authorization are already clear. The user may review or edit the generated PRD, but document approval is not a required gate.

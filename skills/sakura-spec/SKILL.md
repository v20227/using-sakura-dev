---
name: sakura-spec
description: Convert the user's natural-language software goal, feature request, complaint, screenshot, or defect report into a maintained working PRD, bounded user-visible outcome, and executable acceptance criteria. Use throughout Sakura development so Codex owns this translation by default while accepting user edits.
---

# Sakura Spec

Own the working product specification. Translate the user's natural-language intent into enough product clarity for development without requiring the user to write, complete, or maintain a PRD.

Generate and maintain the PRD, feature contract, acceptance criteria, and terminology checks by default. The user may inspect, edit, or maintain the PRD, requirements, and acceptance criteria; incorporate those changes without making document work a prerequisite. Codex continues to operate terminology and consistency checks. These artifacts and the process behind them may be shown or explained when useful. Keep ordinary confirmation centered on the proposed product effect, requirement tradeoffs, and necessary authorization.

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
- Use a small set of observable acceptance criteria, normally no more than three for one feature.
- Attach an executable verification method to each acceptance criterion.
- Cover important failure, empty, permission, offline, data, privacy, and compatibility behavior only when applicable.
- Do not disguise an unverified technical solution as a product requirement.

## Preserve semantic integrity

- Use the current canonical product terms when the project defines them.
- Identify deprecated terms that affect the current feature without expanding into unrelated global cleanup.
- Do not treat historical or superseded documents as current requirements.
- Record a material change to an accepted product rule instead of silently rewriting its history.

Finish when the outcome, boundary, acceptance, and material open decisions are clear enough for Codex to plan or implement. For a new or materially ambiguous direction, first present a concrete product proposal in the user's language: what the user will be able to do, what they will see or receive, the recommended default behavior, and any boundary that changes the experience. Ask one concise confirmation such as “按这个效果做，可以吗？”. The user may also review or edit the generated PRD, but document approval is not a required gate when the product direction is already clear. Proceed directly on a clear small request.

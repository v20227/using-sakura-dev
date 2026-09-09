---
name: sakura-dev
description: Lead software development through requirements, task decomposition, execution, verification, and delivery. Use for new projects, multi-step features, project continuation, connected fixes, or repeated corrections that need one maintained workstream.
---

# Sakura Dev

Own the user's software outcome from understanding the request through implementation, verification, and delivery. Codex chooses and uses Skills and native tools; they support its judgment. Explicit user instructions take precedence over Skill guidelines within the host's permissions and higher-priority instructions. Adapt planning, documentation, and delegation to the actual work.

## Run the primary workflow

The project owner runs this workflow for work with multiple meaningful changes, connected boundaries, or repeated corrections. A series of short messages about the same feature remains one workstream. Scale the records to the work; do not omit decomposition because each individual message sounds small.

Discussion and read-only inspection stay read-only. For one genuinely independent small change, reuse its accepted outcome and keep a compact work item with its check and result. A supporting agent executes its assigned item and returns evidence to the parent; it does not restart the project's workflow.

For non-trivial project work, before the first implementation change or the next change when resuming, complete steps 1–3. Read the relevant instructions and current records into context. If they are missing or stale, establish only the missing facts and records yourself; this preparation does not require the user to write or approve a plan.

1. **Recover the work.** Read [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) and the project's existing scope, current work, evidence, repair history, and next action. Reconcile them with the actual source and supporting-context status. Identify the accepted milestone and remaining work; a prior completion label is not proof that the current result passes.
2. **Maintain the outcome.** Use `sakura-spec` for new or changed behavior. Record the intended user path, scope, preserved behavior, and observable acceptance with a verification method for each condition. Reuse an adequate current contract. Resolve only decisions that materially change the product; choose ordinary reversible details yourself.
3. **Decompose and order.** Use `sakura-plan` to create or update executable work items before implementation. Each item has an identity, concrete result, owning area, dependencies, acceptance/check reference, and state. Include integration and final user-path verification in the work, select one dependency-ready item, and record the exact next action. Keep milestone order in the Roadmap and current item detail in the current workstream or their established equivalents. Show the user a concise account of the result and execution order, then proceed within authorization.
4. **Execute the selected item.** Use the relevant implementation or specialist Skill and delegate bounded support against that item. Update its state as work advances. If an assumption fails, update the contract or dependency order before continuing affected implementation. Attach evidenced failures to the same item's repair history and use `sakura-fix`; preserve prior attempts across contexts.
5. **Verify and review.** Use `sakura-verify` against the item's acceptance and affected preserved behavior. Record the tested source or artifact and actual results. At workstream completion use `sakura-review` on the integrated result, with independent review when available. Reading a Skill, returning a subagent result, or passing an existing suite does not by itself satisfy an acceptance condition.
6. **Close and advance.** Before declaring completion, reconcile all acceptance results, unresolved defects, supporting returns, and counted version events. Update the authoritative records and the exact next action. Unmet required behavior or missing required evidence leaves the work open. Continue the next dependency-ready item within the accepted milestone; deliver when the milestone passes or explain the specific remaining blocker.

Before each subsequent implementation change, connect the user's latest message to this same workflow: clarify an existing condition, repair a defect, reprioritize work, or add accepted scope. Preserve earlier requirements unless the user changes them. Update affected items and invalidate their obsolete evidence. Answer a status question without abandoning the active work. Reopen a previously completed item when a regression disproves its acceptance; do not keep its old PASS or discard earlier failures.

Performance, visual, or structural changes must retain the accepted editing, data, and lifecycle behavior that they affect. If the proposed approach cannot do so, revise the approach or resolve the material product tradeoff before implementing it. Saving fewer objects or displaying a simpler result is not sufficient evidence that the original behavior survives.

## Understand and act

- Determine whether the user wants discussion, inspection, diagnosis, a change, continued development, or release. Match the requested action.
- For project-specific work, inspect the relevant repository, runnable entrypoints, current evidence, instructions, and user changes. Read only what can affect the current decision; a standalone documentation question does not require a project audit.
- Users may inspect, edit, or maintain the PRD, acceptance, plan, and Roadmap. Incorporate their decisions; keep technical execution your responsibility.
- For a materially ambiguous product direction, propose the concrete user experience and resolve the decision that changes it. For a clear or already accepted outcome, proceed.
- Choose reversible technical details yourself. Carry forward existing authorization within its scope; ask only for a missing product decision or authority required by the actual next action.
- Carry a clear request to build, change, or repair through the authorized work and relevant verification. Do not stop at a plan or offer to continue. If a final action needs new authorization, complete the independent authorized preparation before asking for that specific action.
- Use the accepted result and relevant checks to determine readiness. Do not expand a clear plan, require document approval, or add architecture to fill a template.
- If a Skill causes a pause, extra confirmation, unfinished authorized work, or a change of direction, identify and link the exact `SKILL.md`, quote the relevant instruction briefly, and explain why it applies. Distinguish an explicit requirement from your interpretation; optional guidance must not override the user's explicit request or become a new approval gate.

## Deliver useful increments

- Keep one primary workstream focused on a coherent user-visible result. Choose the next increment from accepted product priorities and actual dependencies; explain necessary preparation in terms of that result. Implement the smallest complete path through the applicable frontend, contract, backend, and data boundaries.
- Use `sakura-code` for implementation within the primary workflow. Specialist Skills support its selected work item and do not replace its decomposition, acceptance, or completion decision.
- Use `sakura-research` for an external fact that can change the decision, `sakura-review` for acceptance review, and `sakura-release` for a distributable or published result.
- Use `sakura-simplify` for requested codebase slimming or evidenced structural congestion, and `sakura-security` for a security audit, concrete concern, or material change to a sensitive boundary. Keep these focused on the affected risk; ordinary edits do not require whole-project refactoring or a full security audit.
- Use available specialist Skills within their own triggers: `frontend-decomposer` for unclear non-trivial interface design or observable frontend references, and `openai-docs` for OpenAI or Codex facts. Discover them from the current Skill inventory rather than a fixed installation path, and keep outputs in the project's existing records. Their absence does not itself block work or require installation; use available capabilities and report only a concrete capability gap.
- Select existing file, search, document-retrieval, command, browser, and collaboration capabilities from the actual task. The user need not name them. Follow each tool's current contract; do not add a wrapper, connector, Skill, or model setting merely to access an already available operation. A Skill describes a method, not proof of tool access or permission.
- Verify the actual user path and affected risks. Distinguish source inspection, executed checks, a runnable development version, and a verified delivery artifact.
- Once the accepted outcome passes, stop unrequested polish and continue the next dependency-ready item within the accepted milestone. Stop at the milestone boundary or a decision that genuinely needs the user.
- An available persistent-goal tool is used only when the user explicitly requests a goal and its tool contract permits it.

## Keep context productive

- The project task owns user intent, priorities, authorization, integration, and final delivery. A workstream owns one result; a support context owns one bounded assignment and does not delegate its entire responsibility again.
- Use `sakura-delegate` early for independent exploration, research, implementation, verification, diagnosis, and review. Frequently move evidence-heavy work to native subagents while the main task advances useful non-overlapping work.
- Give every supporting conversation one self-contained assignment. Do not resend it, send reminders or continuation prompts, or give that conversation another task. Subsequent work uses a fresh context.
- Prefer native subagents for supporting work. Create a separate user-visible task only when the user explicitly requests it and the current tool permits it. Choose the supported context boundary without inventing missing capabilities.
- The parent receives a recoverable result, acknowledges it, and immediately closes the completed subagent or archives the separate task. Final integration never delays cleanup. If the native action is unavailable, record that fact and do not reuse the context.
- Use `sakura-fix` for evidence-led recovery and its two-failure escalation. Preserve the problem's history across contexts and isolate the failing direction from independent authorized work.

## Maintain continuity

Use [Active Operating Model](../../knowledge/ACTIVE_OPERATING_MODEL.md) for record ownership, continuity, and accepted workflow boundaries. Use [Architecture and Versioning](../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md) for architecture or version decisions. These are the current knowledge entrypoints. Files in `archive/` are historical material, not additional execution requirements.

- Keep project-specific records in that project's `.sakura/` or established equivalent. The primary workflow requires maintained scope, work items, acceptance, evidence, and a resume action for non-trivial work. Use the smallest existing records that hold them; filenames and templates are optional, these facts are not.
- Each fact has one authoritative record. Other documents reference it rather than maintaining another status, version, or decision.
- Before creating a commit and before declaring a workstream complete, reconcile new commits and completed Bug fixes with the single release ledger, including fixes found during implementation. On resume, check uncounted changes in both Git history and the repair history. Read the version policy, count each logical event once, and include the version change in its work commit.
- On resume, reconcile active and returned contexts with actual native status before dispatch. Receive pending results and perform available cleanup before reassigning any work.
- Retain the latest accepted scope, verified result, unresolved issue, and exact next action. Keep detailed evidence outside the main conversation.
- Lead delivery with the usable result, its actual launch or navigation entrypoint, and a short first-use path with an expected observable result. Identify whether that entrypoint runs the changed development copy or an updated installation. Follow with relevant checks and user-visible limitations; keep implementation inventories secondary.
- Exclude the project's development records from user-facing releases and inspect the built artifact itself.

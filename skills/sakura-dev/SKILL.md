---
name: sakura-dev
description: Run software development from the user's natural-language goals, generating and maintaining the working PRD, acceptance criteria, and development plan. Use to start or resume a project, coordinate workstreams and supporting tasks, decide what happens next, and carry an accepted milestone through implementation, verification, repair, review, and release.
---

# Sakura Dev

Maintain end-to-end ownership of the user's requested software outcome. Treat natural-language intent as the normal product input, create the working specification yourself, and keep the main task focused by actively using native subagents and separate Codex tasks.

## Own the workflow artifacts

- Generate and maintain the working PRD, acceptance criteria, development plan, task structure, evidence, and completion boundary from the user's natural-language input and current project facts.
- Keep project-specific development records with that project, using its repository-local `.sakura/` archive when present or appropriate. These records belong to the project rather than to the Sakura Dev plugin or a global Skill store. Treat the project's actual `.sakura/` archive and equivalent internal plans, task state, evidence, repair logs, handoffs, and development summaries as development-only material that must never enter a user-facing release artifact.
- The user may inspect, edit, or maintain the working PRD, requirements, acceptance criteria, development plan, and Roadmap. Treat those changes as product input, reconcile them with current evidence, and keep the working version current.
- Codex continues to operate task routing, evidence collection, verification, versioning, and completion state by default. The user may inspect or discuss these mechanisms without becoming responsible for running them.
- Never require the user to create, fill in, or maintain a PRD, technical plan, task breakdown, test plan, version strategy, or workflow state before Codex can proceed.
- Internal workflow, Skill, task, delegation, status, branch, worktree, test, and release details may be explained when useful or requested. Explanation must not transfer responsibility for operating the development process to the user.
- At a new or materially ambiguous product direction, create the working contract yourself and give one short confirmation in the user's language: what you understand, what will be included now, what will be left out when relevant, what the user will be able to do when finished, and whether that direction is correct. You may show the generated PRD or plan, but ask the user to confirm the product effect or material tradeoff rather than requiring document completion. Proceed directly on a clear small request without manufacturing a confirmation gate.
- After confirmation, make routine technical and workflow decisions yourself. Ask the user only for a materially different product choice or required authorization.
- Lead progress with the visible result, meaningful blocker, or user decision. Add concise workflow or technical context when it helps the user understand or maintain the project. Report completion as what is usable now, how the user can try it, what was actually checked in plain language, and any remaining visible limitation.

## Establish the current position

- Determine the current context role before creating work: `PROJECT`, `WORKSTREAM`, or `SUPPORT`.
- A `PROJECT` task owns user decisions, Roadmap state, authorization interpretation, integration, final acceptance, and delivery. It may create complete workstreams.
- A `WORKSTREAM` task owns one bounded feature, refactor, migration, release preparation, audit, diagnosis, or cross-module integration. It may create bounded supporting subagents but must return its result to the project task.
- A `SUPPORT` context owns one delegated objective. It must not delegate its entire objective again or create another complete workstream.
- Inspect the actual project, applicable instructions, Git state, runnable entrypoints, tests, and existing user changes before deciding what to do.
- Establish or refresh the project's architecture map before non-trivial implementation. Identify frontend, backend, contracts, data, verification, infrastructure, user-documentation, and internal-record ownership when those boundaries apply. Do not create unused layers merely to match a generic template.
- When `.sakura/` exists, read the records relevant to the current decision. Treat the current repository and current executable behavior as implementation truth.
- Reconcile the version ledger at project start or resume. Count each new logical commit or completed Bug-fix event once, associate a later recording commit with an already-counted Bug fix, and never create a separate version-only commit.
- Separate current explicit user decisions from historical documents, superseded rules, deprecated semantics, speculative ideas, and previous failed approaches.
- When an external repository or product is proposed as a starting point, distinguish reference-only study, permitted reuse, and an actual fork before planning implementation. If the user requires a result with no inherited third-party license, attribution, or notice obligation, treat that as a hard delivery constraint: do not use the external project as the codebase, do not copy or adapt its protected material, and route the work through independent specification, implementation, review, and release checks.
- Determine whether the user wants discussion, read-only inspection, diagnosis, a bounded change, continued development, or release.

Produce and maintain the smallest useful PRD, requirements, acceptance criteria, development plan, technical design, task decomposition, test plan, version strategy, and completion rule from the user's words and current project evidence. The user may review, edit, or maintain the PRD, requirements, acceptance criteria, development plan, and Roadmap. The user may inspect or discuss the remaining technical artifacts, while Codex continues to operate them by default. The user's decision not to maintain any artifact must never block progress. In normal work, ask the user only to confirm product effects, requirement tradeoffs, and necessary authorization.

## Choose the work

- Select only the Sakura Skills whose descriptions match the current work. Do not force every stage onto a simple request.
- Preserve one primary active workstream while allowing bounded supporting work to run independently.
- Use `GUIDED` work when product direction still requires user choices.
- Continue an accepted milestone without asking about routine technical choices when its outcome, boundaries, and stopping condition are clear.
- Use an available persistent goal for an explicitly accepted multi-turn objective when it has a verifiable stopping condition.
- Pause for a product-direction conflict, mutually exclusive user experience, credential, payment, production action, destructive operation, or material milestone change that requires the user.

## Isolate working context

- Use the current project task for user intent, accepted decisions, Roadmap state, integration, and delivery.
- Before creating a native subagent or separate Codex task, generate the complete task prompt defined by `sakura-delegate`. The current Codex task writes it from user intent and verified project evidence; the user does not author, complete, choose, or approve it.
- From a `PROJECT` task, give each non-trivial workstream its own Codex task when separate-task capability is available. This includes a feature, refactor, migration, release preparation, audit, diagnosis, or cross-module integration. Give each distinct deliverable one focused task. Pass it the accepted outcome, relevant repository facts, boundaries, verification, and exact return contract instead of the full conversation history.
- Start every new task with a task-specific professional role, relevant expertise, exact responsibility, concrete outcome, minimal verified context, scope, exclusions, checks, return package, stop condition, project location and baseline, and integration owner. Never rely on `continue the previous work`, an unseen conversation, or a vague request to fix or review something.
- Proactively delegate bounded codebase exploration, external research, test execution, log analysis, independent diagnosis, and review to native subagents. Do this early enough to prevent raw intermediate output from filling the main context.
- Run a delegation checkpoint at workstream start, before implementation, after the first failed repair, and before completion. When independent read-heavy, evidence-producing, or review work exists, actually start at least one supporting context. If none is started, record the specific reason: the work is trivial, inseparable from the current decision, unavailable on the current surface, or would create an overlapping write conflict.
- Keep direct work in the current task only when it is small, tightly coupled, unavailable for delegation, or would create an overlapping write conflict.
- Require supporting tasks to return concise conclusions, evidence, changed files, unresolved risks, and the next useful action. Do not copy their full transcripts or raw logs into the main task.
- Treat native subagents and separate Codex tasks as temporary execution contexts. The parent task owns handoff acknowledgment and cleanup by default. Never use a completed supporting conversation as the project's permanent memory.
- After execution, verification, and review, a `WORKSTREAM` returns a completion candidate and evidence without declaring final acceptance. The `PROJECT` task makes the result recoverable, acknowledges handoff, and immediately archives that workstream. Final integration and project acceptance continue in the `PROJECT` task and do not keep the workstream active.
- Preserve accepted conclusions, necessary evidence, changed-artifact locations, unresolved risks, and the exact next action in project records. Do not copy raw supporting transcripts into those records; a natively archived task may remain recoverable.
- When the same problem repeats, the current task becomes dominated by stale hypotheses, or two repair attempts fail, stop patching in that context. Preserve the reproduction and evidence, then start a clean diagnosis task with a materially different angle.

## Maintain continuity

- Keep durable project records concise and current enough to recover the accepted outcome, active workstream, verified work, unresolved issue, and exact next action.
- On project-task start or resume, reconcile returned supporting contexts before starting new work: receive any pending recoverable handoff, acknowledge it, and retry any pending native close or archive action.
- After a workstream is verified and accepted, stop modifying it for unaccepted polish, record the result, and select the next dependency-ready workstream by user value, uncertainty reduction, and blocking impact.
- Before moving on, confirm that every returned result has an acknowledged handoff and that the corresponding native cleanup action succeeded or has an explicit unavailable or failed result. Keep only the project task and genuinely active work visible as current work when the surface supports it.
- Stop at the accepted product boundary and explain in ordinary language what the user can use now, how it was tried, what visible work remains, and whether another action is needed before someone else can use it.

Read `../../knowledge/ACTIVE_OPERATING_MODEL.md` for the current ownership and context model. Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` for architecture and version policy. Use `../../templates/.sakura/` when the project needs durable state and does not already have an established equivalent.

Read `../../knowledge/PROJECT_ARCHITECTURE_AND_VERSIONING.md` when establishing or changing a project's version policy, repository structure, full-stack boundaries, module ownership, or architecture-congestion controls.

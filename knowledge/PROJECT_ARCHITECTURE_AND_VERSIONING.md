# Project Architecture and Versioning

Use this policy when Codex establishes or changes a project's version strategy, repository structure, full-stack boundaries, or module ownership. Apply it to the actual stack and existing architecture; do not manufacture unused layers or empty directories.

## Decimal display version

The Sakura Dev default display-version sequence is a fixed-width decimal string:

```text
0.100.00
0.100.01
0.100.02
...
0.100.99
0.101.00
```

Treat the value as a string, never as a floating-point number.

- A new project adopting this policy starts from display version `0.100.00` unless it already has an explicit version policy.
- Advance the final two-digit field once for every Git commit or completed bug-fix change.
- A bug fix and the commit that records that same fix are one increment, not two.
- If one bug fix is intentionally represented by multiple commits, each commit advances the version once.
- Uncommitted edits, autosaves, test reruns, generated caches, and abandoned attempts do not advance the display version.
- Carry `0.100.99` to `0.101.00`. Carry `0.999.99` to `1.000.00`.
- Record the triggering commit or completed non-Git change with every increment so the sequence is auditable.

### Public Sakura Dev repository override

The public `using-sakura-dev` repository uses release-oriented versioning for collaboration:

- A contributor's PR commits do not each advance the public version.
- The maintainer advances the final two-digit field once for a formal public release or a completed Bug fix merged into the public repository.
- A PR may contain multiple commits; its version change, if needed, is made once by the maintainer in the release or merge commit.
- Every public release has a matching `CHANGELOG.md` entry, Git Tag, and GitHub Release.
- The bug-fix rule still counts a bug fix and its recording release once rather than twice.

Maintain a logical increment ledger instead of recounting raw commit hashes on every run:

Keep this ledger and the current version in `.sakura/RELEASE.md` or the project's existing version record. Other project records reference it. Historical release artifacts retain the version they were actually built with.

- Give each counted change one stable event ID and record its display version, trigger, and commit when available.
- When a completed Bug fix increments before it is committed, mark the event pending commit association. Attach the later commit to that event without incrementing again.
- When Codex creates a commit, update the version record before committing and include the version change in the same commit as the work that triggered it.
- Never create a separate version-only commit after a change; that would create a self-triggering increment loop.
- At resume, identify commits after the last counted logical baseline. Count genuinely new commits once, including merge commits, while treating amend or rebase replacements of already-counted logical changes as the same events rather than new work.
- In a non-Git project, a completed Bug fix can be the counted recoverable change. If the project later adopts Git, associate imported history with the baseline rather than replaying old work as new increments.

When a package format requires strict semantic versioning, keep the exact display version in Sakura records and user-facing artifact names while normalizing numeric identifiers for machine metadata:

```text
Display      Machine
0.100.00  -> 0.100.0
0.100.01  -> 0.100.1
0.100.09  -> 0.100.9
0.100.10  -> 0.100.10
0.101.00  -> 0.101.0
```

A cachebuster or build identifier distinguishes local reinstall and test builds without creating a second display-version increment. Codex manages both values; the user does not translate them.

## Architecture decision

Prefer one modular codebase with explicit full-stack boundaries before considering multiple services. Preserve a sound established architecture in an existing project. For a new full-stack project, use the following logical ownership model and create only the areas required by accepted functionality:

```text
project/
├── apps/
│   ├── frontend/
│   └── backend/
├── packages/
│   ├── contracts/
│   ├── sdk/
│   ├── ui/
│   └── config/
├── database/
├── tests/
├── infrastructure/
├── scripts/
├── docs/
└── .sakura/
```

Do not force this exact spelling on an existing stack. Map each responsibility to the project's native conventions and record that mapping in `.sakura/ARCHITECTURE.md` or the established equivalent. A frontend-only, backend-only, library, CLI, mobile, desktop, embedded, or single-process project uses only the applicable boundaries.

## Frontend ownership

The frontend owns rendering, interaction, navigation, client state, and calls through published contracts. A useful logical decomposition is:

```text
frontend/src/
├── app/          bootstrap, router, providers, guards, configuration
├── pages/        route-level composition
├── layouts/      navigation and page shells
├── features/     user-visible actions and their UI, model, API adapter, tests
├── entities/     frontend representation of business entities
└── shared/       proven reusable UI, API client, utilities, styles, assets
```

- Keep business behavior out of `main`, `App`, root routes, providers, and other composition entrypoints.
- Keep feature-specific UI, state, API calls, helpers, and tests with that feature.
- Pages and layouts compose features; they do not become alternate business-logic layers.
- Move code to `shared` only when stable cross-feature reuse is evidenced. Do not create generic wrappers or utilities for speculative reuse.
- Frontend code must not import backend implementation files or access the database directly.

## Backend ownership

The backend owns business rules, use cases, persistence coordination, external-service adapters, authentication enforcement, jobs, and server-side interfaces. A useful module decomposition is:

```text
backend/src/
├── app/                 bootstrap, server, configuration, middleware, wiring
├── modules/
│   └── <module>/
│       ├── domain/          entities, value objects, policies, domain errors
│       ├── application/     use cases, ports, command/query DTOs
│       ├── infrastructure/  repositories, database and external adapters
│       ├── transport/       routes, controllers, validation, serialization
│       └── tests/
├── auth/                cross-cutting authentication when actually shared
├── jobs/                background work when required
├── events/              event handling when required
├── observability/       runtime logging, metrics and health when required
└── shared/              proven backend-wide primitives
```

- `domain` must not depend on HTTP, UI, database drivers, or framework bootstrapping.
- `application` coordinates use cases and defines ports needed from infrastructure.
- `infrastructure` implements persistence and external integrations behind those ports.
- `transport` converts protocol input into application calls and serializes results.
- Backend modules must not import frontend source.
- Do not create `auth`, `jobs`, `events`, or observability layers when the accepted product does not need them.

## Contracts and SDK ownership

`packages/contracts` or its project-native equivalent is the only shared boundary between frontend and backend. It may contain request and response schemas, validation schemas, error codes, event schemas, and interface versions. It must not contain UI state, database access, server business logic, or framework-specific implementation.

```text
frontend -> contracts <- backend
```

When a generated or maintained client SDK is useful, place it behind `packages/sdk` or the stack's equivalent and generate or update it from the accepted contract. Do not maintain duplicate handwritten request and response types in frontend and backend.

## Database ownership

The database area owns schemas, migrations, seeds, and test fixtures. Backend infrastructure accesses it; frontend code never does.

```text
database/
├── schema/
├── migrations/
├── seeds/
└── fixtures/
```

- Every production schema change requires a migration or the stack's recoverable equivalent.
- Separate production data, seed data, and test fixtures.
- A schema change invalidates affected backend, contract, integration, and end-to-end evidence.

## Verification ownership

Keep checks at the boundary they prove:

```text
tests/
├── frontend/     components and feature interactions
├── backend/      unit and backend integration behavior
├── contracts/    frontend/backend agreement
└── e2e/          complete user paths across running boundaries
```

Frontend and backend checks passing separately do not prove a full-stack feature. Require contract or integration evidence and an end-to-end user path when the accepted outcome crosses both sides.

## Infrastructure, scripts, docs, and internal records

- `infrastructure` owns local runtime, containers, CI, deployment, environments, monitoring, and operational configuration that the product actually needs.
- `scripts` owns maintained development, build, migration, verification, and packaging helpers rather than loose one-off files in the repository root.
- `docs` contains user-facing or operator-facing documentation, not working PRDs, raw logs, task handoffs, or AI development history.
- `.sakura` contains project-specific internal product contracts, current state, architecture mapping, evidence, task handoffs, and release state. It remains with the development project and is excluded from user delivery artifacts.

## Vertical feature rule

Implement a full-stack feature as one bounded vertical slice:

```text
accepted user outcome
-> contract
-> backend use case and persistence boundary
-> frontend interaction
-> integration
-> end-to-end verification
-> removal of superseded paths
```

A feature is not complete merely because its frontend or backend works alone. The current workstream records applicable layers and explains omissions only when they affect the accepted result.

## Congestion and architecture gates

Before implementation, identify the owning module, entrypoint, dependencies, public contract, data owner, affected tests, and any implementation being replaced.

During implementation:

- Add behavior to its owning feature or backend module rather than expanding root entrypoints or generic files.
- Keep composition files limited to assembly, routing, providers, dependency wiring, and startup.
- Do not create `utils`, `common`, `helpers`, manager, factory, wrapper, or shared modules without a specific stable responsibility and evidenced reuse.
- Do not let frontend reach into backend source, backend reach into frontend source, or either side bypass the shared contract.
- Do not keep `old`, `new`, `v2`, `final`, or compatibility implementations in parallel without an accepted compatibility requirement and removal condition.
- Split a file or module when it accumulates unrelated responsibilities or becomes the repeated destination for unrelated workstreams. Line count may trigger inspection but is not the completion rule.

Before completion, review the integrated result for entrypoint business logic, mixed responsibilities, duplicate implementations, deprecated routes or semantics, unreachable code, unused abstractions, unowned files, contract duplication, boundary violations, and empty speculative scaffolding. Remove superseded implementation only after the replacement has current verification.

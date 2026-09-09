# Architecture Map

Codex generates and maintains this map from the actual repository and accepted product work. The user may inspect it but is not required to design modules, choose directories, or keep it current.

INTERNAL CODEX RECORD. Describe the architecture that exists or is approved for the current work. Do not create empty directories merely to make the repository resemble this record.

## Project shape

- Project type:
- Architecture style:
- Frontend root / not applicable reason:
- Backend root / not applicable reason:
- Contracts root / not applicable reason:
- Database root / not applicable reason:
- Cross-boundary tests root:
- Infrastructure root / not applicable reason:
- Maintained scripts root:
- User documentation root:
- Internal project records: `.sakura/`

## Runtime entrypoints

| Surface | Entrypoint | Responsibility | Must not contain |
|---|---|---|---|
| Frontend |  | Bootstrap and composition | Feature business logic |
| Backend |  | Server bootstrap and wiring | Module business logic |
| Worker / job |  |  |  |

Remove unused rows.

## Frontend ownership

| Feature or area | Location | Public entry | State owner | Contract dependency | Tests |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Backend ownership

| Module | Location | Domain owner | Application use cases | Infrastructure adapters | Transport | Tests |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

## Contract and data ownership

| Contract or data area | Canonical location | Producers | Consumers | Version or migration state |
|---|---|---|---|---|
|  |  |  |  |  |

## Dependency directions

Allowed:

- Frontend features depend on frontend shared primitives and published contracts.
- Backend transport depends on application use cases.
- Backend application depends on domain and defines infrastructure ports.
- Backend infrastructure implements application ports.
- Frontend and backend depend on contracts without importing each other's implementation.

Project-specific additions:

-

Forbidden:

- Frontend importing backend implementation.
- Backend importing frontend implementation.
- Frontend accessing the database directly.
- Contracts containing UI state, database access, or business implementation.

## Current architecture change

- Workstream:
- Owning module:
- Affected entrypoints:
- Frontend impact:
- Contract impact:
- Backend impact:
- Database / migration impact:
- Integration impact:
- Verification impact:
- Infrastructure impact:
- Existing implementation replaced:
- Compatibility requirement and removal condition:

## Congestion watch

| Location | Observed pressure | Required action | Deadline or trigger | Status |
|---|---|---|---|---|
|  |  |  |  |  |

Check entrypoint business logic, mixed responsibilities, repeated dumping into shared or generic files, duplicate implementations, deprecated routes or semantics, unreachable code, unused abstractions, unowned files, duplicated contracts, boundary violations, and speculative empty scaffolding.

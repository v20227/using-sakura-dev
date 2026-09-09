# Architecture Map

Codex maintains the actual module boundaries. The user may inspect this map and does not need to design or maintain it. Create only the sections relevant to the project.

## Project shape

- Project type and architecture:
- Applicable runtime surfaces:
- Source roots for frontend, backend, contracts, data, tests, infrastructure, and scripts:
- User documentation:
- Internal records: `.sakura/`

Describe the applicable boundaries together; omit unused layers rather than creating empty directories.

## Entrypoints

| Surface | Location | Composition responsibility |
|---|---|---|
|  |  |  |

Keep entrypoints focused on startup, routing, wiring, and assembly.

## Frontend ownership

| Feature | Location | UI and state responsibility | Contract dependency | Tests |
|---|---|---|---|---|
|  |  |  |  |  |

## Backend ownership

| Module | Location | Business responsibility | Transport and persistence boundaries | Tests |
|---|---|---|---|---|
|  |  |  |  |  |

## Contracts and data

| Contract or data area | Canonical location | Owner | Producers / consumers |
|---|---|---|---|
|  |  |  |  |

## Dependency rules

- Frontend and backend communicate through published contracts without importing each other's implementation.
- Frontend code does not access the database directly.
- Contract definitions do not contain UI state or database and business implementations.
- Keep feature-specific behavior with the feature and use shared modules for evidenced reuse.
- Project-specific boundaries:

This file describes stable ownership. Proposed changes, compatibility removal conditions, and current congestion repairs belong in CURRENT_WORKSTREAM.md or the Roadmap. Update this map when those changes are verified.

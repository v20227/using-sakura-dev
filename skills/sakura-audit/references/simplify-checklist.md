# Reference: Structural Simplification Checklist

Load during `sakura-audit` (`simplify` mode).

- **Behavior Invariance:** Never propose changes that alter public contracts, persisted schemas, or verified UX behavior.
- **Remove Speculative Complexity:** Flag unused abstractions, one-off wrappers, dead feature flags, and premature multi-layer indirection.
- **Keep Shared Folders Clean:** Flag unrelated utilities dumped into `shared/`, `utils/`, or `common/` that blur module ownership.
- **Delete Obsolete Parallel Paths:** Flag old and new implementations left side-by-side without an explicit removal condition.

# Refactor without changing the contract

1. Name the observable contract and any explicitly approved breaking changes. Trace public and dynamic callers, stored formats, error behavior and compatibility boundaries.
2. Before editing, capture representative success, failure and old-data behavior. Reuse existing tests or record input and expected output in an isolated fixture. Check the test can detect a relevant fault.
3. Locate the owner of each mutable fact. Reduce duplicate paths, pass-through layers and invalid states. Keep cohesive modules. Split by responsibility and consumer needs.
4. Migrate callers with the contract change. Remove obsolete paths once consumers and compatibility obligations are accounted for. For data migrations test restoration and a second run on the migrated copy.
5. Replay the same inputs. Investigate differences against approved behavior before updating expectations. Verify integration through real entrypoints. Report unrelated defects separately.

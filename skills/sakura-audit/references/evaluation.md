# Evaluate a workflow change

1. Freeze the current version, one candidate change, representative tasks and pass criteria before running. Include a prior failure, an unaffected small edit and a read-only request. For a stateful change include interruption and fresh-session recovery.
2. Give each candidate the same initial workspace, model, permissions and tool budget in separate directories. Show only the natural request. Keep scoring criteria and other runs outside the candidate's workspace.
3. Check outputs and actions directly. Count false completion, regressions, unauthorized writes, unnecessary stops, elapsed time and available usage. Include blocked and incomplete runs. Repeat noisy cases. Verify the intended variant was actually loaded.
4. Use [assessment](assessment.md) for comparison. Grade observable behavior first. For subjective choices hide authorship and swap order on a second pass. Treat reversals as ties. Remove one new rule at a time to test whether it earns its cost.
5. Reject false passes or scope violations. Keep changes only when benefits persist across comparable trials without unacceptable regressions. Record unavailable runs as gaps.

For stateful gates, enumerate the bounded combinations of scope, issue state, input validity, evidence and review. Check that every accepted state satisfies all requirements. Test interruption between writes and retry with the same input. For complex concurrent protocols, reuse a project model checker when available. Map each modeled action to a real command, replay counterexamples on the implementation and invalidate model claims when the mapping changes.

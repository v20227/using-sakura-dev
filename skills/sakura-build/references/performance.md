# Measure and improve

1. Choose one user-visible metric, its direction, a representative workload, correctness checks and stop condition. Reproduce the complaint. Profile separately to identify the limiter and estimate the improvement it could explain.
2. Use identical data, hardware, production settings, cache conditions, concurrency and measurement boundaries. Count completed work and errors, including retries, timeouts and skipped work. Verify outputs. Test the measurement on different workloads before freezing it.
3. Use the project's benchmark or [local runner](runner.md). For a comparison alternate baseline and candidate at least five times each. Separate cold and warm samples. Report units, sample counts, median, range, errors and actual work. A single run supports only a rough observation.
4. For iterative optimization change one mechanism per round. Record hypothesis, before and after, checks and disposition. Keep only reproducible improvements that preserve behavior. Discard only your own unsuccessful edits. Stop at the agreed goal or a real limit.
5. Report no measurable difference when the effect falls within noise. Mark the result inconclusive when the work, output or environment differs or the result lacks a plausible explanation. Confirm gains on the path a user waits for.

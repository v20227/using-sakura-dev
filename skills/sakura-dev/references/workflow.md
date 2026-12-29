# Managed acceptance

Use Python 3.9+ at the project root. Set TOOLS to the absolute installed `skills/sakura-dev/scripts` directory. Keep one lead writer and one active outcome. For a small fix or a project with its own active tracker, keep equivalent evidence there. Never create a conflicting ledger.

## Recover

```sh
python3 "$TOOLS/project_check.py" . --base "$BASE" --paths --json
python3 "$TOOLS/gate.py" status
```

Use a verified ancestor for BASE or omit the flag. Project check exits 1 for findings and 2 if inspection failed. Gate status only reads. Inspect its state even on exit 0. A current acceptance needs `accepted`. Old receipts without fingerprints require revalidation.

## Run and observe

```sh
python3 "$TOOLS/gate.py" start M2 --goal "Reopen a saved draft" --next "Exercise restart" --mode full --input src --input tests --check suite --behavior reopen
python3 "$TOOLS/gate.py" check suite --environment local -- python3 -m unittest discover -s tests
python3 "$TOOLS/gate.py" observe reopen --environment desktop --expect "Body retained" --actual "Same text after restart" --proof-file evidence/reopen.txt --result pass
```

- Declare every relevant source, test, dependency, configuration and artifact. Each outcome binds all its criteria to one input set. Use separate outcomes for unrelated work. Input changes invalidate the affected outcome. For intentional moves, replace the entire set with `inputs --input src --input tests`, then verify again.
- Use `--pending` for unresolved product choices, then `confirm` once settled. Use `--independent` for high-risk Lite work. Update the next action with `next "Check restart"`.
- Run trusted commands explicitly after `--`, without secrets. Results stay in the terminal. Rerunning a check withdraws its earlier pass before execution. A command alone cannot prove user behavior.
- Observe the real entry. Use `pass`, `fail` or `blocked`. Save each output separately, outside the input set. Supply an existing project-relative regular file to `--proof-file`. Its hash is rechecked at status, review and closure. For [runner](../../sakura-build/references/runner.md) JSON reports, a pass also requires successful samples and current configuration and driver inputs. Verify the case actually exercises the criterion.
- For a manual observation use `--proof "Observer, entry, action and run ID"`. A legacy note naming an existing relative file binds the file. Notes can accompany files. Keep raw evidence available for independent replay. Digests detect changes. Reviewer identity and manual observations require a real assignment and direct confirmation.

## Repair

```sh
python3 "$TOOLS/gate.py" issue A --via reopen --repro "Empty after restart"
python3 "$TOOLS/gate.py" failed A --tried "Flush before close" --evidence "Old value after restart"
python3 "$TOOLS/gate.py" failed A --tried "Wait for completion" --evidence "No write in the expected directory"
python3 "$TOOLS/gate.py" diagnose A --premise "The same build is running" --probe "Compare process and package paths" --evidence "Host loaded an older build"
```

Initial reproduction counts zero. After two failed repairs on one issue, pause that direction. Test the shared premise before another attempt. Full and independent outcomes require the premise, probe and distinct evidence. Re-run the linked check or observation, then use `resolve A`. Continue unaffected tasks.

## Review and close

```sh
python3 "$TOOLS/gate.py" status
python3 "$TOOLS/gate.py" review --by "peer-2" --snapshot "$SNAPSHOT" --decision pass --proof-file evidence/review.txt
python3 "$TOOLS/gate.py" close
```

Use the snapshot the independent reviewer actually examined and record their verdict. Report `changes` or `blocked` when appropriate. Review requires all checks current and all issues resolved. Changed proof reopens acceptance. Recheck missing criteria and obtain fresh review before closing. The next start retains a compact completion index. Keep detailed outputs in existing history.

Use --proof-file whenever an evidence file is expected. A missing file named inside a free-form note cannot be tracked as a file. An unsuccessful observation or adverse review withdraws its earlier result even when recording the new file fails. Correct the evidence and repeat the action before closing.

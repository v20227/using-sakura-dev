# Running project checks

Use [verify.py](../scripts/verify.py) from the project root. Set RUNNER to its absolute path. Review the project commands and the files they invoke before running them. Only run trusted commands in an authorized, isolated workspace. This tool runs the selected program with your current permissions. Inspection never starts it.

```sh
python3 "$RUNNER" init
python3 "$RUNNER" run reopen
python3 "$RUNNER" benchmark before after --runs 5
```

Init exclusively creates `.sakura/verify.json`. Replace the example with a project-owned driver. Both commands accept `--out DIR` within the project. Each case lists its command arguments without a shell, relevant input files, expected stdout excluding final line breaks, and an optional timeout in seconds. Require the driver to fail on a wrong instance, bad output or incomplete work. Verify launch, operate the real entry, read back the result, then clean up only resources you own. Use temporary data separate from actual user data.

```json
{
  "cases": {
    "reopen": {"argv":["python3","tests/reopen.py"],"inputs":["tests/reopen.py","app.py"],"expect":"saved"},
    "before": {"argv":["./old","export"],"inputs":["old","data.csv"],"workload":"export-v1","expect":"100 rows verified"},
    "after": {"argv":["./new","export"],"inputs":["new","data.csv"],"workload":"export-v1","expect":"100 rows verified"}
  }
}
```

Standard output is a deterministic assertion, limited to 1 MiB. Exit 0 means all assertions passed, 1 indicates failed or changed inputs, 2 indicates setup error. Inspect the JSON even on success. The benchmark measures end-to-end process time, alternates the commands and reports the median gap against the larger observed range. A slower candidate can pass correctness. Inspect the verdict separately. Verify actual completed work in the driver. Matching workload labels alone prove nothing.

Keep the returned proof_file under the project and outside the input set. Bind it with gate observe --proof-file after checking its result and matching input hashes. Include the driver, config, relevant dependencies and tested artifact in gate inputs. Run again if any changed between launch and recording.

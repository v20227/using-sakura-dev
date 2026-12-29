import argparse
import hashlib
import json
import os
import platform
import signal
import subprocess
import sys
import tempfile
import time
from threading import Timer
from pathlib import Path

sys.dont_write_bytecode = True
from measure import compare

ROOT = Path.cwd()
CONFIG = Path(".sakura/verify.json")


def require(value, message):
    if not value:
        raise ValueError(message)


def location(name):
    path = ROOT / name
    require(not Path(name).is_absolute() and ".." not in Path(name).parts
            and ".git" not in Path(name).parts and path.resolve() == path,
            "Use an unlinked path in the project")
    return path


def initialize():
    path = location(CONFIG)
    path.parent.mkdir(exist_ok=True)
    case = dict(argv=["python3", "tests/reopen.py"], inputs=["tests/reopen.py"],
                expect="saved", timeout=30)
    with path.open("x") as out:
        json.dump({"cases": {"reopen": case}}, out, indent=2)
    return dict(config=str(CONFIG))


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def inputs(paths):
    result = {}
    for name in paths:
        path = location(name)
        require(path.is_file(), f"Missing input: {name}")
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
        result[name] = [digest.hexdigest(), path.stat().st_mode & 0o111]
    return result


def validate(case):
    argv = case["argv"]
    require(isinstance(argv, list) and argv and all(isinstance(v, str) and v for v in argv), "Invalid argv")
    require(isinstance(case["inputs"], list) and case["inputs"], "List input files")
    require(isinstance(case["expect"], str) and case["expect"].strip(), "Expected output required")
    require(len(case["expect"].encode()) <= 1048576, "Expected output too long")
    if "workload" in case:
        require(isinstance(case["workload"], str) and case["workload"].strip(), "Invalid workload")
    require(type(case.get("timeout", 30)) is int and 0 < case.get("timeout", 30) <= 3600, "Invalid timeout")
    require(set(case) <= {"argv", "inputs", "expect", "timeout", "workload"}, "Unknown field")


def sample(name, case):
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        start = time.perf_counter_ns()
        try:
            with subprocess.Popen(case["argv"], stdin=subprocess.DEVNULL, stdout=out,
                                  stderr=err, start_new_session=True) as process:
                expired = False

                def stop():
                    nonlocal expired
                    if process.poll() is None:
                        expired = True
                        try:
                            if os.name == "posix":
                                os.killpg(process.pid, signal.SIGKILL)
                            else:
                                process.kill()
                        except ProcessLookupError:
                            pass

                timer = Timer(case.get("timeout", 30), stop)
                timer.start()
                try:
                    code = process.wait()
                    elapsed = (time.perf_counter_ns() - start) / 1000000
                finally:
                    timer.cancel()
                    timer.join()
                if expired:
                    return dict(case=name, result="timeout")
        except OSError as exc:
            return dict(case=name, result="unavailable", error=type(exc).__name__)
        out.seek(0)
        actual = out.read(1048577)
        ok = len(actual) <= 1048576 and actual.rstrip(b"\r\n") == case["expect"].encode()
        return dict(case=name, result="pass" if code == 0 and ok else "fail",
                    ms=elapsed, exit=code, matched=ok, output_sha256=sha(actual), stderr_bytes=err.tell())


def execute(args):
    config = location(CONFIG)
    raw = config.read_bytes()
    fingerprint = sha(raw)
    cases = json.loads(raw)["cases"]
    names = args.cases
    for name in names:
        validate(cases[name])
    if args.action == "benchmark":
        a, b = [cases[n] for n in names]
        require(names[0] != names[1] and a["argv"] != b["argv"], "Choose distinct commands")
        require(a.get("workload") and a["workload"] == b.get("workload")
                and a["expect"] == b["expect"], "Expected work or result differs")
        require(5 <= args.runs <= 100, "Use 5 to 100 runs")
    paths = sorted({p for n in names for p in cases[n]["inputs"]})
    baseline = inputs(paths)
    folder = location(args.out)
    folder.mkdir(parents=True, exist_ok=True)
    samples = []
    result = {"schema": "sakura-run-v1", "config_sha256": fingerprint, "inputs": baseline, "samples": samples,
              "platform": platform.platform(), "time_ns": time.time_ns(), "result": "pass"}
    for name in names * getattr(args, "runs", 1):
        row = sample(name, cases[name])
        samples.append(row)
        try:
            stable = inputs(paths) == baseline and sha(location(CONFIG).read_bytes()) == fingerprint
        except (OSError, ValueError):
            stable = False
        if not stable or row["result"] != "pass":
            result["result"] = row["result"] if stable else "inputs_changed"
            break
    if args.action == "benchmark" and result["result"] == "pass":
        result.update(compare(samples, names), workload=cases[names[0]]["workload"])
    with tempfile.NamedTemporaryFile(mode="w", dir=location(args.out), prefix="run-",
                                     suffix=".json", delete=False) as out:
        json.dump(result, out, indent=2)
    result["proof_file"] = str(Path(out.name).relative_to(ROOT))
    return result


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("init")
    for name, count in [("run", 1), ("benchmark", 2)]:
        sub = commands.add_parser(name)
        sub.add_argument("cases", nargs=count)
        sub.add_argument("--out", default=".sakura-local/evidence")
        if count == 2:
            sub.add_argument("--runs", type=int, default=5)
    args = parser.parse_args()
    result = initialize() if args.action == "init" else execute(args)
    print(json.dumps(result, indent=2))
    return int(result.get("result", "pass") != "pass")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError, RuntimeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)

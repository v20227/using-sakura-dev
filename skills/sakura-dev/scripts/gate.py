import argparse
import re
import shlex
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from gate_store import BEGIN, END, encode, load_work, now, require, write_work, writer
from gate_evidence import approval_digest, proof, review_digest, snapshot, stamp, status


def fresh(args, old):
    history = []
    if old:
        require(old.get("accepted"), "Finish the active outcome before replacing it")
        history = old["history"] + [dict(id=old["id"], **old["accepted"])]
    require(args.id not in [item["id"] for item in history], "Use a new outcome ID")
    checks = args.check or []
    behavior = args.behavior
    require(len(set(checks + behavior)) == len(checks + behavior), "Duplicate criterion")
    return dict(schema=1, id=args.id, goal=args.goal, next=args.next, history=history,
                confirmed=not args.pending, independent=args.independent or args.mode == "full",
                inputs=sorted(set(args.input)), issues={}, receipts={},
                criteria={name: "check" if name in checks else "observe" for name in checks + behavior})


def invalidate(data, name=None):
    if name:
        data["receipts"].pop(name, None)
    if data.get("accepted"):
        data["superseded"] = data.pop("accepted")
    data.pop("review", None)


def capture(root, data, args, key):
    record = dict(snapshot=key, environment=args.environment)
    if args.action == "check":
        cmd = args.command
        require(cmd and cmd[0] != "--", "Pass an explicit command after --")
        require(not re.search(r"(?i)(token|passwd|password|api[_-]?key|authorization|secret)[= :]|://[^ /]+@", shlex.join(cmd)),
                "Do not pass sensitive arguments")
        record.update(command=shlex.join(cmd), expected="exit 0")
        try:
            result = subprocess.run(cmd, cwd=root, stdout=sys.stderr)
            record.update(exit=result.returncode, result="pass" if result.returncode == 0 else "fail")
        except OSError as error:
            record.update(exit=None, result="unavailable", reason=type(error).__name__)
    else:
        record.update(result=args.result, expected=args.expect, actual=args.actual, **proof(root, args))
    if snapshot(root, data) != key:
        record["result"] = "inputs_changed"
    invalidate(data)
    data["receipts"][args.id] = stamp(record, args.id)
    return {"pass": 0, "unavailable": 2}.get(record["result"], 1)


def repair(data, args, view):
    key = view["snapshot"]
    issues = data["issues"]
    if args.action == "issue":
        require(args.id not in issues and args.via in data["criteria"], "Issue exists or check unknown")
        issues[args.id] = dict(via=args.via, repro=args.repro, streak=0, attempts=[], diagnoses=[])
        invalidate(data, args.via)
        return
    item = issues.get(args.id)
    require(item and not item.get("resolved"), "Unknown or resolved issue")
    if args.action == "failed":
        require(item["streak"] < 2, "New diagnosis required before another repair")
        require(not any(a["evidence"] == args.evidence for a in item["attempts"]), "New evidence required")
        item["attempts"].append(dict(tried=args.tried, evidence=args.evidence, time=now()))
        item["streak"] += 1
        invalidate(data, item["via"])
    elif args.action == "diagnose":
        require(bool(args.premise) == bool(args.probe), "Supply both --premise and --probe")
        if item["streak"] >= 2 and (data["independent"] or data.get("needs_review")):
            require(args.premise, "Test the shared premise with --premise and --probe")
        prior = [d if isinstance(d, str) else d["evidence"] for d in item["diagnoses"]]
        require(args.evidence not in prior + [a["evidence"] for a in item["attempts"]],
                "Provide distinct diagnostic evidence")
        item["diagnoses"].append(dict(premise=args.premise, probe=args.probe, evidence=args.evidence,
                                      snapshot=key, time=now()))
        if item["streak"] >= 2:
            item["streak"] = 0
        invalidate(data, item["via"])
    else:
        require(item["streak"] < 2 and item["via"] not in view["missing"],
                "Current passing reproduction and any required diagnosis needed")
        item["resolved"] = dict(snapshot=key, time=now())
        invalidate(data)


def execute(root, args):
    original, data = load_work(root)
    if args.action == "status":
        print(encode(status(root, data) if data else {"state": "unmanaged"}))
        return 0
    if args.action == "start":
        if data:
            require(status(root, data)["state"] == "accepted", "Prior outcome has unresolved changes")
        data = fresh(args, data)
        snapshot(root, data)
    require(data, "No managed work entry")
    if args.action == "inputs":
        data["inputs"] = sorted(set(args.input))
        snapshot(root, data)
        data["receipts"] = {}
        invalidate(data)
        data["next"] = "Verify the revised input set"
    view = status(root, data)
    key = view["snapshot"]
    code = 0
    if args.action in ("start", "inputs"):
        pass
    elif args.action == "confirm":
        require(not data["confirmed"], "Already confirmed")
        data["confirmed"] = True
    elif args.action == "next":
        data["next"] = args.text
    else:
        require(data["confirmed"], "Scope decision still pending")
        require(key, "Missing input. Restore it or use inputs to re-declare the complete set")
        if args.action in ("check", "observe"):
            require(data["criteria"].get(args.id) == args.action, "Wrong check ID or check type")
            if (args.action == "check" and args.command) or (args.action == "observe" and args.result != "pass"):
                invalidate(data, args.id)
                original = write_work(root, original, data)
            code = capture(root, data, args, key)
        elif args.action in ("issue", "failed", "diagnose", "resolve"):
            repair(data, args, view)
        elif args.action == "review":
            require(not view["missing"] and not view["open_issues"], "Verification incomplete")
            require(args.snapshot == key, "Reviewed snapshot has changed")
            require(args.by.strip().casefold() not in {"self", "implementer", "me", "本人", "自己"}, "Independent reviewer needed")
            invalidate(data)
            data["needs_review"] = True
            if args.decision != "pass":
                original = write_work(root, original, data)
                code = 1
            data["review"] = stamp(dict(by=args.by, snapshot=key, decision=args.decision,
                                        basis=review_digest(data), **proof(root, args)), "review")
        elif args.action == "close":
            require(view["state"] == "ready_to_close", "Cannot close: " + view["state"])
            data["accepted"] = dict(snapshot=key, time=now(), evidence=approval_digest(data))
            data["next"] = "Complete"
    updated = status(root, data)
    if args.action in ("review", "close"):
        require(key == updated["snapshot"] and not updated["missing"] and not updated["evidence_changed"],
                "Source or evidence changed during sign-off")
    write_work(root, original, data)
    print(encode(updated))
    return code


def cli():
    parser = argparse.ArgumentParser(description="Record scoped Sakura Dev acceptance in WORK.md.")
    subs = parser.add_subparsers(dest="action", required=True)
    subs.add_parser("status")
    start = subs.add_parser("start")
    start.add_argument("id")
    for flag in ("goal", "next"):
        start.add_argument("--" + flag, required=True)
    start.add_argument("--mode", choices=("lite", "full"), default="lite")
    for flag in ("independent", "pending"):
        start.add_argument("--" + flag, action="store_true")
    for flag in ("input", "check", "behavior"):
        start.add_argument("--" + flag, action="append", required=flag != "check")
    subs.add_parser("inputs").add_argument("--input", action="append", required=True)
    subs.add_parser("confirm")
    subs.add_parser("next").add_argument("text")
    for kind, flags in (("check", ["environment"]), ("observe", ["environment", "expect", "actual"]),
                        ("issue", ["via", "repro"]), ("failed", ["tried", "evidence"]),
                        ("diagnose", ["evidence"]), ("resolve", []), ("review", ["by", "snapshot"])):
        sub = subs.add_parser(kind)
        if kind != "review":
            sub.add_argument("id")
        for label in flags:
            sub.add_argument("--" + label, required=True)
        if kind == "diagnose":
            sub.add_argument("--premise")
            sub.add_argument("--probe")
        if kind in ("review", "observe"):
            sub.add_argument("--proof")
            sub.add_argument("--proof-file")
        if kind == "observe":
            sub.add_argument("--result", choices=("pass", "fail", "blocked"), required=True)
        if kind == "review":
            sub.add_argument("--decision", choices=("pass", "changes", "blocked"), required=True)
    subs.add_parser("close")
    argv = sys.argv[1:]
    command = []
    if argv[:1] == ["check"] and "--" in argv:
        at = argv.index("--")
        command, argv = argv[at + 1:], argv[:at]
    args = parser.parse_args(argv)
    for value in vars(args).values():
        for token in value if isinstance(value, list) else [value]:
            if isinstance(token, str):
                require(token.strip() and len(token.splitlines()) == 1 and not token.endswith(("\n", "\r")), "Fields must be nonempty single lines")
    args.command = command
    root = Path.cwd().resolve()
    if args.action == "status":
        return execute(root, args)
    with writer(root):
        return execute(root, args)


if __name__ == "__main__":
    try:
        sys.exit(cli())
    except (ValueError, KeyError, TypeError, OSError, RuntimeError, AttributeError, IndexError) as error:
        print(f"Gate stopped: {error}", file=sys.stderr)
        sys.exit(2)

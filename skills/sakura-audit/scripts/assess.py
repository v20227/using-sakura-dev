import argparse
import json
import sys
from pathlib import Path


def require(value, message):
    if not value:
        raise ValueError(message)


def text(value):
    require(isinstance(value, str) and value.strip(), "Missing text")
    return value.strip()


def merge(data):
    snapshot = text(data["snapshot"])
    expected = data["required"]
    require(isinstance(expected, list) and expected, "List required slices")
    required = {text(name) for name in expected}
    require(len(expected) == len(required), "Duplicate slice")
    received, groups, unavailable = set(), {}, []
    require(isinstance(data["reports"], list), "List reports")
    for row in data["reports"]:
        name = text(row["slice"])
        require(name in required and name not in received, "Unexpected or repeated slice")
        received.add(name)
        if row.get("snapshot") != snapshot or row.get("state") not in ("pass", "findings"):
            unavailable.append(name)
            continue
        text(row["method"])
        text(row["evidence"])
        items = row["findings"]
        require(isinstance(items, list) and bool(items) == (row["state"] == "findings"),
                "Inconsistent report")
        for finding in items:
            level = finding["level"]
            require(level in ("VERIFIED", "SOURCE_SUPPORTED", "HYPOTHESIS"), "Unknown evidence level")
            for field in ["location", "impact", "evidence"]:
                text(finding[field])
            if level == "VERIFIED":
                for field in ["command", "expected", "actual", "replay"]:
                    text(finding[field])
            cause = text(finding["cause"])
            groups.setdefault(cause, []).append(dict(finding, slice=name))
    gaps = sorted(required.difference(received).union(unavailable))
    return dict(snapshot=snapshot, gaps=gaps, groups=groups,
                state="blocked" if gaps else "findings" if groups else "covered")


def compare(data):
    tasks = data["tasks"]
    require(isinstance(tasks, list) and tasks, "List planned comparisons")
    expected = {text(name) for name in tasks}
    require(len(expected) == len(tasks), "Duplicate task")
    results = {}
    for trial in data["trials"]:
        name = text(trial["task"])
        require(name in expected and name not in results, "Unexpected or repeated task")
        left, right = trial["a"], trial["b"]
        require(left in ("pass", "fail", "blocked") and right in ("pass", "fail", "blocked"), "Unknown result")
        if "blocked" in [left, right]:
            result = "gap"
        elif left != right:
            result = "improved" if right == "pass" else "regressed"
        elif left == "fail":
            result = "both_failed"
        else:
            result = "tie"
            if "choices" in trial:
                choices = trial["choices"]
                require(isinstance(choices, list) and len(choices) == 2 and
                        all(v in ["first", "second", "tie"] for v in choices), "Use two blinded choices")
                if choices == ["first", "second"]:
                    result = "prefer_a"
                if choices == ["second", "first"]:
                    result = "prefer_b"
        results[name] = result
    results.update({name: "gap" for name in sorted(expected - set(results))})
    counts = {k: list(results.values()).count(k) for k in sorted(set(results.values()))}
    return dict(state="blocked" if {"gap", "regressed", "both_failed"}.intersection(counts)
                else "compared", outcomes=results, counts=counts)


def import_ocr(data):
    comments = data.get("comments")
    require(comments is None or isinstance(comments, list), "Invalid comments")
    candidates = []
    for item in comments or []:
        candidates.append(dict(path=text(item["path"]), line=item.get("start_line"),
                               severity=item.get("severity"), content=text(item["content"]), level="HYPOTHESIS"))
    summary = data.get("summary") or {}
    issues = []
    if data.get("status") != "success" or "comments" not in data:
        issues.append("incomplete")
    if data.get("review_status") not in (None, "", "success", "completed"):
        issues.append("check_review_status")
    if data.get("warnings") or summary.get("budget_exceeded") or (data.get("tool_calls") or {}).get("failure"):
        issues.append("check_coverage")
    if summary.get("files_reviewed", 1) == 0 or summary.get("comments", len(candidates)) != len(candidates):
        issues.append("check_counts")
    return dict(state="blocked" if issues else "unverified", issues=issues, candidates=candidates)


def main():
    actions = {"merge": merge, "compare": compare, "ocr": import_ocr}
    cli = argparse.ArgumentParser()
    cli.add_argument("action", choices=actions)
    cli.add_argument("file", type=Path)
    args = cli.parse_args()
    data = json.loads(args.file.read_text(encoding="utf-8"))
    result = actions[args.action](data)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return int(result["state"] not in ("covered", "compared"))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (KeyError, ValueError, TypeError, AttributeError, OSError) as exc:
        print("Invalid report:", exc, file=sys.stderr)
        sys.exit(2)

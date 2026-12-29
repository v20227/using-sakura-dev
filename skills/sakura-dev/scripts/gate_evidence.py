import hashlib
import json
import os
from pathlib import Path

from gate_store import digest, now, require


class MissingInput(ValueError):
    pass


def scoped(root, entry):
    rel = Path(entry)
    require(not rel.is_absolute() and rel.parts and ".." not in rel.parts and ".git" not in rel.parts,
            "Use a relative path inside the project")
    item = root / rel
    require(rel.as_posix() not in ("WORK.md", ".sakura-work.lock") and item.resolve() == item,
            f"Linked or reserved path: {entry}")
    return item


def file_digest(path):
    require(path.is_file() and not path.is_symlink(), f"Expected regular file: {path.name}")
    h = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def raise_walk_error(error):
    raise error


def snapshot(root, data):
    paths = set()
    for entry in data["inputs"]:
        item = scoped(root, entry)
        if not item.exists():
            raise MissingInput(entry)
        paths.add(item)
        if item.is_dir():
            for current, folders, files in os.walk(item, onerror=raise_walk_error):
                folders[:] = [d for d in folders if d not in (".git", "__pycache__")]
                paths.update(Path(current) / name for name in folders + files)
    rows = []
    for path in sorted(paths):
        label = path.relative_to(root).as_posix()
        require(not path.is_symlink(), f"Linked input: {label}")
        if path.is_dir():
            rows.append([label, "dir"])
        else:
            rows.append([label, path.stat().st_mode & 0o111, file_digest(path)])
    require(rows, "No inputs")
    return digest([data["id"], data["goal"], data["criteria"], data["independent"], data["inputs"], rows])


def verify_report(root, path):
    if path.suffix.lower() != ".json":
        return False
    require(path.stat().st_size <= 4_000_000, "Use a compact JSON evidence file")
    report = json.loads(path.read_bytes())
    if not isinstance(report, dict):
        return False
    if report.get("schema") != "sakura-run-v1":
        require(not {"config_sha256", "samples", "inputs"}.issubset(report), "Unrecognized runner report")
        return False
    config = scoped(root, ".sakura/verify.json")
    require(file_digest(config) == report["config_sha256"], "Runner configuration changed")
    cases = json.loads(config.read_bytes())["cases"]
    rows = report["samples"]
    require(report["result"] == "pass" and isinstance(rows, list) and rows, "No successful run")
    required = set()
    for row in rows:
        require(row["result"] == "pass" and row["matched"] is True
                and type(row["exit"]) is int and row["exit"] == 0, "Sample did not pass")
        required.update(cases[row["case"]]["inputs"])
    require(required and set(report["inputs"]) == required, "Incomplete runner inputs")
    for name, fingerprint in report["inputs"].items():
        item = scoped(root, name)
        require([file_digest(item), item.stat().st_mode & 0o111] == fingerprint, f"Changed runner input: {name}")
    return True


def proof(root, args):
    name, note = args.proof_file, args.proof
    require(name or note, "Provide --proof-file or --proof")
    if not name and "://" not in note and len(note.encode()) <= 255:
        candidate = Path(note)
        if not candidate.is_absolute() and ".." not in candidate.parts and (root / candidate).is_file():
            name = note
    result = {"proof": note or name, "proof_kind": "note"}
    if name:
        path = scoped(root, name)
        result.update(proof_kind="file", proof_path=path.relative_to(root).as_posix(), sha256=file_digest(path))
        if getattr(args, "result", None) == "pass" and verify_report(root, path):
            result["proof_kind"] = "runner"
    return result


def stamp(record, name):
    record["time"] = now()
    record["receipt"] = digest([name, record])
    return record


def intact(root, record, name):
    fields = {k: v for k, v in record.items() if k != "receipt"}
    if record.get("receipt") != digest([name, fields]):
        return False
    kind = record.get("proof_kind")
    if kind in ("file", "runner"):
        try:
            path = scoped(root, record["proof_path"])
            return file_digest(path) == record["sha256"] and (kind != "runner" or verify_report(root, path))
        except (ValueError, OSError, RuntimeError, KeyError, TypeError, AttributeError):
            return False
    return True


def fields(row, *names):
    return all(isinstance(row.get(n), str) and row[n].strip() for n in names)


def valid_receipt(row, kind, key):
    if not key or row.get("snapshot") != key or row.get("result") != "pass":
        return False
    if not fields(row, "time", "environment", "expected"):
        return False
    if kind == "check":
        return fields(row, "command") and type(row.get("exit")) is int and row["exit"] == 0
    return kind == "observe" and fields(row, "actual", "proof")


def review_digest(data):
    return digest([data["receipts"], data["issues"]])


def approval_digest(data):
    return digest([review_digest(data), data.get("review"), data.get("needs_review")])


def status(root, data):
    missing_input = None
    try:
        key = snapshot(root, data)
    except MissingInput as error:
        key, missing_input = None, str(error)
    claims = data["receipts"]
    require("observe" in data["criteria"].values(), "Missing behavioral criteria")
    invalid = sorted(name for name, row in claims.items() if not intact(root, row, name))
    missing = sorted(name for name, kind in data["criteria"].items()
                     if name in invalid or not valid_receipt(claims.get(name, {}), kind, key))
    issues = [k for k, v in data["issues"].items() if not v.get("resolved")]
    paused = [k for k in issues if data["issues"][k]["streak"] >= 2]
    review = data.get("review") or {}
    review_stale = bool(review) and (bool(missing) or review.get("snapshot") != key
                                     or not intact(root, review, "review")
                                     or review.get("basis") != review_digest(data))
    reviewed = (not review_stale and review.get("snapshot") == key and review.get("decision") == "pass"
                and fields(review, "by", "proof", "time"))
    accepted = data.get("accepted") or {}
    changed = bool(invalid or review_stale or accepted and
                   (accepted.get("evidence") != approval_digest(data) or not fields(accepted, "time", "snapshot")))
    action = data["next"]
    if not data["confirmed"]:
        state = "pending_decision"
    elif missing_input:
        state = "inputs_required"
        action = f"Restore {missing_input} or explicitly replace the input set"
    elif paused:
        state, action = "diagnosis_required", "Test the shared premise and record distinct evidence"
    elif issues:
        state = "repair"
    elif missing or changed:
        state = "reopened" if accepted else "verification_required"
        if changed:
            action = "Recheck changed or incomplete evidence and obtain fresh review"
        if review_stale and not missing and not accepted:
            state = "review_required"
    elif (data["independent"] or data.get("needs_review")) and not reviewed:
        state = "review_required"
    elif accepted.get("snapshot") == key:
        state = "accepted"
    else:
        state = "ready_to_close"
    if state == "review_required":
        action = "Address outstanding findings and obtain fresh independent review"
    elif state == "ready_to_close":
        action = "Close the verified outcome"
    elif action == "Complete" and state != "accepted":
        action = "Recheck affected inputs and evidence"
    return dict(id=data["id"], goal=data["goal"], state=state, snapshot=key, missing=missing,
                evidence_changed=changed, invalid_receipts=invalid, review_stale=review_stale,
                open_issues=issues, paused=paused, next=action,
                proof_kinds={k: v.get("proof_kind", "legacy") for k, v in claims.items() if "proof" in v},
                failed_attempts={k: data["issues"][k]["streak"] for k in issues})

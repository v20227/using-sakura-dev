import hashlib
import os
import re
import subprocess
from pathlib import Path


def git(root, *args, optional=False):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0", LC_ALL="C")
    proc = subprocess.run(
        ["git", "--no-pager", "-c", "core.fsmonitor=false", "-c", "core.untrackedCache=false", *args],
        cwd=root, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
    )
    if proc.returncode:
        if optional:
            return ""
        raise ValueError(proc.stderr.decode(errors="replace").strip() or f"git {args[0]} failed")
    return proc.stdout.decode(errors="surrogateescape").rstrip("\n")


def table_rows(lines):
    active = False
    latest = {}
    for line_no, line in enumerate(lines, 1):
        if "|" not in line:
            active = False
            continue
        cells = [value.replace("\\|", "|").strip().strip("\x60")
                 for value in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if cells[0] == "验收项" and len(cells) == 7:
            active = True
        elif active and cells[0] and not re.fullmatch(r":?-+:?", cells[0]):
            latest[cells[0]] = (line_no, cells)
    return latest.values()


def compare_file(root, value, rev, proof=False):
    binding = re.fullmatch(r"(sha256=[0-9a-f]{64}|[0-9a-f]{7,64})\s+(.+)", value, re.I)
    if not binding and not proof:
        return "unknown"
    key, raw = binding.groups() if binding else ("", value)
    rel = Path(raw.strip("\x60"))
    if not rel.parts or rel.is_absolute() or ".." in rel.parts or ".git" in rel.parts:
        return "unknown"
    path = root / rel
    try:
        if path.resolve() != path:
            return "unknown"
        if not path.is_file():
            return "missing" if binding or "." in rel.name else "unknown"
        if key.lower().startswith("sha256="):
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            return "matched" if digest.hexdigest() == key[7:].lower() else "changed"
        if key and rev:
            commit = git(root, "rev-parse", "--verify", "--end-of-options", key + "^{commit}")
            if git(root, "merge-base", commit, rev) != commit:
                return "unknown"
            entry = git(root, "--literal-pathspecs", "ls-tree", "-z", commit, "--", rel.as_posix())
            if not entry.startswith(("100644 blob ", "100755 blob ")):
                return "unknown"
            mode, _, blob = entry.split("\t", 1)[0].split()
            if (mode == "100755") != bool(path.stat().st_mode & 0o111):
                return "changed"
            actual = git(root, "hash-object", "--no-filters", "--", rel.as_posix())
            return "matched" if actual == blob else "changed"
    except (OSError, ValueError, RuntimeError):
        return "unknown"
    return "unknown"


def receipts(root, lines, rev, findings):
    rows = []
    for line_no, cells in table_rows(lines):
        row = dict(item=cells[0], line=line_no, status="unknown")
        rows.append(row)
        if len(cells) != 7 or not all(cells):
            continue
        verdict = re.fullmatch(r"(PASS|通过|已通过)(?:\s+(.+))?", cells[-1], re.I)
        if not verdict:
            row["status"] = "pending"
            continue
        source = compare_file(root, cells[1], rev)
        proof = compare_file(root, verdict[2] or "", rev, proof=True)
        row.update(source=source, proof=proof)
        if {source, proof} & {"changed", "missing"}:
            row["status"] = "stale"
        elif source == proof == "matched":
            row["status"] = "matched"
    for state, message in (("stale", "关联文件已变更或缺失，需重新验证"),
                           ("unknown", "证据不足，无法核对"),
                           ("pending", "尚未通过")):
        ids = [row["item"] for row in rows if row["status"] == state]
        if ids:
            findings.append(f"手工验收{message}（{'、'.join(ids)}）。")
    return rows


def inspect_work(root, work, rev, findings, work_exists=True):
    legacy = [prefix + name for prefix in (".sakura/", "") for name in ("CURRENT_WORKSTREAM.md", "STATE.md")
              if (root / (prefix + name)).is_file()]
    if not work:
        if legacy:
            findings.append("存在旧工作记录。续做时先核对原记录，避免建立第二份进度表。")
        return {"work": "empty" if work_exists else "absent", "legacy": legacy}
    if legacy:
        findings.append("工作单与旧进度文件并存（" + "、".join(legacy) + "）。确认哪份是当前记录，避免双台账。")
    from gate import BEGIN, END, load_work, status
    if BEGIN in work or END in work:
        current, data = load_work(root)
        if current.replace("\r\n", "\n").lstrip("\ufeff") != work:
            raise ValueError("WORK.md changed during inspection")
        if data is None:
            raise ValueError("Incomplete managed work entry")
        view = status(root, data)
        if view["state"] != "accepted":
            findings.append("当前进度为 " + view["state"] + "，请核对下一步。")
        return {"managed": view, "legacy": legacy}
    lines = work.splitlines()
    checked = re.findall(r"^\s*[-*] +\[[xX]\]\s*里程碑\s*(\d+)\b", work, re.M)
    result = {"lines": len(lines), "characters": len(work), "max_line_chars": max(map(len, lines), default=0),
              "completed_entries": len(checked), "legacy": legacy,
              "receipts": receipts(root, lines, rev, findings)}
    if not rev:
        return result
    if re.search(r"^.*(?:基线提交|当前分支).*尚无提交", work, re.M):
        findings.append("当前已有 Git 提交，工作单仍写着尚无提交。")
    subject = git(root, "log", "-1", "--format=%s", rev, "--")
    match = re.search(r"\bm(\d+)\b", subject, re.I)
    if match:
        milestone = match.group(1)
        result["head_hint"] = "M" + milestone
        pointer = next((line for line in lines if "当前活动里程碑" in line), "")
        mentions = re.findall(r"(?:里程碑\s*|\bM)(\d+)\b", pointer, re.I)
        result["pointer_hints"] = ["M" + number for number in mentions]
        if mentions and milestone not in mentions:
            findings.append(f"最新提交标题包含 M{milestone}，工作单指针提到 " +
                            "、".join(result["pointer_hints"]) + "。核对差异后再续做。")
    if not git(root, "ls-files", "--", "WORK.md"):
        findings.append("工作单未跟踪，无法从 Git 核对记录版本。")
        return result
    if not git(root, "ls-tree", "--name-only", rev, "--", "WORK.md"):
        findings.append("当前提交尚未包含工作单。")
        return result
    last = git(root, "log", "-1", "--format=%H", rev, "--", "WORK.md")
    if last:
        result["work_last_commit"] = last[:12]
        result["commits_since_work"] = int(git(root, "rev-list", "--count", last + ".." + rev))
    if git(root, "diff", "--name-only", "--no-ext-diff", "--", "WORK.md") or \
            git(root, "diff", "--cached", "--name-only", "--no-ext-diff", "--", "WORK.md"):
        findings.append("工作单有未提交修改。最近校验记录以已提交版本为准，工作区改动单独核对。")
    recent = False
    labels = {}
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            recent = "最近一次真实校验记录" in line
        label = re.match(r"^\s*[-*]\s*\**(命令|结果)\**\s*[：:]", line)
        if recent and label:
            labels["command" if label[1] == "命令" else "result"] = number
    labels.update({str(row["line"]): row["line"] for row in result["receipts"]})
    origins = {}
    if labels:
        blame = git(root, "blame", "--no-textconv", "--line-porcelain", "--", "WORK.md")
        hashes = re.findall(r"^([a-f0-9]{40,64}) [0-9]+ [0-9]+(?: [0-9]+)?$", blame, re.M)
        for key, line in labels.items():
            if line > len(hashes):
                raise ValueError("WORK.md changed during inspection")
            origin = hashes[line - 1]
            origins[key] = origin[:12] if origin.strip("0") else "uncommitted"
        for row in result["receipts"]:
            row["origin"] = origins.pop(str(row["line"]))
    result["line_origins"] = origins
    if origins:
        result["legacy_evidence"] = "unknown"
        findings.append("旧格式记录只能核对行来源，请复核原始证据。")
    if "uncommitted" in origins.values():
        labels = {"command": "命令", "result": "结果"}
        raw = "、".join(labels.get(name, name) for name, origin in origins.items() if origin == "uncommitted")
        findings.append(f"最近校验记录的{raw}行尚未提交，不能作为已入库的验证证据。")
    if len(set(origins.values())) > 1:
        findings.append("最近校验的命令行和结果行最后修改于不同版本。应核对同次验证的原始记录。")
    return result

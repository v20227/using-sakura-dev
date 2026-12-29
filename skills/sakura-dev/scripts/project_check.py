import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from ledger_check import git, inspect_work
from skill_sources import read_rel


def changes(root, rev, base, findings, show_paths):
    def names(*args):
        paths = git(root, *args).split("\0")
        return set(filter(None, paths))

    diff = ("diff", "--name-only", "--no-renames", "--no-ext-diff", "--no-textconv", "-z")
    groups = {
        "staged": names(*diff, "--cached", "--"),
        "unstaged": names(*diff, "--"),
        "untracked": names("ls-files", "--others", "--exclude-standard", "-z"),
    }
    sha = ""
    if base:
        if not rev:
            raise ValueError("Cannot compare a baseline before the first commit")
        sha = git(root, "rev-parse", "--verify", "--end-of-options", base + "^{commit}")
        common = git(root, "merge-base", sha, rev)
        if common != sha:
            raise ValueError("Baseline is not an ancestor of HEAD. Choose the intended common ancestor.")
        groups["committed"] = names(*diff, sha, rev, "--")
    unique = set().union(*groups.values())
    if not base and rev:
        findings.append("未提供验收基线，已提交的差异尚未核对。")
    result = {key: len(files) for key, files in groups.items()}
    result.update(unique_paths=len(unique), baseline=sha[:12] if base else None)
    if groups["staged"]:
        findings.append("有已暂存的改动。普通 git diff 不覆盖暂存内容，请单独核对。")
    if groups["untracked"]:
        findings.append("有未跟踪文件。逐项确认归属，普通 git diff 不覆盖它们。")
    if show_paths:
        result["paths"] = {key: sorted(files) for key, files in groups.items()}
    return result


def inspect(root, base=None, show_paths=False, packages=False, package_only=False):
    root = Path(root).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError("Expected a project directory")
    findings = []
    summary = {"project": root.name}
    if packages or package_only:
        from package_check import inspect_packages
        summary.update(inspect_packages(root, findings, package_only))
        if package_only:
            return dict(summary, findings=findings, behavior_checked=False)
    rev = ""
    if (root / ".git").exists():
        top = Path(git(root, "rev-parse", "--show-toplevel")).resolve()
        if top != root:
            raise ValueError(f"Run at the repository root: {top}")
        rev = git(root, "rev-parse", "--verify", "HEAD", optional=True)
        summary["head"] = rev[:12] or "unborn"
        summary["changes"] = changes(root, rev, base, findings, show_paths)
    else:
        top = git(root, "rev-parse", "--show-toplevel", optional=True) if shutil.which("git") else ""
        if top:
            raise ValueError(f"Run at the repository root: {Path(top).resolve()}")
        if base:
            raise ValueError("Baseline requires a Git repository root")
        summary["head"] = None
        findings.append("未在指定目录发现 Git 根标识。按本地记录核对，不推断版本。")
    work_text, work_error = read_rel(root, "WORK.md")
    if work_error:
        findings.append(f"工作单无法读取：{work_error}")
        summary["ledger"] = {"work": "unreadable", "error": work_error}
    else:
        summary["ledger"] = inspect_work(root, work_text, rev, findings, (root / "WORK.md").is_file())
    if summary["head"] is not None and rev != git(root, "rev-parse", "--verify", "HEAD", optional=True):
        raise ValueError("HEAD changed during inspection. Run again.")
    summary.update(findings=findings, behavior_checked=False)
    return summary


def display_project(report):
    head = report["head"]
    revision = "无 Git 基线" if head is None else ("还没有提交" if head == "unborn" else head)
    print(f"{report['project']}  ·  {revision}")
    if "changes" in report:
        states = report["changes"]
        scope = f"从 {states['baseline']} 到 HEAD 有 {states['committed']} 个变更路径" if states["baseline"] else "未指定基线，未比较已提交的改动"
        print(scope)
        print(f"已暂存 {states['staged']}，未暂存 {states['unstaged']}，未跟踪 {states['untracked']}，合计去重 {states['unique_paths']} 个路径")
        for group, paths in states.get("paths", {}).items():
            for name in paths:
                print(f"  {group}  {json.dumps(name, ensure_ascii=False)}")
    ledger = report["ledger"]
    if "managed" in ledger:
        print(json.dumps(ledger["managed"], ensure_ascii=False))
    elif "lines" in ledger:
        print(f"工作单共 {ledger['lines']} 行，{ledger['characters']} 个字符，最长一行 {ledger['max_line_chars']} 个字符")
        origins = ledger.get("line_origins", {})
        if origins:
            print("最近校验的记录行最后改动   命令 " + origins.get("command", "未知") + "   结果 " + origins.get("result", "未知"))
        if ledger.get("legacy"):
            print("旧进度文件  " + "、".join(ledger["legacy"]))
    elif ledger.get("work") == "empty":
        print("WORK.md 为空文件")
    elif ledger.get("work") == "unreadable":
        print("WORK.md 无法读取  " + ledger.get("error", ""))
    elif ledger.get("legacy"):
        print("旧进度文件  " + "、".join(ledger["legacy"]))
    else:
        print("未找到 WORK.md")

    for row in ledger.get("receipts", []):
        print(f"  {row['item']}  {row['status']}  ·  WORK.md L{row['line']}")


def display(report):
    if "head" in report:
        display_project(report)
    package = report.get("package")
    if package and package.get("profile") == "codex":
        print(f"Sakura Dev {package['version']}  ·  Codex  ·  {package['references']} 个本地引用")
    discovery = report.get("discovery", {})
    if discovery.get("opencode"):
        print("OpenCode  ·  " + "、".join(discovery["opencode"]["sources"]))
    for key in ("missing", "invalid", "broken"):
        if package and package.get(key):
            print(key + "  " + "、".join(package[key]))
    if discovery.get("remote_skill_sources"):
        print(f"远程技能源 {discovery['remote_skill_sources']} 个，未联网核对")
    for issue in report["findings"]:
        print("· " + issue)
    print("本次仅检查本地记录和文件，未验证产品功能。")


def main(packages=False):
    parser = argparse.ArgumentParser(description="Inspect a Sakura project (Codex or OpenCode layout) without running project commands.")
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--base", help="Also review committed differences since this ancestor")
    parser.add_argument("--paths", action="store_true", help="Include relative file paths, grouped by Git state")
    parser.add_argument("--package-only", action="store_true", help="Check this plugin alone, ignoring other installations")
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()
    if args.package_only and (args.base or args.paths):
        parser.error("--package-only cannot report repository changes")
    try:
        data = inspect(args.root, args.base, args.paths, packages, args.package_only)
    except (OSError, ValueError, subprocess.SubprocessError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
        print(f"Check failed: {exc}", file=sys.stderr)
        return 2
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        display(data)
    return 1 if data["findings"] else 0


if __name__ == "__main__":
    sys.exit(main())

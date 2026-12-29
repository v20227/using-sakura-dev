import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STAGES = ("dev", "scope", "build", "fix", "audit", "delegate", "release")
BASE_FILES = set("""
.gitignore
.codex-plugin/plugin.json
.github/CODEOWNERS
.github/PULL_REQUEST_TEMPLATE.md
.github/ISSUE_TEMPLATE/bug_report.md
.github/ISSUE_TEMPLATE/feature_request.md
README.md
CHANGELOG.md
CONTRIBUTING.md
CODE_OF_CONDUCT.md
SECURITY.md
MIGRATION_GUIDE.md
LICENSE
adapters/README.md
docs/COMPATIBILITY.md
docs/DEVELOPMENT_REPORT.md
docs/PUBLIC_VERIFICATION.md
docs/RELEASE_PROCESS.md
examples/marketplace.json
knowledge/OPERATING_MODEL.md
scripts/build-public-release.sh
scripts/verify-public-release.sh
scripts/test-release-scripts.sh
scripts/release.py
scripts/test_release.py
scripts/sakura_check.py
skills/sakura-dev/references/workflow.md
skills/sakura-dev/scripts/gate.py
skills/sakura-dev/scripts/project_check.py
skills/sakura-build/references/desktop-fixed-viewport.md
skills/sakura-build/references/dsh-cordis-plugin.md
skills/sakura-scope/references/github-reference-intake.md
skills/sakura-audit/references/security-checklist.md
skills/sakura-audit/references/simplify-checklist.md
skills/sakura-release/references/public-release-boundary.md
templates/full/ARCHITECTURE.md
templates/full/RELEASE.md
templates/lite/AGENTS.md
templates/lite/WORK.md
""".split())
BASE_FILES.update(f"skills/sakura-{stage}/SKILL.md" for stage in STAGES)
FILES = BASE_FILES | set("""
skills/sakura-dev/scripts/gate_evidence.py
skills/sakura-dev/scripts/gate_store.py
skills/sakura-dev/scripts/ledger_check.py
skills/sakura-dev/scripts/package_check.py
skills/sakura-dev/scripts/skill_sources.py
skills/sakura-dev/references/continuation.md
skills/sakura-build/references/verification.md
skills/sakura-build/references/refactor.md
skills/sakura-build/references/visual.md
skills/sakura-build/references/performance.md
skills/sakura-build/references/runner.md
skills/sakura-build/scripts/verify.py
skills/sakura-build/scripts/measure.py
skills/sakura-audit/references/evaluation.md
skills/sakura-audit/references/assessment.md
skills/sakura-audit/scripts/assess.py
""".split())
SECRET = re.compile(r"ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")


def ensure(valid, message):
    if not valid:
        raise ValueError(message)


def manifest_hash(root, files=None):
    if files is None:
        files = FILES
    rows = {n: hashlib.sha256((root / n).read_bytes()).hexdigest() for n in sorted(files)}
    return hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()


def verify(root, strict=True):
    root = root.resolve(strict=True)
    for tool in ("scripts/sakura_check.py", "skills/sakura-dev/scripts/gate.py",
                 "skills/sakura-dev/scripts/project_check.py", "skills/sakura-build/scripts/verify.py",
                 "skills/sakura-audit/scripts/assess.py"):
        ensure(tool in FILES, f"Missing core command: {tool}")
    if strict:
        dirs = {str(p) for name in FILES for p in Path(name).parents}
        for current, folders, names in os.walk(root, onerror=fail_walk):
            for item in folders + names:
                path = Path(current) / item
                name = path.relative_to(root).as_posix()
                ensure(not path.is_symlink() and name in (dirs if item in folders else FILES),
                       f"Unexpected distribution path: {name}")
    content = {}
    for name in sorted(FILES):
        p = root / name
        ensure(p.is_file() and p.resolve() == p and p.stat().st_size < 4_000_000,
               f"Missing, linked or invalid file: {name}")
        text = p.read_text(encoding="utf-8")
        ensure(text.strip(), f"Empty file: {name}")
        ensure(not SECRET.search(text), f"Potential secret in {name}")
        if name.endswith(".py"):
            compile(text, name, "exec")
        content[name] = text
    manifest = json.loads(content[".codex-plugin/plugin.json"])
    ensure(manifest["name"] == "sakura-dev" and manifest["skills"] == "./skills/", "Wrong plugin identity")
    match = re.fullmatch(r"(\d+\.\d+\.\d+)\+local\.\d{8}", manifest["version"])
    ensure(match, "Invalid plugin version")
    version = match[1]
    for name, pattern in {
        "README.md": r"^# Sakura Dev (\S+)\s*$",
        "CHANGELOG.md": r"^## \[([^\]]+)\]",
        "docs/DEVELOPMENT_REPORT.md": r"^# Sakura Dev (\S+)\s*$",
        "knowledge/OPERATING_MODEL.md": r"^# Sakura Dev (\S+)\s*$",
    }.items():
        key = re.search(pattern, content[name], re.M)
        ensure(key and key[1] == version, f"Wrong current version: {name}")
    market = json.loads(content["examples/marketplace.json"])
    ensure(market["name"] == "sakura-local" and len(market["plugins"]) == 1, "Unexpected marketplace")
    entry = market["plugins"][0]
    ensure(entry["name"] == "sakura-dev" and entry["source"] == {"source": "local", "path": "./plugins/sakura-dev"},
           "Unexpected installation source")
    for stage in STAGES:
        folder = f"skills/sakura-{stage}"
        text = content[folder + "/SKILL.md"]
        header = re.match(r"\A---\nname: ([a-z-]+)\ndescription: ([^\n]+)\n---\n", text)
        ensure(header and header[1] == "sakura-" + stage and 10 <= len(header[2].strip()) <= 1024
               and ": " not in header[2], f"Invalid frontmatter: {folder}")
        body = re.sub(r"<!--.*?-->", "", text[header.end():], flags=re.S)
        body = re.sub(r"(?m)^#.*$", "", body)
        ensure(body.strip(), f"Missing skill body: {folder}")
    for name, text in content.items():
        if not name.endswith(".md") or not name.startswith(("skills/", "knowledge/")):
            continue
        folder = Path(name).parent
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("https://", "#")):
                continue
            rel = (root / folder / link.split("#", 1)[0]).resolve().relative_to(root).as_posix()
            ensure(rel in FILES, f"Unresolved reference: {folder}/{link}")
    return version, manifest_hash(root)


def smoke(root):
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, HOME=tmp, XDG_CONFIG_HOME=tmp, PYTHONDONTWRITEBYTECODE="1")
        def invoke(script, *args):
            result = subprocess.run([sys.executable, "-B", root / script, *args],
                                    cwd=tmp, capture_output=True, text=True, env=env, timeout=20)
            ensure(result.returncode == 0, f"Cannot run {script}: {result.stderr[:250]}")
            return result.stdout

        subprocess.run(["git", "init", "-q", tmp], env=env, check=True)
        info = json.loads(invoke("scripts/sakura_check.py", ".", "--json"))
        ensure(info.get("behavior_checked") is False, "Invalid inspection result")
        package = json.loads(invoke("scripts/sakura_check.py", str(root), "--package-only", "--json"))
        ensure(len(package["package"]["effective"]) == len(STAGES), "Incomplete plugin discovery")
        status = json.loads(invoke("skills/sakura-dev/scripts/gate.py", "status"))
        ensure(status["state"] == "unmanaged", "Unexpected initial state")
        for tool in ("sakura-build/scripts/verify.py", "sakura-audit/scripts/assess.py"):
            ensure("usage:" in invoke("skills/" + tool, "--help"), f"Invalid entry: {tool}")


def fail_walk(error):
    raise error


def build(source, target):
    source = source.resolve(strict=True)
    ensure(not target.is_symlink() and not target.exists(), "Output already exists")
    target = target.resolve()
    ensure(not target.is_relative_to(source), "Choose an output directory outside the source tree")
    expected = verify(source, strict=False)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp) / "tree"
        for name in sorted(FILES):
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, dest, follow_symlinks=False)
            ensure(not dest.is_symlink(), f"Linked file: {name}")
            dest.chmod(0o755 if name.endswith(".sh") else 0o644)
        ensure(verify(stage) == expected, "Source changed during build")
        smoke(stage)
        ensure(verify(stage) == expected, "Smoke test modified distribution")
        ensure(not target.exists() and not target.is_symlink(), "Output appeared during build")
        stage.rename(target)
    return expected


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("action", choices=("source", "verify", "build"))
    cli.add_argument("root", type=Path)
    cli.add_argument("target", type=Path, nargs="?")
    args = cli.parse_args()
    ensure((args.action == "build") == bool(args.target), "Only build requires a destination")
    result = build(args.root, args.target) if args.target else verify(args.root, args.action == "verify")
    print(f"PASS {args.action} | {len(STAGES)} entries | {len(FILES)} files | {result[0]} | sha256 {result[1]}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, IndexError, TypeError, SyntaxError, OSError, subprocess.SubprocessError) as exc:
        print(f"Verification failed: {exc}", file=sys.stderr)
        sys.exit(1)

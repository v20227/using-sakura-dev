import json
import re

from skill_sources import SKILL_IDS, STAGES, read_rel, skill_candidates, skill_sources


def skill_errors(name, text, codex):
    header = re.match(r"\A---\n(.*?)\n---(?:\n|\Z)", text, re.S)
    if not header:
        return ["header"]
    fields = {}
    for line in header[1].splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip("\"'")
    errors = []
    if codex and fields.get("name") != name:
        errors.append("name")
    if not fields.get("description", "").strip():
        errors.append("description")
    if fields.get("opencode/autoinvoke") == "false" and not codex:
        errors.append("opencode/autoinvoke")
    body = re.sub(r"<!--.*?-->", "", text[header.end():], flags=re.S)
    if not re.search(r"^(?!\s*#).*\w", body, re.M):
        errors.append("body")
    return errors


def references(path, text, boundary, seen, broken):
    links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text)
    links += re.findall(r"\x60((?:scripts/|references/|\.\./\.\./)[\w./-]+\.(?:py|md))\x60", text)
    for link in set(links):
        if link.startswith(("https://", "http://")):
            continue
        target = (path.parent / link).resolve()
        if not target.is_relative_to(boundary):
            broken.add(link)
            continue
        rel = target.relative_to(boundary).as_posix()
        seen.add(rel)
        if not read_rel(boundary, rel)[0].strip():
            broken.add(rel)


def inspect_entries(runtime, entries, findings):
    missing = [stage for stage in STAGES if "sakura-" + stage not in entries]
    seen, broken, invalid = set(), set(), {}
    for name, (path, boundary, label) in sorted(entries.items()):
        text, error = read_rel(boundary, path)
        if error or (runtime == "codex" and path.resolve() != path):
            invalid[name] = ["path"]
            continue
        errors = skill_errors(name, text, runtime == "codex")
        if errors:
            invalid[name] = errors
        references(path, text, boundary, seen, broken)
    if missing:
        findings.append(f"{runtime} 缺少入口 " + "、".join(missing))
    if invalid:
        findings.append(f"{runtime} 入口不完整 " + "、".join(f"{k} ({', '.join(v)})" for k, v in invalid.items()))
    if broken:
        findings.append(f"{runtime} 引用缺失或越界 " + "、".join(sorted(broken)))
    return dict(profile=runtime, runtime=[runtime], missing=missing, invalid=invalid, broken=sorted(broken),
                references=len(seen), sources=list(dict.fromkeys(v[2] for v in entries.values())),
                effective={k: v[2] for k, v in sorted(entries.items())}, remote_tag_checked=False)


def check_metadata(root, version, findings):
    readme = read_rel(root, "README.md")[0]
    local = not version.startswith(("0.200.", "3."))
    pattern = r"^# Sakura Dev (\S+)\s*$" if local else r"当前版本\s*[：:]\s*[*\x60 ]*([\d.]+)"
    heading = re.search(pattern, readme, re.M)
    if not heading or heading[1] != version:
        findings.append("README 当前版本字段缺失或与本地插件不符。")
    try:
        market = json.loads(read_rel(root, "examples/marketplace.json")[0])
        sources = [entry["source"] for entry in market["plugins"] if entry["name"] == "sakura-dev"]
        if local:
            if sources != [{"source": "local", "path": "./plugins/sakura-dev"}]:
                findings.append("安装示例的来源与本地插件目录不一致。")
        elif [item.get("ref") for item in sources] != ["v" + version]:
            findings.append("安装示例里的版本标记与插件版本不一致。")
    except (AttributeError, ValueError, TypeError, KeyError):
        findings.append("本地安装示例缺失或不可读。")


def inspect_local(root, findings, required):
    manifest = root / ".codex-plugin/plugin.json"
    text, error = read_rel(root, manifest)
    try:
        meta = json.loads(text) if text else {}
        if not isinstance(meta, dict):
            raise ValueError
    except ValueError:
        meta, error = {}, "invalid"
    skills = root / "skills"
    local = {name: (skills / name / "SKILL.md", root, "repo: skills/") for name in SKILL_IDS
             if (skills / name / "SKILL.md").is_file()}
    local_target = local and (manifest.exists() or (root / "scripts/sakura_check.py").is_file())
    if not required and meta.get("name") != "sakura-dev" and not local_target:
        if error or (manifest.exists() and not text):
            findings.append("插件清单无法读取。")
        return None
    build = meta.get("version")
    version = build.split("+")[0] if isinstance(build, str) else ""
    if (error or manifest.resolve() != manifest or meta.get("name") != "sakura-dev"
            or not re.fullmatch(r"\d+\.\d+\.\d+", version) or meta.get("skills") != "./skills/"):
        findings.append("当前目录中缺少有效的 Sakura Dev 插件清单或技能路径。")
    package = inspect_entries("codex", local, findings)
    package.update(version=version or None, build=build)
    if skills.is_dir() and skills.resolve() == skills:
        extra = sorted(path.parent.name for path in skills.glob("*/SKILL.md") if path.parent.name not in SKILL_IDS)
        if extra:
            findings.append("当前插件存在额外入口 " + "、".join(extra))
            package["extra"] = extra
    if version:
        check_metadata(root, version, findings)
    commands = [] if version.startswith("0.200.") else ["scripts/sakura_check.py"]
    if not version.startswith(("0.200.", "3.")):
        commands += ["skills/sakura-dev/scripts/project_check.py", "skills/sakura-dev/scripts/gate.py"]
    if not version.startswith(("0.", "3.")):
        commands.extend(f"skills/sakura-dev/scripts/{name}.py" for name in (
            "gate_evidence", "gate_store", "ledger_check", "package_check", "skill_sources"))
        commands += ["skills/sakura-build/scripts/measure.py", "skills/sakura-build/scripts/verify.py",
                     "skills/sakura-audit/scripts/assess.py"]
    for entry in commands:
        if (root / entry).resolve() != root / entry or not read_rel(root, entry)[0].strip():
            findings.append(f"缺少可用的核心命令 {entry}")
            if entry not in package["broken"]:
                package["broken"].append(entry)
    return package


def inspect_packages(root, findings, package_only):
    package = inspect_local(root, findings, package_only)
    if package_only:
        return {"package": package}
    sources, remote, missing = skill_sources(root, findings)
    entries = {}
    for label, folder, boundary in sources:
        for name, path in skill_candidates(folder):
            entries[name] = (path, boundary, label)
    opencode = inspect_entries("opencode", entries, findings) if entries else None
    discovery = dict(opencode=opencode, missing_sources=missing, remote_skill_sources=remote)
    active = package if package is not None else opencode
    if active is not None:
        active.update(missing_sources=missing, remote_skill_sources=remote)
    return dict(package=active, discovery=discovery)

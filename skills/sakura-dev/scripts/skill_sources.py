import json
import os
import re
from pathlib import Path

STAGES = ("dev", "scope", "build", "fix", "audit", "delegate", "release")
SKILL_IDS = tuple("sakura-" + stage for stage in STAGES)
QUOTED = r'"(?:[^"\\]|\\.)*"'


def read_rel(base, rel):
    path = base / rel
    try:
        if not path.resolve().is_relative_to(base):
            return "", f"File outside project: {rel}"
        if not path.exists():
            return "", ""
        if not path.is_file() or path.stat().st_size > 4_000_000:
            return "", f"Cannot check file: {rel}"
        return path.read_text(encoding="utf-8-sig"), ""
    except (OSError, ValueError, RuntimeError) as exc:
        return "", str(exc)


def parse_jsonc(text):
    def keep_strings(match):
        return match[0] if match[0].startswith('"') else " "

    cleaned = re.sub(QUOTED + r"|//[^\n]*|/\*.*?\*/", keep_strings, text, flags=re.S)
    return json.loads(re.sub(QUOTED + r"|,(?=\s*[}\]])", keep_strings, cleaned))


def config_skill_entries(root, findings):
    for rel in ("opencode.json", "opencode.jsonc", ".opencode/opencode.json", ".opencode/opencode.jsonc"):
        text, error = read_rel(root, rel)
        if error:
            findings.append(f"OpenCode 配置无法读取（{rel}）：{error}")
        if not text.strip():
            continue
        try:
            obj = parse_jsonc(text)
        except ValueError as exc:
            findings.append(f"OpenCode 配置无法解析（{rel}）：{exc}")
            continue
        if not isinstance(obj, dict) or "skills" not in obj:
            continue
        values = obj["skills"]
        if isinstance(values, dict):
            values = values.get("paths", []) + values.get("urls", []) if all(
                isinstance(values.get(k, []), list) for k in ("paths", "urls")) else None
        if not isinstance(values, list):
            findings.append(f"OpenCode 配置的 skills 字段格式不符（{rel}）。")
            continue
        for value in values:
            if isinstance(value, str) and value.strip():
                yield value


def skill_sources(root, findings):
    home = Path.home()
    config = Path(os.environ.get("XDG_CONFIG_HOME") or home / ".config").expanduser() / "opencode"
    default = [
        ("compat-global: ~/.claude/skills", home / ".claude/skills", home / ".claude"),
        ("compat-global: ~/.agents/skills", home / ".agents/skills", home / ".agents"),
        ("global: ~/.config/opencode/skills", config / "skills", config),
        ("compat-project: .claude/skills", root / ".claude/skills", root),
        ("compat-project: .agents/skills", root / ".agents/skills", root),
        ("project: .opencode/skills", root / ".opencode/skills", root),
    ]
    remote, missing = 0, []
    for entry in config_skill_entries(root, findings):
        if entry.startswith(("http://", "https://")):
            remote += 1
            continue
        path = root / Path(entry).expanduser()
        if not path.is_dir():
            missing.append(entry)
            findings.append(f"OpenCode 配置引用的技能源目录不存在：{entry}")
            continue
        boundary = root if path.resolve().is_relative_to(root) else path.parent
        default.append((f"config: {entry}", path, boundary))
    sources = [(label, folder.resolve(), boundary.resolve())
               for label, folder, boundary in default if folder.is_dir()]
    return sources, remote, missing


def skill_candidates(folder):
    for name in SKILL_IDS:
        for path in (folder / name / "SKILL.md", folder / (name + ".md")):
            if path.is_file():
                yield name, path
                break

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from release import FILES, STAGES, build, verify

ROOT = Path(__file__).resolve().parents[1]


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.src = self.tmp / "source with space"
        self.target = self.tmp / "distribution"
        self.version, self.digest = build(ROOT, self.src)

    def test_roundtrip(self):
        self.assertEqual(build(self.src, self.target), (self.version, self.digest))
        self.assertEqual(verify(self.target), (self.version, self.digest))

    def test_each_stage_required(self):
        for name in STAGES:
            with self.subTest(name=name):
                p = self.src / "skills" / ("sakura-" + name) / "SKILL.md"
                text = p.read_bytes()
                p.unlink()
                with self.assertRaisesRegex(ValueError, "Missing"):
                    build(self.src, self.target)
                p.write_bytes(text)

    def test_missing_reference(self):
        (self.src / "skills/sakura-audit/references/security-checklist.md").unlink()
        with self.assertRaisesRegex(ValueError, "security-checklist"):
            verify(self.src)

    def test_invalid_reference(self):
        p = self.src / "skills/sakura-dev/SKILL.md"
        p.write_text(p.read_text() + "\n[Missing](references/unlisted.md)\n")
        with self.assertRaisesRegex(ValueError, "Unresolved reference"):
            verify(self.src)

    def test_extra_files_only_in_source(self):
        for name in ("docs/local-memo.md", ".sakura/STATE.md", "WORK.md", ".DS_Store", "evals/draft.md", ".env"):
            p = self.src / name
            p.parent.mkdir(exist_ok=True)
            p.write_text("private synthetic fixture")
        with self.assertRaisesRegex(ValueError, "Unexpected"):
            verify(self.src)
        build(self.src, self.target)
        self.assertEqual({p.relative_to(self.target).as_posix() for p in self.target.rglob("*") if p.is_file()}, FILES)
        self.assertTrue((self.src / "WORK.md").exists())

    def test_version_field(self):
        p = self.src / "README.md"
        p.write_text(p.read_text().replace(self.version, "9.999.99", 1) + "\n" + self.version)
        with self.assertRaisesRegex(ValueError, "Wrong current version"):
            verify(self.src)

    def test_future_version(self):
        next_version = str(int(self.version.split(".")[0]) + 1) + ".000.00"
        for name in (".codex-plugin/plugin.json", "README.md", "CHANGELOG.md", "docs/DEVELOPMENT_REPORT.md",
                     "knowledge/OPERATING_MODEL.md"):
            p = self.src / name
            p.write_text(p.read_text().replace(self.version, next_version, 1))
        self.assertEqual(build(self.src, self.target)[0], next_version)

    def test_no_overwrite(self):
        build(self.src, self.target)
        with self.assertRaisesRegex(ValueError, "already exists"):
            build(self.src, self.target)
        self.assertEqual(verify(self.target)[1], self.digest)

    def test_secret_in_test_itself(self):
        p = self.src / "scripts/test_release.py"
        p.write_text(p.read_text() + "\n# " + "ghp_" + "x" * 24)
        with self.assertRaisesRegex(ValueError, "Potential secret"):
            verify(self.src)

    def test_wrong_source(self):
        p = self.src / "examples/marketplace.json"
        obj = json.loads(p.read_text())
        obj["plugins"][0]["source"]["path"] = "./unlisted"
        p.write_text(json.dumps(obj))
        with self.assertRaisesRegex(ValueError, "installation source"):
            verify(self.src)

    def test_malformed_manifest(self):
        (self.src / ".codex-plugin/plugin.json").write_text("{")
        with self.assertRaises(json.JSONDecodeError):
            verify(self.src)

    def test_broken_header(self):
        p = self.src / "skills/sakura-dev/SKILL.md"
        p.write_text(p.read_text().replace("name: sakura-dev", "name: other"))
        with self.assertRaisesRegex(ValueError, "frontmatter"):
            verify(self.src)

    def test_empty_skill_body(self):
        page = self.src / "skills/sakura-fix/SKILL.md"
        page.write_text(page.read_text().split("\n---\n", 1)[0] + "\n---\n# Fix\n<!-- empty -->\n")
        with self.assertRaisesRegex(ValueError, "Missing skill body"):
            build(self.src, self.target)

    def test_missing_entry_even_if_removed_from_list(self):
        from unittest.mock import patch
        with patch("release.FILES", FILES - {"scripts/sakura_check.py"}):
            with self.assertRaisesRegex(ValueError, "Missing core command: scripts/sakura_check.py"):
                build(self.src, self.target)
        self.assertFalse(self.target.exists())

    def test_broken_entry_in_package(self):
        (self.src / "scripts/sakura_check.py").write_text("raise SystemExit(2)")
        with self.assertRaisesRegex(ValueError, "Cannot run"):
            build(self.src, self.target)
        self.assertFalse(self.target.exists())

    def test_symlink(self):
        p = self.src / "README.md"
        p.rename(self.tmp / "readme")
        p.symlink_to(self.tmp / "readme")
        with self.assertRaisesRegex(ValueError, "linked"):
            build(self.src, self.target)
        self.assertFalse(self.target.exists())


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ROOT = Path(sys.argv.pop(1)).resolve()
    unittest.main(verbosity=2)

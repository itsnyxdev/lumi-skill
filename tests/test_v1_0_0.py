"""Unit and integration tests for Lumi Skill v1.0.0 (Distribution & Release Packaging)."""

from __future__ import annotations

import sys
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_skill  # noqa: E402


class TestV100DistributionAndRelease(unittest.TestCase):
    """Verify v1.0.0 distribution docs, SKILL.md version, and release workflow."""

    def test_skill_md_version_is_1_0_0(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        meta = validate_skill.parse_frontmatter(text)
        self.assertEqual(meta["metadata"]["version"], "1.3.0-beta.2")

    def test_all_readmes_document_npx_skills_and_v1_0_0(self) -> None:
        for readme_name in ("README.md", "README.fa.md", "README.ar.md"):
            content = (ROOT / readme_name).read_text(encoding="utf-8")
            self.assertIn(
                "npx skills add itsnyxdev/lumi-skill",
                content,
                f"{readme_name} must document npx skills add itsnyxdev/lumi-skill",
            )
            self.assertIn(
                "version-v1.3.0--beta.2-",
                content,
                f"{readme_name} must display v1.3.0-beta.2",
            )

    def test_release_workflow_configuration(self) -> None:
        workflow_path = ROOT / ".github" / "workflows" / "release.yml"
        self.assertTrue(workflow_path.is_file(), "Missing .github/workflows/release.yml")
        raw = workflow_path.read_text(encoding="utf-8")
        self.assertIn("release:", raw)
        self.assertIn("types: [published]", raw)
        self.assertIn("scripts/package_skill.py", raw)
        self.assertIn("lumi-skill.skill", raw)

    def test_skill_archive_excludes_dev_directories(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            skill_path = Path(tmpdir) / "lumi-skill.skill"
            subprocess.run(
                [sys.executable, "scripts/package_skill.py", str(skill_path)],
                cwd=ROOT,
                check=True,
            )
            install = Path(tmpdir) / "install"
            with zipfile.ZipFile(skill_path, "r") as archive:
                names = archive.namelist()
                self.assertIn("templates/sketch/fonts.css", names)
                archive.extractall(install)
            subprocess.run(
                [sys.executable, str(install / "scripts/validate_skill.py"), "--package"],
                check=True,
            )
            for name in names:
                self.assertNotRegex(name, r"(?:sample|style-guide|/design/|\.(?:woff2?|ttf|pdf)$)")
            self.assertIn("SKILL.md", names)
            self.assertIn("commands/help.md", names)
            self.assertIn("LICENSE", names)
            forbidden_prefixes = (".git/", ".agents/", ".claude/", "tests/")
            for name in names:
                self.assertFalse(
                    name.startswith(forbidden_prefixes) or name.rstrip("/") in {".git", ".agents", ".claude", "tests"},
                    f"Excluded path leaked into archive: {name}",
                )


if __name__ == "__main__":
    unittest.main()

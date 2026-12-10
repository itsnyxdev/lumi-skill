"""Unit and integration tests for Lumi Skill v1.0.0 (Distribution & Release Packaging)."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


class TestV100DistributionAndRelease(unittest.TestCase):
    """Verify v1.0.0 distribution docs, SKILL.md version, and release workflow."""

    def test_skill_md_version_is_1_0_0(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        end = text.find("\n---\n", 4)
        self.assertNotEqual(end, -1)
        meta = yaml.safe_load(text[4:end])
        self.assertEqual(meta["metadata"]["version"], "1.0.0")

    def test_all_readmes_document_npx_skills_and_v1_0_0(self) -> None:
        for readme_name in ("README.md", "README.fa.md", "README.ar.md"):
            content = (ROOT / readme_name).read_text(encoding="utf-8")
            self.assertIn(
                "npx skills add itsnyxdev/lumi-skill",
                content,
                f"{readme_name} must document npx skills add itsnyxdev/lumi-skill",
            )
            self.assertIn(
                "v1.0.0",
                content,
                f"{readme_name} must reference v1.0.0",
            )

    def test_release_workflow_configuration(self) -> None:
        workflow_path = ROOT / ".github" / "workflows" / "release.yml"
        self.assertTrue(workflow_path.is_file(), "Missing .github/workflows/release.yml")
        raw = workflow_path.read_text(encoding="utf-8")
        data = yaml.safe_load(raw)
        # PyYAML parses unquoted `on:` as boolean True
        triggers = data.get("on") or data.get(True)
        self.assertIsInstance(triggers, dict)
        self.assertEqual(triggers["release"]["types"], ["published"])
        self.assertIn("lumi-skill.zip", raw)
        self.assertIn("lumi-skill.skill", raw)
        for excluded in (".specify", ".agents", "specs", "tests"):
            self.assertIn(excluded, raw)

    @unittest.skipUnless(shutil.which("zip"), "zip CLI not installed")
    def test_skill_archive_excludes_dev_directories(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            zip_path = Path(tmpdir) / "lumi-skill.zip"
            skill_path = Path(tmpdir) / "lumi-skill.skill"
            subprocess.run(
                [
                    "zip",
                    "-r",
                    "-q",
                    str(zip_path),
                    ".",
                    "-x",
                    ".git/*",
                    ".git",
                    ".specify/*",
                    ".specify",
                    ".agents/*",
                    ".agents",
                    "specs/*",
                    "specs",
                    "tests/*",
                    "tests",
                ],
                cwd=ROOT,
                check=True,
            )
            zip_path.rename(skill_path)
            self.assertTrue(skill_path.is_file())
            with zipfile.ZipFile(skill_path, "r") as zf:
                names = zf.namelist()
            self.assertIn("SKILL.md", names)
            self.assertIn("commands/help.md", names)
            self.assertIn("LICENSE", names)
            forbidden_prefixes = (".git/", ".specify/", ".agents/", "specs/", "tests/")
            for name in names:
                self.assertFalse(
                    name.startswith(forbidden_prefixes) or name.rstrip("/") in {".git", ".specify", ".agents", "specs", "tests"},
                    f"Excluded path leaked into archive: {name}",
                )


if __name__ == "__main__":
    unittest.main()

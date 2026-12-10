"""Unit and integration tests for Lumi Skill v0.1.0 (Core Infrastructure)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import extract_source  # noqa: E402
import generate_report  # noqa: E402
import validate_skill  # noqa: E402


class TestSkillArchitecture(unittest.TestCase):
    def test_repo_root_skill_validates(self) -> None:
        errors = validate_skill.validate_repo(ROOT)
        self.assertEqual(errors, [])

    def test_antigravity_symlink_resolves_to_root(self) -> None:
        agy_skill = ROOT / ".agents" / "skills" / "lumi" / "SKILL.md"
        self.assertTrue(agy_skill.exists())
        self.assertEqual(agy_skill.resolve(), (ROOT / "SKILL.md").resolve())


class TestSourceExtraction(unittest.TestCase):
    def test_markdown_extraction_splits_headings(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md = Path(tmp) / "notes.md"
            md.write_text("# Intro\nHello\n## Details\nWorld\n", encoding="utf-8")
            result = extract_source.extract_source(md)
            self.assertEqual(result["status_summary"], {"EXTRACTED": 2})
            self.assertEqual(result["segments"][0]["title"], "Intro")
            self.assertEqual(result["segments"][1]["title"], "Details")
            self.assertEqual(result["limitations"], [])

    def test_html_extraction_strips_scripts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            html = Path(tmp) / "page.html"
            html.write_text(
                "<html><head><script>bad()</script></head><body><h1>Title</h1><p>Body</p></body></html>",
                encoding="utf-8",
            )
            result = extract_source.extract_source(html)
            self.assertEqual(result["status_summary"], {"EXTRACTED": 1})
            text = result["segments"][0]["text"]
            self.assertIn("Title", text)
            self.assertIn("Body", text)
            self.assertNotIn("bad()", text)

    def test_binary_file_marked_unreadable(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bin_file = Path(tmp) / "bad.txt"
            bin_file.write_bytes(b"\x00\x01\x02\x03")
            result = extract_source.extract_source(bin_file)
            self.assertEqual(result["status_summary"], {"UNREADABLE": 1})
            self.assertTrue(result["limitations"])

    def test_missing_file_marked_unreadable(self) -> None:
        result = extract_source.extract_source(Path("/nonexistent/lumi-missing.md"))
        self.assertEqual(result["status_summary"], {"UNREADABLE": 1})
        self.assertIn("not found", result["limitations"][0].lower())

    def test_report_generation_includes_required_sections(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md = Path(tmp) / "sample.md"
            md.write_text("# Topic\nContent.\n", encoding="utf-8")
            data = extract_source.extract_source(md)
            report = generate_report.render_report(data, "Test audit", ["generation-report.md"])
            for heading in (
                "## 1. Task Overview",
                "## 5. Extraction Status",
                "## 9. Source-Grounding Classification",
                "## 12. Known Limitations",
                "## 15. Generated Output Files",
            ):
                self.assertIn(heading, report)

    def test_cli_check_capabilities_outputs_json(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "extract_source.py"), "--check-capabilities"],
            capture_output=True,
            text=True,
            check=True,
        )
        parsed = json.loads(proc.stdout)
        self.assertTrue(parsed["capabilities"]["md"])
        self.assertTrue(parsed["capabilities"]["txt"])


if __name__ == "__main__":
    unittest.main()

"""Unit and integration tests for Lumi Skill v1.3.0 (Templates, Palettes & M3 Expressive Widgets)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import export_document  # noqa: E402
import lumi_config  # noqa: E402
import validate_skill  # noqa: E402
import validate_widget  # noqa: E402


class TestTemplateConfigAndExporter(unittest.TestCase):
    def test_config_template_and_palette_defaults_and_validation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            g_path = Path(tmp) / "global.json"
            p_path = Path(tmp) / "project.json"
            resolved = lumi_config.resolve_config(g_path, p_path)
            self.assertEqual(resolved["values"]["default_template"], "breeze")
            self.assertEqual(resolved["values"]["default_palette"], "signature")

            updated = lumi_config.set_config("default_template", "margin", global_path=g_path, project_path=p_path)
            self.assertEqual(updated["values"]["default_template"], "margin")
            updated = lumi_config.set_config("default_palette", "matcha", global_path=g_path, project_path=p_path)
            self.assertEqual(updated["values"]["default_palette"], "matcha")

            with self.assertRaises(ValueError):
                lumi_config.set_config("default_template", "nonexistent", global_path=g_path, project_path=p_path)
            with self.assertRaises(ValueError):
                lumi_config.set_config("default_palette", "neon-pink", global_path=g_path, project_path=p_path)

    def test_list_templates_cli(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "export_document.py"), "--list-templates"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertEqual(data["templates"], ["breeze", "folio", "spark", "chalk", "sketch", "margin"])
        self.assertEqual(data["default_template"], "breeze")
        self.assertEqual(data["shared_palettes"], ["sky", "matcha", "latte", "berry", "coral"])
        self.assertEqual(data["locked_palettes"]["chalk"], "graphite")

    def test_render_all_templates_rtl_ltr_and_chalk_lock(self) -> None:
        md = (
            "## Topic One\n\n"
            "Key ==concept== [Source: p.14].\n\n"
            "> [!NOTE] Definition\n> Sample note.\n\n"
            "> [!WARNING] Pitfall\n> Watch overflow.\n\n"
            "- [x] Done task\n- [ ] Pending task\n\n"
            ":::answer-sm\n\n"
            "---pagebreak---\n\n"
            "## Summary\n\nWrap up.\n"
        )
        for tpl in export_document.TEMPLATES:
            html_rtl = export_document.render_html(md, title="عنوان", rtl=True, lang="fa", template=tpl, palette="signature")
            html_ltr = export_document.render_html(md, title="Title", rtl=False, lang="en", template=tpl, palette="matcha")
            self.assertIn(f'data-template="{tpl}"', html_rtl)
            self.assertIn('dir="rtl"', html_rtl)
            self.assertIn('dir="ltr"', html_ltr)
            self.assertIn("callout-note", html_rtl)
            self.assertIn("callout-warning", html_rtl)
            self.assertIn("task-list", html_rtl)
            self.assertIn("answer-box-sm", html_rtl)
            self.assertIn("page-break", html_rtl)
            self.assertIn("source-tag", html_rtl)
            self.assertIn("<mark>concept</mark>", html_ltr)

            sig = export_document.SIGNATURE_PALETTES[tpl]
            self.assertIn(f'data-palette="{sig}"', html_rtl)
            if tpl == "chalk":
                self.assertIn('data-palette="graphite"', html_ltr)
            else:
                self.assertIn('data-palette="matcha"', html_ltr)
            if tpl == "margin":
                self.assertIn("cornell-grid", html_ltr)
                self.assertIn("cornell-row", html_ltr)
                self.assertIn("cornell-summary", html_ltr)

    def test_backward_compatible_export_defaults(self) -> None:
        html_out = export_document.render_html("# Hello\n\nWorld", title="Test")
        self.assertIn('data-template="breeze"', html_out)
        self.assertIn('data-palette="glacier"', html_out)


class TestWidgetValidator(unittest.TestCase):
    def test_sample_m3_expressive_widget_passes(self) -> None:
        sample = ROOT / "templates" / "samples" / "widget-m3-expressive-fa.html"
        self.assertTrue(sample.is_file())
        self.assertEqual(validate_widget.validate_widget_file(sample, require_rtl=True), [])

    def test_validator_rejects_external_cdn_static_and_missing_attrs(self) -> None:
        bad_html = """<!DOCTYPE html>
<html>
<head>
  <link rel="stylesheet" href="https://cdn.example.com/app.css">
  <script src="https://cdn.example.com/lib.js"></script>
  <style>
    @import url("https://fonts.googleapis.com/css2?family=Inter");
    body { color: #111; }
  </style>
</head>
<body><p>Static page</p></body>
</html>"""
        errors = validate_widget.validate_widget_html(bad_html, require_rtl=True)
        joined = "\n".join(errors)
        self.assertIn("viewport", joined)
        self.assertIn("dir=\"rtl\"", joined)
        self.assertIn("lang", joined)
        self.assertIn("External dependency", joined)
        self.assertIn("@import", joined)
        self.assertIn("interactive control", joined)
        self.assertIn("--md-sys-color-", joined)
        self.assertIn("prefers-reduced-motion", joined)


class TestV130RepoIntegrity(unittest.TestCase):
    def test_samples_commands_wrappers_and_skill_validation(self) -> None:
        templates_dir = ROOT / "templates"
        for tpl in export_document.TEMPLATES:
            tpl_dir = templates_dir / tpl
            for filename in ("DESIGN.md", "template.css", "sample.html", "style-guide.html"):
                self.assertTrue((tpl_dir / filename).is_file(), f"Missing templates/{tpl}/{filename}")

        commands = {p.stem for p in (ROOT / "commands").glob("*.md")}
        self.assertEqual(len(commands), 20)
        self.assertIn("widget", commands)

        wrappers = [p.name for p in (ROOT / ".agents" / "skills").iterdir() if p.is_dir() and p.name.startswith("lumi-")]
        self.assertEqual(len(wrappers), 7)
        self.assertIn("lumi-widget", wrappers)

        claude_cmds = list((ROOT / ".claude" / "commands").glob("lumi-*.md"))
        self.assertEqual(len(claude_cmds), 20)

        self.assertEqual(validate_skill.validate_repo(ROOT), [])


if __name__ == "__main__":
    unittest.main()

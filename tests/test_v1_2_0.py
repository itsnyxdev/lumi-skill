"""Unit and integration tests for Lumi Skill v1.2.0 (Config, OCR/Export Choice & Hybrid Discovery)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import lumi_config  # noqa: E402
import validate_skill  # noqa: E402


class TestLumiConfig(unittest.TestCase):
    def test_defaults_and_agent_vision_ocr_default(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            g_path = Path(tmp) / "global.json"
            p_path = Path(tmp) / "project.json"
            resolved = lumi_config.resolve_config(g_path, p_path)
            self.assertEqual(resolved["values"]["ocr_mode"], "agent_vision")
            self.assertEqual(resolved["values"]["export_mode"], "ask")
            self.assertTrue(resolved["values"]["bilingual_terms"])
            self.assertEqual(resolved["values"]["translation_target_lang"], "fa")
            self.assertEqual(resolved["values"]["default_export_format"], "md")
            self.assertEqual(resolved["values"]["generation_report"], "substantial")
            self.assertTrue(all(src == "default" for src in resolved["sources"].values()))

    def test_precedence_project_over_global_over_default(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            g_path = Path(tmp) / "global.json"
            p_path = Path(tmp) / "project.json"
            lumi_config.set_config("translation_target_lang", "ar", scope="global", global_path=g_path, project_path=p_path)
            lumi_config.set_config("ocr_mode", "external", scope="global", global_path=g_path, project_path=p_path)
            lumi_config.set_config("ocr_mode", "internal", scope="project", global_path=g_path, project_path=p_path)
            resolved = lumi_config.resolve_config(g_path, p_path)
            self.assertEqual(resolved["values"]["translation_target_lang"], "ar")
            self.assertEqual(resolved["sources"]["translation_target_lang"], "global")
            self.assertEqual(resolved["values"]["ocr_mode"], "internal")
            self.assertEqual(resolved["sources"]["ocr_mode"], "project")
            self.assertEqual(resolved["sources"]["export_mode"], "default")

    def test_cli_show_get_set_reset_and_boolean_coercion(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            g_path = Path(tmp) / "global" / "config.json"
            p_path = Path(tmp) / "project" / "config.json"
            script = str(ROOT / "scripts" / "lumi_config.py")
            common = ["--global-path", str(g_path), "--project-path", str(p_path)]

            proc_set = subprocess.run(
                [sys.executable, script, "set", "bilingual_terms", "no", "--scope", "project", *common],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("bilingual_terms = false", proc_set.stdout)

            proc_get = subprocess.run(
                [sys.executable, script, "get", "bilingual_terms", *common],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(proc_get.stdout.strip(), "false")

            proc_json = subprocess.run(
                [sys.executable, script, "show", "--json", *common],
                capture_output=True,
                text=True,
                check=True,
            )
            data = json.loads(proc_json.stdout)
            self.assertFalse(data["values"]["bilingual_terms"])
            self.assertEqual(data["sources"]["bilingual_terms"], "project")

            subprocess.run(
                [sys.executable, script, "reset", "bilingual_terms", "--scope", "project", *common],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertFalse(p_path.exists())

            proc_human = subprocess.run(
                [sys.executable, script, "show", *common],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("bilingual_terms = true  [default]", proc_human.stdout)

    def test_cli_reset_full_scope_and_errors(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            g_path = Path(tmp) / "global.json"
            p_path = Path(tmp) / "project.json"
            script = str(ROOT / "scripts" / "lumi_config.py")
            common = ["--global-path", str(g_path), "--project-path", str(p_path)]

            lumi_config.set_config("export_mode", "agent_choice", scope="global", global_path=g_path, project_path=p_path)
            subprocess.run([sys.executable, script, "reset", "--scope", "global", *common], check=True)
            self.assertFalse(g_path.exists())

            for bad_args in (
                ["get", "nonexistent_key"],
                ["set", "ocr_mode", "invalid_engine"],
                ["set", "bilingual_terms", "maybe"],
            ):
                proc = subprocess.run(
                    [sys.executable, script, *bad_args, *common],
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(proc.returncode, 1)
                self.assertIn("ERROR:", proc.stderr)

            p_path.write_text("{not valid json", encoding="utf-8")
            proc_bad_json = subprocess.run(
                [sys.executable, script, "show", *common],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc_bad_json.returncode, 1)
            self.assertIn("ERROR:", proc_bad_json.stderr)


class TestOcrAndExportPolicy(unittest.TestCase):
    def test_ocr_policy_defaults_to_agent_vision_and_blocks_implicit_internal(self) -> None:
        for rel in (
            "workflows/source-analysis.md",
            "commands/analyze.md",
            "references/document-formats.md",
        ):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("agent_vision", text, f"{rel} must specify agent_vision default")
            self.assertIn("internal", text, f"{rel} must explain explicit internal OCR opt-in")
            self.assertIn("explicitly", text.lower(), f"{rel} must require explicit request for internal OCR")

    def test_export_policy_documents_config_and_optional_renderers(self) -> None:
        for rel in (
            "workflows/content-generation.md",
            "commands/create.md",
            "workflows/translation.md",
            "commands/translate.md",
        ):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("lumi_config.py", text, f"{rel} must reference lumi_config.py")
            for renderer in ("Typst", "LaTeX", "Pandoc", "Playwright"):
                self.assertIn(renderer, text, f"{rel} must mention {renderer} as an optional renderer")


class TestHybridCommandDiscovery(unittest.TestCase):
    EXPECTED_WRAPPERS = (
        "lumi-analyze",
        "lumi-create",
        "lumi-learn",
        "lumi-quiz",
        "lumi-translate",
        "lumi-config",
    )

    def test_six_wrapper_skills_and_nineteen_claude_commands(self) -> None:
        skills_dir = ROOT / ".agents" / "skills"
        for name in self.EXPECTED_WRAPPERS:
            wrapper_md = skills_dir / name / "SKILL.md"
            self.assertTrue(wrapper_md.is_file(), f"Missing wrapper skill: {wrapper_md}")
            meta = validate_skill.parse_frontmatter(wrapper_md.read_text(encoding="utf-8"))
            self.assertEqual(meta["name"], name)
            self.assertEqual(validate_skill.validate_frontmatter(meta), [])

        command_stems = {p.stem for p in (ROOT / "commands").glob("*.md")}
        self.assertGreaterEqual(len(command_stems), 19)
        claude_dir = ROOT / ".claude" / "commands"
        for stem in command_stems:
            mapping = claude_dir / f"lumi-{stem}.md"
            self.assertTrue(mapping.is_file(), f"Missing Claude command: {mapping}")
            self.assertIn("$ARGUMENTS", mapping.read_text(encoding="utf-8"))

        self.assertEqual(validate_skill.validate_repo(ROOT), [])

    def test_validator_catches_invalid_wrapper_and_missing_claude_command(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "SKILL.md").write_text(
                "---\nname: lumi\ndescription: Test skill\n---\n# Lumi\n",
                encoding="utf-8",
            )
            (root / "commands").mkdir()
            (root / "commands" / "help.md").write_text("# Help\n", encoding="utf-8")

            bad_wrapper = root / ".agents" / "skills" / "lumi-help"
            bad_wrapper.mkdir(parents=True)
            (bad_wrapper / "SKILL.md").write_text(
                "---\nname: wrong-name\ndescription: Bad wrapper\n---\nSee [missing](../../../nope.md)\n",
                encoding="utf-8",
            )
            wrapper_errors = validate_skill.check_wrapper_skills(root)
            self.assertTrue(any("does not match directory name" in e for e in wrapper_errors))
            self.assertTrue(any("Broken link" in e for e in wrapper_errors))

            (root / ".claude" / "commands").mkdir(parents=True)
            claude_errors = validate_skill.check_claude_commands(root)
            self.assertTrue(any("lumi-help.md" in e for e in claude_errors))


if __name__ == "__main__":
    unittest.main()

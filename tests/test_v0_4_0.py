"""Unit and integration tests for Lumi Skill v0.4.0 (Active Learning, Flashcards & Visuals)."""

from __future__ import annotations

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import generate_anki  # noqa: E402
import validate_skill  # noqa: E402
import validate_svg  # noqa: E402


class TestV040SkillAndCommands(unittest.TestCase):
    def test_skill_validates_with_phase4_commands(self) -> None:
        self.assertEqual(validate_skill.validate_repo(ROOT), [])

    def test_help_advertises_phase4_commands(self) -> None:
        help_text = (ROOT / "commands" / "help.md").read_text(encoding="utf-8")
        for cmd in ("/lumi-cards", "/lumi-quiz", "/lumi-practice", "/lumi-map"):
            self.assertIn(cmd, help_text)


class TestAnkiExport(unittest.TestCase):
    def test_deduplication_and_tsv_export_with_rtl(self) -> None:
        deck = {
            "deck_name": "Algorithms",
            "cards": [
                {"front": "What is O(1)?", "back": "Constant time", "tags": ["complexity"]},
                {"front": "  what is o(1)? ", "back": "Duplicate", "tags": ["complexity"]},
                {"front": "پیچیدگی زمانی چیست؟", "back": "میزان رشد", "rtl": True, "tags": ["fa"]},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "deck.tsv"
            _, dups = generate_anki.export_cards(deck, out)
            self.assertEqual(dups, 1)
            content = out.read_text(encoding="utf-8")
            self.assertIn("#separator:tab", content)
            rows = list(csv.reader(content.splitlines()[3:], delimiter="\t"))
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[1][0], '<div dir="rtl" lang="fa">پیچیدگی زمانی چیست؟</div>')

    def test_missing_genanki_raises_for_apkg(self) -> None:
        if not generate_anki.probe_anki_capabilities()["apkg_genanki"]:
            with tempfile.TemporaryDirectory() as tmp:
                with self.assertRaises(RuntimeError):
                    generate_anki.export_cards({"cards": []}, Path(tmp) / "deck.apkg")

    def test_cli_check_capabilities(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "generate_anki.py"), "--check-capabilities"],
            capture_output=True,
            text=True,
            check=True,
        )
        data = json.loads(proc.stdout)
        self.assertTrue(data["capabilities"]["tsv"])


class TestSvgValidation(unittest.TestCase):
    def test_valid_svg_passes(self) -> None:
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40"/></svg>'
        self.assertEqual(validate_svg.validate_svg_text(svg), [])

    def test_malformed_or_missing_dimensions_fail(self) -> None:
        self.assertTrue(validate_svg.validate_svg_text("<svg><rect/></svg>"))
        self.assertTrue(validate_svg.validate_svg_text("<not-svg/>"))
        self.assertTrue(validate_svg.validate_svg_text("<svg>"))


if __name__ == "__main__":
    unittest.main()

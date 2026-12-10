"""Unit and integration tests for Lumi Skill v0.5.0 (Adaptive Learning & Persistence)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import learning_state  # noqa: E402
import validate_skill  # noqa: E402


class TestV050SkillAndCommands(unittest.TestCase):
    def test_skill_validates_with_all_18_commands(self) -> None:
        self.assertEqual(validate_skill.validate_repo(ROOT), [])
        help_text = (ROOT / "commands" / "help.md").read_text(encoding="utf-8")
        for cmd in (
            "/lumi-help", "/lumi-analyze", "/lumi-learn", "/lumi-explain",
            "/lumi-create", "/lumi-summary", "/lumi-translate", "/lumi-notes",
            "/lumi-cards", "/lumi-quiz", "/lumi-practice", "/lumi-map",
            "/lumi-plan", "/lumi-exam", "/lumi-progress", "/lumi-review",
            "/lumi-audit", "/lumi-report",
        ):
            self.assertIn(cmd, help_text)


class TestLearningStateAndSpacedRepetition(unittest.TestCase):
    def test_session_persistence_and_mastery_estimate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            state_file = Path(tmp) / "state.json"
            learning_state.init_state(state_file, "Algorithms", ["Master Big-O"])
            d0 = date(2026, 12, 10)
            learning_state.record_review(state_file, "Nested Loops", 3, today=d0)
            entry = learning_state.record_review(state_file, "Nested Loops", 3, today=d0 + timedelta(days=1))
            self.assertEqual(entry["reps"], 2)
            self.assertEqual(entry["interval_days"], 6)
            self.assertEqual(entry["estimated_mastery"], 1.0)

            # Failed recall resets interval & records misconception
            failed = learning_state.record_review(
                state_file,
                "Nested Loops",
                1,
                today=d0 + timedelta(days=7),
                misconception="Confused dependent loop bounds",
            )
            self.assertEqual(failed["reps"], 0)
            self.assertEqual(failed["interval_days"], 1)
            self.assertIn("Confused dependent loop bounds", failed["misconceptions"])
            self.assertAlmostEqual(failed["estimated_mastery"], 0.67)

    def test_due_topics_filtering(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            state_file = Path(tmp) / "state.json"
            d0 = date(2026, 12, 10)
            learning_state.record_review(state_file, "Recursion", 3, today=d0)
            self.assertEqual(learning_state.due_topics(state_file, today=d0), [])
            self.assertEqual(learning_state.due_topics(state_file, today=d0 + timedelta(days=1)), ["Recursion"])

    def test_cli_init_and_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            state_file = Path(tmp) / "cli.json"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "learning_state.py"), "init", "--file", str(state_file), "--subject", "Linear Algebra"],
                capture_output=True,
                check=True,
            )
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "learning_state.py"), "status", "--file", str(state_file)],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(json.loads(proc.stdout)["subject"], "Linear Algebra")


if __name__ == "__main__":
    unittest.main()

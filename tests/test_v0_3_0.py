"""Unit and integration tests for Lumi Skill v0.3.0 (Interactive Learning Engine)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_skill  # noqa: E402


class TestV030InteractiveLearning(unittest.TestCase):
    def test_skill_validates_with_phase3_commands(self) -> None:
        self.assertEqual(validate_skill.validate_repo(ROOT), [])

    def test_help_advertises_learn_and_explain(self) -> None:
        help_text = (ROOT / "commands" / "help.md").read_text(encoding="utf-8")
        self.assertIn("/lumi-learn", help_text)
        self.assertIn("/lumi-explain", help_text)

    def test_educational_methods_covers_all_ten_methods(self) -> None:
        methods = (ROOT / "references" / "educational-methods.md").read_text(encoding="utf-8")
        for name in (
            "Active Recall",
            "Spaced Repetition",
            "Socratic Learning",
            "Feynman Technique",
            "Teach-Back",
            "Worked Examples",
            "Problem-Based Learning",
            "Analogy-Based Learning",
            "Interleaved Practice",
            "Retrieval Practice",
        ):
            self.assertIn(name, methods)

    def test_interactive_workflow_enforces_modes_and_misconception_detection(self) -> None:
        wf = (ROOT / "workflows" / "interactive-learning.md").read_text(encoding="utf-8")
        for term in ("Source-Based", "Model-Based", "Hybrid", "Misconception Detection"):
            self.assertIn(term, wf)


if __name__ == "__main__":
    unittest.main()

"""End-to-end and integration tests for Lumi Skill v0.6.0 (Quality & Integration)."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import audit_coverage  # noqa: E402
import export_document  # noqa: E402
import extract_source  # noqa: E402
import generate_anki  # noqa: E402
import generate_report  # noqa: E402
import validate_skill  # noqa: E402
import validate_svg  # noqa: E402


class TestV060EndToEnd(unittest.TestCase):
    def test_coverage_audit_detects_covered_omitted_and_unreadable(self) -> None:
        extract_data = {
            "source": {"filename": "book.md"},
            "segments": [
                {"id": "seg-1", "title": "Graphs", "status": "EXTRACTED", "text": "Graphs have vertices and edges."},
                {"id": "seg-2", "title": "Dynamic Programming", "status": "EXTRACTED", "text": "Memoization avoids recomputation."},
                {"id": "page-3", "title": "Page 3", "status": "UNREADABLE", "text": ""},
            ],
        }
        generated = "# Graphs\nGraphs consist of vertices and edges.\n"
        audit = audit_coverage.audit_coverage(extract_data, generated)
        by_id = {s["id"]: s["coverage"] for s in audit["segments"]}
        self.assertEqual(by_id["seg-1"], "FULLY_COVERED")
        self.assertEqual(by_id["seg-2"], "OMITTED")
        self.assertEqual(by_id["page-3"], "UNREADABLE")

    def test_e2e_extract_export_audit_and_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            src = tmp_path / "lesson.md"
            src.write_text("# مرتبه‌سازی\nالگوریتم ادغام `O(n log n)` است.\n", encoding="utf-8")

            extracted = extract_source.extract_source(src)
            html_out = tmp_path / "lesson.html"
            export_document.export_document(
                extracted["segments"][0]["text"],
                html_out,
                rtl=True,
                title="درس",
            )
            audit = audit_coverage.audit_coverage(extracted, html_out.read_text(encoding="utf-8"))
            self.assertEqual(audit["measured_counts"].get("FULLY_COVERED"), 1)

            report_path = tmp_path / "generation-report.md"
            report_path.write_text(
                generate_report.render_report(extracted, "E2E Persian lesson", [str(html_out)]),
                encoding="utf-8",
            )
            self.assertTrue(report_path.is_file())

    def test_e2e_anki_and_svg_pipeline(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            tsv_out = tmp_path / "cards.tsv"
            generate_anki.export_cards(
                {"deck_name": "CS", "cards": [{"front": "BFS", "back": "Queue", "tags": ["graph"]}]},
                tsv_out,
            )
            self.assertTrue(tsv_out.is_file())

            svg_out = tmp_path / "map.svg"
            svg_out.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100"><text x="10" y="50">BFS</text></svg>',
                encoding="utf-8",
            )
            self.assertEqual(validate_svg.validate_svg_file(svg_out), [])

    def test_cli_audit_coverage(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            ext_json = tmp_path / "ext.json"
            gen_md = tmp_path / "gen.md"
            ext_json.write_text(
                json.dumps({"source": {"filename": "a.md"}, "segments": [{"id": "s1", "title": "Alpha", "status": "EXTRACTED", "text": "Alpha beta gamma"}]}),
                encoding="utf-8",
            )
            gen_md.write_text("# Alpha\nAlpha beta gamma\n", encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "audit_coverage.py"), str(ext_json), str(gen_md)],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertEqual(json.loads(proc.stdout)["measured_counts"]["FULLY_COVERED"], 1)

    def test_full_skill_validation_passes(self) -> None:
        self.assertEqual(validate_skill.validate_repo(ROOT), [])


if __name__ == "__main__":
    unittest.main()

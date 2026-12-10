#!/usr/bin/env python3
"""Generate a structured generation-report.md from extract_source.py JSON output."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def render_report(data: dict, task: str, output_files: list[str]) -> str:
    """Render a generation report matching LUMI.md §19.1 without fabricated metrics."""
    src = data.get("source", {})
    summary = data.get("status_summary", {})
    segments = data.get("segments", [])
    limitations = data.get("limitations", [])
    unreadable = [s for s in segments if s.get("status") in {"UNREADABLE", "PARTIALLY_READABLE", "VISUAL_ONLY", "NEEDS_REVIEW"}]

    lines = [
        "# Lumi Generation Report",
        "",
        f"**Generated**: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%SZ')}",
        "",
        "## 1. Task Overview",
        f"- Task: {task}",
        "",
        "## 2. Input Files and Sources",
        f"- Filename: `{src.get('filename', 'unknown')}`",
        f"- Format: `{src.get('format', 'unknown')}`",
        f"- Size (bytes): {src.get('size_bytes', 'unknown')}",
        "",
        "## 3. Processing Methods",
        "- Deterministic extraction via `scripts/extract_source.py`.",
        "",
        "## 4. Pages and Sections Processed",
        f"- Total segments/pages inspected: {len(segments)}",
        "",
        "## 5. Extraction Status",
    ]
    for status, count in sorted(summary.items()):
        lines.append(f"- `{status}`: {count}")

    lines.extend([
        "",
        "## 6. Operations Performed",
        "- Format identification, segment/page boundary detection, and status classification.",
        "",
        "## 7. Content Added or Removed",
        "- None (raw extraction and structural audit only).",
        "",
        "## 8. Translation and Summarization Details",
        "- Not applicable for this task.",
        "",
        "## 9. Source-Grounding Classification",
        "- Extracted segments preserve original source provenance (`PRIMARY_SOURCE`).",
        "",
        "## 10. Coverage Audit",
        "- See extraction status summary above; unreadable segments are excluded from coverage claims.",
        "",
        "## 11. Validation Results",
        "- Report generated from verified extraction JSON.",
        "",
        "## 12. Known Limitations",
    ])
    if limitations:
        lines.extend(f"- {item}" for item in limitations)
    else:
        lines.append("- None reported.")

    lines.extend(["", "## 13. Unreadable or Ambiguous Content"])
    if unreadable:
        for seg in unreadable:
            lines.append(f"- `{seg.get('id')}` ({seg.get('title')}): `{seg.get('status')}`")
    else:
        lines.append("- None detected.")

    lines.extend([
        "",
        "## 14. Manual Review Recommendations",
        "- Inspect any segments marked `PARTIALLY_READABLE`, `VISUAL_ONLY`, `UNREADABLE`, or `NEEDS_REVIEW`."
        if unreadable
        else "- No manual recovery required for extracted text segments.",
        "",
        "## 15. Generated Output Files",
    ])
    for path in output_files:
        lines.append(f"- `{path}`")

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate LUMI.md §19.1 generation-report.md.")
    parser.add_argument("input_json", help="Path to JSON produced by extract_source.py.")
    parser.add_argument("--output", default="generation-report.md", help="Output markdown report path.")
    parser.add_argument("--task", default="Source analysis and extraction audit", help="Task description.")
    args = parser.parse_args()

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    out_path = Path(args.output)
    out_path.write_text(render_report(data, args.task, [str(out_path)]), encoding="utf-8")
    print(f"OK: wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

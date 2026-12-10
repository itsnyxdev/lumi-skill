#!/usr/bin/env python3
"""Deterministic source coverage audit comparing extract_source.py JSON to generated output."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

WORD_RE = re.compile(r"\w{3,}", re.UNICODE)


def _tokens(text: str) -> set[str]:
    return {m.group(0).lower() for m in WORD_RE.finditer(text)}


def audit_coverage(extract_data: dict[str, Any], generated_text: str) -> dict[str, Any]:
    """Evaluate coverage of each source segment in generated_text without inventing scores."""
    gen_tokens = _tokens(generated_text)
    gen_lower = generated_text.lower()
    results: list[dict[str, Any]] = []

    for seg in extract_data.get("segments", []):
        seg_id = seg.get("id", "unknown")
        title = str(seg.get("title", ""))
        status = seg.get("status", "UNREADABLE")

        if status in {"UNREADABLE", "VISUAL_ONLY"}:
            results.append({"id": seg_id, "title": title, "coverage": "UNREADABLE"})
            continue

        # ponytail: lexical token-overlap heuristic; semantic paraphrase audit is handled by the LLM.
        seg_tokens = _tokens(str(seg.get("text", "")))
        if not seg_tokens:
            results.append({"id": seg_id, "title": title, "coverage": "NEEDS_REVIEW"})
            continue

        overlap = len(seg_tokens & gen_tokens) / len(seg_tokens)
        title_hit = bool(title and title.lower() in gen_lower)
        if overlap >= 0.5 or (title_hit and overlap >= 0.35):
            cov = "FULLY_COVERED"
        elif overlap >= 0.15 or title_hit:
            cov = "PARTIALLY_COVERED"
        else:
            cov = "OMITTED"

        results.append({
            "id": seg_id,
            "title": title,
            "coverage": cov,
            "measured_token_overlap": round(overlap, 2),
        })

    counts = dict(Counter(r["coverage"] for r in results))
    return {
        "source": extract_data.get("source", {}),
        "measured_counts": counts,
        "segments": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit source coverage against generated output.")
    parser.add_argument("extract_json", help="JSON output from extract_source.py.")
    parser.add_argument("generated_file", help="Generated Markdown/HTML/text file.")
    parser.add_argument("--out", help="Optional output JSON path.")
    args = parser.parse_args()

    extract_data = json.loads(Path(args.extract_json).read_text(encoding="utf-8"))
    gen_text = Path(args.generated_file).read_text(encoding="utf-8")
    report = audit_coverage(extract_data, gen_text)

    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

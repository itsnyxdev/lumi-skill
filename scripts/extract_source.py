#!/usr/bin/env python3
"""Extract educational source content with explicit per-segment status and capability probing."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import shutil
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")


class _TextHTMLParser(HTMLParser):
    """Minimal stdlib HTML-to-text extractor skipping script/style blocks."""

    def __init__(self) -> None:
        super().__init__()
        self._skip_depth = 0
        self.chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in {"script", "style"}:
            self._skip_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in {"script", "style"} and self._skip_depth > 0:
            self._skip_depth -= 1
        elif tag.lower() in {"p", "div", "li", "h1", "h2", "h3", "h4", "h5", "h6", "br", "tr"}:
            self.chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0 and data.strip():
            self.chunks.append(data.strip() + " ")


def probe_capabilities() -> dict[str, bool]:
    """Inspect actual installed extractors in the current runtime."""
    return {
        "txt": True,
        "md": True,
        "html": True,
        "pymupdf": importlib.util.find_spec("fitz") is not None,
        "pdfplumber": importlib.util.find_spec("pdfplumber") is not None,
        "pypdf": importlib.util.find_spec("pypdf") is not None,
        "python_docx": importlib.util.find_spec("docx") is not None,
        "python_pptx": importlib.util.find_spec("pptx") is not None,
        "tesseract": shutil.which("tesseract") is not None,
    }


def _read_text_with_status(path: Path) -> tuple[str | None, str, list[str]]:
    """Read text file cleanly, distinguishing UTF-8 vs partial fallback vs unreadable binary."""
    raw = path.read_bytes()
    if b"\x00" in raw:
        return None, "UNREADABLE", [f"{path.name}: contains null bytes (binary/unreadable as text)."]
    try:
        return raw.decode("utf-8"), "EXTRACTED", []
    except UnicodeDecodeError:
        text = raw.decode("utf-8", errors="replace")
        return text, "PARTIALLY_READABLE", [
            f"{path.name}: non-UTF-8 bytes replaced during decoding; manual review recommended."
        ]


def _extract_markdown(text: str, status: str) -> list[dict[str, Any]]:
    """Split markdown into heading-anchored segments with line boundaries."""
    lines = text.splitlines()
    segments: list[dict[str, Any]] = []
    cur_title = "Document Intro"
    cur_start = 1
    cur_lines: list[str] = []

    for idx, line in enumerate(lines, start=1):
        match = HEADING_RE.match(line)
        if match and (cur_lines or idx > 1):
            segments.append({
                "id": f"seg-{len(segments) + 1}",
                "title": cur_title,
                "line_start": cur_start,
                "line_end": idx - 1,
                "status": status,
                "text": "\n".join(cur_lines).strip(),
            })
            cur_title = match.group(2)
            cur_start = idx
            cur_lines = [line]
        else:
            if match and not cur_lines:
                cur_title = match.group(2)
                cur_start = idx
            cur_lines.append(line)

    if cur_lines or not segments:
        segments.append({
            "id": f"seg-{len(segments) + 1}",
            "title": cur_title,
            "line_start": cur_start,
            "line_end": max(len(lines), 1),
            "status": status,
            "text": "\n".join(cur_lines).strip(),
        })
    return segments


def _extract_pdf(path: Path, caps: dict[str, bool]) -> tuple[list[dict[str, Any]], list[str]]:
    """Extract PDF pages when pypdf or pymupdf is available; otherwise report UNREADABLE."""
    if caps["pymupdf"]:
        import fitz  # type: ignore

        doc = fitz.open(path)
        segments: list[dict[str, Any]] = []
        limitations: list[str] = []
        for i, page in enumerate(doc, start=1):
            txt = page.get_text("text").strip()
            status = "EXTRACTED" if txt else "VISUAL_ONLY"
            if not txt:
                limitations.append(f"Page {i}: no extractable text (marked VISUAL_ONLY).")
            segments.append({
                "id": f"page-{i}",
                "title": f"Page {i}",
                "page": i,
                "status": status,
                "text": txt,
            })
        return segments, limitations

    if caps["pypdf"]:
        from pypdf import PdfReader  # type: ignore

        reader = PdfReader(str(path))
        segments = []
        limitations = []
        for i, page in enumerate(reader.pages, start=1):
            txt = (page.extract_text() or "").strip()
            status = "EXTRACTED" if txt else "VISUAL_ONLY"
            if not txt:
                limitations.append(f"Page {i}: no extractable text (marked VISUAL_ONLY).")
            segments.append({
                "id": f"page-{i}",
                "title": f"Page {i}",
                "page": i,
                "status": status,
                "text": txt,
            })
        return segments, limitations

    return (
        [{
            "id": "doc-1",
            "title": path.name,
            "status": "UNREADABLE",
            "text": "",
        }],
        ["PDF extraction unavailable: neither pymupdf nor pypdf is installed."],
    )


def extract_source(path: Path) -> dict[str, Any]:
    """Analyze and extract a source file into a grounded JSON structure."""
    caps = probe_capabilities()
    if not path.is_file():
        return {
            "source": {"filename": path.name, "path": str(path), "format": path.suffix.lower()},
            "capabilities": caps,
            "status_summary": {"UNREADABLE": 1},
            "segments": [{"id": "err-1", "title": path.name, "status": "UNREADABLE", "text": ""}],
            "limitations": [f"Source file not found: {path}"],
        }

    ext = path.suffix.lower()
    limitations: list[str] = []
    segments: list[dict[str, Any]] = []

    if ext in {".md", ".markdown"}:
        text, status, lims = _read_text_with_status(path)
        limitations.extend(lims)
        segments = (
            _extract_markdown(text, status)
            if text is not None
            else [{"id": "seg-1", "title": path.name, "status": "UNREADABLE", "text": ""}]
        )
    elif ext in {".txt", ".text", ""}:
        text, status, lims = _read_text_with_status(path)
        limitations.extend(lims)
        line_count = len(text.splitlines()) if text else 0
        segments = [{
            "id": "seg-1",
            "title": path.name,
            "line_start": 1,
            "line_end": max(line_count, 1),
            "status": status,
            "text": (text or "").strip(),
        }]
    elif ext in {".html", ".htm"}:
        text, status, lims = _read_text_with_status(path)
        limitations.extend(lims)
        if text is None:
            segments = [{"id": "seg-1", "title": path.name, "status": "UNREADABLE", "text": ""}]
        else:
            parser = _TextHTMLParser()
            parser.feed(text)
            cleaned = re.sub(r"[ \t]+\n", "\n", "".join(parser.chunks)).strip()
            segments = [{"id": "seg-1", "title": path.name, "status": status, "text": cleaned}]
    elif ext == ".pdf":
        segments, lims = _extract_pdf(path, caps)
        limitations.extend(lims)
    else:
        segments = [{"id": "seg-1", "title": path.name, "status": "UNREADABLE", "text": ""}]
        limitations.append(f"Format '{ext}' is not supported by built-in extractors in this environment.")

    counts = dict(Counter(seg["status"] for seg in segments))
    return {
        "source": {
            "filename": path.name,
            "path": str(path),
            "format": ext or "plain",
            "size_bytes": path.stat().st_size,
        },
        "capabilities": caps,
        "status_summary": counts,
        "segments": segments,
        "limitations": limitations,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lumi source extractor with status tracking.")
    parser.add_argument("source", nargs="?", help="Path to source document.")
    parser.add_argument("--check-capabilities", action="store_true", help="Print runtime extractor capabilities.")
    parser.add_argument("--out", help="Write JSON output to file instead of stdout.")
    args = parser.parse_args()

    if args.check_capabilities:
        payload: Any = {"capabilities": probe_capabilities()}
    elif args.source:
        payload = extract_source(Path(args.source))
    else:
        parser.error("Provide a source path or --check-capabilities.")
        return 2

    rendered = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

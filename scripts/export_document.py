#!/usr/bin/env python3
"""Export educational Markdown content to Markdown, RTL-aware HTML, or probed PDF/DOCX."""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")


def probe_export_capabilities() -> dict[str, bool]:
    """Probe available export backends in the current runtime."""
    return {
        "md": True,
        "html": True,
        "pdf_weasyprint": importlib.util.find_spec("weasyprint") is not None,
        "docx_python_docx": importlib.util.find_spec("docx") is not None,
    }


def _inline_to_html(text: str) -> str:
    """Escape HTML and isolate inline code spans as LTR for mixed-script safety."""
    escaped = html.escape(text)
    return CODE_SPAN_RE.sub(r'<code dir="ltr" class="bidi-ltr">\1</code>', escaped)


def markdown_to_html_body(md_text: str) -> str:
    """Convert basic Markdown (headings, lists, code fences, paragraphs) to HTML."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    in_list = False

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    for line in lines:
        if line.strip().startswith("```"):
            close_list()
            if not in_code:
                out.append('<pre dir="ltr" class="bidi-ltr"><code>')
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            continue
        if in_code:
            out.append(html.escape(line))
            continue

        m = HEADING_RE.match(line)
        if m:
            close_list()
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{_inline_to_html(m.group(2))}</h{lvl}>")
        elif line.lstrip().startswith(("- ", "* ")):
            if not in_list:
                out.append("<ul>")
                in_list = True
            item = line.lstrip()[2:]
            out.append(f"<li>{_inline_to_html(item)}</li>")
        elif not line.strip():
            close_list()
        else:
            close_list()
            out.append(f"<p>{_inline_to_html(line)}</p>")

    close_list()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def render_html(md_text: str, title: str, rtl: bool = False, lang: str = "en") -> str:
    """Wrap Markdown body in a clean, print-ready, RTL/LTR-aware HTML document."""
    direction = "rtl" if rtl else "ltr"
    eff_lang = "fa" if (rtl and lang == "en") else lang
    font_stack = (
        "'Vazirmatn', 'Sahel', 'Noto Sans Arabic', Tahoma, sans-serif"
        if rtl
        else "system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
    )
    body = markdown_to_html_body(md_text)
    return (
        f'<!DOCTYPE html>\n<html lang="{html.escape(eff_lang)}" dir="{direction}">\n<head>\n'
        f'  <meta charset="utf-8">\n'
        f'  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"  <title>{html.escape(title)}</title>\n"
        f"  <style>\n"
        f"    body {{ font-family: {font_stack}; max-width: 78ch; margin: 2rem auto; "
        f"padding: 0 1.25rem; line-height: 1.75; color: #1a1a1a; }}\n"
        f"    .bidi-ltr {{ unicode-bidi: isolate; direction: ltr; }}\n"
        f"    pre {{ background: #f6f8fa; padding: 0.9rem; border-radius: 6px; overflow-x: auto; }}\n"
        f"    code {{ font-family: 'Vazir Code', ui-monospace, monospace; font-size: 0.92em; }}\n"
        f"    @media print {{ body {{ margin: 0; max-width: none; }} }}\n"
        f"  </style>\n</head>\n<body>\n{body}\n</body>\n</html>\n"
    )


def export_document(
    md_text: str,
    output: Path,
    fmt: str | None = None,
    title: str = "Lumi Study Document",
    rtl: bool = False,
    lang: str = "en",
) -> Path:
    """Export Markdown content to the requested format; fail explicitly if backend missing."""
    target_fmt = (fmt or output.suffix.lstrip(".") or "md").lower()
    caps = probe_export_capabilities()
    output.parent.mkdir(parents=True, exist_ok=True)

    if target_fmt in {"md", "markdown"}:
        output.write_text(md_text, encoding="utf-8")
        return output

    if target_fmt in {"html", "htm"}:
        output.write_text(render_html(md_text, title=title, rtl=rtl, lang=lang), encoding="utf-8")
        return output

    if target_fmt == "pdf":
        if not caps["pdf_weasyprint"]:
            raise RuntimeError("PDF export unavailable: 'weasyprint' is not installed.")
        import weasyprint  # type: ignore

        html_str = render_html(md_text, title=title, rtl=rtl, lang=lang)
        weasyprint.HTML(string=html_str).write_pdf(str(output))
        return output

    if target_fmt == "docx":
        if not caps["docx_python_docx"]:
            raise RuntimeError("DOCX export unavailable: 'python-docx' is not installed.")
        import docx  # type: ignore

        doc = docx.Document()
        for line in md_text.splitlines():
            m = HEADING_RE.match(line)
            if m:
                doc.add_heading(m.group(2), level=min(len(m.group(1)), 4))
            elif line.strip():
                doc.add_paragraph(line)
        doc.save(str(output))
        return output

    raise ValueError(f"Unsupported export format: '{target_fmt}'.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Lumi educational Markdown documents.")
    parser.add_argument("input_md", nargs="?", help="Input Markdown file.")
    parser.add_argument("--output", "-o", help="Output file path.")
    parser.add_argument("--format", "-f", help="Target format (md, html, pdf, docx).")
    parser.add_argument("--title", default="Lumi Study Document", help="Document title.")
    parser.add_argument("--rtl", action="store_true", help="Enable RTL layout (e.g., Persian).")
    parser.add_argument("--lang", default="en", help="HTML lang attribute (defaults to 'fa' if --rtl).")
    parser.add_argument("--check-capabilities", action="store_true", help="Print export capabilities.")
    args = parser.parse_args()

    if args.check_capabilities:
        print(json.dumps({"capabilities": probe_export_capabilities()}, indent=2))
        return 0

    if not args.input_md or not args.output:
        parser.error("Provide input_md and --output, or --check-capabilities.")
        return 2

    md_text = Path(args.input_md).read_text(encoding="utf-8")
    try:
        out = export_document(
            md_text,
            Path(args.output),
            fmt=args.format,
            title=args.title,
            rtl=args.rtl,
            lang=args.lang,
        )
    except (RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: exported {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

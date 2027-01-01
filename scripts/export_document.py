#!/usr/bin/env python3
"""Export educational Markdown content to Markdown, templated RTL/LTR HTML, or probed PDF/DOCX."""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"

TEMPLATES: tuple[str, ...] = ("breeze", "folio", "spark", "chalk", "sketch", "margin")
SHARED_PALETTES: tuple[str, ...] = ("sky", "matcha", "latte", "berry", "coral")
SIGNATURE_PALETTES: dict[str, str] = {
    "breeze": "glacier",
    "folio": "oxford",
    "spark": "amber",
    "chalk": "graphite",
    "sketch": "cobalt",
    "margin": "linen",
}
LOCKED_PALETTES: dict[str, str] = {
    "chalk": "graphite",
}

HEADING_RE = re.compile(r"^(#{1,6})\s+(.+)$")
OL_ITEM_RE = re.compile(r"^\s*\d+\.\s+(.+)$")
TASK_ITEM_RE = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+(.+)$")
CALLOUT_RE = re.compile(r"^\[!(NOTE|TIP|WARNING|EXAMPLE|FORMULA|SUMMARY)\]\s*(.*)$", re.IGNORECASE)
ANSWER_BOX_RE = re.compile(r"^:::(answer(?:-sm|-lg)?)\s*$")
PAGE_BREAK_RE = re.compile(r"^---pagebreak---\s*$", re.IGNORECASE)
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)")
MARK_RE = re.compile(r"==(.+?)==")
SOURCE_TAG_RE = re.compile(r"\[Source:\s*([^\]]+)\]")
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")

CALLOUT_LABELS: dict[str, tuple[str, str]] = {
    "note": ("Note", "تعریف / نکته"),
    "tip": ("Tip", "راهنما"),
    "warning": ("Pitfall", "اشتباه رایج"),
    "example": ("Worked Example", "مثال حل‌شده"),
    "formula": ("Formula", "فرمول"),
    "summary": ("Summary", "خلاصه"),
}

SUMMARY_HEADINGS = {"summary", "خلاصه", "جمع‌بندی", "جمع بندی"}


def probe_export_capabilities() -> dict[str, bool]:
    """Probe available export backends in the current runtime."""
    return {
        "md": True,
        "html": True,
        "pdf_weasyprint": importlib.util.find_spec("weasyprint") is not None,
        "docx_python_docx": importlib.util.find_spec("docx") is not None,
    }


def list_templates() -> dict[str, object]:
    """Return discovered templates, signature mappings, and shared palettes."""
    available = [name for name in TEMPLATES if (TEMPLATES_DIR / name / "template.css").is_file()]
    return {
        "templates": available,
        "default_template": "breeze",
        "shared_palettes": list(SHARED_PALETTES),
        "signature_palettes": {k: SIGNATURE_PALETTES[k] for k in available},
        "locked_palettes": dict(LOCKED_PALETTES),
    }


def resolve_template(template: str | None) -> str:
    """Validate and normalize a template name."""
    name = (template or "breeze").strip().lower()
    if name not in TEMPLATES:
        valid = ", ".join(TEMPLATES)
        raise ValueError(f"Unknown template '{name}'. Valid templates: {valid}.")
    return name


def resolve_palette(template: str, palette: str | None = "signature") -> str:
    """Resolve effective palette for a template (enforcing locked monochrome rules)."""
    tpl = resolve_template(template)
    if tpl in LOCKED_PALETTES:
        return LOCKED_PALETTES[tpl]
    raw = (palette or "signature").strip().lower()
    if raw in {"", "signature"}:
        return SIGNATURE_PALETTES[tpl]
    valid = set(SHARED_PALETTES) | set(SIGNATURE_PALETTES.values())
    if raw not in valid:
        raise ValueError(
            f"Unknown palette '{raw}'. Use 'signature', a shared palette "
            f"({', '.join(SHARED_PALETTES)}), or a signature palette."
        )
    return raw


def load_template_css(template: str) -> str:
    """Load standalone template CSS from templates/<template>/template.css."""
    tpl = resolve_template(template)
    css_path = TEMPLATES_DIR / tpl / "template.css"
    if css_path.is_file():
        css = css_path.read_text(encoding="utf-8")
        font_import = '@import url("fonts.css");'
        if font_import in css:
            faces = css_path.with_name("fonts.css").read_text(encoding="utf-8")
            css = css.replace(font_import, faces)
        return css
    return (
        "body { max-width: 78ch; margin: 2rem auto; padding: 0 1.25rem; line-height: 1.75; }\n"
        ".bidi-ltr { unicode-bidi: isolate; direction: ltr; }\n"
    )


def _inline_to_html(text: str) -> str:
    """Escape HTML, convert inline styles/links/marks/source tags, and isolate inline code as LTR."""
    code_tokens: list[str] = []

    def _stash_code(match: re.Match[str]) -> str:
        code_tokens.append(f'<code dir="ltr" class="bidi-ltr">{html.escape(match.group(1))}</code>')
        return f"\x00CODE{len(code_tokens) - 1}\x00"

    stashed = CODE_SPAN_RE.sub(_stash_code, text)
    escaped = html.escape(stashed)
    escaped = LINK_RE.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', escaped)
    escaped = SOURCE_TAG_RE.sub(lambda m: f'<span class="source-tag">[Source: {m.group(1)}]</span>', escaped)
    escaped = BOLD_RE.sub(r"<strong>\1</strong>", escaped)
    escaped = ITALIC_RE.sub(r"<em>\1</em>", escaped)
    escaped = MARK_RE.sub(r"<mark>\1</mark>", escaped)
    for idx, tok in enumerate(code_tokens):
        escaped = escaped.replace(f"\x00CODE{idx}\x00", tok)
    return escaped


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _render_callout(kind: str, header_text: str, body_lines: list[str], rtl: bool = False) -> str:
    k = kind.lower()
    en_lbl, fa_lbl = CALLOUT_LABELS.get(k, (kind.title(), kind.title()))
    default_lbl = fa_lbl if rtl else en_lbl
    title = header_text.strip() or default_lbl
    inner = markdown_to_html_body("\n".join(body_lines), template="breeze", rtl=rtl) if body_lines else ""
    return (
        f'<div class="callout callout-{k}">'
        f'<div class="callout-title">{_inline_to_html(title)}</div>'
        f"{inner}</div>"
    )


def _render_blocks(md_text: str, rtl: bool = False) -> str:
    """Convert Markdown blocks (headings, lists, task lists, callouts, tables, answer boxes) to HTML."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    list_tag: str | None = None
    in_task_list = False
    in_quote = False
    quote_lines: list[str] = []
    i = 0

    def close_list() -> None:
        nonlocal list_tag, in_task_list
        if list_tag:
            out.append(f"</{list_tag}>")
            list_tag = None
            in_task_list = False

    def flush_quote() -> None:
        nonlocal in_quote, quote_lines
        if not in_quote:
            return
        if quote_lines:
            cm = CALLOUT_RE.match(quote_lines[0].strip())
            if cm:
                out.append(_render_callout(cm.group(1), cm.group(2), quote_lines[1:], rtl=rtl))
            else:
                qbody = "\n".join(f"<p>{_inline_to_html(ql)}</p>" for ql in quote_lines if ql.strip())
                out.append(f"<blockquote>{qbody}</blockquote>")
        in_quote = False
        quote_lines = []

    def close_blocks() -> None:
        close_list()
        flush_quote()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            close_blocks()
            if not in_code:
                out.append('<pre dir="ltr" class="bidi-ltr"><code>')
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            i += 1
            continue
        if in_code:
            out.append(html.escape(line))
            i += 1
            continue

        if PAGE_BREAK_RE.match(stripped):
            close_blocks()
            out.append('<div class="page-break"></div>')
            i += 1
            continue

        ans_m = ANSWER_BOX_RE.match(stripped)
        if ans_m:
            close_blocks()
            cls = ans_m.group(1)
            extra = "" if cls == "answer" else f" answer-box-{cls.split('-')[1]}"
            out.append(f'<div class="answer-box{extra}" aria-label="Answer space"></div>')
            i += 1
            continue

        if stripped == "---":
            close_blocks()
            out.append("<hr>")
            i += 1
            continue

        if "|" in line and i + 1 < len(lines) and TABLE_SEP_RE.match(lines[i + 1]):
            close_blocks()
            headers = _split_table_row(line)
            out.append(
                "<table><thead><tr>"
                + "".join(f"<th>{_inline_to_html(h)}</th>" for h in headers)
                + "</tr></thead><tbody>"
            )
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                cells = _split_table_row(lines[i])
                out.append("<tr>" + "".join(f"<td>{_inline_to_html(c)}</td>" for c in cells) + "</tr>")
                i += 1
            out.append("</tbody></table>")
            continue

        task_m = TASK_ITEM_RE.match(line)
        m = HEADING_RE.match(line)
        ol_m = OL_ITEM_RE.match(line)

        if m:
            close_blocks()
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{_inline_to_html(m.group(2))}</h{lvl}>")
        elif task_m:
            flush_quote()
            if list_tag != "ul" or not in_task_list:
                close_list()
                out.append('<ul class="task-list">')
                list_tag = "ul"
                in_task_list = True
            checked = ' checked' if task_m.group(1).lower() == "x" else ""
            out.append(
                f'<li class="task-item"><input type="checkbox"{checked} disabled>'
                f"<span>{_inline_to_html(task_m.group(2))}</span></li>"
            )
        elif line.lstrip().startswith(("- ", "* ")):
            flush_quote()
            if list_tag != "ul" or in_task_list:
                close_list()
                out.append("<ul>")
                list_tag = "ul"
                in_task_list = False
            out.append(f"<li>{_inline_to_html(line.lstrip()[2:])}</li>")
        elif ol_m:
            flush_quote()
            if list_tag != "ol":
                close_list()
                out.append("<ol>")
                list_tag = "ol"
                in_task_list = False
            out.append(f"<li>{_inline_to_html(ol_m.group(1))}</li>")
        elif line.lstrip().startswith(">"):
            close_list()
            in_quote = True
            quote_lines.append(line.lstrip()[1:].lstrip())
        elif not stripped:
            close_blocks()
        else:
            close_blocks()
            out.append(f"<p>{_inline_to_html(line)}</p>")
        i += 1

    close_blocks()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def _render_cornell_body(md_text: str, rtl: bool = False) -> str:
    """Transform Markdown into a 3-zone Cornell Notes layout (H2 -> Cue, body -> Notes, Summary -> Footer)."""
    lines = md_text.splitlines()
    intro: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    summary_lines: list[str] = []
    current_cue: str | None = None
    current_notes: list[str] = []
    in_code = False

    def flush_section() -> None:
        nonlocal current_cue, current_notes
        if current_cue is not None:
            if current_cue.strip().lower() in SUMMARY_HEADINGS:
                summary_lines.extend(current_notes)
            else:
                sections.append((current_cue, current_notes))
            current_cue = None
            current_notes = []

    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
        if not in_code and line.startswith("## ") and not line.startswith("### "):
            flush_section()
            current_cue = line[3:].strip()
            continue
        if current_cue is None:
            intro.append(line)
        else:
            current_notes.append(line)
    flush_section()

    # Extract trailing > [!SUMMARY] callout from the last section if no Summary heading was given
    if not summary_lines and sections:
        last_cue, last_notes = sections[-1]
        for idx, nl in enumerate(last_notes):
            if nl.lstrip().startswith(">") and "[!SUMMARY]" in nl.upper():
                tail = last_notes[idx:]
                sections[-1] = (last_cue, last_notes[:idx])
                for tl in tail:
                    cleaned = tl.lstrip()[1:].lstrip() if tl.lstrip().startswith(">") else tl
                    cleaned = re.sub(r"^\[!SUMMARY\]\s*", "", cleaned, flags=re.IGNORECASE)
                    if cleaned:
                        summary_lines.append(cleaned)
                break

    out: list[str] = []
    if any(ln.strip() for ln in intro):
        out.append(f'<div class="cornell-intro">{_render_blocks(chr(10).join(intro), rtl=rtl)}</div>')

    if sections:
        out.append('<div class="cornell-grid">')
        for cue, notes in sections:
            notes_html = _render_blocks("\n".join(notes), rtl=rtl)
            out.append(
                '<div class="cornell-row">'
                f'<aside class="cornell-cue"><h2>{_inline_to_html(cue)}</h2></aside>'
                f'<div class="cornell-notes">{notes_html}</div>'
                "</div>"
            )
        out.append("</div>")

    if any(ln.strip() for ln in summary_lines):
        sum_label = "خلاصه" if rtl else "Summary"
        out.append(
            '<section class="cornell-summary">'
            f'<div class="cornell-summary-title">{sum_label}</div>'
            f"{_render_blocks(chr(10).join(summary_lines), rtl=rtl)}"
            "</section>"
        )

    return "\n".join(out) if out else _render_blocks(md_text, rtl=rtl)


def markdown_to_html_body(md_text: str, template: str = "breeze", rtl: bool = False) -> str:
    """Convert Markdown to HTML body, applying Cornell grouping when template is 'margin'."""
    if template == "margin":
        return _render_cornell_body(md_text, rtl=rtl)
    return _render_blocks(md_text, rtl=rtl)


def render_html(
    md_text: str,
    title: str,
    rtl: bool = False,
    lang: str = "en",
    template: str = "breeze",
    palette: str = "signature",
) -> str:
    """Wrap Markdown body in a self-contained, templated, RTL/LTR-aware HTML document."""
    tpl = resolve_template(template)
    pal = resolve_palette(tpl, palette)
    direction = "rtl" if rtl else "ltr"
    eff_lang = "fa" if (rtl and lang == "en") else lang
    css = load_template_css(tpl)
    body = markdown_to_html_body(md_text, template=tpl, rtl=rtl)
    tpl_label = html.escape(tpl)
    pal_label = html.escape(pal)
    return (
        f'<!DOCTYPE html>\n'
        f'<html lang="{html.escape(eff_lang)}" dir="{direction}" '
        f'data-template="{tpl_label}" data-palette="{pal_label}">\n<head>\n'
        f'  <meta charset="utf-8">\n'
        f'  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"  <title>{html.escape(title)}</title>\n"
        f"  <style>\n{css}\n  </style>\n</head>\n<body>\n"
        f'  <a class="skip-link" href="#main-content">Skip to main content</a>\n'
        f'  <main id="main-content" class="doc-shell" tabindex="-1">\n'
        f'    <header class="doc-header">\n'
        f'      <h1 class="doc-title">{html.escape(title)}</h1>\n'
        f'      <div class="doc-meta">'
        f'<span class="doc-badge">{tpl_label}</span>'
        f'<span>palette: {pal_label}</span>'
        f'<span>{direction.upper()}</span>'
        f"</div>\n"
        f"    </header>\n"
        f'    <article class="doc-body">\n{body}\n    </article>\n'
        f"  </main>\n</body>\n</html>\n"
    )


def export_document(
    md_text: str,
    output: Path,
    fmt: str | None = None,
    title: str = "Lumi Study Document",
    rtl: bool = False,
    lang: str = "en",
    template: str = "breeze",
    palette: str = "signature",
) -> Path:
    """Export Markdown content to the requested format; fail explicitly if backend missing."""
    target_fmt = (fmt or output.suffix.lstrip(".") or "md").lower()
    caps = probe_export_capabilities()
    output.parent.mkdir(parents=True, exist_ok=True)

    if target_fmt in {"md", "markdown"}:
        output.write_text(md_text, encoding="utf-8")
        return output

    if target_fmt in {"html", "htm"}:
        output.write_text(
            render_html(md_text, title=title, rtl=rtl, lang=lang, template=template, palette=palette),
            encoding="utf-8",
        )
        return output

    if target_fmt == "pdf":
        if not caps["pdf_weasyprint"]:
            raise RuntimeError("PDF export unavailable: 'weasyprint' is not installed.")
        import weasyprint  # type: ignore

        html_str = render_html(md_text, title=title, rtl=rtl, lang=lang, template=template, palette=palette)
        warned = False

        def warn_if_font_unavailable(url: str) -> None:
            nonlocal warned
            if url.startswith("https://cdn.jsdelivr.net/") and not warned:
                print("Warning: CDN font unavailable. PDF may use fallback fonts.", file=sys.stderr)
                warned = True

        try:
            from weasyprint.urls import URLFetcher
        except ImportError:
            from weasyprint import default_url_fetcher

            def fetch_resource(url: str):
                try:
                    return default_url_fetcher(url, timeout=10)
                except Exception:
                    warn_if_font_unavailable(url)
                    raise

            url_fetcher = fetch_resource
        else:
            class FontFetcher(URLFetcher):
                def fetch(self, url, headers=None):
                    try:
                        return super().fetch(url, headers)
                    except Exception:
                        warn_if_font_unavailable(url)
                        raise

            url_fetcher = FontFetcher(timeout=10)

        weasyprint.HTML(string=html_str, url_fetcher=url_fetcher).write_pdf(str(output))
        return output

    if target_fmt == "docx":
        if not caps["docx_python_docx"]:
            raise RuntimeError("DOCX export unavailable: 'python-docx' is not installed.")
        import docx  # type: ignore
        from docx.oxml import OxmlElement  # type: ignore

        doc = docx.Document()
        for line in md_text.splitlines():
            m = HEADING_RE.match(line)
            if m:
                para = doc.add_heading(m.group(2), level=min(len(m.group(1)), 4))
            elif line.strip():
                para = doc.add_paragraph(line)
            else:
                continue
            if rtl:
                para._p.get_or_add_pPr().append(OxmlElement("w:bidi"))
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
    parser.add_argument("--template", "-t", default="breeze", help="Visual template name (default: breeze).")
    parser.add_argument("--palette", "-p", default="signature", help="Color palette name or 'signature'.")
    parser.add_argument("--list-templates", action="store_true", help="Print available templates and palettes.")
    parser.add_argument("--check-capabilities", action="store_true", help="Print export capabilities.")
    args = parser.parse_args()

    if args.check_capabilities:
        print(json.dumps({"capabilities": probe_export_capabilities()}, indent=2))
        return 0

    if args.list_templates:
        print(json.dumps(list_templates(), indent=2))
        return 0

    if not args.input_md or not args.output:
        parser.error("Provide input_md and --output, --list-templates, or --check-capabilities.")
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
            template=args.template,
            palette=args.palette,
        )
    except (RuntimeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"OK: exported {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

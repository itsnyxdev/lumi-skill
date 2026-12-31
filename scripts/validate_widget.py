#!/usr/bin/env python3
"""Validate single-file, zero-dependency, M3 Expressive Lumi HTML learning widgets."""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

EXTERNAL_URL_RE = re.compile(r"^\s*(?:https?:)?//", re.IGNORECASE)
CSS_IMPORT_EXTERNAL_RE = re.compile(
    r"@import\s+(?:url\(\s*['\"]?|['\"])(?:https?:)?//[^)'\"\s]+",
    re.IGNORECASE,
)
CSS_URL_EXTERNAL_RE = re.compile(
    r"url\(\s*['\"]?(?:https?:)?//[^)'\"\s]+",
    re.IGNORECASE,
)
INTERACTIVE_TAGS = {"button", "input", "select", "textarea"}
INTERACTIVE_ROLES = {"tab", "slider", "switch", "button", "radio", "checkbox"}
THEME_TOKEN_RE = re.compile(r"--md-sys-color-[a-z0-9-]+|--primary\b")
REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion\s*:\s*reduce", re.IGNORECASE)


class _WidgetHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.has_html = False
        self.has_head = False
        self.has_body = False
        self.has_style = False
        self.has_script = False
        self.has_viewport = False
        self.html_attrs: dict[str, str] = {}
        self.external_refs: list[str] = []
        self.interactive_count = 0
        self.style_chunks: list[str] = []
        self._in_style = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if t == "html":
            self.has_html = True
            self.html_attrs = attr_map
        elif t == "head":
            self.has_head = True
        elif t == "body":
            self.has_body = True
        elif t == "style":
            self.has_style = True
            self._in_style = True
        elif t == "script":
            self.has_script = True
            src = attr_map.get("src", "")
            if src and EXTERNAL_URL_RE.match(src):
                self.external_refs.append(f"<script src=\"{src}\">")
        elif t == "link":
            href = attr_map.get("href", "")
            if href and EXTERNAL_URL_RE.match(href):
                self.external_refs.append(f"<link href=\"{href}\">")
        elif t == "meta":
            if attr_map.get("name", "").lower() == "viewport":
                self.has_viewport = True

        if t in INTERACTIVE_TAGS:
            self.interactive_count += 1
        elif attr_map.get("role", "").lower() in INTERACTIVE_ROLES:
            self.interactive_count += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "style":
            self._in_style = False

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.style_chunks.append(data)


def validate_widget_html(html_text: str, require_rtl: bool = False) -> list[str]:
    """Validate an HTML widget string and return a list of error messages."""
    errors: list[str] = []
    if not html_text.strip():
        return ["Widget HTML file is empty."]

    if "<!doctype html>" not in html_text.lower():
        errors.append("Missing required '<!DOCTYPE html>' declaration.")

    parser = _WidgetHTMLParser()
    try:
        parser.feed(html_text)
        parser.close()
    except Exception as exc:  # pragma: no cover - defensive
        errors.append(f"HTML parse error: {exc}")
        return errors

    for flag, label in (
        (parser.has_html, "<html>"),
        (parser.has_head, "<head>"),
        (parser.has_body, "<body>"),
        (parser.has_style, "<style>"),
        (parser.has_script, "<script>"),
        (parser.has_viewport, '<meta name="viewport">'),
    ):
        if not flag:
            errors.append(f"Missing required {label} element.")

    direction = parser.html_attrs.get("dir", "").lower()
    lang = parser.html_attrs.get("lang", "").strip()
    if direction not in {"rtl", "ltr"}:
        errors.append("<html> must declare dir=\"rtl\" or dir=\"ltr\".")
    if not lang:
        errors.append("<html> must declare a non-empty lang attribute (e.g., lang=\"fa\" or lang=\"en\").")
    if require_rtl and direction != "rtl":
        errors.append(f"Expected RTL widget (dir=\"rtl\"), got dir=\"{direction or 'missing'}\".")

    for ref in parser.external_refs:
        errors.append(f"External dependency not allowed in offline widget: {ref}")

    all_css = "\n".join(parser.style_chunks)
    for match in CSS_IMPORT_EXTERNAL_RE.finditer(all_css):
        errors.append(f"External CSS @import not allowed in offline widget: {match.group(0)}")
    for match in CSS_URL_EXTERNAL_RE.finditer(all_css):
        errors.append(f"External CSS url() not allowed in offline widget: {match.group(0)}")

    if parser.interactive_count < 1:
        errors.append("Widget must include at least one interactive control (<button>, <input>, <select>, or ARIA role).")

    if not THEME_TOKEN_RE.search(all_css):
        errors.append("Widget CSS should define M3 Expressive or Lumi color tokens (--md-sys-color-* or --primary).")

    if not REDUCED_MOTION_RE.search(all_css):
        errors.append("Widget CSS must respect '@media (prefers-reduced-motion: reduce)'.")

    return errors


def validate_widget_file(path: Path, require_rtl: bool = False) -> list[str]:
    if not path.is_file():
        return [f"Widget file not found: {path}"]
    return validate_widget_html(path.read_text(encoding="utf-8"), require_rtl=require_rtl)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Lumi single-file M3 Expressive HTML widgets.")
    parser.add_argument("widget_html", type=Path, help="Path to the HTML widget file.")
    parser.add_argument("--rtl", action="store_true", help="Enforce dir=\"rtl\" on <html>.")
    parser.add_argument("--json", action="store_true", help="Emit validation result as JSON.")
    args = parser.parse_args()

    errors = validate_widget_file(args.widget_html, require_rtl=args.rtl)
    if args.json:
        print(json.dumps({"file": str(args.widget_html), "valid": not errors, "errors": errors}, indent=2))
    elif errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
    else:
        print(f"OK: {args.widget_html} passed M3 Expressive widget validation.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

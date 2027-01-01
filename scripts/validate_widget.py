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
SURFACE_CONTAINER_RE = re.compile(r"--md-sys-color-surface-container(?:-[a-z]+)?\b")
DARK_THEME_RE = re.compile(r'data-theme\s*=\s*["\']dark["\']|prefers-color-scheme\s*:\s*dark', re.IGNORECASE)
EXPRESSIVE_TOKEN_RE = re.compile(r"color-mix\s*\(|--md-sys-shape-corner-[a-z0-9-]+", re.IGNORECASE)
REDUCED_MOTION_RE = re.compile(r"prefers-reduced-motion\s*:\s*reduce", re.IGNORECASE)
PURE_BLACK_RE = re.compile(r"#000(?:000)?(?![0-9a-fA-F])")
VH_100_RE = re.compile(r"\b100vh\b", re.IGNORECASE)
INTER_FONT_RE = re.compile(r"font-family\s*:[^;]*\b['\"]?Inter['\"]?\b", re.IGNORECASE)
TRANSITION_ALL_RE = re.compile(r"transition\s*:\s*all\b", re.IGNORECASE)
FOCUS_VISIBLE_RE = re.compile(r":focus-visible\b")
LEAKED_JARGON_RE = re.compile(
    r"\b(?:MD3\s+Expressive|Custom\s+Domain\s+Micro-App|MODEL_GENERATED|SOURCE_SUPPORTED|DERIVED)\b"
)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u26FF\u2700-\u27BF]")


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
        self.visible_text_chunks: list[str] = []
        self._in_style = False
        self._in_script = False
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if "style" in attr_map:
            self.style_chunks.append("inline {" + attr_map["style"] + "}")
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
            self._in_script = True
            src = attr_map.get("src", "")
            if src and EXTERNAL_URL_RE.match(src):
                self.external_refs.append(f"<script src=\"{src}\">")
        elif t == "title":
            self._in_title = True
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
        t = tag.lower()
        if t == "style":
            self._in_style = False
        elif t == "script":
            self._in_script = False
        elif t == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.style_chunks.append(data)
        elif not self._in_script and not self._in_title:
            self.visible_text_chunks.append(data)


SPRING_PAIR_RE = re.compile(
    r"var\(\s*(--md-sys-motion-spring-(?:fast|default|slow)-(?:spatial|effects))-duration\s*\)"
    r"\s+var\(\s*\1\s*\)"
)


def motion_errors(css: str) -> list[str]:
    """Validate explicit shorthands in the offline widget kit."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    errors = []
    token_file = Path(__file__).resolve().parents[1] / "references/widget/motion.css"
    token_pattern = r"(--md-sys-motion-spring-[\w-]+)\s*:\s*([^;{}]+)"
    canonical = dict(re.findall(token_pattern, token_file.read_text(encoding="utf-8")))
    for token, value in re.findall(token_pattern, css):
        if value.split() != canonical.get(token, "").split():
            errors.append(f"Unknown or modified spring token {token}")
    for selector, block in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        for declaration in block.split(";"):
            name, _, value = declaration.partition(":")
            name = name.strip().lower()
            if not re.fullmatch(r"(transition|animation)(-property|-timing-function|-duration|-delay)?", name):
                continue
            value = value.replace("!important", "").strip()
            if value == "none":
                continue
            for item in value.split(","):
                item = item.strip()
                if re.search(r"\b(progress|m3-wavy)\b", selector, re.I) and re.fullmatch(
                    r"[\w-]+\s+[\d.]+m?s\s+linear(?:\s+infinite)?", item
                ):
                    continue
                if "page" in selector and re.fullmatch(r"(?:opacity|[\w-]*fade[\w-]*) (?:90|210)ms linear", item):
                    continue
                prop, *rest = item.split(maxsplit=1) or [""]
                match = SPRING_PAIR_RE.fullmatch(rest[0]) if rest else None
                if not match or prop == "all" or name not in {"transition", "animation"}:
                    errors.append(f"Use an explicit property or animation with its matching spring pair: {item}")
                    continue
                key = match[1]
                if name == "transition" and (prop == "opacity" or prop.endswith("color")) and key.endswith("spatial"):
                    errors.append(f"Use a monotone effects spring for {prop}")
                for suffix in ("", "-duration"):
                    if not re.search(re.escape(key + suffix) + r"\s*:", css):
                        errors.append(f"Missing spring token {key}{suffix}")
    return errors


def validate_widget_html(html_text: str, require_rtl: bool = False, strict: bool = False) -> list[str]:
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

    if strict:
        if not SURFACE_CONTAINER_RE.search(all_css):
            errors.append("Strict M3 Expressive check: CSS must define '--md-sys-color-surface-container*' tonal surface tokens.")
        if not DARK_THEME_RE.search(all_css):
            errors.append('Strict M3 Expressive check: CSS must define dark mode tokens (data-theme="dark" or prefers-color-scheme: dark).')
        if not EXPRESSIVE_TOKEN_RE.search(all_css):
            errors.append("Strict M3 Expressive check: CSS should use color-mix() state layers or --md-sys-shape-corner-* shape tokens.")
        if PURE_BLACK_RE.search(all_css):
            errors.append("Strict anti-slop check: Avoid pure '#000'/'#000000' in CSS; use '--md-sys-color-scrim' or off-black tonal ink.")
        if VH_100_RE.search(all_css):
            errors.append("Strict anti-slop check: Replace '100vh' with '100dvh' to avoid mobile viewport jumps.")
        if INTER_FONT_RE.search(all_css):
            errors.append("Strict anti-slop check: Avoid generic 'Inter' in font-family; use a characterful paired font stack.")
        if TRANSITION_ALL_RE.search(all_css):
            errors.append("Strict anti-slop check: Avoid 'transition: all'; animate only explicit properties.")
        errors.extend(motion_errors(all_css))
        if not FOCUS_VISIBLE_RE.search(all_css):
            errors.append("Strict anti-slop check: CSS must define ':focus-visible' styling for keyboard accessibility.")
        visible_text = " ".join(parser.visible_text_chunks)
        jargon_match = LEAKED_JARGON_RE.search(visible_text)
        if jargon_match:
            errors.append(
                f"Strict anti-slop check: Remove leaked scaffolding token '{jargon_match.group(0)}' from visible copy "
                "(keep machine tags in data-grounding attributes)."
            )
        emoji_match = EMOJI_RE.search(visible_text)
        if emoji_match:
            errors.append(f"Strict anti-slop check: Avoid emoji glyph '{emoji_match.group(0)}' in UI text; use inline SVG icons.")

    return errors


def validate_widget_file(path: Path, require_rtl: bool = False, strict: bool = False) -> list[str]:
    if not path.is_file():
        return [f"Widget file not found: {path}"]
    return validate_widget_html(path.read_text(encoding="utf-8"), require_rtl=require_rtl, strict=strict)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Lumi single-file M3 Expressive HTML widgets.")
    parser.add_argument("widget_html", type=Path, help="Path to the HTML widget file.")
    parser.add_argument("--rtl", action="store_true", help="Enforce dir=\"rtl\" on <html>.")
    parser.add_argument("--strict", action="store_true", help="Enforce full M3 Expressive surface, dark mode, and shape/state-layer checks.")
    parser.add_argument("--json", action="store_true", help="Emit validation result as JSON.")
    args = parser.parse_args()

    errors = validate_widget_file(args.widget_html, require_rtl=args.rtl, strict=args.strict)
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

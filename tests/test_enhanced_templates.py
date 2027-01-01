"""Automated audit suite for promoted enhanced Lumi templates."""

from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
TEMPLATES = ("breeze", "folio", "spark", "chalk", "sketch", "margin")

REQUIRED_DIAG_TOKENS = (
    "--diag-bg",
    "--diag-node-fill",
    "--diag-node-stroke",
    "--diag-primary-fill",
    "--diag-primary-stroke",
    "--diag-primary-text",
    "--diag-secondary-fill",
    "--diag-secondary-stroke",
    "--diag-secondary-text",
    "--diag-accent-fill",
    "--diag-accent-stroke",
    "--diag-accent-text",
    "--diag-group-fill",
    "--diag-group-stroke",
    "--diag-edge",
    "--diag-edge-muted",
    "--diag-text",
    "--diag-text-muted",
    "--diag-radius",
    "--diag-stroke-w",
    "--diag-edge-w",
    "--diag-font",
    "--diag-font-mono",
)

REQUIRED_DIAG_CLASSES = (
    ".diag-canvas",
    ".diag-group",
    ".diag-group-label",
    ".diag-node",
    ".diag-node-primary",
    ".diag-node-secondary",
    ".diag-node-accent",
    ".diag-terminal",
    ".diag-decision",
    ".diag-io",
    ".diag-badge",
    ".diag-edge",
    ".diag-edge-primary",
    ".diag-edge-dashed",
    ".diag-arrow",
    ".diag-title",
    ".diag-label",
    ".diag-sublabel",
    ".diag-mono",
)

PERSIAN_FONTS = {
    "breeze": ("Vazirmatn", "Estedad"),
    "folio": ("Markazi Text",),
    "spark": ("Normal Sans", "IBM Plex Sans"),
    "chalk": ("Sahel",),
    "sketch": ("Vazirmatn", "Noto Kufi Arabic"),
    "margin": ("Arad", "Source Sans 3", "Inconsolata"),
}


def strip_css_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)


def extract_css_var(css: str, name: str) -> str | None:
    m = re.search(rf"{re.escape(name)}\s*:\s*([^;]+);", css)
    return m.group(1).strip() if m else None


def hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore[return-value]


def rel_luminance(hex_color: str) -> float:
    def ch(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(hex_color)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = rel_luminance(fg), rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


class TestEnhancedTemplateMigration(unittest.TestCase):
    def test_legacy_removed_and_enhanced_promoted(self) -> None:
        self.assertFalse((TEMPLATES_DIR / "enhanced").exists(), "templates/enhanced/ should be removed")
        for legacy in ("_base.css", "palettes.css", *(f"{t}.css" for t in TEMPLATES)):
            self.assertFalse((TEMPLATES_DIR / legacy).exists(), f"Legacy file should be removed: templates/{legacy}")
        self.assertTrue(
            (TEMPLATES_DIR / "samples" / "widget-m3-expressive-fa.html").is_file(),
            "Widget sample must remain intact",
        )
        for tpl in TEMPLATES:
            for fn in ("DESIGN.md", "template.css", "sample.html", "style-guide.html"):
                self.assertTrue((TEMPLATES_DIR / tpl / fn).is_file(), f"Missing templates/{tpl}/{fn}")


class TestDiagramThemes(unittest.TestCase):
    def test_diag_tokens_classes_and_mermaid_spec(self) -> None:
        for tpl in TEMPLATES:
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            design = (TEMPLATES_DIR / tpl / "DESIGN.md").read_text(encoding="utf-8")
            with self.subTest(template=tpl):
                for tok in REQUIRED_DIAG_TOKENS:
                    self.assertIn(f"{tok}:", css, f"Missing token {tok} in {tpl}/template.css")
                for cls in REQUIRED_DIAG_CLASSES:
                    self.assertIn(cls, css, f"Missing class {cls} in {tpl}/template.css")
                self.assertIn("themeVariables", design, f"Missing Mermaid themeVariables in {tpl}/DESIGN.md")

                if tpl == "chalk":
                    for fill_tok in (
                        "--diag-bg",
                        "--diag-node-fill",
                        "--diag-primary-fill",
                        "--diag-secondary-fill",
                        "--diag-accent-fill",
                        "--diag-group-fill",
                    ):
                        val = extract_css_var(css, fill_tok)
                        self.assertEqual(val.upper() if val else "", "#FFFFFF", f"chalk {fill_tok} must be #FFFFFF")

                for family in ("primary", "secondary", "accent"):
                    fg = extract_css_var(css, f"--diag-{family}-text")
                    bg = extract_css_var(css, f"--diag-{family}-fill")
                    self.assertIsNotNone(fg)
                    self.assertIsNotNone(bg)
                    if fg and bg and fg.startswith("#") and bg.startswith("#"):
                        ratio = contrast_ratio(fg, bg)
                        self.assertGreaterEqual(ratio, 4.5, f"{tpl} diag {family} contrast {ratio:.2f}:1 < 4.5:1")

    def test_sample_and_style_guide_use_themed_svgs(self) -> None:
        for tpl in TEMPLATES:
            for fn in ("sample.html", "style-guide.html"):
                html = (TEMPLATES_DIR / tpl / fn).read_text(encoding="utf-8")
                with self.subTest(template=tpl, file=fn):
                    self.assertRegex(html, r'<svg[^>]*role="img"', f"Missing role='img' SVG in {tpl}/{fn}")
                    self.assertIn("diag-", html, f"No .diag-* SVG classes used in {tpl}/{fn}")


class TestPersianTypographyAndCSSDiscipline(unittest.TestCase):
    def test_persian_fonts_rtl_reset_and_bidi(self) -> None:
        for tpl in TEMPLATES:
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            with self.subTest(template=tpl):
                for tok in ("--font-rtl-display", "--font-rtl-body", "--font-rtl-ui"):
                    self.assertIn(f"{tok}:", css, f"Missing {tok} in {tpl}/template.css")
                self.assertIn('html[dir="rtl"]', css)
                self.assertRegex(css, r'letter-spacing:\s*0\s*;', f"Missing RTL letter-spacing: 0 in {tpl}")
                self.assertIn(".bidi-ltr", css)
                for fn in ("sample.html", "style-guide.html"):
                    html = (TEMPLATES_DIR / tpl / fn).read_text(encoding="utf-8")
                    self.assertIn("template.css", html)
                    self.assertIn("fonts.css", css)
                    source = (TEMPLATES_DIR / tpl / "fonts.css").read_text(encoding="utf-8")
                    self.assertIn("https://cdn.jsdelivr.net/", source)
                    self.assertNotIn("data:font/", source)
                    for font in PERSIAN_FONTS[tpl]:
                        self.assertIn(font, source, f"Missing font {font} in {tpl}/{fn}")

    def test_zero_important_balanced_braces_and_spacing_tokens(self) -> None:
        for tpl in TEMPLATES:
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            with self.subTest(template=tpl):
                self.assertNotIn("!important", css, f"Found !important in {tpl}/template.css")
                self.assertEqual(css.count("{"), css.count("}"), f"Unbalanced braces in {tpl}/template.css")
                self.assertIn("--space-1:", css)
                self.assertIn("--space-4:", css)

    def test_distinct_typography_and_no_banned_fonts(self) -> None:
        expected_display = {
            "breeze": "Estedad",
            "folio": "Source Serif 4",
            "spark": "IBM Plex Sans",
            "chalk": "Sahel",
            "sketch": "Noto Kufi Arabic",
            "margin": "Source Sans 3",
        }
        self.assertEqual(len(set(expected_display.values())), len(TEMPLATES), "Display fonts must be unique")
        banned_patterns = (
            r"['\"]Inter['\"]",
            r"family=Inter\b",
            r"['\"]Calibri['\"]",
            r"#6D28D9",
        )
        for tpl, font_name in expected_display.items():
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            with self.subTest(template=tpl):
                self.assertIn(font_name, css, f"Expected display font '{font_name}' in {tpl}/template.css")
                for pat in banned_patterns:
                    self.assertNotRegex(css, pat, f"Banned token {pat} found in {tpl}/template.css")
                for fn in ("sample.html", "style-guide.html"):
                    html = (TEMPLATES_DIR / tpl / fn).read_text(encoding="utf-8")
                    for pat in banned_patterns:
                        self.assertNotRegex(html, pat, f"Banned token {pat} found in {tpl}/{fn}")
        master_design = (TEMPLATES_DIR / "DESIGN.md").read_text(encoding="utf-8")
        for pat in banned_patterns:
            self.assertNotRegex(master_design, pat, f"Banned token {pat} found in templates/DESIGN.md")

    def test_live_shared_palettes_and_exporter_css_parity(self) -> None:
        shared_palettes = ("sky", "matcha", "latte", "berry", "coral")
        required_exporter_selectors = (
            ".source-tag",
            ".callout-note",
            ".callout-warning",
            ".answer-box",
            ".task-list",
            ".page-break",
        )
        for tpl in TEMPLATES:
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            sg = (TEMPLATES_DIR / tpl / "style-guide.html").read_text(encoding="utf-8")
            with self.subTest(template=tpl):
                for sel in required_exporter_selectors:
                    self.assertIn(sel, css, f"Missing exporter selector {sel} in {tpl}/template.css")
                if tpl == "chalk":
                    self.assertIn(':root[data-palette]', css, "chalk must explicitly lock [data-palette]")
                else:
                    for pal in shared_palettes:
                        self.assertIn(
                            f':root[data-palette="{pal}"]',
                            css,
                            f"Missing live shared palette override '{pal}' in {tpl}/template.css",
                        )
                    self.assertIn('id="paletteSelect"', sg, f"Missing live palette switcher in {tpl}/style-guide.html")

        # Archetype-specific structural assertions
        sketch_css = strip_css_comments((TEMPLATES_DIR / "sketch" / "template.css").read_text(encoding="utf-8"))
        self.assertIn(".title-block", sketch_css)
        self.assertIn(".answer-box-grid", sketch_css)
        self.assertIn(".answer-box-blank", sketch_css)
        self.assertRegex(sketch_css, r"\.exercise-block\s*\{[^}]*break-inside:\s*avoid")

        margin_css = strip_css_comments((TEMPLATES_DIR / "margin" / "template.css").read_text(encoding="utf-8"))
        self.assertIn(".is-blank-cues", margin_css)
        cornell_row_blocks = re.findall(r"(?m)^\.cornell-row\s*\{([^}]*)\}", margin_css)
        for block in cornell_row_blocks:
            self.assertNotIn("break-inside: avoid", block, "margin .cornell-row must allow cross-page breaks")

        breeze_css = strip_css_comments((TEMPLATES_DIR / "breeze" / "template.css").read_text(encoding="utf-8"))
        self.assertIn(".thesis-plate", breeze_css)

        folio_css = strip_css_comments((TEMPLATES_DIR / "folio" / "template.css").read_text(encoding="utf-8"))
        self.assertIn(".chapter-num", folio_css)
        self.assertEqual((extract_css_var(folio_css, "--bg") or "").upper(), "#FFFFFF")

        spark_css = strip_css_comments((TEMPLATES_DIR / "spark" / "template.css").read_text(encoding="utf-8"))
        self.assertIn(".sec-num", spark_css)


class TestPDFAndWCAG22(unittest.TestCase):
    def test_chalk_bilingual_sheets(self) -> None:
        root = TEMPLATES_DIR / "chalk"
        for name in ("sample", "style-guide"):
            self.assertEqual((root / f"{name}.html").read_bytes(), (root / f"{name}-ltr.html").read_bytes())
            for direction, language in (("rtl", "fa"), ("ltr", "en")):
                with self.subTest(name=name, direction=direction):
                    html = (root / f"{name}-{direction}.html").read_text(encoding="utf-8")
                    self.assertIn(f'lang="{language}"', html)
                    self.assertIn(f'dir="{direction}"', html)
                    self.assertIn('href="template.css"', html)
                    self.assertNotIn("fonts.googleapis.com", html)

    def test_dual_engine_pdf_rules(self) -> None:
        for tpl in TEMPLATES:
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            with self.subTest(template=tpl):
                self.assertIn("@media print", css)
                self.assertIn("@page", css)
                self.assertIn("@page :first", css)
                self.assertIn("orphans:", css)
                self.assertIn("widows:", css)
                self.assertIn("table-header-group", css)
                self.assertIn("bookmark-level:", css)
                self.assertIn(".skip-link", css)
                # Ensure no standalone outer `table { ... break-inside: avoid ... }` rule exists
                outer_table_blocks = re.findall(r"(?m)^table\s*\{([^}]*)\}", css)
                for block in outer_table_blocks:
                    self.assertNotIn("break-inside: avoid", block, f"Outer table has break-inside: avoid in {tpl}")

    def test_wcag22_accessibility_and_media_queries(self) -> None:
        for tpl in TEMPLATES:
            css = strip_css_comments((TEMPLATES_DIR / tpl / "template.css").read_text(encoding="utf-8"))
            with self.subTest(template=tpl):
                self.assertIn("prefers-reduced-motion: reduce", css)
                self.assertIn("prefers-contrast: more", css)
                self.assertIn("forced-colors: active", css)
                self.assertIn(".skip-link", css)
                self.assertIn(".sr-only", css)
                for fn in ("sample.html", "style-guide.html"):
                    html = (TEMPLATES_DIR / tpl / fn).read_text(encoding="utf-8")
                    self.assertIn('class="skip-link"', html, f"Missing skip-link in {tpl}/{fn}")
                    self.assertIn('id="main-content"', html, f"Missing #main-content in {tpl}/{fn}")
                    self.assertIn('aria-live="polite"', html, f"Missing aria-live status in {tpl}/{fn}")
                    # Every <th> must specify scope="col" or scope="row"
                    th_tags = re.findall(r"<th\b[^>]*>", html)
                    self.assertGreater(len(th_tags), 0, f"Expected tables in {tpl}/{fn}")
                    for tag in th_tags:
                        self.assertRegex(tag, r'scope="(col|row)"', f"Missing scope on <th> in {tpl}/{fn}: {tag}")
                    # Every role="img" SVG must have <title> and <desc>
                    for svg in re.findall(r'<svg\b[^>]*role="img"[^>]*>.*?</svg>', html, flags=re.DOTALL):
                        self.assertIn("<title", svg, f"Missing <title> on role='img' SVG in {tpl}/{fn}")
                        self.assertIn("<desc", svg, f"Missing <desc> on role='img' SVG in {tpl}/{fn}")

    def test_optional_live_pdf_export(self) -> None:
        has_wp = importlib.util.find_spec("weasyprint") is not None
        chrome = shutil.which("chromium") or shutil.which("google-chrome") or shutil.which("chromium-browser")
        if not has_wp and not chrome:
            self.skipTest("Neither weasyprint nor chromium is installed in this environment")
        sample = TEMPLATES_DIR / "breeze" / "sample.html"
        with tempfile.TemporaryDirectory() as tmp:
            pdf_out = Path(tmp) / "breeze.pdf"
            if has_wp:
                import weasyprint  # type: ignore

                weasyprint.HTML(filename=str(sample)).write_pdf(str(pdf_out))
            else:
                flags = ["--headless", "--disable-gpu"]
                if os.environ.get("GITHUB_ACTIONS") == "true":
                    # Hosted runners can disable the user namespaces Chromium needs.
                    flags.append("--no-sandbox")
                subprocess.run(
                    [chrome, *flags, f"--print-to-pdf={pdf_out}", sample.as_uri()],
                    check=True,
                )
            self.assertTrue(pdf_out.is_file() and pdf_out.stat().st_size > 1024)


if __name__ == "__main__":
    unittest.main()

# Breeze · Technical reading brief

Breeze presents one question at a time. The opening statement sits on a pale blue field. The rest of the page gives the reader room to follow an argument, compare cases or work through a problem.

## Files and structure

- [Persian specimen](sample-rtl.html) and [English specimen](sample-ltr.html) demonstrate the same content. The three pages are an example, not a length limit or a prescribed lesson plan.
- [راهنمای طراحی](style-guide-rtl.html) and [Design guide](style-guide-ltr.html) show type roles, colour, spacing and examples. The screen controls switch language files or preview another palette. The unqualified HTML names mirror the LTR files.
- Load `template.css` with its sibling `fonts/` directory. Set the document language, direction, `data-template="breeze"` and `data-palette="glacier"` on the root.
- Use a `main.doc-shell` with one H1. A `.doc-body` accepts arbitrary flowing content. For a curated page opening, wrap an independent section in `.sheet` and place its topic and position in `.running`. Consecutive sheets start on fresh printed pages. Long sheets flow onto subsequent pages.

## Type and measure

Estedad 700 sets headings and the main result. Vazirmatn 400 sets body text, with 600–700 for emphasis. Both variable fonts include Latin glyphs and are available under the OFL. Code uses the system monospace. Persian and English use a unitless line height of **1.6** at every size, including captions and code.

The 2 CSS pixel unit corresponds to 1.5 points at actual print size. Hairlines use a half unit. Spacing uses increments of 4 pixels. The page canvas is 760 pixels wide including 48 pixels of padding per side. Prose stops at 560 pixels and diagrams may span the column.

| Role | CSS pixels | Print points |
|---|---:|---:|
| Main title | 40 | 30 |
| Page title | 32 | 24 |
| Section | 24 | 18 |
| Finding | 20 | 15 |
| Lead | 18 | 13.5 |
| Body | 16 | 12 |
| Caption and code | 14 | 10.5 |
| Palette labels | 12 | 9 |

At 640 pixels and below, title sizes become 28, 24 and 20 pixels. Side padding drops to 16 pixels. The sample flow switches to a vertical SVG. Isolate inline Latin with `bdi`, use `dir="ltr"` for formulas and code, and preserve Persian half spaces.

## Glacier

| Role | Token | Colour |
|---|---|---|
| Screen canvas | `--bg` | #F5FAFD |
| Print paper | `--surface` | #FFFFFF |
| Table headings and code | `--surface-tonal` | #EAF3F8 |
| Main finding | `--primary-soft` | #DBF0FA |
| Dividers | `--border` | #C5D9E5 |
| Emphasis | `--primary` | #035E8C |
| Ink on tinted surfaces | `--primary-ink` | #064769 |
| Captions | `--text-muted` | #46586B |
| Main text | `--text` | #0F1D2B |

The five alternate palettes are sky, matcha, latte, berry and coral. The diagram kit follows each palette through `--diag-*` variables. Use shape, labels and line patterns alongside colour. Include a title and description in each SVG.

For Mermaid diagrams, read the active theme after loading the stylesheet.

```js
const styles = getComputedStyle(document.documentElement)
const token = name => styles.getPropertyValue('--diag-' + name).trim()
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: 'Vazirmatn, sans-serif',
    fontSize: '16px',
    background: token('bg'),
    primaryColor: token('primary-fill'),
    primaryBorderColor: token('primary-stroke'),
    primaryTextColor: token('primary-text'),
    lineColor: token('edge')
  }
})
```

## Reading and print

Use one `.thesis-plate` for the opening claim. Use `.callout-note`, `.callout-warning` and `.callout-example` for brief asides. A formula gets its own line. Keep table headers scoped and place code in `pre > code`. Use `.answer-box` for writing space and `details` for an answer that readers can reveal.

Print with Chromium at 100% on A4 with CSS page size and background graphics enabled. Page margins are 56 pixels vertically and 64 horizontally. Page numbers appear at the bottom. Short examples stay together, table headers repeat, and the sample solution is visible on paper. Allow the fonts to load before exporting.

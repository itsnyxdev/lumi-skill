# Lumi Visual Design System (`Template × Palette`)

Lumi uses standalone, enhanced **per-template directories** (`templates/<name>/`), each following a 4-file contract (`DESIGN.md`, `template.css`, `sample.html`, `style-guide.html`). Zero dependency on shared legacy base/palette CSS files. This specification is the index shared across:

- **HTML / CSS runtime** ([export_document.py](../scripts/export_document.py) + `templates/<name>/template.css`)
- **Figma** (Frame sizes, Auto Layout grids, Variable Collections & Modes)
- **External / Agent-chosen renderers** (Chromium/Playwright, WeasyPrint, Typst, LaTeX, Pandoc)

---

## 1. Semantic Token Contract

Every template consumes the same 12 semantic CSS custom properties (mapping 1-to-1 to a Figma Variable Collection):

| CSS Token | Figma Variable | Role |
|---|---|---|
| `--bg` | `color/bg` | Page background canvas (forced `#FFFFFF` in print) |
| `--surface` | `color/surface` | Primary card, sheet, or elevated container surface |
| `--surface-tonal` | `color/surface-tonal` | Subtle secondary fill (formulas, code blocks, table headers) |
| `--primary` | `color/primary` | Main structural accent, headings, active strokes, cue rules |
| `--primary-soft` | `color/primary-soft` | Soft tint behind definitions, active pills, and headers |
| `--secondary` | `color/secondary` | Supporting accent (tips, progress, checked states) |
| `--secondary-soft` | `color/secondary-soft` | Soft tint behind tips and easy/completed badges |
| `--accent` | `color/accent` | Attention accent (pitfalls, traps, challenging tasks) |
| `--accent-soft` | `color/accent-soft` | Soft tint behind warnings and pitfall boxes |
| `--text` | `color/text` | Primary body copy ink |
| `--text-muted` | `color/text-muted` | Metadata, captions, source tags, running headers |
| `--border` | `color/border` | Dividers, table rules, and container borders |

---

## 2. Color Palettes (5 Shared + 6 Signature)

### Shared Palettes (usable with any color template)

| Palette | Character | `--bg` | `--surface` | `--surface-tonal` | `--primary` | `--primary-soft` | `--secondary` | `--secondary-soft` | `--accent` | `--accent-soft` | `--text` | `--text-muted` | `--border` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `sky` | Lumi Brand Light Blue | `#F8FBFF` | `#FFFFFF` | `#EFF6FF` | `#0284C7` | `#E0F2FE` | `#0EA5E9` | `#E0F7FF` | `#D97706` | `#FEF3C7` | `#0F172A` | `#475569` | `#CBD5E1` |
| `matcha` | Calm Sage / Matcha | `#F7FAF7` | `#FFFFFF` | `#EEF4EE` | `#3F704D` | `#E3F0E6` | `#5B8C7B` | `#E2F1EC` | `#C2410C` | `#FFEDD5` | `#1A241D` | `#4E5E52` | `#CFDCD1` |
| `latte` | Warm Cream Paper | `#FBF8F3` | `#FFFFFF` | `#F3ECE1` | `#8C5A3C` | `#F5E9DF` | `#6B7B5E` | `#EAEFE5` | `#B45309` | `#FEF3C7` | `#2B211A` | `#6B5B4E` | `#DFD3C3` |
| `berry` | Modern Soft Violet | `#FAF8FF` | `#FFFFFF` | `#F3EEFC` | `#6D28D9` | `#EDE9FE` | `#0D9488` | `#CCFBF1` | `#BE185D` | `#FCE7F3` | `#1E1B2E` | `#5B5470` | `#DDD6FE` |
| `coral` | Energetic Peach / Coral | `#FFF9F7` | `#FFFFFF` | `#FCEEE9` | `#DC5B42` | `#FEE6E0` | `#0F766E` | `#CCFBF1` | `#B45309` | `#FEF3C7` | `#261A17` | `#6B524C` | `#EAD5CE` |

### Signature Palettes (default per template when `palette = "signature"`)

| Template | Signature Palette | `--bg` | `--surface` | `--surface-tonal` | `--primary` | `--primary-soft` | `--secondary` | `--secondary-soft` | `--accent` | `--accent-soft` | `--text` | `--text-muted` | `--border` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `breeze` | `glacier` | `#F8FAFC` | `#FFFFFF` | `#F1F5F9` | `#0284C7` | `#E0F2FE` | `#0D9488` | `#CCFBF1` | `#D97706` | `#FEF3C7` | `#0F172A` | `#475569` | `#E2E8F0` |
| `folio` | `oxford` | `#FFFFFF` | `#FAF9F6` | `#F3F4F6` | `#1E3A5F` | `#EEF2F7` | `#8C6239` | `#FBF6F0` | `#9F1239` | `#FFF1F2` | `#111827` | `#4B5563` | `#D1D5DB` |
| `spark` | `amber` | `#FFFFFF` | `#FFFBEB` | `#F4F4F5` | `#B45309` | `#FEF3C7` | `#27272A` | `#E4E4E7` | `#DC2626` | `#FEE2E2` | `#18181B` | `#52525B` | `#D4D4D8` |
| `chalk` | `graphite` *(locked)* | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#111111` | `#FFFFFF` | `#333333` | `#FFFFFF` | `#000000` | `#FFFFFF` | `#111111` | `#4A4A4A` | `#555555` |
| `sketch` | `cobalt` | `#FFFFFF` | `#F8FAFC` | `#F1F5F9` | `#2563EB` | `#DBEAFE` | `#059669` | `#D1FAE5` | `#EA580C` | `#FFEDD5` | `#0F172A` | `#475569` | `#CBD5E1` |
| `margin` | `linen` | `#FCFBF7` | `#FFFFFF` | `#F4F2EA` | `#4D7C5B` | `#ECF4EE` | `#8A6D46` | `#F7F1E8` | `#C2410C` | `#FFEDD5` | `#1F2421` | `#5C645E` | `#DDD8C8` |

> **Palette Lock Rule:** Selecting template `chalk` always resolves to `graphite` (even if another palette is requested) to preserve zero-fill economical printing.

---

## 3. Template Specifications

### `breeze` — Digital Study *(Default)*
- **Signature Palette:** `glacier`
- **Grid & Margins:** Single-column `max-width: 780px` on screen; A4 `18mm` margins in print.
- **Typography:** RTL `Vazirmatn` (`15.5px`, `line-height: 1.85`); LTR `Inter` (`15.5px`, `line-height: 1.65`); mono `Vazir Code` / `JetBrains Mono`.
- **Distinctive Elements:** Soft `14px` cards, pill topic header, `4px` `border-inline-start` callout accents, rounded tonal tables, subtle pill source tags.
- **Figma Frame:** Digital `840px` wide + A4 `595×842`, vertical Auto Layout (`gap: 20px`), 6 Variable Modes (`glacier` + 5 shared).

### `folio` — Official Academic Textbook
- **Signature Palette:** `oxford`
- **Grid & Margins:** Print-first A4 with wide outer note margin (`padding-inline-end: 3.5rem` on screen, `20mm 34mm 20mm 18mm` asymmetric print margins), crisp `2px–4px` corners, `@page` running header & page number footer.
- **Typography:** RTL `Vazirmatn` (`14.5px`, `line-height: 1.9`); LTR editorial serif `Source Serif 4` / `Georgia` for prose & headings + `Inter` for tables/labels.
- **Distinctive Elements:** Double-ruled `H1` chapter banner, top-and-bottom ruled definition/theorem boxes, formal proof/example frames ending with `∎`, LaTeX Booktabs tables (horizontal rules only, no vertical grid lines).
- **Figma Frame:** A4 `595×842`, asymmetric outer note column, Running Header/Footer component, Booktabs table component.

### `spark` — High-Density Exam Cheatsheet
- **Signature Palette:** `amber`
- **Grid & Margins:** 2-column A4 portrait (`column-count: 2`, `column-gap: 14px`, vertical rule, `10mm` print margins); `column-span: all` slim header banner; collapses to 1 column under `640px`.
- **Typography:** Compact `12px` (`9pt` print), RTL `line-height: 1.55`, LTR `line-height: 1.4`, `11px` monospace blocks.
- **Distinctive Elements:** Colored ribbon `H2` bars (`6px` radius), compact formula strips, ultra-dense high-contrast tables, slim pitfall bars, strict `break-inside: avoid` across columns/pages.
- **Figma Frame:** A4 `595×842`, `28px` margin, 2-column grid (`gutter: 14px`), `Ribbon H2`, `Formula Strip`, `Compact Table`.

### `chalk` — Economical B&W Print *(Locked Monochrome)*
- **Signature Palette:** `graphite` (locked, zero fills)
- **Grid & Margins:** Single-column A4 with `15mm` margins, sharp `2px` corners.
- **Typography:** `14px` (`10pt` print), RTL `line-height: 1.75`, LTR `line-height: 1.55`, `#000000` headings, `#111111` body, `#4A4A4A` muted (no faint grays that vanish in toner-save mode).
- **Distinctive Elements:** Zero background fills everywhere — blocks are differentiated purely by **stroke semantics**:
  - `definition`: `3px solid` start border
  - `formula`: `3px double` outer frame
  - `pitfall`: `1.5px dashed` border
  - `tip`: `1.5px dotted` border
  - Tables: horizontal rules only, white header with thick bottom border.
- **Figma Frame:** A4 `595×842`, `42px` margin, stroke-only component variants (`Solid / Dashed / Dotted / Double`).

### `sketch` — Practice Workbook
- **Signature Palette:** `cobalt`
- **Grid & Margins:** Generous single-column layout (`max-width: 780px`), `10px` radius, `16mm` A4 print margins, score/date metadata strip under header, automatic page break before the Answer Key.
- **Typography:** `15px`, RTL `line-height: 1.8`, LTR `line-height: 1.6`.
- **Distinctive Elements:** Circular/pill exercise badges on `H3`, difficulty tags, `16px` square checkboxes for task lists, lined writing `.answer-box` (`repeating-linear-gradient` + `1.5px dashed`), subtle hint strips, `.page-break` separating the Answer Key.
- **Figma Frame:** A4 `595×842`, `Exercise Card` component with S/M/L `Lined Answer Box` variants + separate `Answer Key` frame.

### `margin` — Cornell Notes
- **Signature Palette:** `linen`
- **Grid & Margins:** 3-zone logical layout that auto-flips cleanly between RTL and LTR:
  1. Top metadata header
  2. Two-column CSS Grid (`28%` Cue at `inline-start` + `72%` Notes at `inline-end`, divided by `2px solid var(--primary)`)
  3. Full-width bottom Summary footer box
- **Typography:** Notes `14.5px` (RTL `1.8`, LTR `1.6`); Cue `13.5px` weight `600` in `--primary`.
- **Distinctive Elements:** Smart automatic alignment in `export_document.py` (`H2` -> Cue column, following content -> aligned Notes column, final `Summary`/`خلاصه` heading or `> [!SUMMARY]` -> bottom Summary box).
- **Figma Frame:** A4 `595×842`, Auto Layout split `28% / 72%` + bottom Summary footer, horizontally flippable for RTL/LTR.

---

## 4. Markdown Block Conventions

Lumi's Markdown exporter (`scripts/export_document.py`) and external renderer guides share these clean Markdown extensions:

| Feature | Markdown Syntax | HTML Output |
|---|---|---|
| Definition callout | `> [!NOTE] Title` | `<div class="callout callout-note">` |
| Tip callout | `> [!TIP] Title` | `<div class="callout callout-tip">` |
| Pitfall / warning | `> [!WARNING] Title` | `<div class="callout callout-warning">` |
| Worked example | `> [!EXAMPLE] Title` | `<div class="callout callout-example">` |
| Formula block | `> [!FORMULA] Title` | `<div class="callout callout-formula">` |
| Summary block | `> [!SUMMARY] Title` | `<div class="callout callout-summary">` (bottom box in `margin`) |
| Checkboxes | `- [ ] Task` / `- [x] Done` | `<ul class="task-list"><li class="task-item">` |
| Answer box | `:::answer-sm` / `:::answer` / `:::answer-lg` | `<div class="answer-box answer-box-..."></div>` |
| Page break | `---pagebreak---` | `<div class="page-break"></div>` |
| Source citation | `[Source: p.14]` | `<span class="source-tag">[Source: p.14]</span>` |
| Highlight | `==key term==` | `<mark>key term</mark>` |

---

## 5. Shared Architecture Contracts (Diagrams, Persian RTL, PDF & WCAG 2.2 AA)

Every standalone template (`templates/{breeze,folio,spark,chalk,sketch,margin}/`) implements:

### Diagram, Shape & Flowchart Kit (`--diag-*` + `.diag-*`)
Each `template.css` defines `--diag-bg`, `--diag-node-fill`, `--diag-node-stroke`, `--diag-primary-{fill,stroke,text}`, `--diag-secondary-{fill,stroke,text}`, `--diag-accent-{fill,stroke,text}`, `--diag-group-{fill,stroke}`, `--diag-edge`, `--diag-edge-muted`, `--diag-text`, `--diag-text-muted`, `--diag-radius`, `--diag-stroke-w`, `--diag-edge-w`, `--diag-font`, `--diag-font-mono`, and reusable SVG classes (`.diag-canvas`, `.diag-group`, `.diag-group-label`, `.diag-node`, `.diag-node-primary`, `.diag-node-secondary`, `.diag-node-accent`, `.diag-terminal`, `.diag-decision`, `.diag-io`, `.diag-badge`, `.diag-edge`, `.diag-edge-primary`, `.diag-edge-dashed`, `.diag-arrow`, `.diag-title`, `.diag-label`, `.diag-sublabel`, `.diag-mono`). Each template's `DESIGN.md` includes a matching `mermaid.initialize({ theme: 'base', themeVariables: { ... } })` block.

### Distinct Persian Font Pairings
| Template | Persian Display | Persian Body | Persian UI / Tables | RTL Leading |
|---|---|---|---|---|
| `breeze` | `Vazirmatn` | `Vazirmatn` | `IBM Plex Sans Arabic` | `1.82` |
| `folio` | `Amiri` | `Noto Naskh Arabic` | `Vazirmatn` | `1.92` |
| `spark` | `IBM Plex Sans Arabic` | `IBM Plex Sans Arabic` | `IBM Plex Sans Arabic` | `1.62` |
| `chalk` | `Vazirmatn` | `Noto Naskh Arabic` | `Vazirmatn` | `1.85` |
| `sketch` | `Vazirmatn` | `Vazirmatn` | `IBM Plex Sans Arabic` | `1.85` |
| `margin` | `Amiri` | `Vazirmatn` | `Vazirmatn` | `1.82` |

All templates enforce `letter-spacing: 0` in RTL/`lang="fa"`, `hyphens: none; overflow-wrap: break-word;`, `tabular-nums`, and `.bidi-ltr` isolation.

### Dual-Engine PDF Optimization (Chromium/Playwright + WeasyPrint)
- `@page` A4 portrait margins with `@top-left` / `@top-right` running headers, `@bottom-center` pagination, and `@page :first` header suppression.
- `orphans` / `widows`, `thead { display: table-header-group; }`, `tfoot { display: table-footer-group; }`, and `tr` / `figure` / `pre` / `.callout-formula` / `.answer-box` break protection (never outer `table { break-inside: avoid; }`).
- WeasyPrint `bookmark-level: 1|2|3` PDF outlines on `.doc-title`/`h1`, `h2`, `h3`.
- `print-color-adjust: exact` on color templates; strict `#FFFFFF` zero-fill on `chalk`.

### WCAG 2.2 AA Accessibility Baseline
- `.skip-link` -> `#main-content` (`tabindex="-1"`), hidden in print.
- `.sr-only` utility + `#dirStatus` (`aria-live="polite"`) on direction toggle.
- `24px+` minimum interactive target sizing (`32px+` buttons) and `2px solid` `:focus-visible` outlines.
- `<th scope="col">` on all column headers and keyboard-focusable table scroll regions.
- Accessible content SVGs (`role="img"`, `aria-labelledby`, `<title>`, `<desc>`) and decorative icons (`aria-hidden="true" focusable="false"`).
- `@media (prefers-reduced-motion: reduce)`, `@media (prefers-contrast: more)`, and `@media (forced-colors: active)` with zero `!important`.

## 6. Non-HTML Renderer Mapping (Typst / LaTeX / Playwright)

- **Playwright / Chrome / WeasyPrint:** Load the generated self-contained HTML directly; `@page` and `@media print` rules are embedded inline.
- **Typst / LaTeX:** Mirror the template's exact margin geometry, font families, and active palette hex values from Section 2 & Section 3. Always preserve BiDi isolation (`#text(dir: ltr)` in Typst, `\textlatin{}` / `\LR{}` in XeLaTeX) and Persian ZWNJ (`U+200C`).

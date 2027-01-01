# Lumi Visual Design System (`Template × Palette`)

Each template has a shared stylesheet, versioned CDN font declarations and a design guide. The repository also provides RTL and LTR specimens and style guides. HTML loads the original fonts online and uses system fallback fonts offline.

This specification is the index shared across:

- **HTML / CSS runtime** ([export_document.py](../scripts/export_document.py) + `templates/<name>/template.css`)
- **Figma** (Frame sizes, Auto Layout grids, Variable Collections & Modes)
- **External / Agent-chosen renderers** (Chromium/Playwright, WeasyPrint, Typst, LaTeX, Pandoc)

---

## 1. Semantic Token Contract

Every template implements the 12 semantic CSS custom properties (mapping 1-to-1 to a Figma Variable Collection):

| CSS Token | Figma Variable | Role |
|---|---|---|
| `--bg` | `color/bg` | Page background canvas (forced `#FFFFFF` in print) |
| `--surface` | `color/surface` | Primary elevated plate, sheet, or sheet-frame surface |
| `--surface-tonal` | `color/surface-tonal` | Subtle secondary fill (formulas, code blocks, table headers) |
| `--primary` | `color/primary` | Main structural accent, headings, active strokes, cue band/spine |
| `--primary-soft` | `color/primary-soft` | Soft tint behind focal plates, active states, and highlights |
| `--secondary` | `color/secondary` | Supporting structural ink / muted secondary accent |
| `--secondary-soft` | `color/secondary-soft` | Subtle supporting surface tint |
| `--accent` | `color/accent` | Attention / critical-limit accent (pitfalls, cautions, limits) |
| `--accent-soft` | `color/accent-soft` | Soft tint behind alerts or critical highlights (when filled) |
| `--text` | `color/text` | Primary body copy ink |
| `--text-muted` | `color/text-muted` | Metadata, captions, source tags, running headers |
| `--border` | `color/border` | Hairline dividers, table rules, and container borders |

---

## 2. Color Palettes (5 Shared + 6 Signature)

All 5 color templates (`breeze`, `folio`, `spark`, `sketch`, `margin`) ship live `:root[data-palette="sky|matcha|latte|berry|coral"]` CSS overrides directly inside `template.css` so `export_document.py --palette <name>` and every `style-guide.html` palette switcher change real rendered tokens without external files.

### Shared Palettes (usable with any color template)

| Palette | Character | `--bg` | `--surface` | `--surface-tonal` | `--primary` | `--primary-soft` | `--secondary` | `--secondary-soft` | `--accent` | `--accent-soft` | `--text` | `--text-muted` | `--border` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `sky` | Nordic Sky Blue | `#FFFFFF` | `#F3F8FD` | `#EAF2FA` | `#0369A1` | `#E2F2FC` | `#334E68` | `#EAF2FA` | `#9A3412` | `#FFEDD5` | `#0F1B2A` | `#46586C` | `#CEDBE8` |
| `matcha` | Botanical Sage | `#FFFFFF` | `#F4F9F5` | `#EBF2EC` | `#2E6041` | `#E4F0E7` | `#3E5447` | `#EBF2EC` | `#9A3412` | `#FFEDD5` | `#17221B` | `#4A5A4E` | `#CFDCD2` |
| `latte` | Archival Umber | `#FFFFFF` | `#FAF6F0` | `#F1EBE0` | `#7A4B2E` | `#F5EAE1` | `#594D43` | `#F1EBE0` | `#9A3412` | `#FEF3C7` | `#261E18` | `#5E5045` | `#DDD3C5` |
| `berry` | Editorial Mulberry | `#FFFFFF` | `#FAF6F8` | `#F2EBF0` | `#7A2454` | `#F6E7F0` | `#544650` | `#F2EBF0` | `#991B1B` | `#FEE2E2` | `#221920` | `#5A4B56` | `#DDD0D9` |
| `coral` | Terracotta Vermilion | `#FFFFFF` | `#FDF6F4` | `#F7ECE8` | `#B8402C` | `#FCEAE6` | `#594642` | `#F7ECE8` | `#991B1B` | `#FEE2E2` | `#241917` | `#5D4B47` | `#E2D2CD` |

> **Per-Template Discipline:** Each template adapts shared palette tokens to its own visual grammar — for example, `breeze` stays strictly monochromatic (one accent family only), `folio` removes fills behind theorems/remarks, `spark` reserves accent ink for section tabs and critical limits, and `margin` applies `--primary` to its solid cue column band (verified >= 5.6:1 contrast with white cue ink across all 6 palettes).

### Signature Palettes (default per template when `palette = "signature"`)

| Template | Signature Palette | `--bg` | `--surface` | `--surface-tonal` | `--primary` | `--primary-soft` | `--secondary` | `--secondary-soft` | `--accent` | `--accent-soft` | `--text` | `--text-muted` | `--border` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `breeze` | `glacier` *(one-blue)* | `#F5FAFD` | `#FFFFFF` | `#EAF3F8` | `#035E8C` | `#DBF0FA` | `#334E68` | `#EAF3F8` | `#0F1D2B` | `#E5ECF2` | `#0F1D2B` | `#46586B` | `#C5D9E5` |
| `folio` | `oxford` *(oxblood on white)* | `#FFFFFF` | `#FFFFFF` | `#F6F5F3` | `#7C2D36` | `#F6ECEB` | `#8A6232` | `#F5EFE4` | `#8C3218` | `#F9ECE7` | `#1C1917` | `#57504A` | `#DFDBD4` |
| `spark` | `amber` *(transit vermilion)* | `#FFFFFF` | `#FFFFFF` | `#F4F4F5` | `#C2410C` | `#FFF1EC` | `#3F3F46` | `#F4F4F5` | `#991B1B` | `#FEF2F2` | `#18181B` | `#52525B` | `#D4D4D8` |
| `chalk` | `graphite` *(locked zero-fill)* | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#000000` | `#FFFFFF` | `#4A4A4A` | `#FFFFFF` | `#000000` | `#FFFFFF` | `#1A1A1A` | `#4A4A4A` | `#666666` |
| `sketch` | `cobalt` | `#FFFFFF` | `#FFFFFF` | `#EEF3F7` | `#195594` | `#E8F2FC` | `#334E68` | `#EDF3F6` | `#9A3412` | `#FFEDD5` | `#152838` | `#46586C` | `#B1C2D1` |
| `margin` | `linen` *(white + solid pine)* | `#FFFFFF` | `#FFFFFF` | `#F3F6F4` | `#1F4E3D` | `#E9F2EC` | `#4E5A53` | `#F3F6F4` | `#9A4A2E` | `#F7ECE6` | `#1B221E` | `#4E5A53` | `#D4DCD7` |

> **Palette Lock Rule:** Selecting template `chalk` always resolves to `graphite` (even if another palette is requested) to preserve zero-fill economical printing and copier-proof contrast.

---

## 3. Template Specifications (6 Distinct Archetypes)

| Template | Archetype | Dials (`F / D / O`) | LTR Display / Body / Mono | Signature Element |
|---|---|---|---|---|
| `breeze` | Modern Technical Brief | `4 / 4 / 2` | Estedad / Vazirmatn / system monospace | A single reading column with glacier tints and a compact thesis |
| `folio` | Contemporary University Press | `9 / 6 / 2` | `Source Serif 4` / `Source Serif 4` / `IBM Plex Mono` *(only fully serif theme)* | Two-zone `.chapter-num` opener + adaptive press-marked scholia on pure white paper |
| `spark` | Transit-Timetable Reference | `5 / 9 / 1` | `Barlow Condensed` / `Barlow` / `JetBrains Mono` | Solid vermilion page-edge section tabs + condensed 2-column A4 two-sided grid |
| `chalk` | Worked problems | `6 / 6 / 1` | Sahel Black / Sahel Regular / system monospace | Paired reasoning and calculation with handwriting space |
| `sketch` | Engineering drawing workbook | `5 / 4 / 1` | Noto Kufi Arabic / Vazirmatn | Aligned drawing fields with a common origin and a 50 mm print check |
| `margin` | Active-Recall Cornell Sheet | `4 / 6 / 1` | `Source Sans 3` / `Source Sans 3` / `Inconsolata` | Writable light sage cue margin (`#F5F8F6`) + `2.5pt` pine spine + `70.0mm` dashed self-test fold line + blank-cue class mode |

### `breeze` — Modern Technical Brief *(Default)*
- **Glacier** uses a pale blue canvas, white paper, tonal fills for supporting material and deep blue for emphasis.
- **Sizing** follows a 2px (1.5pt) scale with fine rules. A4 margins are 56px vertically and 64px horizontally.
- **Typography** pairs CDN-hosted Estedad headings with Vazirmatn body text at 1.6 leading in both directions. Standalone HTML references versioned font URLs.
- **Examples** demonstrate the component set in both directions. Their pagination and subject matter are illustrative.

### `folio` — Contemporary University Press *(Only Fully Serif Theme)*
- **Signature Palette:** `oxford` — deep oxblood (`#7C2D36`) and antique brass (`#8A6232` / `#6E4C23`) on crisp `#FFFFFF` white paper.
- **Grid & Margins:** Asymmetric single-column A4 book grid (`24mm 28mm 26mm 34mm` LTR / `24mm 34mm 26mm 28mm` RTL via `@page rtl-page` → `148mm × 247mm` type area, localized running heads, `@page :first` suppression).
- **Typography:** CDN-hosted OFL-1.1 fonts (`fonts.css`) — LTR `Source Serif 4` + `IBM Plex Mono`; RTL `Markazi Text` (Variable `400..700`, `11.5pt` print, `1.85` RTL / `1.55` LTR leading).
- **Distinctive Elements:** Two-zone `.chapter-num` opener (`38pt` print) on page 1; adaptive `.margin-note` scholia (`200px` outer lane on `≥ 1120px` desktop, `10mm`-indented normal-flow scholia in A4 print and mobile); fill-free photocopy-proof press rules for theorems, proofs (`∎`), examples (`double` rule), remarks, and cautions (`▲` + overbar); Booktabs horizontal-only tables.

### `spark` — Transit-Timetable Reference *(Two-Sided A4 Cheatsheet)*
- **Signature Palette:** `amber` — neutral zinc ink (`#18181B`) with high-visibility transit vermilion (`#C2410C`) reserved exclusively for section numbers/tabs and critical limits (zero vermilion formula fills or routine status chips).
- **Grid & Margins:** 2-column A4 portrait (`10mm 9mm` print margins, `column-gap: 14px`, crisp vertical hairline divider) engineered to fit cleanly on **2 A4 sides**; collapses cleanly to 1 column under `680px`.
- **Typography:** LTR `Barlow Condensed` for headings, edge tabs, and dense tables (preventing narrow-column operator/code wraps) + `Barlow` body (`12.5px` screen / `8.2pt` print) + `JetBrains Mono`; RTL `IBM Plex Sans Arabic` + `Vazirmatn`.
- **Distinctive Elements:** Solid vermilion page-edge section tabs (`.sec-num` + `.edge-index-bar`), monochrome tonal formula strips, ultra-clean condensed reference tables, and critical-limit callout flags.

### `chalk` — Worked problems for photocopying

- **Graphite** keeps the paper and every fill white. A short rule marks the result.
- **Reading order** follows the reasoning and calculation together, one step per row. On phones each explanation precedes its equation.
- **Print** uses one A4 sheet per worked problem, with space for an independent attempt.
- **Type** uses Sahel Black for headings and Sahel Regular for prose. Keep equations left-to-right in both languages.

### `sketch` — Engineering drawing workbook

A student can overlay the solution on a drawing to check alignment. Keep the same origin and axis directions across the reference, 5 mm grid, plain sheet and solution in both languages. Print at actual size and measure the 50 mm scale before drawing.

Persian headings use Noto Kufi Arabic Bold. Vazirmatn sets the instructions and labels. The cobalt ink distinguishes construction marks, while stroke patterns preserve their meaning in grayscale.

### `margin` — Active-Recall Cornell Sheet *(Botanical Stationery Notebook)*
- **Signature Palette:** `linen` — pure `#FFFFFF` notes paper paired with a whisper-light writable sage cue margin (`--cue-bg: #F5F8F6`, <4% ink coverage, drops to white in B&W photocopy), deep pine (`#1F4E3D`) structural spine/fold-line ink, and warm rust (`#9A4A2E`) strictly for pitfalls.
- **Grid & Margins:** 3-zone logical layout with exact 1/3 A4 physical fold registration (`20mm` top/bottom, `18mm` binding margin for ISO 838 binder punches, `14mm` outer margin):
  1. Top session header (`18pt` print `.doc-title` + Essential Question `.doc-essential-q`)
  2. Two-column CSS Grid (`52mm` / `29.2%` writable Cue column at `inline-start` + `126mm` / `70.8%` Notes column at `inline-end`, separated by a `1pt` dashed **self-test fold line** at `70.0mm` from the binding edge)
  3. Full-width end-of-session Synthesis band, `7.5mm`-ruled write-in recall box, and mastery self-check
- **Typography:** CDN-hosted OFL-1.1 fonts (`fonts.css`) — RTL variable `Arad` (`11pt` print, `1.80` leading), LTR variable `Source Sans 3` (`11pt` print, `1.55` leading), and `Inconsolata` mono.
- **Distinctive Elements:** Pencil-writable light cue column anchored by a `2.5pt` pine binding spine; functional `70.0mm` dashed fold line (`✂`); toggleable **blank-cue class mode** (`.is-blank-cues`, `7.5mm` print / `28px` screen ruled lines); unboxed press-rule callouts (`NOTE`, `TIP`, `EXAMPLE`, `WARNING` with `▲` + overbar) distinguishable in 1-bit B&W photocopy; natural multi-page `.cornell-row` flow.

---

## 4. Markdown Block Conventions

Lumi's Markdown exporter ([export_document.py](../scripts/export_document.py)) and external renderer guides share these clean Markdown extensions:

| Feature | Markdown Syntax | HTML Output |
|---|---|---|
| Definition callout | `> [!NOTE] Title` | `<div class="callout callout-note">` |
| Tip callout | `> [!TIP] Title` | `<div class="callout callout-tip">` |
| Pitfall / warning | `> [!WARNING] Title` | `<div class="callout callout-warning">` |
| Worked example | `> [!EXAMPLE] Title` | `<div class="callout callout-example">` |
| Formula block | `> [!FORMULA] Title` | `<div class="callout callout-formula">` |
| Summary block | `> [!SUMMARY] Title` | `<div class="callout callout-summary">` (bottom box in `margin`) |
| Checkboxes | `- [ ] Task` / `- [x] Done` | `<ul class="task-list"><li class="task-item">` |
| Answer box | `:::answer-sm` / `:::answer` / `:::answer-lg` | `<div class="answer-box answer-box-..."></div>` *(plus `.answer-box-grid` & `.answer-box-blank` in `sketch`)* |
| Page break | `---pagebreak---` | `<div class="page-break"></div>` |
| Source citation | `[Source: p.14]` | `<span class="source-tag">[Source: p.14]</span>` |
| Highlight | `==key term==` | `<mark>key term</mark>` |

---

## 5. Shared Architecture Contracts (Diagrams, Persian RTL, PDF & WCAG 2.2 AA)

Every standalone template (`templates/{breeze,folio,spark,chalk,sketch,margin}/`) implements:

### Diagram, Shape & Flowchart Kit (`--diag-*` + `.diag-*`)
Each `template.css` defines all 23 `--diag-*` tokens (`--diag-bg`, `--diag-node-fill`, `--diag-node-stroke`, `--diag-primary-{fill,stroke,text}`, `--diag-secondary-{fill,stroke,text}`, `--diag-accent-{fill,stroke,text}`, `--diag-group-{fill,stroke}`, `--diag-edge`, `--diag-edge-muted`, `--diag-text`, `--diag-text-muted`, `--diag-radius`, `--diag-stroke-w`, `--diag-edge-w`, `--diag-font`, `--diag-font-mono`) and all 19 reusable SVG classes (`.diag-canvas`, `.diag-group`, `.diag-group-label`, `.diag-node`, `.diag-node-primary`, `.diag-node-secondary`, `.diag-node-accent`, `.diag-terminal`, `.diag-decision`, `.diag-io`, `.diag-badge`, `.diag-edge`, `.diag-edge-primary`, `.diag-edge-dashed`, `.diag-arrow`, `.diag-title`, `.diag-label`, `.diag-sublabel`, `.diag-mono`). Each template's `DESIGN.md` includes a matching `mermaid.initialize({ theme: 'base', themeVariables: { ... } })` block.

### Distinct Persian Font Pairings
| Template | Persian Display | Persian Body | Persian UI / Tables | RTL Leading |
|---|---|---|---|---|
| `breeze` | `Estedad` | `Vazirmatn` | `Vazirmatn` | `1.6` |
| `folio` | `Markazi Text` | `Markazi Text` | `Markazi Text` | `1.85` |
| `spark` | `IBM Plex Sans Arabic` | `IBM Plex Sans Arabic` | `IBM Plex Sans Arabic` | `1.60` |
| `chalk` | Sahel Black | Sahel Regular | Sahel | `1.75` |
| `sketch` | Noto Kufi Arabic | Vazirmatn | Vazirmatn | `1.80` |
| `margin` | `Arad` | `Arad` | `Arad` | `1.80` |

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
- `<th scope="col">` or `<th scope="row">` on all table headers and keyboard-focusable table scroll regions.
- Accessible content SVGs (`role="img"`, `aria-labelledby`, `<title>`, `<desc>`) and decorative icons (`aria-hidden="true" focusable="false"`).
- `@media (prefers-reduced-motion: reduce)`, `@media (prefers-contrast: more)`, and `@media (forced-colors: active)` with zero `!important`.

---

## 6. Non-HTML Renderer Mapping (Typst / LaTeX / Playwright)

- **Playwright / Chrome / WeasyPrint:** Load the generated self-contained HTML directly; `@page` and `@media print` rules are embedded inline.
- **Typst / LaTeX:** Mirror the template's exact margin geometry, font families, and active palette hex values from Section 2 & Section 3. Always preserve BiDi isolation (`#text(dir: ltr)` in Typst, `\textlatin{}` / `\LR{}` in XeLaTeX) and Persian ZWNJ (`U+200C`).

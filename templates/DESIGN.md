# Lumi Visual Design System (`Template × Palette`)

Lumi uses standalone, self-contained **per-template directories** (`templates/<name>/`), each following a 4-file contract (`DESIGN.md`, `template.css`, `sample.html`, `style-guide.html`). Zero dependency on shared legacy base or palette CSS files. Every template has a distinct structural archetype, its own zero-overlap typography stack, and a single unmistakable signature element so no two themes look like recolored variants of the same layout.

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
| `breeze` | `glacier` *(one-blue)* | `#FFFFFF` | `#F4F8FB` | `#EEF3F7` | `#035E8C` | `#E3F1F8` | `#334E68` | `#EEF3F7` | `#0F1D2B` | `#E5ECF2` | `#0F1D2B` | `#46586B` | `#D1DCE5` |
| `folio` | `oxford` *(oxblood on white)* | `#FFFFFF` | `#FFFFFF` | `#F6F5F3` | `#7C2D36` | `#F6ECEB` | `#8A6232` | `#F5EFE4` | `#8C3218` | `#F9ECE7` | `#1C1917` | `#57504A` | `#DFDBD4` |
| `spark` | `amber` *(transit vermilion)* | `#FFFFFF` | `#FFFFFF` | `#F4F4F5` | `#C2410C` | `#FFF1EC` | `#3F3F46` | `#F4F4F5` | `#991B1B` | `#FEF2F2` | `#18181B` | `#52525B` | `#D4D4D8` |
| `chalk` | `graphite` *(locked zero-fill)* | `#FFFFFF` | `#FFFFFF` | `#FFFFFF` | `#000000` | `#FFFFFF` | `#4A4A4A` | `#FFFFFF` | `#000000` | `#FFFFFF` | `#1A1A1A` | `#4A4A4A` | `#666666` |
| `sketch` | `cobalt` *(vellum & blueprint)* | `#F8F7F2` | `#FFFFFF` | `#EEF1F5` | `#1D4ED8` | `#EBF2FE` | `#047857` | `#E8F8F1` | `#B91C1C` | `#FDEEEE` | `#151E2E` | `#465468` | `#CBD5E1` |
| `margin` | `linen` *(white + solid pine)* | `#FFFFFF` | `#FFFFFF` | `#F3F6F4` | `#1F4E3D` | `#E9F2EC` | `#4E5A53` | `#F3F6F4` | `#9A4A2E` | `#F7ECE6` | `#1B221E` | `#4E5A53` | `#D4DCD7` |

> **Palette Lock Rule:** Selecting template `chalk` always resolves to `graphite` (even if another palette is requested) to preserve zero-fill economical printing and copier-proof contrast.

---

## 3. Template Specifications (6 Distinct Archetypes)

| Template | Archetype | Dials (`F / D / O`) | LTR Display / Body / Mono | Signature Element |
|---|---|---|---|---|
| `breeze` | Modern Technical Brief | `4 / 4 / 2` | `Plus Jakarta Sans` / `Public Sans` / `Fira Code` | Framed `.thesis-plate` with oversized 3-figure KPI strip (sole framed block on the page) |
| `folio` | Contemporary University Press | `9 / 6 / 2` | `Source Serif 4` / `Source Serif 4` / `IBM Plex Mono` *(only fully serif theme)* | Outer-margin display `.chapter-num` + `8.5pt` side marginalia on pure white paper |
| `spark` | Transit-Timetable Reference | `5 / 9 / 1` | `Barlow Condensed` / `Barlow` / `JetBrains Mono` | Solid vermilion page-edge section tabs + condensed 2-column A4 two-sided grid |
| `chalk` | Bold Photocopy Sheet | `6 / 6 / 1` | `Work Sans 800/900` / `Literata` / `Source Code Pro` | Copier-proof 6-stroke semantic grammar (`.stroke-key`) + zero fills + unboxed line-numbered code |
| `sketch` | Engineering Drawing Pad | `5 / 5 / 2` | `Outfit` / `DM Sans` / `Space Mono` | ISO corner `.title-block` + lined / `5mm` grid / blank answer pads + perforated Answer Key |
| `margin` | Active-Recall Cornell Sheet | `4 / 6 / 1` | `Source Sans 3` / `Source Sans 3` / `Inconsolata` | Solid pine cue band + dashed self-test fold line + toggleable blank-cue class mode |

### `breeze` — Modern Technical Brief *(Default)*
- **Signature Palette:** `glacier` — strictly one glacier blue (`#035E8C`) with cool slate ink (`#0F1D2B`), zero secondary rainbow callout colors.
- **Grid & Margins:** Single-column `max-width: 760px` on screen; tightened A4 `15mm 16mm` margins in print with compact vertical cadence.
- **Typography:** LTR `Plus Jakarta Sans` headings + `Public Sans` body (`15px`, `line-height: 1.62`) + `Fira Code`; RTL `Vazirmatn` + `IBM Plex Sans Arabic`.
- **Distinctive Elements:** The opening `.thesis-plate` with oversized three-figure stat strip (`clamp(1.6rem, 3.1vw, 2.15rem)`, `16pt` print) is the **only framed card** on the page. Notes, tips, warnings, examples, and formulas are set as unboxed indented text with a short uppercase label and thin rule. Code blocks use a light tonal surface (`#EEF3F7`) matching the technical brief aesthetic.

### `folio` — Contemporary University Press *(Only Fully Serif Theme)*
- **Signature Palette:** `oxford` — deep oxblood (`#7C2D36`) carrying all warmth against crisp `#FFFFFF` white paper.
- **Grid & Margins:** Print-first A4 with wide outer marginalia track (`22mm 16mm 22mm 20mm` margins, running headers, `@page :first` suppression).
- **Typography:** LTR `Source Serif 4` across display headings and body copy (`15.5px`, `line-height: 1.68`) + `IBM Plex Sans` for UI/table labels + `IBM Plex Mono`; RTL `Amiri` display + `Noto Naskh Arabic` prose + `Vazirmatn` UI.
- **Distinctive Elements:** Oversized outer-margin `.chapter-num` focal point on page 1; `0.85rem` (`8.5pt` print) margin notes; fill-free theorems, propositions, definitions, remarks, and cautions separated strictly by hairline rules, left indents, and academic numbering; formal proofs ending with `∎`; Booktabs horizontal-only tables.

### `spark` — Transit-Timetable Reference *(Two-Sided A4 Cheatsheet)*
- **Signature Palette:** `amber` — neutral zinc ink (`#18181B`) with high-visibility transit vermilion (`#C2410C`) reserved exclusively for section numbers/tabs and critical limits (zero vermilion formula fills or routine status chips).
- **Grid & Margins:** 2-column A4 portrait (`10mm 9mm` print margins, `column-gap: 14px`, crisp vertical hairline divider) engineered to fit cleanly on **2 A4 sides**; collapses cleanly to 1 column under `680px`.
- **Typography:** LTR `Barlow Condensed` for headings, edge tabs, and dense tables (preventing narrow-column operator/code wraps) + `Barlow` body (`12.5px` screen / `8.2pt` print) + `JetBrains Mono`; RTL `IBM Plex Sans Arabic` + `Vazirmatn`.
- **Distinctive Elements:** Solid vermilion page-edge section tabs (`.sec-num` + `.edge-index-bar`), monochrome tonal formula strips, ultra-clean condensed reference tables, and critical-limit callout flags.

### `chalk` — Bold Photocopy Sheet *(Locked Monochrome)*
- **Signature Palette:** `graphite` (strictly locked `#FFFFFF` canvas & zero fills across all containers, badges, code, and SVG diagrams).
- **Grid & Margins:** Single-column A4 with `14mm 15mm` margins and strict `0px` sharp corners.
- **Typography:** LTR heavy black `Work Sans` (`800`/`900`) for display headings and labels + crisp `Literata` for body prose (`15px` / `9.8pt` print) + `Source Code Pro`; RTL `Vazirmatn` + `Noto Naskh Arabic`.
- **Distinctive Elements:** Exaggerated copier-proof 6-stroke semantic grammar documented in `.stroke-key`:
  - `definition`: `5px solid` start rule
  - `law / formula`: `6px double` outer frame
  - `pitfall / warning`: `2.5px dashed` frame
  - `heuristic / tip`: `3px dotted` start rule
  - `example`: `1.5px solid` architectural L-bracket
  - `action / summary`: `3px solid` top & bottom rules
  Inline code variables and `.source-tag` citations are unboxed so frames never compete with semantic borders; `pre` code blocks are unboxed with CSS-counter monospace line numbers.

### `sketch` — Engineering Drawing Pad *(Practice Workbook)*
- **Signature Palette:** `cobalt` — warm drafting vellum (`#F8F7F2` screen, `#FFFFFF` print) with blueprint cobalt (`#1D4ED8`), emerald (`#047857`), and redline (`#B91C1C`) technical inks.
- **Grid & Margins:** Single-column drafting sheet (`max-width: 780px`), `15mm 16mm` A4 print margins, `break-inside: avoid` on `.exercise-block` so no question splits from its answer pad, automatic `.page-break` before the perforated Answer Key.
- **Typography:** LTR `Outfit` technical sans headings + `DM Sans` body + `Space Mono` numbering and title block; RTL `Vazirmatn` + `IBM Plex Sans Arabic`.
- **Distinctive Elements:** ISO-style corner `.title-block` (student name, date, sheet code, score); three answer-pad modes — `.answer-box` (`30px` lined writing pad), `.answer-box-grid` (`5mm` square engineering grid for graphs/molecules/circuits), and `.answer-box-blank` (open drawing frame with corner registration ticks); unboxed margin annotations replacing colored callout cards; mark-based difficulty notation (`4 marks · Tier I`) instead of colored dots.

### `margin` — Active-Recall Cornell Sheet *(Cornell Notes)*
- **Signature Palette:** `linen` — pure `#FFFFFF` paper with ONE solid deep-pine (`#1F4E3D`) cue band (white text, `9.5:1` contrast) and hairline structural rules.
- **Grid & Margins:** 3-zone logical layout that auto-flips cleanly between RTL and LTR:
  1. Top metadata header (`18pt` print `.doc-title`)
  2. Two-column CSS Grid (`30%` solid-pine Cue column at `inline-start` + `70%` white Notes column at `inline-end`, separated by a functional dashed **self-test fold line** `.cornell-fold-rule`)
  3. Full-width bottom Synthesis / Summary footer box
- **Typography:** LTR humanist `Source Sans 3` (display, cues, and notes) + `Inconsolata` mono; RTL `Amiri` display + `Vazirmatn` body/UI.
- **Distinctive Elements:** Functional dashed fold line down the cue/notes seam so students can fold back the notes to quiz themselves; toggleable **blank-cue class mode** (`.is-blank-cues` switches the cue column to white ruled lines for live note-taking); plain scannable cue prompts (no keyword pill clouds or icon callouts); `.cornell-row` flows cleanly across page boundaries without trapping orphan whitespace.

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
| `breeze` | `Vazirmatn` | `Vazirmatn` | `IBM Plex Sans Arabic` | `1.82` |
| `folio` | `Amiri` | `Noto Naskh Arabic` | `Vazirmatn` | `1.92` |
| `spark` | `IBM Plex Sans Arabic` | `IBM Plex Sans Arabic` | `IBM Plex Sans Arabic` | `1.60` |
| `chalk` | `Vazirmatn` | `Noto Naskh Arabic` | `Vazirmatn` | `1.82` |
| `sketch` | `Vazirmatn` | `Vazirmatn` | `IBM Plex Sans Arabic` | `1.82` |
| `margin` | `Amiri` | `Vazirmatn` | `Vazirmatn` | `1.80` |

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

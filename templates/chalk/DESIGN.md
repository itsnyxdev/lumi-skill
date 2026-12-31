---
name: Lumi — chalk
description: Economical black-and-white zero-fill print study sheet driven by editorial typography and a toner-free stroke grammar.
dials:
  formality: 7
  density: 6
  ornament: 1
colors:
  paper: "#FFFFFF"
  ink-primary: "#000000"
  ink-body: "#1A1A1A"
  ink-muted: "#4A4A4A"
  ink-rule: "#666666"
typography:
  doc-title:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "2rem"
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: "-0.025em"
  heading-1:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "1.5rem"
    fontWeight: 700
    lineHeight: 1.24
    letterSpacing: "-0.018em"
  heading-2:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "1.24rem"
    fontWeight: 700
    lineHeight: 1.28
    letterSpacing: "-0.012em"
  heading-3:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "1.03rem"
    fontWeight: 700
    lineHeight: 1.35
    letterSpacing: "0em"
  body:
    fontFamily: "Literata, Georgia, Times New Roman, serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.48
    letterSpacing: "0em"
  body-rtl:
    fontFamily: "Vazirmatn, Noto Sans Arabic, Tahoma, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.78
    letterSpacing: "0em"
  ui-label:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: 1.38
    letterSpacing: "0.01em"
  ui-body:
    fontFamily: "IBM Plex Sans, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: "0em"
  formula:
    fontFamily: "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "1.0625rem"
    fontWeight: 500
    lineHeight: 1.55
    letterSpacing: "0.005em"
rounded:
  none: "0px"
spacing:
  space-1: "0.25rem"
  space-2: "0.5rem"
  space-3: "0.75rem"
  space-4: "1rem"
  space-5: "1.25rem"
  space-6: "1.5rem"
  space-8: "2rem"
  space-10: "2.5rem"
  space-12: "3rem"
components:
  stroke-key:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-muted}"
    rounded: "{rounded.none}"
    padding: "0.45rem 0"
  doc-badge:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: "0.125rem 0.5rem"
  callout-note:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-body}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0 0.5rem 1.25rem"
  callout-formula:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    padding: "1.1rem 1.4rem"
  callout-warning:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-body}"
    rounded: "{rounded.none}"
    padding: "0.9rem 1.25rem"
  callout-tip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-body}"
    rounded: "{rounded.none}"
    padding: "0.9rem 1.25rem"
  callout-example:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-body}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0 0.9rem 1.25rem"
  callout-summary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-body}"
    rounded: "{rounded.none}"
    padding: "0.9rem 0"
  source-tag:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-muted}"
    rounded: "{rounded.none}"
    padding: "0.05rem 0.38rem"
  chalk-btn:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.ui-label}"
    rounded: "{rounded.none}"
    padding: "0.3rem 0.7rem"
---

# Doc & Design System: Lumi `chalk`

`chalk` is a locked-monochrome, zero-fill print study sheet designed for laser printers, photocopiers, and focused screen reading. Every surface stays pure white (`#FFFFFF`). Educational meaning is carried strictly by stroke style, rule weight, indentation, and typographic contrast so pages stay sharp even in toner-save draft mode on recycled paper.

## 0. Editorial dials

- **FORMALITY: 7 / 10** — Direct academic reference prose. Precise terms, zero fluff, zero conversational windups.
- **DENSITY: 6 / 10** — Structured handout density with tight scannable tables, inline vector figures, and ruled answer space.
- **ORNAMENT: 1 / 10** — Pure monochrome print rules only. No tinted cards, no icons, no rounded badges, no shadows.

## 1. Format and engine

Deliverable: Standalone HTML/CSS document prepared for `A4 portrait` print-to-PDF and responsive web viewing down to `375px`.
Engine: Single shared stylesheet (`./template.css`) with zero JavaScript layout dependencies. JavaScript in `sample.html` and `style-guide.html` handles only the LTR/RTL direction toggle.
Palette lock: Always resolves to `graphite` even if another `data-palette` attribute is supplied.

## 2. Structure (BLUF / pyramid)

Every `chalk` document opens with a **BLUF lead paragraph** (`.doc-bluf`) directly under the masthead that states the governing claim and practical takeaway in two or three sentences. Supporting sections follow with **informative sentence-case headings** that state the point, not a vague topic label. The document closes with a **next-action block** (`.callout-summary`), never a recap paragraph that repeats earlier sections.

## 3. Signature element (mandatory, exactly one)

**The toner-free stroke key bar (`.stroke-key`)** — a compact single-row legend strip beneath the masthead rule that pairs tiny zero-fill stroke swatches with the six monochrome border grammars (`solid bar` definition, `double` law/formula, `dashed` pitfall, `dotted` heuristic, `hairline L` worked example, `top/bottom` next action).

It comes directly from `chalk`'s zero-fill constraint: because color and shading cannot distinguish semantic blocks on draft paper, the sheet prints its own decoding key once at the top. Sustained in `template.css` (`.stroke-key`, `.stroke-chip`), rendered beneath the header in `sample.html` (both English LTR and Persian RTL), and documented as a specimen in `style-guide.html`.

## 4. Voice and prose discipline

Prose is the default for arguments, derivations, and explanations. Lists appear only when items are genuinely parallel and scannable (3 to 7 items, identical grammatical form). Banned tells across every `chalk` document:

- No intro that restates the prompt ("This document aims to...", "In today's world...").
- No conclusion that summarizes what was already stated; close with an action or implication.
- No bold-bombing; bold marks only a critical contrast or first-time key term.
- No connector cliches (`Furthermore`, `Moreover`, `Additionally`, `It is important to note`, `Delve`, `Leverage`, `Robust`, `Seamless`, `Elevate`, `distraction-free`, `various`, `several`, `numerous`).
- No Title Case or ALL CAPS spam in headings, badges, table headers, or callout titles. Use sentence case.
- No em-dash crutches. Prefer colons, periods, commas, or parentheses.
- No emojis, clipart, or decorative Unicode prefixes (`▲`, `◆`, `⚠`, `💡`).
- No invented placeholder names (`Acme`, `John Doe`) or fake round figures (`99.9%`). Cite concrete sources and exact calculated values.

## 5. Colors (strict zero-fill monochrome)

A four-ink ramp on pure white paper. Even the lightest structural rule clears WCAG AA (`>= 4.5:1`) for small text and avoids vanishing on toner-save printers.

| Token | Name | Hex | Ratio vs `#FFFFFF` | WCAG rating | Role |
|---|---|---|---:|---|---|
| `--paper` | Paper white | `#FFFFFF` | `1.00:1` | Base | Every surface background |
| `--ink-primary` | Carbon black | `#000000` | `21.00:1` | AAA | Document title, headings, primary rules, formula frame, summary rules, marks |
| `--ink-body` | Graphite ink | `#1A1A1A` | `17.40:1` | AAA | Body prose, table cells, code, task text, dashed pitfall border |
| `--ink-muted` | Slate toner | `#4A4A4A` | `8.86:1` | AAA | Metadata, captions, source tags, dotted tip border, example start rule, blockquotes |
| `--ink-rule` | Hairline lead | `#666666` | `5.74:1` | AA (text) / AAA (UI) | Table row dividers, answer-box rulings, example closing rule, source-tag border |

### Lumi 12-token contract mapping

| Semantic token | Resolves to | Hex |
|---|---|---|
| `--bg`, `--surface`, `--surface-tonal` | `--paper` | `#FFFFFF` |
| `--primary-soft`, `--secondary-soft`, `--accent-soft` | `--paper` | `#FFFFFF` |
| `--primary` | `--ink-primary` | `#000000` |
| `--text`, `--accent` | `--ink-body` | `#1A1A1A` |
| `--secondary`, `--text-muted` | `--ink-muted` | `#4A4A4A` |
| `--border` | `--ink-rule` | `#666666` |

**Zero-fill rule:** never assign a non-`#FFFFFF` background to any document surface. The only allowed inverted fill is browser text selection (`::selection`: `#000000` background, `#FFFFFF` text). **No-faint-gray rule:** never introduce grays lighter than `#666666` for text, rules, or writing lines.

## 6. Typography and layout

`chalk` pairs **Literata** (editorial serif for LTR prose and headings) with **IBM Plex Sans** (technical humanist sans for UI, metadata, tables, and captions), **IBM Plex Mono** (equations, code, and tabular numeric columns), and **Vazirmatn** (Persian/Arabic RTL prose, headings, and UI). `Inter`, `Calibri`, and bare `Times New Roman` defaults are excluded.

| Level | Family | Size (screen / print) | Weight | Line height | Tracking (LTR / RTL) |
|---|---|---|---|---|---|
| `.doc-title` | `Literata` / `Vazirmatn` | `2rem` / `1.55rem` mobile | `700` | `1.18` | `-0.025em` / `0` |
| `h1` | `Literata` / `Vazirmatn` | `1.5rem` / `1.3rem` mobile | `700` | `1.24` | `-0.018em` / `0` |
| `h2` | `Literata` / `Vazirmatn` | `1.24rem` / `1.14rem` mobile | `700` | `1.28` | `-0.012em` / `0` |
| `h3` | `Literata` / `Vazirmatn` | `1.03rem` | `700` | `1.35` | `0` / `0` |
| `h4` | `IBM Plex Sans` / `Vazirmatn` | `0.875rem` | `700` | `1.4` | `0` / `0` |
| `body`, `p` | `Literata` / `Vazirmatn` | `0.9375rem` / `10pt` print | `400` | `1.48` LTR / `1.78` RTL | `0` / `0` |
| `.formula-expr` | `IBM Plex Mono` | `1.0625rem` | `500` | `1.55` | `0.005em` |
| `code`, `pre` | `IBM Plex Mono` | `0.87em` / `0.875rem` | `400` | `1.55` | `0` |
| `.callout-title`, `thead th` | `IBM Plex Sans` / `Vazirmatn` | `0.78rem` | `700` | `1.35` | `0.01em` / `0` |
| `.doc-meta`, `.source-tag`, `.caption` | `IBM Plex Sans` / `Vazirmatn` | `0.75rem` | `500` | `1.4` | `0` / `0` |

**Layout discipline:** `.doc-shell` caps at `740px`, centered with generous margins (`padding-block: 2.5rem 3rem`, `padding-inline: 1.5rem`). Body prose caps at `68ch`. Every heading carries substantially more space above than below (`margin-block: 2.25rem 0.65rem` on `h2`; `1.5rem 0.4rem` on `h3`) so headings bind to the text they introduce. Connected Persian/Arabic scripts reset `letter-spacing: 0` and keep `text-transform: none`. Embedded LTR equations, units, code, and citations inside RTL prose wrap in `.bidi-ltr` (`unicode-bidi: isolate; direction: ltr; text-align: left;`).

## 7. Figures, tables, and data

- **Tables (`.table-wrap` > `table`):** horizontal rules only (`2px solid #000000` outer top/bottom, `1px solid #000000` under `thead`, `1px solid #666666` row dividers, zero vertical lines, white header). Apply `.num` to numeric/data columns for right-aligned monospace tabular numerals (`font-variant-numeric: tabular-nums`).
- **Figures (`figure.doc-figure`):** inline monochrome SVG diagrams on `#FFFFFF` with `#000000`/`#4A4A4A` strokes only (no tinted fills, no pixelated screenshots). Every figure carries a number, an assertive `figcaption` stating what the graphic proves, and a cited source line.

## 8. Shapes, elevation, and components

Corner radius is `0px` across every element (`--radius-none` through `--radius-pill`). Elevation and drop shadows are zero; the sole `box-shadow` is the optical `inset 0 0 0 1px #000000` hover ring on interactive buttons.

| Class | Role | Stroke grammar |
|---|---|---|
| `.callout-note` | Definition | `3px solid #000000` inline-start bar only; open top, bottom, and inline-end |
| `.callout-formula` | Canonical equation | `3px double #000000` full outer frame, centered equation |
| `.callout-warning` | Pitfall or sign trap | `1.5px dashed #1A1A1A` full outer frame |
| `.callout-tip` | Study heuristic | `1.5px dotted #4A4A4A` full outer frame |
| `.callout-example` | Worked example | `1px solid #4A4A4A` inline-start + `1px solid #666666` bottom closing rule |
| `.callout-summary` | Next action close | `2px solid #000000` top and bottom rules; open sides |

Interactive controls (`a`, `.chalk-btn`, `.dir-toggle`, `ul.task-list`, `.chalk-input`, `.empty-state`, `.answer-box`) remain strictly zero-fill, distinguish `:hover`, `:active`, `:focus-visible`, `:disabled`, and error states by border style/weight plus explicit text labels, and never use `!important`.

## 9. Print rules (`@media print`)

`A4 portrait`, margins `16mm 18mm`, `10pt` base prose, `.doc-shell` unboxed. Screen-only controls (`.no-print`, `.dir-toggle`) hide automatically. Headings use `break-after: avoid`; callouts, tables, figures, code blocks, blockquotes, and answer boxes use `break-inside: avoid`; `thead` repeats across page breaks; paragraphs enforce `orphans: 3; widows: 3;`. `.page-break` suppresses its dashed screen line and inserts `break-before: page`.

## 10. Anti-patterns (BANNED)

- Never add background tints, zebra striping, or gray headers (even `#F8F8F8` wastes toner).
- Never use `Inter`, `Calibri`, or bare default `Times New Roman`.
- Never use box-bordered tables or vertical grid lines.
- Never prepend Unicode glyphs or emojis (`▲`, `◆`, `⚠`, `💡`) via CSS or HTML.
- Never use Title Case or ALL CAPS spam in headings, badges, table headers, or callout titles.
- Never open with a prompt-restating windup or close with a repetitive summary.
- Never apply negative letter-spacing or uppercase transforms inside `html[dir="rtl"]`.
- Never introduce grays lighter than `#666666`.

## 11. Pre-flight verification (`antislop-docs` Part C)

- [x] BLUF lead paragraph delivers the thesis and takeaway first.
- [x] No intro restating the task; no repetitive conclusion-summary.
- [x] Titles inform in sentence case (no Title Case or ALL CAPS spam).
- [x] Prose by default; lists only where parallel and scannable (3 to 7 items).
- [x] Sparse, deliberate bold; zero bold-bombing.
- [x] Zero connector cliches or vague filler without data.
- [x] Varied sentence rhythm across paragraphs.
- [x] Distinctive typography (`Literata`, `IBM Plex Sans`, `IBM Plex Mono`, `Vazirmatn`), `68ch` measure, `1.48` LTR / `1.78` RTL leading.
- [x] Clear scale + weight heading hierarchy with more space above than below; horizontal-rule tables with right-aligned mono `.num` columns.
- [x] Numbered inline SVG figure with assertive caption and cited source; real, verified calculations.
- [x] Exactly one signature element declared and sustained: the toner-free stroke key bar (`.stroke-key`).
- [x] Zero emojis, clipart, decorative Unicode, or vendor default cover.

## 12. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

Zero-fill toner-free monochrome stroke grammar (`0px` corners, strictly `#FFFFFF` fills, stroke style encodes meaning) in `./template.css`:

- **Stroke semantics:** Default solid `1.5px #1A1A1A`, Primary solid `2px #000000`, Secondary dotted `2 2 #4A4A4A`, Accent/Pitfall dashed `5 3 #1A1A1A`, Terminal heavy `2px #000000`, Group dashed `6 3 #666666`.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'IBM Plex Sans', 'Vazirmatn', sans-serif",
    fontSize: '12px',
    background: '#FFFFFF',
    primaryColor: '#FFFFFF',
    primaryBorderColor: '#000000',
    primaryTextColor: '#000000',
    secondaryColor: '#FFFFFF',
    secondaryBorderColor: '#4A4A4A',
    secondaryTextColor: '#1A1A1A',
    tertiaryColor: '#FFFFFF',
    tertiaryBorderColor: '#1A1A1A',
    tertiaryTextColor: '#1A1A1A',
    lineColor: '#1A1A1A',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#666666',
    textColor: '#1A1A1A'
  }
});
```

## 13. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `Vazirmatn` (headings/UI/tables 500–700) + `Noto Naskh Arabic` (body prose 400–700), RTL leading `1.85`, `letter-spacing: 0` across RTL/`[lang="fa"]`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`16mm 18mm`, zero-fill economical print), running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `tr` break protection (outer `table` paginates cleanly), `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `32px` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, and `forced-colors: active`.

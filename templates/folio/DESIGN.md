# `folio` Design & Document Specification (`DOC.md` + `DESIGN.md`)

Single source of truth for Lumi **`folio`** (**Option 1 — Contemporary University Press**): a formal, book-like academic study booklet and monograph chapter built on pure `#FFFFFF` white paper with deep Oxford oxblood ink (`#7C2D36`), asymmetric A4 binding margins, unshaded press-rule academic blocks, adaptive marginalia/inset scholia, and CDN-hosted OFL-1.1 typography (`Markazi Text` for Persian/RTL + `Source Serif 4` for English/LTR + `IBM Plex Mono` for code).

---

## 0. Editorial Dials

`FORMALITY: 9 | DENSITY: 6 | ORNAMENT: 2`

- **FORMALITY 9 (university press monograph):** Calm canonical noun-phrase headings, rigorous theorem–proof–example separation, zero blog assertions, zero SaaS checklists or workbook pads.
- **DENSITY 6 (book reading):** Full `148mm × 247mm` A4 type area (`66–73 ch` at `11.5pt`), `1.85` Persian leading / `1.55` English leading.
- **ORNAMENT 2 (press rules & typography):** Crisp white paper, press-rule weights/patterns, indentation, academic numbering, and Q.E.D. tombstones (`∎`)—zero tinted theorem cards, zero drop shadows, zero pill badges.

---

## 1. Format, Engine & Layout Geometry

- **Deliverable & engine:** Print-first A4 HTML/CSS booklet (`template.css` + `fonts.css`). Single shared stylesheet for RTL and LTR using CSS logical properties. Zero `!important` rules.
- **Asymmetric A4 book grid:** `24mm` top, `26mm` bottom, `34mm` inner binding margin (right in RTL via `@page rtl-page`, left in LTR via `@page`), `28mm` outer fore-edge margin -> `148mm × 247mm` type area.
- **Strict screen/print isolation:** Responsive breakpoints (`@media screen and (max-width: 679px)` and `@media screen and (min-width: 1120px)`) never trigger during A4 print.
- **Localized running heads & bare folios:** Document-scoped `@page` strings (`@top-right` / `@top-left`) with `@page :first` suppression and centered bare folios (`counter(page, persian)` in RTL, `counter(page)` in LTR).

---

## 2. Signature Element (mandatory, exactly one)

**The Two-Zone Chapter Opener Numeral & Adaptive Press-Marked Scholia** — a ceremonial Page 1 lockup pairing a `112mm` canonical title zone with a `28mm` `38pt` oxblood `.chapter-num` at `inline-end`, echoed through the chapter by press-marked `.margin-note` scholia that float cleanly in a `200px` outer lane on wide screens (`≥ 1120px`) and settle into normal-flow `10mm`-indented scholia in A4 print and narrow screens (zero dead margin columns, zero overlap).

---

## 3. Visual Direction & Color Tokens (WCAG 2.2 AA/AAA)

### Signature palette (`oxford` — Oxblood & Antique Brass on Pure White)

| Token | Hex | Role | Contrast vs `#FFFFFF` |
|---|---|---|---|
| `--bg` | `#FFFFFF` | Pure white book paper canvas | Base |
| `--surface` | `#FFFFFF` | Formula strips, figures, controls | Base |
| `--surface-tonal` | `#F6F5F3` | Quiet tint for code listings & Chapter Summary only | Surface |
| `--text` | `#1C1917` | Charcoal press ink | **17.49:1** (AAA) |
| `--text-muted` | `#57504A` | Captions, metadata, running heads, scholia | **7.92:1** (AAA) |
| `--primary` | `#7C2D36` | Deep oxblood: `.chapter-num`, `H2` numerals, theorem/example rules, `∎`, links | **9.19:1** (AAA) |
| `--primary-hover` | `#5E2028` | Pressed link & diagram primary text | **12.26:1** (AAA) |
| `--primary-soft` | `#F6ECEB` | Text selection, `<mark>` highlight & diagram primary node fill | Surface tint |
| `--secondary` | `#8A6232` | Antique brass remark & proof press rules | **5.42:1** (AA) |
| `--secondary-ink` | `#6E4C23` | Deepened brass for remark titles & proof lead-ins | **7.72:1** (AAA) |
| `--secondary-soft` | `#F5EFE4` | Diagram secondary node fill | Surface tint |
| `--accent` | `#8C3218` | Venetian rust for analytical cautions & `▲` sigil | **8.13:1** (AAA) |
| `--accent-ink` | `#6B2410` | Deepened rust for diagram accent text | **11.14:1** (AAA) |
| `--accent-soft` | `#F9ECE7` | Diagram accent node fill | Surface tint |
| `--rule-ink` | `#2C2622` | Booktabs top/mid/bottom rules, opener & summary rules | **14.92:1** (AAA) |
| `--border` | `#DFDBD4` | Hairline row separators & formula dividers | Decorative |
| `--border-strong` | `#766F66` | Interactive controls, code frame, blockquote rule | **4.96:1** (AA UI) |

### Shared palettes (`data-palette="sky|matcha|latte|berry|coral"`)

`./template.css` defines live `:root[data-palette="..."]` overrides for all five shared Lumi palettes while preserving Folio's pure `#FFFFFF` paper canvas, unshaded theorem/remark rule system, and full `--diag-*` re-tokenization.

---

## 4. CDN-hosted OFL 1.1 typography

Versioned font URLs and upstream sources are listed in [fonts.css](fonts.css).

- **RTL display, prose, tables & UI (`--font-rtl-display`, `--font-rtl-body`, `--font-rtl-ui`):** `'Markazi Text', 'Noto Naskh Arabic', serif` (Variable `400..700`, Arabic + Latin subsets)
- **LTR display, prose & UI (`--font-ltr-serif`):** `'Source Serif 4', 'Iowan Old Style', Georgia, serif` (Variable `400..700` upright + `400` italic, Latin + Latin-ext + Greek subsets)
- **Code & monospace (`--font-mono`):** `'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace` (`400` + `500` Latin)

Print body: **`11.5pt`**, leading **`1.85`** (RTL) / **`1.55`** (LTR). RTL strictly enforces `letter-spacing: 0`, `hyphens: none`, `overflow-wrap: break-word`, and `.bidi-ltr` / `dir="ltr"` isolation for math and code.

---

## 5. Anti-Patterns (BANNED)

- No cream/beige page canvas (pure `#FFFFFF` paper lets oxblood carry the warmth).
- No background washes behind `.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-example`, or `.proof`.
- No `∎` tombstone on worked examples (reserved strictly for `.proof`).
- No vertical grid rules on Booktabs tables, no SaaS icons, no external Google Fonts `<link>` tags, and no `!important` rules.

---

## 6. Diagram, Shape & Flowchart Theme (`--diag-*` + Mermaid)

University press schematic plate theme (`2px` radius, `1.25px` node stroke, `1.4px` edge weight, `#FFFFFF` canvas):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Markazi Text', 'Source Serif 4', Georgia, serif",
    fontSize: '13px',
    background: '#FFFFFF',
    primaryColor: '#F6ECEB',
    primaryBorderColor: '#7C2D36',
    primaryTextColor: '#5E2028',
    secondaryColor: '#F5EFE4',
    secondaryBorderColor: '#8A6232',
    secondaryTextColor: '#6E4C23',
    tertiaryColor: '#F9ECE7',
    tertiaryBorderColor: '#8C3218',
    tertiaryTextColor: '#6B2410',
    lineColor: '#2C2622',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#DFDBD4',
    textColor: '#1C1917'
  }
});
```

---

## 7. Dual-Engine PDF & WCAG 2.2 AA Baseline

- **PDF (Chromium/Playwright + WeasyPrint):** Asymmetric A4 portrait margins (`24mm 28mm 26mm 34mm` LTR; `24mm 34mm 26mm 28mm` RTL via `@page rtl-page`), localized running heads + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **Photocopy-proof grammar:** Distinct rule weights/patterns (solid `2.5pt` + brackets for theorems, `1pt` dashed + `∎` for proofs, `3.5pt` double for examples, `1pt` solid for remarks, `2.5pt` + `24mm` overbar + `▲` for cautions, dotted underline on `<mark>`).
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `32px+` interactive targets, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

# `spark` — Swiss Scientific Reference (`DESIGN.md`)

**Archetype:** Quick Revision & Formula Sheet (*مرور سریع و فرمول‌نامه*)
**Visual Direction:** **Option 1 — Swiss Scientific Reference**
**Dials:** `FORMALITY: 6 | DENSITY: 7 | ORNAMENT: 1`
**Primary Direction:** Persian (RTL) first, with exact logical symmetry for English (LTR), Arabic, and bilingual STEM sheets.

---

## 1. Signature Element

**The Indexed Formula–Condition Ledger (`.callout-formula`).**

Every core formula block (`> [!FORMULA]`) renders as a rule-bound Swiss ledger spanning the full `176mm` type area (`100%` screen) with three stacked bands:
1. **Ledger Header Band** (`--surface-tonal`, `1.5pt solid --rule-ink` top rule, `0.75pt solid --border-strong` bottom rule): formula range and canonical topic group title.
2. **Equation Rows** (`#FFFFFF` rows separated by `0.5pt solid --border`): explicit 3-track CSS Grid (`16mm` tabular formula code in `--primary` aligned with the `H2` Index Rail + `4mm` gutter + `80mm` isolated-LTR canonical equation + `4mm` gutter + `72mm` missing-variable / operational selector note). Wide/tall equations use `.formula-row--wide` (spanning `156mm` with the note directly beneath). Long ledgers (`> 6` rows) use `.formula-ledger--long` to allow clean page breaks between rows while keeping header/rows/footer intact.
3. **Validity & SI Units Footer Strip** (`--surface-tonal`, `0.75pt solid --border-strong` top rule, `1.5pt solid --rule-ink` bottom rule): explicit **validity condition** (*شرط اعتبار / Valid when*) and **SI variable/unit key** (*کلید یکاها / SI units*).

---

## 2. Grid & Page Geometry (A4 Index-Rail Reference Grid)

Zero CSS `column-count` anywhere. Density 7 is achieved through horizontal ledger alignment, structured grouping, and crisp Booktabs tables — never microscopic prose.

- **Trim size:** A4 portrait (`210mm × 297mm`).
- **Margins:**
  - **RTL (`@page rtl-page`, right-bound):** `18mm` top · `20mm` right (binding) · `18mm` bottom · `14mm` left (fore-edge).
  - **LTR (`@page` / `@page ltr-page`, left-bound):** `18mm` top · `14mm` right (fore-edge) · `18mm` bottom · `20mm` left (binding).
  - **Cover (`@page cover`):** `24mm` all sides; running heads and folios suppressed.
- **Printable type area:** `176mm × 261mm` (`16mm` Index Rail + `4mm` gutter + `156mm` primary content field).
- **Running heads & folios:** Suppressed on `@page :first` (Sheet Opener); on pages 2+, sheet title sits at `inline-start` (`@top-right` in RTL, `@top-left` in LTR), unit scope at `inline-end`, and localized pagination at `@bottom-center`.
- **Responsive screen isolation:** All desktop (`≥ 900px`), tablet (`640px–899px`), and phone (`< 640px`) breakpoints are strictly scoped inside `@media screen` so Chromium/Playwright A4 print rendering is never affected.

---

## 3. CDN-hosted OFL 1.1 typography (`fonts.css`)

The stylesheet [fonts.css](fonts.css) references versioned CDN files for all three families.

| Role | Family | License | Weights / Notes |
|---|---|---|---|
| **Persian / RTL Display, Body & UI** | `Normal Sans` (`نرمال سنس`) | SIL OFL 1.1 | Variable `100..900` (`AzadQalam/normal-sans`) |
| **Latin / LTR Display, Body & UI** | `IBM Plex Sans` | SIL OFL 1.1 | `400`, `500`, `600`, `700`, `400 italic` |
| **Code & Numerical Verification** | `JetBrains Mono` | SIL OFL 1.1 | `400`, `500`, `600` |

### Type Scale & BiDi Discipline
- **Body prose:** `11pt` print (`16px` desktop / `15px` phone), leading **`1.72` RTL / `1.50` LTR** (`68–75` CPL across `156mm`).
- **`H1` Sheet Title:** `18pt` (`1.30` RTL / `1.20` LTR), weight `700`.
- **`H2` Section Heading:** `13pt` (`1.35` RTL / `1.25` LTR) paired with `15pt` bold `tabular-nums` `.sec-num` in the `16mm` Index Rail under a `2pt solid --primary` bar.
- **`H3` Sub-group:** `11pt` (`1.40` / `1.30`), weight `700`.
- **Ledger Equations:** `11.5pt` (`1.45`), isolated LTR (`.bidi-ltr`).
- **Validity Strip, Tables, Captions, Quick Key:** `9.5pt` (`1.55` RTL / `1.40` LTR).
- **Code Verification (`pre code`):** `9.5pt` (`1.45`), isolated LTR, `~82` chars per print line, soft-wrap fallback in print.
- **RTL Rules:** `letter-spacing: 0` on all `[dir="rtl"]` / `:lang(fa)` / `:lang(ar)` text, `hyphens: none; overflow-wrap: break-word;`, `tabular-nums` on numerals, zero synthetic italics on Persian prose.

---

## 4. Colour Tokens & Shared Palettes (WCAG 2.2 AA / AAA)

### Signature Palette: `amber` Refined (Signal Vermilion & Cool Zinc)

| Token | Hex | Role | Contrast vs `#FFFFFF` |
|---|---|---|---|
| `--bg` | `#FFFFFF` | Pure white sheet canvas (print & screen) | Base |
| `--surface` | `#FFFFFF` | Formula rows, figures, controls | Base |
| `--surface-tonal` | `#F4F4F5` | Ledger header/footer strip, code block, 60-Second Recap | Surface |
| `--text` | `#18181B` | Primary body copy, equations, table cells | **17.72:1** (AAA) |
| `--text-muted` | `#52525B` | Metadata, SI unit labels, captions, running heads | **7.73:1** (AAA) |
| `--primary` | `#B83B0A` | `H2` rail numerals (`۰۱`–`۰۵`), formula codes (`۱.۱`), `H2` rail bar, links | **5.73:1** (AA+) |
| `--primary-ink` | `#9A2F06` | Diagram primary text, hover state | **7.55:1** (AAA) |
| `--primary-soft` | `#FFF2EC` | `<mark>` tint & diagram primary fill | Tint |
| `--secondary` | `#3F3F46` | Graphite structural ink (`TIP` dashed rule, diagram secondary) | **10.44:1** (AAA) |
| `--secondary-soft` | `#F4F4F5` | Diagram secondary fill | Tint |
| `--accent` | `#991B1B` | Exam Trap (`WARNING`) spine, top overbar, `▲` sigil & title | **8.31:1** (AAA) |
| `--accent-ink` | `#7F1D1D` | Diagram accent text | **10.02:1** (AAA) |
| `--accent-soft` | `#FEF2F2` | Diagram accent fill | Tint |
| `--rule-ink` | `#27272A` | Heavy ledger top/bottom rules, Booktabs rules, `NOTE`/`EXAMPLE`/`SUMMARY` rules | **14.89:1** (AAA) |
| `--border` | `#D4D4D8` | Hairline row dividers & figure borders | Divider |
| `--border-strong` | `#71717A` | Code frame, controls, neutral diagram stroke | **4.83:1** (AA) |

### Live Shared Palettes
`template.css` ships live overrides for `:root[data-palette="sky|matcha|latte|berry|coral"]` keeping pure `#FFFFFF` paper (`--bg` and `--surface`) while adapting `--primary`, `--secondary`, `--accent`, `--surface-tonal`, and all 23 `--diag-*` tokens with `≥ 4.5:1` contrast.

---

## 5. Component Visual Grammar (Photocopy-Proof)

- **Sheet Opener (`.doc-header`):** Full `176mm` width, `2pt solid --rule-ink` bottom rule, `0.5pt solid --border` hairline above the 1–2 line **Conventions & Units** baseline, inline-end plain sheet code in `--primary`. Zero pill badges or web nav bars.
- **Operational Definition (`.callout-note`):** `#FFFFFF`, `2pt solid --rule-ink` `inline-start` rule, inset `20mm` to `156mm` field.
- **Decision Shortcut (`.callout-tip`):** `#FFFFFF`, `1.5pt dashed --secondary` `inline-start` rule, inset `20mm`.
- **Exam Trap (`.callout-warning`):** `#FFFFFF`, `2.5pt solid --accent` `inline-start` rule + `20mm` top overbar (`1.5pt solid --accent`) + `▲` sigil (`aria-hidden="true"`), inset `20mm`.
- **Worked Micro-Check (`.callout-example`):** `#FFFFFF`, full `176mm` width, `3pt double --rule-ink` `inline-start` rule + `0.5pt solid --border` top/bottom hairlines, numbered run-in steps (never `∎`).
- **60-Second Recap (`.callout-summary`):** `--surface-tonal`, full `176mm` width, `1.5pt solid --rule-ink` top and bottom capstone rules.
- **Quick-Lookup Tables (`table`):** Booktabs horizontal-only (`1.5pt` top/bottom, `0.75pt` header rule, `0.5pt` row hairlines), zero vertical rules, zero SaaS status pills.
- **Inline `<mark>`:** `--primary-soft` fill + `1pt dotted --primary` bottom underline so highlights survive monochrome photocopying.

---

## 6. Diagram Theme (`--diag-*` / `.diag-*`) & Mermaid Configuration

All 23 `--diag-*` tokens and 19 `.diag-*` SVG classes are implemented in `template.css`. Matching Mermaid initialization for Option 1 (`amber` refined):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Normal Sans', 'IBM Plex Sans', sans-serif",
    fontSize: '13px',
    background: '#FFFFFF',
    primaryColor: '#FFF2EC',
    primaryBorderColor: '#B83B0A',
    primaryTextColor: '#9A2F06',
    secondaryColor: '#F4F4F5',
    secondaryBorderColor: '#3F3F46',
    secondaryTextColor: '#3F3F46',
    tertiaryColor: '#FEF2F2',
    tertiaryBorderColor: '#991B1B',
    tertiaryTextColor: '#7F1D1D',
    lineColor: '#27272A',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#D4D4D8',
    textColor: '#18181B'
  }
});
```

---

## 7. Print, Pagination & WCAG 2.2 AA Contract

- **Pagination:** `orphans: 3; widows: 3;`, `break-after: avoid` on `h1–h3`, `thead { display: table-header-group; }`, `tfoot { display: table-footer-group; }`, `break-inside: avoid` on `tr`, `figure`, `pre`, short callouts, `.exercise-item`, and standard `.callout-formula` (never outer `table`). WeasyPrint `bookmark-level: 1|2|3` on headings.
- **Accessibility:** `.skip-link` → `#main-content` (`tabindex="-1"`), `.sr-only`, `#dirStatus` (`aria-live="polite"`), `32px+` interactive controls, `2px solid` `:focus-visible` outlines, `<th scope="col|row">`, keyboard-focusable table/code scroll wrappers, `role="img"` + `aria-labelledby` + `<title>` + `<desc>` on content SVGs, and full `prefers-reduced-motion: reduce`, `prefers-contrast: more`, and `forced-colors: active` media queries with zero `!important`.

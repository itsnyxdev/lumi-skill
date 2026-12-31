---
name: "Lumi Sketch — Practice Workbook"
description: "Warm drafting-paper workbook design system with Newsreader + DM Sans + Vazirmatn typography, horizontal-rule tables, Ruled Margin Spec signature element, and RTL/LTR logical parity."
colors:
  paper-bg: "#FAF9F5"
  surface: "#FFFFFF"
  surface-tonal: "#F0F2EE"
  blueprint-indigo: "#1E40AF"
  blueprint-indigo-hover: "#1E3A8A"
  indigo-soft: "#EEF2FF"
  indigo-border: "#BFDBFE"
  indigo-ink-muted: "#2D3F73"
  emerald-check: "#047857"
  emerald-soft: "#ECFDF5"
  emerald-border: "#86C5AC"
  emerald-ink-muted: "#065F46"
  rust-alert: "#B91C1C"
  rust-soft: "#FEF2F2"
  rust-border: "#F5B5B5"
  rust-ink-muted: "#7F1D1D"
  caution-amber: "#92400E"
  caution-soft: "#FFFBEB"
  caution-border: "#F2CF7E"
  ink-primary: "#172033"
  ink-muted: "#475569"
  ink-subtle: "#5A6878"
  border-rule: "#CBD5E1"
  border-hairline: "#E2E6EB"
  border-ui: "#7B8794"
  border-strong: "#64748B"
  drafting-line: "#D8DEE6"
typography:
  doc-title:
    fontFamily: "Newsreader, Georgia, serif"
    fontSize: "clamp(1.7rem, 3.2vw, 2.2rem)"
    fontWeight: 600
    lineHeight: 1.18
    letterSpacing: "-0.02em"
  section-heading:
    fontFamily: "Newsreader, Georgia, serif"
    fontSize: "1.45rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  exercise-heading:
    fontFamily: "DM Sans, Vazirmatn, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.32
    letterSpacing: "-0.01em"
  body-ltr:
    fontFamily: "DM Sans, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.5
  body-rtl:
    fontFamily: "Vazirmatn, Sahel, Noto Sans Arabic, Tahoma, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.85
  mono:
    fontFamily: "JetBrains Mono, Vazir Code, ui-monospace, SFMono-Regular, Menlo, monospace"
    fontSize: "0.875em"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "DM Sans, Vazirmatn, system-ui, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "0.01em"
rounded:
  xs: "3px"
  sm: "4px"
  md: "6px"
  lg: "8px"
spacing:
  s1: "4px"
  s2: "8px"
  s3: "12px"
  s4: "16px"
  s5: "20px"
  s6: "24px"
  s8: "32px"
  s10: "40px"
  s12: "48px"
components:
  workbook-header:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.lg}"
    padding: "24px 24px 20px"
  ex-num:
    backgroundColor: "{colors.paper-bg}"
    textColor: "{colors.blueprint-indigo}"
    rounded: "{rounded.xs}"
    height: "28px"
  answer-box:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.sm}"
    padding: "0 16px"
  btn-primary:
    backgroundColor: "{colors.blueprint-indigo}"
    textColor: "{colors.surface}"
    rounded: "{rounded.sm}"
    padding: "6px 13px"
---

# Design System and DOC.md: Lumi `sketch` (practice workbook)

## 0. Dials

FORMALITY: 6 | DENSITY: 5 | ORNAMENT: 2 (baseline 6/5/2)

- **FORMALITY 6:** Instructional and direct. No academic stiffness, no chatty filler.
- **DENSITY 5:** Balanced sheet rhythm: short rules, clean diagrams, ruled writing space, and a tear-off Answer Key.
- **ORNAMENT 2:** Warm paper, hairline rules, and one signature element. No badge soup, no shadows, no decorative icons.

## 1. Format and engine

- Deliverable: Standalone HTML5 workbook + A4 portrait print/PDF stylesheet (`@media print`).
- Engine: Pure semantic HTML + standalone `template.css` (zero dependency on external frameworks or base sheets).
- Brand inheritance: Lumi `sketch` editorial drafting palette (`#FAF9F5` paper, `#1E40AF` blueprint indigo, `#047857` emerald verification, `#B91C1C` rust alert, `#92400E` amber caution).
- Reading directions: Full CSS logical property parity for LTR (`Newsreader` + `DM Sans`) and RTL (`Vazirmatn`).

## 2. Structure (BLUF)

Thesis goes in the first sentence beneath the title, never after a windup. For `sample.html`, the learner learns the deciding rule before touching Exercise 1: **locate priority 4 before reading rotation direction.**

Section skeleton (titles state the point, in sentence case):

1. Workbook header and fillable metadata strip (Student name, Date, Score).
2. `§01 Group 4 sets the sign; CIP rules order the rest` — concise reference prose, 3-step ordered CIP list, horizontal-rule priority table, wedge-dash warning, 3-item pre-practice checklist.
3. `§02 Three exercises step from single to dual stereocenters` — numbered exercises (`01`–`03`) with inline diagrams, optional hint, and ruled answer boxes (`sm` / `md` / `lg`).
4. Perforated print page break (hard `break-before: page` on A4).
5. `§03 Answer key: verified configurations and grading notes` — scannable grading entries plus a concrete next-action diagnostic note (no summary paragraph).
6. Discreet document footer with workbook ID, course code, and print pagination counter.

## 3. Signature element (mandatory, exactly one)

**The ruled margin spec.** Every section and problem pairs a `JetBrains Mono` index marker (`§01`, `01`, `02`, `03`) with a consistent `30px` drafting-line pitch (`--line-pitch` / `--rule-line`), linking the fillable header strip, ruled answer sheets, and tear-off Answer Key into one physical drafting-pad system.

- Why it comes from this content: Practice workbooks are written *on*, not just read. Physical drafting pads index problems in mono on the margin and rule the page at a fixed pitch so handwriting stays aligned.
- Sustained in: Section headings (`.section-index`), exercise headers (`.ex-num`), answer-box writing cadence (`.answer-box`), answer-key grading tags (`.answer-key-index`), and the style-guide anatomy panel.

## 4. Voice

- FORMALITY 6: concrete subject-verb-object sentences, active voice, varied sentence length.
- **BLUF opening:** first sentence delivers the rule or outcome. Never restate the prompt or open with "In today's world" / "This workbook aims to".
- **No conclusion summary:** close with a concrete next action or diagnostic review target.
- **Titles that inform:** sentence case everywhere; no Title Case or ALL CAPS headers.
- **Prose by default; lists earn their place:** use paragraphs for explanations and grading rationales. Use lists strictly for parallel ordered procedures (CIP steps) and scannable checkboxes (pre-practice checklist), kept parallel in grammatical form.
- **Sparse bold:** reserve `<strong>` for a critical term on first mention or a single final verdict. Zero bold-bombing inside body prose.
- **Connector bans:** never use "Furthermore", "Moreover", "Additionally", "It is important to note", "Delve", "Leverage", "Robust", "Seamless", "Elevate".
- **Punctuation:** avoid em-dash overuse; prefer periods, colons, parentheses, or commas.
- **Zero emojis, clipart, or decorative Unicode bullets.**

## 5. Typography and layout

- **Display (LTR):** `Newsreader` (optical serif, 600 weight) for `h1.doc-title`, `h2`, and `blockquote`.
- **Body (LTR):** `DM Sans` (400/500/600) for prose, labels, and form controls.
- **RTL (headings and body):** `Vazirmatn` (400/600/700) with `line-height: 1.85` for native Persian/Arabic legibility.
- **Mono:** `JetBrains Mono` (400/500/600) for formulas, inline code, table numbers (`.num`), `.section-index`, `.ex-num`, `.answer-key-index`, and `.doc-footer` metadata.

### Hierarchy and rhythm

| Role | Face | Size | Weight | Line height | Margin (above / below) |
|---|---|---|---|---|---|
| `h1.doc-title` | Newsreader (LTR) / Vazirmatn (RTL) | `clamp(1.7rem, 3.2vw, 2.2rem)` | 600 | 1.18 | `0 / 8px` |
| `h2` | Newsreader (LTR) / Vazirmatn (RTL) | `1.45rem` (23.2px) | 600 | 1.25 | `40px / 12px` |
| `h3` | DM Sans / Vazirmatn | `1.0625rem` (17px) | 600 | 1.32 | `32px / 12px` |
| Body `p`, `li` | DM Sans / Vazirmatn | `0.9375rem` (15px) | 400 | `1.5` (LTR) / `1.85` (RTL) | `12px / 12px` |
| Table / Answer key | DM Sans / Vazirmatn | `0.875rem` (14px) | 400 | 1.48 | — |
| Meta / captions | DM Sans / JetBrains Mono | `0.75rem` (12px) | 500–600 | 1.35 | — |

- Body measure capped at `70ch` (`68ch` on list items). Reading container capped at `780px` on warm `#FAF9F5` paper.
- Headings always carry substantially more space above than below so they attach to the content that follows.
- Tables use **horizontal rules only** (zero 4-sided box borders). Numeric columns (`th.num`, `td.num`) are right-aligned (`text-align: end`) in monospace `tabular-nums`.

## 6. Colors and contrast (WCAG 2.1)

| CSS Variable | Hex | Role | Computed WCAG 2.1 Contrast |
|---|---|---|---|
| `--bg` | `#FAF9F5` | Warm drafting paper canvas (`#FFFFFF` on print) | `--text` 15.44:1, `--text-muted` 7.19:1, `--text-subtle` 5.41:1 |
| `--surface` | `#FFFFFF` | Header sheet, answer boxes, diagram plates | `--text` 16.27:1, `--text-muted` 7.58:1, `--primary` 8.72:1 |
| `--surface-tonal` | `#F0F2EE` | Code blocks, formula callout, table header wash | `--text` 14.44:1, `--text-muted` 6.73:1, `--primary` 7.74:1 |
| `--primary` | `#1E40AF` | Blueprint indigo: margin indices, links, primary button, focus | `#FFFFFF` 8.72:1, on `--bg` 8.28:1, on `--primary-soft` 7.80:1 |
| `--primary-hover` | `#1E3A8A` | Hover state for primary controls and links | `#FFFFFF` 10.36:1 |
| `--primary-soft` | `#EEF2FF` | Note callout wash, text selection, focus ring | `--text` 14.55:1, `--primary` 7.80:1, `--primary-ink-muted` 9.07:1 |
| `--secondary` | `#047857` | Emerald: checked boxes, tip callout, easy dot, Answer Key index | `#FFFFFF` 5.48:1, on `--secondary-soft` 5.21:1, on `--bg` 5.21:1 |
| `--accent` | `#B91C1C` | Rust: warning callout, hard dot, validation errors | `#FFFFFF` 6.47:1, on `--accent-soft` 5.91:1, on `--bg` 6.14:1 |
| `--caution` | `#92400E` | Amber: medium difficulty indicator | on `--caution-soft` 6.84:1, on `--bg` 6.73:1 |
| `--text` | `#172033` | Primary ink | on `--bg` 15.44:1, on `--surface` 16.27:1 |
| `--text-muted` | `#475569` | Captions, metadata, secondary headers | on `--bg` 7.19:1, on `--surface` 7.58:1 |
| `--text-subtle` | `#5A6878` | Placeholders, source citations | on `--bg` 5.41:1 |
| `--border` | `#CBD5E1` | Structural card rules and `<hr>` | Decorative divider |
| `--border-hairline` | `#E2E6EB` | Checklist and table row dividers | Quiet separator |
| `--border-ui` | `#7B8794` | Interactive strokes: checkboxes, meta rules, answer dashes | on `--surface` 3.66:1, on `--bg` 3.48:1 (WCAG 1.4.11 >= 3:1) |
| `--border-strong` | `#64748B` | Table top/bottom rules, hover borders, print rules | on `--surface` 4.76:1, on `--bg` 4.52:1 |
| `--rule-line` | `#D8DEE6` | `30px` writing rules inside `.answer-box` | Low-glare graphite guide |

Hue-matched secondary ink rule: inside tinted callouts, use `--primary-ink-muted` (`#2D3F73`), `--secondary-ink-muted` (`#065F46`), or `--accent-ink-muted` (`#7F1D1D`) instead of neutral gray.

## 7. Components and print

- **Workbook header (`.doc-header`, `.workbook-meta-strip`):** White flat-bordered sheet with semantic `<label>`/`<input>` fields for Student name, Date, and Score (`___ / 20 pts`).
- **Editorial exercise metadata (`.ex-meta`, `.diff-meta`, `.diff-dot`):** Replaces cartoonish rounded pill badges with clean mono points and a quiet `6px` semantic dot + text (`Easy`, `Medium`, `Hard`).
- **Ruled answer boxes (`.answer-box`, `-sm`, `-md`, `-lg`):** `1.25px dashed #7B8794` frame over `30px` horizontal writing lines (`sm` 72px, `md` 132px, `lg` 222px). Supports print writing, `contenteditable`, and `<textarea>`.
- **Open checklist (`ul.task-list`):** Hairline-divided rows with custom `18×18px` emerald check states; zero boxed item cards.
- **Horizontal-rule table (`.table-wrap`, `table`):** Zero 4-sided box border; `border-block` rules only, `overflow-x: auto` for `375px` viewports, right-aligned mono `.num` columns.
- **Perforated page break (`.page-break`):** Dashed tear-off rule on screen, hard `break-before: page` in `@media print` before Answer Key.
- **Discreet footer (`.doc-footer`):** Course code, workbook ID, and print running page number (`counter(page)`).
- **Responsive breakpoints:** `<= 680px` stacks `.mol-grid` to 1 column and wraps `.ex-meta`; `<= 440px` stacks `.workbook-meta-strip` to 1 column with zero horizontal overflow at `375px`.

## 8. Figures and data

- Every figure is numbered (`Figure 1`, `Figure 2`, `Figure 3a`, `Figure 3b`) with an assertive caption stating what the diagram proves and a cited source (e.g., `Wade & Simek, Organic Chemistry, 9th ed., Ch. 5`).
- Inline crisp vector SVG only; no raster screenshots, no emojis, no clipart.
- Real textbook stereochemistry examples and atomic numbers (`Br = 35`, `Cl = 17`, `C = 6`); zero placeholder names ("Acme", "John Doe") or fabricated round stats.

## 9. Anti-patterns (BANNED)

- No intro that restates the prompt; no "In conclusion" summary paragraph.
- No bold-bombing inside prose or answer keys.
- No "Furthermore", "Moreover", "Additionally", "It is important to note", "Delve", "Leverage", "Robust", "Seamless", "Elevate".
- No bullet soup or chopped-paragraph bullets; prose is default.
- No Title Case or ALL CAPS in headings.
- No Calibri/Times/default single-sans pairing.
- No 4-sided box-bordered tables; no left-aligned numeric table columns.
- No cartoonish capsule-pill clutter on exercise difficulty, citations, or section labels.
- No pseudo-element (`::before`/`::after`) user-facing form labels.
- No emojis, clipart, or decorative Unicode icons.
- No drop shadows combined with borders on static cards.
- No horizontal overflow at `375px`.

## 10. Pre-flight checklist

- [x] BLUF rule/thesis in the first sentence beneath the title.
- [x] No prompt-restating intro; no conclusion-summary close.
- [x] Informative titles in sentence case across all 4 files.
- [x] Prose by default; lists restricted to parallel ordered steps and checkboxes.
- [x] Sparse, deliberate bold; zero bold-bombing.
- [x] Zero AI connector cliches or vague filler.
- [x] Varied sentence rhythm and reduced em-dash usage.
- [x] Editorial serif/sans/mono pairing (`Newsreader` + `DM Sans` + `JetBrains Mono`, RTL `Vazirmatn`), `1.5` LTR / `1.85` RTL leading, `70ch` measure.
- [x] Horizontal-rule tables with right-aligned mono tabular numbers.
- [x] Figures numbered with assertive captions and cited sources.
- [x] Single Signature Element (**The ruled margin spec**) named in one sentence and sustained across all 4 files.
- [x] Hard `@media print` page break before Answer Key and responsive down to `375px`.
- [x] Zero emojis/clipart; WCAG AA+ contrast preserved across all text and UI strokes.

## 11. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

Blueprint drafting schematic theme (`4px` corners, `1.5px` strokes, indigo/emerald/rust accents) in `./template.css`:

- **Colors:** Default `#F0F2EE`/`#64748B`, Primary `#EEF2FF`/`#1E40AF` (ink `#1E3A8A`), Secondary `#ECFDF5`/`#047857` (ink `#065F46`), Accent `#FEF2F2`/`#B91C1C` (ink `#7F1D1D`), Group `#FAF9F5`/`#94A3B8`, Edge `#475569`.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'DM Sans', 'IBM Plex Sans Arabic', 'Vazirmatn', sans-serif",
    fontSize: '12px',
    background: '#FFFFFF',
    primaryColor: '#EEF2FF',
    primaryBorderColor: '#1E40AF',
    primaryTextColor: '#1E3A8A',
    secondaryColor: '#ECFDF5',
    secondaryBorderColor: '#047857',
    secondaryTextColor: '#065F46',
    tertiaryColor: '#FEF2F2',
    tertiaryBorderColor: '#B91C1C',
    tertiaryTextColor: '#7F1D1D',
    lineColor: '#475569',
    clusterBkg: '#FAF9F5',
    clusterBorder: '#94A3B8',
    textColor: '#172033'
  }
});
```

## 12. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `Vazirmatn` (display/body 400–700) + `IBM Plex Sans Arabic` (exercise labels, tags, tables, diagram labels 400–600), RTL leading `1.85`, `letter-spacing: 0` reset across all RTL headings/badges/labels/`[lang="fa"]`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`14mm 15mm`), running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `tr` & `.answer-box` break protection (outer `table` paginates cleanly), `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `32px` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, and `forced-colors: active`.

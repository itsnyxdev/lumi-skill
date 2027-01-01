# `margin` — Book & Sheet Layout Specification

**Booklet archetype:** Active-recall Cornell study sheet and lecture-note booklet (*برگهٔ یادگیری فعال و یادداشت‌برداری کرنل*).
**Primary reading direction:** Persian (RTL) first, with full logical mirroring (`inline-start` / `inline-end`) for English (LTR), Arabic, and bilingual technical notes.
**PDF target engine:** Chromium / Playwright (primary), with progressive compatibility for WeasyPrint.

*Scope note: This specification defines page geometry, margins, the asymmetric Cornell grid, fold-line placement, structural type sizes/leading ratios, running heads, pagination, edge-case handling, and responsive breakpoints. Color palette, visual finishes, and specific font families are defined separately by the Graphic Designer and Typesetter.*

---

## 1. Structural Diagnosis & Core Layout Decisions

An audit of the previous `margin` layout revealed five structural and print-geometry flaws:

1. **Tight, symmetric `13mm × 14mm` print margins** left zero binding/punching allowance for course binders and cramped the running head against the top of the sheet.
2. **Undersized `9.5pt` print body text** fell below the `11–12.5pt` Persian readability baseline (`criteria.md`), straining both extended study and black-and-white photocopies.
3. **Hardcoded English `@page` chrome** (`"Lumi Margin · Fold along dashed line to test"` and `"Page X of Y"`) leaked product branding and English labels into Persian booklets, while `string(doc-title)` rendered blank in Chromium/Playwright.
4. **Unwritable dark cue geometry** relied on a heavy filled band rather than an open, padded, handwriting-ready cue margin with clear crease clearance along the fold seam.
5. **Unscoped mobile breakpoint (`max-width: 680px`)** lacked explicit `@media screen` isolation from print media.

This specification establishes a **binder-ready, fold-to-test A4 Cornell grid**:

1. **Exact 1/3 A4 physical fold line (`70mm` from the binding edge):** Combining an `18mm` inner binding margin with a `52mm` Cue column places the vertical dashed fold line at `70.0mm` from the binding edge—exactly one-third of the `210mm` A4 sheet—so folding the Notes column backward cleanly hides the answers while keeping cues readable and writable.
2. **Readable `11pt` notes at `58–68 ch` measure:** Across the `126mm` Notes column (`120mm` usable text width after fold-crease clearance), `11pt` body text (`1.80` RTL / `1.55` LTR leading) delivers `58–68` characters per line, satisfying `criteria.md` without cramping formulas, tables, or code.
3. **Multi-page natural row flow:** `.cornell-row` stays splittable (`break-inside: auto`) across page breaks while atomic blocks inside `.cornell-notes` stay intact—preventing half-blank pages on long lecture topics.

---

## 2. Page Sizes, Binding Side & Margins

### 2.1 Print Page Format (A4 Portrait)

| Parameter | Dimension | Reason |
|---|---|---|
| **Trim size** | `210mm × 297mm` (ISO A4 portrait) | Universal university handout, binder, and photocopy sheet across Iran, Europe, and PDF distribution. |
| **Binding side — RTL (Primary)** | **Right edge** (inner / `inline-start`) · **Left edge** (outer / `inline-end`) | Persian and Arabic binders punch/staple on the right; placing the Cue column at `inline-start` keeps cues anchored to the spine while the Notes side folds away cleanly. |
| **Binding side — LTR (Mirrored)** | **Left edge** (inner / `inline-start`) · **Right edge** (outer / `inline-end`) | Standard English binder geometry; logical `inline-start`/`inline-end` properties mirror the grid automatically without forking layout rules. |
| **Top margin** | `20mm` | Houses the `8pt` running head (`11mm` from top trim, hairline at `14mm`) plus `6mm` clear air above the sheet content. |
| **Bottom margin** | `20mm` | Houses the `8.5pt` centered folio (`10mm` from bottom trim) plus `7mm` clear air below the bottom line of text or summary box. |
| **Inner (binding) margin** | `18mm` | Clears standard ISO 838 binder punch holes (hole center at `12mm`, `6mm` diameter → outer hole edge at `15mm`) with `3mm` breathing room before the Cue column. |
| **Outer (fore-edge) margin** | `14mm` | Comfortable thumb grip for holding loose handouts and clean edge clearance when folding the Notes flap backward. |
| **Total content area** | `178mm × 257mm` | `210 − 18 − 14 = 178mm` wide; `297 − 20 − 20 = 257mm` tall. Maximizes active-recall writing space while preserving calm, uncrowded page framing. |

### 2.2 Single-Sided Default vs. Duplex Binder Spreads

- **Single-sided default (active-recall handouts & tablet PDFs):** Every page uses the same directional `@page` margins (`20mm` top, `18mm` inner, `20mm` bottom, `14mm` outer — `rtl-page` puts `18mm` on the right, LTR default puts `18mm` on the left). **Reason:** Most students print single-sided so they can fold each sheet along the `70mm` vertical seam without back-side text interfering with self-testing, and tablet readers scroll vertically without horizontal page jump.
- **Optional duplex course-binder mode:** When printing a multi-session bound packet two-sided (without folding individual sheets), inner (`18mm`) and outer (`14mm`) margins alternate across facing pages (`@page :left` / `@page :right`) so the `18mm` punch margin always sits at the spine (`36mm` combined gutter across an open spread):
  - **RTL spreads:** Odd pages (`@page :left`) carry `18mm` right (spine) and `14mm` left; even pages (`@page :right`) carry `18mm` left (spine) and `14mm` right.
  - **LTR spreads:** Odd pages (`@page :right`) carry `18mm` left (spine) and `14mm` right; even pages (`@page :left`) carry `18mm` right (spine) and `14mm` left.

### 2.3 Screen Viewports & Strict Media Isolation

All responsive breakpoints **must be scoped strictly to `@media screen`** so no mobile or tablet rule ever fires during A4 print (`210mm ≈ 794px` at 96 dpi).

| Viewport Tier | Breakpoint | Sheet / Grid Width | Cue / Notes Split | Horizontal Padding | Reason |
|---|---|---|---|---|---|
| **Desktop** | `screen`, `≥ 960px` | Centered `940px` max shell | `29.2%` (`~265px`) / `70.8%` (`~643px`) | `32px` outer page padding | Mirrors the A4 Cornell ratio comfortably at desk distance (`~62–70 ch` in Notes). |
| **Tablet / Narrow Laptop** | `screen`, `680px–959px` | Fluid `100%` | `30%` / `70%` | `20px` outer page padding | Preserves side-by-side cue/notes pairing on landscape and portrait tablets (e.g., iPad `768px` with stylus). |
| **Phone** | `screen`, `≤ 679px` | Fluid `100%` | **Single-column stacked** (`100%` Cue above `100%` Notes per row) | `16px` outer page padding | Prevents cramped `110px` cue columns on phones; Cue questions appear immediately above their Notes chunk as a natural self-test card, and `.cornell-fold-bar` hides. |
| **Print / PDF** | `print` only | Fixed `178mm` content area | Fixed `52mm` (`29.2%`) / `126mm` (`70.8%`) | Defined strictly by `@page` (`20/18/20/14mm`) | Guarantees exact `70mm` fold-line registration regardless of browser viewport width. |

---

## 3. Asymmetric Cornell Grid, Fold Line & Writable Cue Geometry

### 3.1 Three-Zone Page Architecture (Compatible with `export_document.py`)

Every session preserves the exact DOM hooks emitted by `scripts/export_document.py`:

1. **Zone 1 — Session Header & Orientation (`.doc-header`, optional `.cornell-intro`):** Spans full `178mm` (`100%` on screen) above the two-column grid.
2. **Zone 2 — Active-Recall Cornell Grid (`.cornell-grid`):**
   - Optional `.cornell-fold-bar` header strip spanning `52mm` + `126mm` once at the top of `.cornell-grid` (never repeated per row; hidden on phones `≤ 679px`).
   - Sequential `.cornell-row` blocks, each pairing `<aside class="cornell-cue">` (`52mm` / `29.2%` at `inline-start`) and `<div class="cornell-notes">` (`126mm` / `70.8%` at `inline-end`).
3. **Zone 3 — End-of-Session Synthesis & Self-Check (`.cornell-summary`):** Spans full `178mm` (`100%` on screen) beneath the final `.cornell-row`, containing the synthesis narrative, Write-In Recall Prompt (`.answer-box`), and Mastery Self-Check (`.task-list`).

### 3.2 Exact Cornell Column & Fold-Line Dimensions (A4 Print vs. Desktop)

| Track / Element | Print (A4) | Desktop (`940px` shell) | Reason |
|---|---|---|---|
| **Cue column outer width (`.cornell-cue`)** | `52mm` (`29.2%`) | `29.2%` (`~265px`) | Wide enough for 2–5 word topic anchors and readable 2-line recall questions without starving the Notes column. |
| **Cue inner padding (`block` / `inline-start` / `inline-end`)** | `4.5mm` top/bottom · `3.5mm` `inline-start` · `4.5mm` `inline-end` (fold side) | `16px` top/bottom · `14px` `inline-start` · `18px` `inline-end` | Keeps cue text `4.5mm` clear of the physical fold crease and leaves `3.5mm` edge margin for handwritten stars/ticks. |
| **Cue usable text measure** | `44mm` (`~24–30 ch` at `9.5pt`) | `~233px` | Ideal scannable width for compact cue questions; prevents awkward single-word wraps. |
| **Fold seam line (`.cornell-fold-rule` / `inline-start` border of `.cornell-notes`)** | `1pt` (`0.35mm`) dashed rule at **`70.0mm` from binding edge** (`18mm` margin + `52mm` cue) | `1.5px` dashed vertical divider between tracks | Exact 1/3 A4 fold registration; crisp enough to survive B&W photocopying while visually distinct from solid table/section hairlines. |
| **Notes column outer width (`.cornell-notes`)** | `126mm` (`70.8%`) | `70.8%` (`~643px`) | Gives main explanations, diagrams, formulas, tables, and code generous horizontal room. |
| **Notes inner padding (`block` / `inline-start` / `inline-end`)** | `4.5mm` top/bottom · `6mm` `inline-start` (fold side) · `0mm` `inline-end` | `16px` top/bottom · `24px` `inline-start` · `4px` `inline-end` | `6mm` crease clearance keeps Notes prose and callouts cleanly away from the fold line; `0mm` on `inline-end` aligns Notes flush with the `14mm` outer page margin to maximize measure. |
| **Notes usable text measure** | `120mm` (`58–68 ch` at `11pt`) | `~615px` (`62–70 ch` at `16px`) | Meets `criteria.md` (`55–75 ch`) in both print and desktop screen reading. |
| **Row-to-row horizontal separator** | `0.5pt` hairline rule across full `178mm` width | `1px` hairline rule | Clearly binds each `.cornell-cue` to its paired `.cornell-notes` chunk across the fold seam. |

### 3.3 Writable Cue Column Geometry (Filled Mode vs. Blank-Cue Class Mode)

Because the cue column is an open, light-surfaced workspace rather than a dark ink slab, its internal geometry supports pen/pencil annotation in both modes:

- **Filled-Cue Study Mode (default):**
  - Row index (`.cue-index`, `8.5pt` tabular) sits above or inline-start of the `H2` cue anchor (`11pt`), followed by `2mm` clearance before `.cue-questions` (`9.5pt`, `1.60` RTL / `1.42` LTR leading).
  - Each cue question carries `2.5mm` bottom spacing and a `4mm` `inline-start` hanging indent so learners can draw a pencil star, checkmark, or question mark beside individual prompts during self-testing.
  - Because Notes cells are typically taller than Cue cells, the open whitespace below the last cue question remains uncluttered for handwritten follow-up cues and exam flags.
- **Blank-Cue Class Mode (`.is-blank-cues`):**
  - Printed cue prompts hide while the row index and optional `H2` topic anchor remain visible (or only ruled lines appear for full live note-taking).
  - Inside `.cornell-cue`, horizontal writing rules repeat at a **`7.5mm` (`21.3pt`) vertical pitch** in print (`28px` on screen), with `4mm` side insets from the cue edges. **Reason:** `7.5mm` is the comfortable minimum pitch for Persian Nastaliq/Naskh and Latin handwriting with a 0.5–0.7mm pen nib, and aligns cleanly with the vertical rhythm of `11pt / 1.80` notes prose (`7.0mm` leading).
  - Minimum blank-cue cell height: `45mm` (`6` ruled lines) per row so short notes rows still leave usable handwriting space.

---

## 4. Structural Type Sizing & Vertical Rhythm (Sizes & Ratios Only)

*Font families and visual styling are specified by the Graphic Designer and Typesetter. This table locks the structural sizes, leading ratios, and vertical spacing required to preserve the Cornell grid.*

### 4.1 Body Measure & Leading Verification

| Context | Body Size | Line-Height | Resulting Leading | Usable Notes Width | Verified Measure | Reason |
|---|---|---|---|---|---|---|
| **Print — Persian (RTL)** | `11pt` | `1.80` | `19.8pt` (`7.0mm`) | `120mm` | `58–68 ch` | Meets `criteria.md` (`11–12.5pt`, `1.7–1.9` Persian leading, `55–75 ch`) while accommodating the two-column Cornell geometry. |
| **Print — English (LTR)** | `11pt` | `1.55` | `17.05pt` (`6.0mm`) | `120mm` | `58–66 ch` | Matches Persian body size for bilingual parity while keeping Latin humanist prose crisp and compact. |
| **Screen — Desktop/Tablet** | `16px` (RTL & LTR) | `1.80` (RTL) / `1.58` (LTR) | `28.8px` / `25.3px` | `~615px` | `62–70 ch` | Comfortable desk/tablet study cadence with zero zoom friction. |
| **Screen — Phone (`≤ 679px`)** | `15.5px` | `1.78` (RTL) / `1.55` (LTR) | `27.6px` / `24px` | `100% − 32px` | `40–52 ch` | Prevents edge-hugging lines on `360–430px` screens. |

### 4.2 Structural Type & Spacing Scale (Print / Screen)

| Element | Print Size | Print Line-Height | Screen Size | Space Above / Below (Print) | Reason |
|---|---|---|---|---|---|
| **Session Title (`H1` / `.doc-title`)** | `18pt` | `1.32` (RTL) / `1.20` (LTR) | `1.65rem` (`26.5px`) | `0mm` / `2.5mm` | Clear session authority that wraps cleanly in 1–2 lines across `178mm` without eating half of Page 1. |
| **Essential Question (`.doc-essential-q`)** | `10.5pt` | `1.65` (RTL) / `1.45` (LTR) | `0.95rem` (`15px`) | `2.5mm` / `2.5mm` | Visually anchored right beneath `H1` to frame active recall for the entire session. |
| **Session Metadata Line** | `8.5pt` | `1.40` | `0.8125rem` (`13px`) | `0mm` / `0mm` | Plain typographic line (course · session · date · reading) with zero pill-badge bloat. |
| **Orientation Intro (`.cornell-intro`)** | `10.5pt` | `1.75` (RTL) / `1.50` (LTR) | `0.9375rem` (`15px`) | `3.5mm` / `4mm` | Sets prerequisites/notation briefly before Row 01. |
| **Fold Bar Labels (`.cornell-fold-bar`)** | `8.5pt` | `1.30` | `0.8rem` (`12.8px`) | `2mm` / `2mm` padding | Quiet functional guide for folding; never competes with headings. |
| **Cue Row Index (`.cue-index`)** | `8.5pt` | `1.20` | `0.8rem` (`12.8px`) | `0mm` / `1mm` | Tabular row numbering (`۰۱`–`۰۵` / `01`–`05`) for quick cross-referencing from prompts. |
| **Cue Topic Anchor (`.cornell-cue h2`)** | `11pt` | `1.45` (RTL) / `1.30` (LTR) | `1.0rem` (`16px`) | `0mm` / `2mm` | Concise non-spoiling anchor; sized to fit 2–5 words in 1–2 lines inside `44mm`. |
| **Cue Recall Questions (`.cue-questions`)** | `9.5pt` | `1.60` (RTL) / `1.42` (LTR) | `0.875rem` (`14px`) | `0mm` / `2.5mm` per item | Readable at arm's length when folded, yet compact enough to keep Cue cells shorter than Notes cells. |
| **Notes Sub-Anchor (`.cornell-notes h3`)** | `11.5pt` | `1.45` (RTL) / `1.30` (LTR) | `1.05rem` (`16.8px`) | `4.5mm` / `2mm` | Rare mid-row division; clearly subordinate to the row's Cue `H2`. |
| **Notes Paragraph (`p`)** | `11pt` | `1.80` (RTL) / `1.55` (LTR) | `16px` | `0mm` / `3mm` | Calm paragraph rhythm inside the `120mm` Notes column. |
| **Callouts (`.callout-*`)** | `10.5pt` | `1.70` (RTL) / `1.48` (LTR) | `0.9375rem` (`15px`) | `3.5mm` / `3.5mm` (`3mm` inner pad) | Slight step down keeps definitions, heuristics, pitfalls, and examples cleanly nested inside `120mm`. |
| **Tables (`th`, `td`)** | `9pt` | `1.42` (RTL) / `1.32` (LTR) | `0.85rem` (`13.5px`) | `4mm` / `4mm` | Fits 4–5 comparison columns cleanly inside `120mm` without cramped wrapping. |
| **Code (`pre code`)** | `8.5pt` | `1.45` | `0.825rem` (`13.2px`) | `3.5mm` / `3.5mm` (`3mm 3.5mm` pad) | Accommodates `60–68` monospace characters across the `113mm` inner code width. |
| **Captions & Source Tags** | `9pt` / `8pt` | `1.45` | `0.825rem` / `0.75rem` | `2mm` from figure/table | Quiet attribution that never interrupts reading flow. |
| **Summary & Self-Check (`.cornell-summary`)** | `10.5pt` | `1.75` (RTL) / `1.50` (LTR) | `0.95rem` (`15px`) | `5mm` above; `4.5mm` inner pad | Full `178mm` capstone band; `62–72 ch` comfortable reading width across the bottom of the session. |
| **Write-In Recall Box (`.answer-box`)** | `7.5mm` rule pitch | — | `28px` rule pitch | `3mm` / `3.5mm` | `.answer-box-sm`: `22.5mm` (`3` lines); `.answer-box`: `37.5mm` (`5` lines); `.answer-box-lg`: `60mm` (`8` lines). |
| **Running Head & Folio** | `8pt` / `8.5pt` | `1.20` | Hidden on screen | Inside `20mm` top/bottom margins | Whisper-quiet page navigation. |

---

## 5. Running Heads, Folios & Session Opener Geometry

### 5.1 Chromium / Playwright & WeasyPrint Running Head Contract

- **No hardcoded template branding:** Never emit `"Lumi Margin"` or English `"Page X of Y"` in `@page` rules.
- **No Chromium-only `string()` failure:** Because Chromium/Playwright does not evaluate GCPM `string(doc-title)` inside `@page` margin boxes, each exported or authored HTML document provides a minimal document-scoped `@page` string assignment with the localized course/session title (with `string-set` retained on `.doc-title` solely as a progressive WeasyPrint fallback).
- **RTL & LTR `@page` mirroring:** Use `@page rtl-page` (applied to `html[dir="rtl"]` root container) for `20mm 18mm 20mm 14mm` margins and `counter(page, persian)` folios, and default `@page` for `20mm 14mm 20mm 18mm` margins and Latin `counter(page)` folios.

### 5.2 Placement & Suppression Rules

| Page / Mode | Top Running Head (`11mm` from top trim) | Bottom Folio (`10mm` from bottom trim) | Reason |
|---|---|---|---|
| **Cover / Session Index (`@page cover`)** | Suppressed | Suppressed | Multi-session binder covers carry no running chrome. |
| **Session Opener (`@page :first`)** | **Suppressed** | Centered bare folio (`۱` in RTL / `1` in LTR) | Avoids repeating the `H1` session title directly above `.doc-header`; bottom folio keeps loose printed handouts ordered. |
| **Continuation Pages — RTL (`@page rtl-page`)** | **`@top-right` (`inline-start`):** Session number + short title (e.g., `جلسهٔ ۰۷ · الگوریتم دایکسترا`) · **`@top-left` (`inline-end`):** Course name + short fold reminder (`طراحی الگوریتم‌ها`) | **`@bottom-center`:** Bare Persian numeral (`۲`, `۳`, ...) | Reading-start corner anchors the session; bare numerals keep the page calm and book-like. |
| **Continuation Pages — LTR (`@page`)** | **`@top-left` (`inline-start`):** Session number + short title (e.g., `Session 07 · Dijkstra's Algorithm`) · **`@top-right` (`inline-end`):** Course name (`Algorithms`) | **`@bottom-center`:** Bare Arabic numeral (`2`, `3`, ...) | Exact logical mirror of RTL running-head hierarchy. |

### 5.3 Page Types & Session Opener Geometry

1. **Cover / Session Index (optional, 4+ sessions):** Dedicated `@page cover` with `break-after: page`. Single-column `178mm` layout aligned to `inline-start`: course title (`24pt`), instructor/term metadata (`10pt`), and a structured session index table (`16mm` session number · `1fr` title + essential question · `16mm` page number · `22mm` spaced-review checkboxes).
2. **Session Header (top of Page 1, `.doc-header`):** Spans full `178mm` (`0mm` extra ceremonial drop so Row 01 begins comfortably on Page 1):
   - Plain metadata line (`8.5pt`) at top or bottom of header (`course · session · date · source`).
   - Canonical `H1` session title (`18pt`).
   - **Essential Question** block (`10.5pt`, `3mm` inner `inline-start` indent) directly below `H1`, separated from `.cornell-intro` / `.cornell-grid` by a crisp bottom rule (`3.5mm` below).
   - Optional `.cornell-intro` (`10.5pt`, max 2–3 sentences) spans full `178mm` with `3.5mm` clearance above `.cornell-fold-bar`.
3. **Active-Recall Body (`.cornell-grid`):** Flows immediately beneath `.cornell-intro` on Page 1 across 2–4 pages without artificial page breaks.
4. **End-of-Session Consolidation (`.cornell-summary`):** Begins `5mm` below the final `.cornell-row` across the full `178mm` width (breaking out of the 2-column split to signal synthesis). Contains, in order:
   - **Session Synthesis** title + 3–4 sentence paragraph (`10.5pt`).
   - **Write-In Recall Prompt** heading + 1–2 line prompt + ruled `.answer-box` (`37.5mm` default, `5` lines at `7.5mm` pitch).
   - **Mastery Self-Check** heading + `.task-list` (`3–5` items, `6mm` hanging indent for square print checkboxes, `2mm` gap between items).

---

## 6. Multi-Page Flow & Page-Break Discipline

Cornell study sheets frequently contain rich rows (explanation + worked example + code, or formula + comparison table). Preventing half-empty pages is a top layout priority.

| Element / Situation | Break Rule | Reason |
|---|---|---|
| **`.cornell-grid` & `.cornell-row`** | **`break-inside: auto`** | **Mandatory:** Allows long rows (e.g., Row 03 with a 4-step worked trace + 15-line Python snippet) to flow seamlessly across page boundaries with zero giant blank voids. |
| **`.cornell-fold-bar`** | `break-after: avoid` | Prevents the column header bar from stranding alone at the bottom of Page 1 without Row 01. |
| **Headings (`h1`, `h2`, `h3`), `.doc-header`, `.callout-title`, `.cornell-summary-title`, table `caption`** | `break-after: avoid` | Guarantees no heading, cue anchor, or block title is orphaned at a page bottom. |
| **Prose (`p`, `li`, `blockquote`)** | `orphans: 3; widows: 3` | Prevents 1–2 line stubs at page tops or bottoms inside `.cornell-notes`. |
| **Short atomic blocks:** `.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-formula`, `<figure>`, `<blockquote>`, `.answer-box`, `tr`, `.task-list` | `break-inside: avoid` | Keeps compact callouts, diagrams + captions, write-in boxes, and table rows intact without creating large gaps. |
| **Long splittable blocks inside Notes:** `<table>`, `.callout-example` (multi-step), `<ol>`, `<ul>` | `break-inside: auto` (break between steps/items/rows) | Allows a 4-step worked example or multi-row table to split cleanly across pages while keeping each individual step or `<tr>` intact. |
| **Code blocks (`<pre>`)** | Short (`≤ 18` lines): `break-inside: avoid`; long (`> 18` lines): `break-inside: auto` | Keeps concise 8–16 line algorithms intact while preventing long listings from pushing half a page blank. |
| **`.cornell-summary` outer section** | **`break-inside: auto`** (with internal `.answer-box` and `.task-list` set to `break-inside: avoid`) | Lets the synthesis start naturally after the last row without forcing a huge empty void at the bottom of the preceding page; if space is tight, the break falls cleanly *between* Synthesis, Write-In Prompt, or Mastery Self-Check. |
| **Manual divider (`.page-break`)** | `break-before: page` | Honors explicit `---pagebreak---` dividers between separate sessions in a multi-session binder. |

### Continuation-Page Geometry When a `.cornell-row` Splits

- When `.cornell-notes` continues onto the next page, the `52mm / 126mm` two-column geometry and the vertical dashed fold line at `70mm` **must continue down the continuation fragment** so the student can fold the continuation page identically to Page 1.
- The Cue cell (`.cornell-cue`) stays anchored at the start of its row on the opening page; the open `52mm` cue lane on the continuation fragment remains clean and writable (and carries ruled lines in `.is-blank-cues` mode) for any extra student notes on the continued topic.

---

## 7. Edge-Case Layout Specifications (Zero Clipping & Zero Collision)

### 7.1 Long & Dense Tables Inside `.cornell-notes` (`120mm` width)

- **Multi-page pagination:** Outer `<table>` uses `break-inside: auto`; `<thead>` uses `table-header-group` (repeating column headers automatically on continuation pages); `<tfoot>` uses `table-footer-group`; individual `<tr>` rows use `break-inside: avoid`.
- **Caption:** Sits above the table (`break-after: avoid`, `2mm` clearance).
- **Column density:** Full `120mm` width in print at `9pt` (`3.5pt 4.5pt` cell padding). Designed for 3–5 columns (average `24–40mm` per column). Short numeric/complexity cells use `tabular-nums` and `nowrap`; descriptive columns wrap naturally. If a table reaches 5 dense columns, step table size down to `8.5pt` (floor: `8pt`) rather than letting cells clip into the fold line or outer margin.
- **Screen overflow:** Wrapped in a keyboard-focusable horizontal scroll region (`.table-wrap`, `tabindex="0"`) on narrow screens; resets to `overflow: visible` in print so nothing clips.

### 7.2 Tall & Wide Formulas (`.callout-formula` & Inline Math)

- **BiDi isolation:** All display and inline math is strictly LTR (`dir="ltr"`, isolated) inside both RTL and LTR notes.
- **Width budget:** Inside `.cornell-notes` (`120mm`), minus `3.5mm` horizontal padding on each side = **`113mm` usable formula width**.
- **Tall formulas (fractions, summations, piecewise cases):** `3mm` vertical inner padding and `break-inside: avoid` on single-relation `.callout-formula` blocks prevent tall limits or stacked fractions from colliding with borders or splitting mid-expression. Multi-equation blocks (3+ display lines) allow breaks *between* individual equation rows.
- **Wide formulas:** On screen, the formula line scrolls horizontally inside `.callout-formula` without pushing the `.cornell-notes` track wider. In print, equations wider than `113mm` should break cleanly at binary operators (`=`, `+`, `|`, `,`); as a print safety floor, display math scales down to `9.5pt` (floor: `9pt`) with soft-wrapping at operators so no equation ever crosses the `70mm` fold line or clips at the outer margin.

### 7.3 Wide Code Blocks (`<pre><code>`)

- **BiDi isolation:** Strictly LTR (`dir="ltr"`, isolated) in both RTL and LTR modes.
- **Measure & capacity:** Spans `120mm` inside `.cornell-notes` with `3.5mm` horizontal inner padding → **`113mm` inner code width**. At `8.5pt` monospace (`line-height: 1.45`), `113mm` fits **60–68 characters per line** without wrapping—sufficient for clean 8–16 line lecture implementations (including the sample Python `dijkstra` function, max 56 chars).
- **Overflow protection:**
  - **Screen:** `overflow-x: auto` preserves exact indentation and prevents horizontal page blowout on phones/tablets.
  - **Print:** Soft-wrap (`pre-wrap` / `break-word`) inside `113mm` so any unexpectedly long line wraps cleanly instead of clipping off the `14mm` outer margin.

### 7.4 Cue Column vs. Notes Column Collision Prevention

- **Strict two-track separation:** Unlike marginalia templates that float side notes into prose, `margin` uses a deterministic two-track grid (`.cornell-cue` at `52mm`, `.cornell-notes` at `126mm`) with `min-width: 0` on both tracks. **Result:** Wide code blocks, tables, SVGs, and formulas inside `.cornell-notes` can never push into `.cornell-cue` or distort the `70mm` fold seam.
- **Crease safety buffer:** `4.5mm` padding on the fold-facing side of `.cornell-cue` + `6mm` padding on the fold-facing side of `.cornell-notes` creates a **`10.5mm` total clear corridor** straddling the `70mm` dashed fold line—so neither printed text nor student pencil marks are lost in the paper fold.
- **Cue taller than Notes:** Each `.cornell-row` stretches vertically to the taller of its two cells (`align-items: stretch`), so a row with 3 detailed cue questions and a brief notes paragraph never collides with the row beneath it.
- **Diagrams (`<figure>` + `<svg>`):** Constrained to `max-width: 100%` (`120mm` print) with proportional height (`max-height: 75mm` recommended for compact Cornell diagrams) so figures stay crisp inside `.cornell-notes` without crowding neighboring text or overflowing into the fold seam.

---

## 8. Quick Reference Summary (Print A4 vs. Screen)

| Dimension | Print (A4 Portrait) | Desktop (`≥ 960px`) | Tablet (`680–959px`) | Phone (`≤ 679px`) |
|---|---|---|---|---|
| **Trim / Shell** | `210mm × 297mm` | Centered `940px` max | Fluid `100%` | Fluid `100%` |
| **Margins / Padding** | `20mm` T · `18mm` inner · `20mm` B · `14mm` outer | `32px` outer padding | `20px` outer padding | `16px` outer padding |
| **Content Width** | `178mm` | `~876px` | `100% − 40px` | `100% − 32px` |
| **Cornell Split** | `52mm` (`29.2%`) / `126mm` (`70.8%`) | `29.2%` / `70.8%` | `30%` / `70%` | Stacked `100%` / `100%` |
| **Fold Line Position** | **`70.0mm`** from binding edge (`1/3` A4) | Vertical dashed seam | Vertical dashed seam | Hidden (stacked cards) |
| **Notes Text Measure** | `120mm` (`58–68 ch`) | `~615px` (`62–70 ch`) | Fluid (`50–65 ch`) | `100% − 32px` (`40–52 ch`) |
| **Body Type / Leading** | `11pt` · `1.80` (RTL) / `1.55` (LTR) | `16px` · `1.80` / `1.58` | `16px` · `1.80` / `1.58` | `15.5px` · `1.78` / `1.55` |
| **Blank-Cue / Answer Pitch** | `7.5mm` (`21.3pt`) | `28px` | `28px` | `28px` |
| **Running Head / Folio** | `8pt` localized (`@page :first` suppressed) / `8.5pt` bare folio | Hidden | Hidden | Hidden |

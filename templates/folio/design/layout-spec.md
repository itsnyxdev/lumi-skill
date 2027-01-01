# `folio` — Book Layout Specification

**Booklet archetype:** Formal, book-like academic study booklet and monograph chapter (*جزوهٔ رسمی و کتاب‌گونه*).
**Primary reading direction:** Persian (RTL) first, with symmetric logical parity for English (LTR), Arabic, and bilingual technical prose.
**PDF target engine:** Chromium / Playwright (primary), with progressive compatibility for WeasyPrint.

---

## 1. Structural Diagnosis & Core Layout Decisions

The previous `folio` layout reserved a permanent `55mm` outer marginalia column (`48mm` lane + `7mm` gap) on every printed A4 page. On pages without margin notes, 31% of the printable width sat empty, forcing prose, tables, figures, and code into a cramped `120mm` lane. Meanwhile, body text printed at `9.5pt / 1.54` (too small and tight for Persian), `@media (max-width: 860px)` fired inadvertently during A4 print (`~794px`), and `@page` headers hardcoded `"Lumi Folio"` alongside `string(doc-title)` which Chromium does not render.

This specification replaces that lopsided two-lane sheet with a **classical asymmetric single-column book grid**:

1. **Full-measure book text block (`148mm × 247mm` on A4):** Eliminates the dead 30% empty column while preserving a calm `66–73 ch` reading measure at `11.5pt` and expanding figures, tables, and code by +23% (`120mm` → `148mm`).
2. **True RTL/LTR binding margins:** Generous `34mm` inner binding margin (right edge in RTL, left edge in LTR) paired with a `28mm` outer fore-edge margin and `24mm / 26mm` top/bottom margins—unmistakably a printed university press monograph, distinct from `breeze` (symmetric screen brief), `margin` (30/70 Cornell split), `spark` (2-column reference), `sketch` (drafting pad), and `chalk` (paired worked-problem rows).
3. **Zero-collision adaptive marginalia:** In A4 print and on screens below `1120px`, `.margin-note` renders as a calm **inset scholium** in normal flow immediately beneath its anchoring paragraph—zero dead columns and zero overlap. On wide desktop viewports (`≥ 1120px`), notes float cleanly into an outer marginalia track outside a centered `68ch` reading column.

---

## 2. Page Sizes, Binding Side & Margins

### 2.1 Print Page Format (A4 Portrait)

| Parameter | Dimension | Reason |
|---|---|---|
| **Trim size** | `210mm × 297mm` (ISO A4 portrait) | Standard university print and photocopy sheet across Iran, Europe, and academic PDF distribution. |
| **Binding side (RTL)** | **Right edge** (inner) / **Left edge** (outer) | Persian and Arabic books bind on the right and open left-to-right; spine allowance must sit on the right. |
| **Binding side (LTR)** | **Left edge** (inner) / **Right edge** (outer) | English books bind on the left and open right-to-left. |
| **Top margin** | `24mm` | Houses the `8.5pt` running head (`14mm` from top trim) plus `7mm` clear air above the first line of prose. |
| **Bottom margin** | `26mm` | Classical book proportion (bottom > top) keeps the text block visually lifted and gives the bottom folio `10mm` clearance from the trim edge. |
| **Inner (binding) margin** | `34mm` | Accommodates staple, comb, or perfect binding without pinching text or forcing the reader to flatten the spine. |
| **Outer (fore-edge) margin** | `28mm` | Comfortable thumb rest for holding printed sheets and light pencil ticks without making the page look lopsided. |
| **Text block (type area)** | `148mm × 247mm` | `210 − 34 − 28 = 148mm` wide; `297 − 24 − 26 = 247mm` tall. Aspect ratio `1.67` mirrors classical golden-ratio book proportions and delivers `66–73` characters per line at `11.5pt`. |

### 2.2 Single-Sided vs. Duplex Spreads

- **Single-sided default (student handouts & tablet/laptop PDFs):** Every page keeps the `34mm` binding margin on the **right** (RTL) or **left** (LTR), and `28mm` on the outer edge. Reason: most students print single-sided or view single pages vertically on tablets; consistent alignment prevents horizontal jumping between pages.
- **Duplex bound book spread mode (optional two-sided print):** When producing a duplex bound booklet, inner (`34mm`) and outer (`28mm`) margins alternate across spreads so facing pages mirror around the spine:
  - **RTL spreads:** Page 1 (and all odd recto pages) sits on the **left** of the open spread (`@page :left`) with `34mm` right (spine) and `28mm` left (fore-edge). Page 2 (and all even verso pages) sits on the **right** (`@page :right`) with `34mm` left (spine) and `28mm` right (fore-edge).
  - **LTR spreads:** Page 1 (and all odd recto pages) sits on the **right** (`@page :right`) with `34mm` left (spine) and `28mm` right (fore-edge). Page 2 (and all even verso pages) sits on the **left** (`@page :left`) with `34mm` right (spine) and `28mm` left (fore-edge).
  - **Facing-page gutter sum:** `34mm + 34mm = 68mm` across the bound spine, preserving full readability even in thick perfect-bound course packs.

### 2.3 Screen Viewports & Strict Media Isolation

All responsive screen breakpoints **must be scoped strictly to screen media** so no viewport breakpoint ever triggers during A4 print (`210mm ≈ 794px` at 96 dpi).

| Viewport Tier | Breakpoint | Reading Column | Side Padding / Outer Track | Reason |
|---|---|---|---|---|
| **Wide Desktop** | `screen`, `≥ 1120px` | Centered `68ch` (`660px` max) | `32px` gap + `200px` outer marginalia lane (inline-end) | Keeps prose centered and calm on pages with no notes while letting occasional marginalia sit beside their anchor paragraph. |
| **Tablet / Compact Desktop** | `screen`, `680px–1119px` | Centered `68ch` (`660px` max) | `32px` horizontal page padding; notes collapse inline | Matches tablet PDF reading proportions without squeezing the prose measure. |
| **Phone** | `screen`, `≤ 679px` | Fluid `100%` width | `16px` horizontal page padding; notes collapse inline | Preserves `42–55 ch` per line on `360–430px` phones without horizontal viewport overflow. |
| **Print / PDF** | `print` only | Fixed `148mm` type area | Defined exclusively by `@page` margins (`24/34/26/28mm`) | Complete decoupling from screen breakpoints prevents the old `860px` print collapse bug. |

---

## 3. Book Grid, Reading Measure & Typography Scale (Sizing Only)

*Note: Font families and visual styling belong to the Graphic Designer and Typesetter; this section specifies only structural sizes, line-heights, and vertical rhythm needed to establish the book grid.*

### 3.1 Body Measure & Line-Height

| Context | Body Size | Line-Height | Resulting Leading | Target Measure | Reason |
|---|---|---|---|---|---|
| **Print — Persian (RTL)** | `11.5pt` | `1.85` | `21.3pt` (`7.5mm`) | `148mm` (`~66–72 ch`) | Meets `criteria.md` (`11–12.5pt`, `1.7–1.9` Persian leading, `55–75 ch`); gives Naskh/Persian diacritics and descenders unhurried breathing room. |
| **Print — English (LTR)** | `11.5pt` | `1.55` | `17.8pt` (`6.3mm`) | `148mm` (`~70–75 ch`) | Matches Persian body size for bilingual parity while keeping Latin serif dense enough for university press prose. |
| **Screen — Desktop/Tablet** | `16.5px` (RTL) / `17px` (LTR) | `1.85` (RTL) / `1.65` (LTR) | `30.5px` / `28px` | `68ch` (`660px`) | Replicates the calm cadence of `11.5pt` print at desk viewing distance. |
| **Screen — Phone** | `16px` | `1.82` (RTL) / `1.62` (LTR) | `29px` / `26px` | `100% − 32px` | Prevents mobile zoom friction while keeping lines scannable. |

### 3.2 Structural Type Scale (Print / Screen)

| Element | Print Size | Print Line-Height | Screen Size | Space Above / Below (Print) | Reason |
|---|---|---|---|---|---|
| **Chapter Numeral (`.chapter-num`)** | `38pt` | `1.0` | `3.25rem` (`52px`) | `0mm` / `0mm` (grid-aligned) | Anchors Page 1 as a monograph chapter without dominating the title. |
| **Chapter Title (`H1`)** | `22pt` | `1.32` (RTL) / `1.22` (LTR) | `2rem` (`32px`) | `0mm` / `2.5mm` | Clear institutional authority; wraps cleanly in 1–2 lines across `112mm`. |
| **Subtitle** | `12pt` | `1.55` (RTL) / `1.4` (LTR) | `1.06rem` (`17px`) | `0mm` / `3mm` | Distinguishes descriptive scope from the canonical chapter title. |
| **Metadata Line** | `9pt` | `1.4` | `0.85rem` (`13.5px`) | `0mm` / `0mm` | Quiet bibliographic grounding (subject · sections · level). |
| **Major Section (`H2`)** | `15pt` | `1.45` (RTL) / `1.3` (LTR) | `1.35rem` (`21.5px`) | `9mm` / `3.5mm` | Strong asymmetric spacing (2.5× more space above than below) binds heading to its opening paragraph. |
| **Subsection (`H3`)** | `12.5pt` | `1.45` (RTL) / `1.35` (LTR) | `1.125rem` (`18px`) | `6.5mm` / `2.5mm` | Clear third-level break for subsections and end-of-chapter Exercises. |
| **Formal Block Title** | `11pt` | `1.4` | `0.95rem` (`15px`) | `0mm` / `2mm` | Keeps theorem/example/remark headings distinct from prose without rivaling `H2`. |
| **Paragraph (`p`)** | `11.5pt` | `1.85` / `1.55` | `16.5px` / `17px` | `0mm` / `3.5mm` | Clear paragraph separation without airy blog gaps. |
| **Inset Scholium (`.margin-note`)** | `9.5pt` | `1.65` (RTL) / `1.45` (LTR) | `0.85rem` (`13.5px`) | `4mm` / `4.5mm` | Legible for substantive historical notes (upgraded from cramped `8.5pt`) while visually subordinate to `11.5pt` prose. |
| **Tables (`th`, `td`)** | `9.5pt` | `1.45` (RTL) / `1.35` (LTR) | `0.875rem` (`14px`) | `5mm` / `5mm` (around table) | Fits 5-column academic comparisons comfortably inside `148mm` without crowding. |
| **Code (`pre code`)** | `8.75pt` | `1.48` | `0.85rem` (`13.5px`) | `4.5mm` / `4.5mm` | Fits `74–78` monospace characters across the `140mm` inner box width. |
| **Captions & Source Tags** | `9.5pt` / `8.5pt` | `1.5` (RTL) / `1.4` (LTR) | `0.85rem` / `0.8rem` | `2.5mm` from figure/table | Quiet, scannable attribution that never competes with prose. |
| **Running Head & Folio** | `8.5pt` / `9pt` | `1.2` | Hidden on screen | Inside `24mm` / `26mm` page margins | Whisper-quiet page navigation. |

---

## 4. Running Heads & Folios (Chromium / Playwright + WeasyPrint)

### 4.1 Chromium / Playwright Engine Constraints
- Chromium does **not** support CSS GCPM `string-set` / `string(doc-title)` inside `@page` margin boxes. Relying on `string(doc-title)` leaves the running head blank in Playwright PDFs, and hardcoding `"Lumi Folio"` leaks English product branding into Persian academic booklets.
- Modern Chromium (Playwright) **does** support `@page` margin boxes (`@top-left`, `@top-right`, `@bottom-center`, `@bottom-left`, `@bottom-right`) with static localized strings, `counter(page)`, `counter(page, persian)`, and `@page :first` / `@page :left` / `@page :right`.

### 4.2 Running Head Delivery Contract
1. **Never hardcode `"Lumi Folio"` or any template brand name** in `@page` margin boxes.
2. **Per-document running head injection (Primary — works in both Chromium/Playwright and WeasyPrint):** The HTML document's head (generated by `export_document.py` or authored directly in `sample-rtl.html` / `sample-ltr.html`) provides a minimal document-scoped `@page` string assignment with the localized course/subject name and chapter title (e.g., `"فصل ۰۲ · سری‌های فوریه و همگرایی دیریکله"` in RTL, `"Chapter 02 · Fourier Series and Dirichlet Convergence"` in LTR).
3. **WeasyPrint fallback:** Retain `string-set` on `.doc-title` as progressive enhancement for WeasyPrint when a document omits per-document `@page` strings. If neither is present in Chromium, the running head stays cleanly blank rather than displaying fallback branding.

### 4.3 Placement & Suppression Rules

| Page / Mode | Top Running Head (`14mm` from top trim) | Bottom Folio (`10mm` from bottom trim) | Reason |
|---|---|---|---|
| **Cover / Title Page (`@page cover`)** | Suppressed | Suppressed | Formal book covers never carry running heads or page numbers. |
| **Chapter Opener (`@page :first`)** | **Suppressed** | Centered quiet folio (`۱` in RTL via Persian counter; `1` in LTR) | Suppressing the top head avoids repeating the `H1` title immediately above itself; keeping a quiet bottom folio helps students keep loose printed sheets ordered. |
| **Body Pages — Single-Sided RTL** | **Right (`@top-right`):** Chapter number + short title; **Left (`@top-left`):** Subject / course name | Centered (`@bottom-center`): bare Persian numeral (`۲`, `۳`, ...) | Reading-start side carries the chapter anchor; bare numerals replace office-report `"Page 2 of 5"` clutter. |
| **Body Pages — Single-Sided LTR** | **Left (`@top-left`):** Subject / course name; **Right (`@top-right`):** Chapter number + short title | Centered (`@bottom-center`): bare Arabic numeral (`2`, `3`, ...) | Mirrors standard English university press running-head hierarchy. |
| **Body Pages — Duplex Spreads** | Outer top corner (`@top-left` on RTL odd / LTR even; `@top-right` on RTL even / LTR odd): verso carries subject/book title, recto carries chapter title | Outer bottom corner (or `@bottom-center`) | Places navigation cues at the thumb-flipping fore-edge of bound spreads. |

- **Clearance geometry:** Running head sits `14mm` below top trim with a hairline separator `3mm` below its baseline, leaving `7mm` of open white space before the first line of body text (total `24mm` top margin). Bottom folio sits `10mm` above bottom trim, leaving `12mm` of open space beneath the last line of body text (total `26mm` bottom margin).

---

## 5. Page Types & Chapter Opener Geometry

### 5.1 Chapter Opener (Page 1 of Every Chapter)
- **Top sink (ceremonial drop):** `6mm` additional top padding above `.doc-header` on print (total `30mm` from top trim to opener top edge) so the chapter opening feels grounded and distinct from continuation pages.
- **Two-zone horizontal lockup (`.doc-header`):** Spans the full `148mm` text block in print (`660px` on desktop/tablet) as a 2-column grid:
  - **Title zone (`inline-start`, `112mm` in print / `1fr` on screen):** Stacked vertically: canonical `H1` title → optional subtitle (`2.5mm` below) → compact single-line metadata (`subject · sections · level`, `3mm` below).
  - **Column gap:** `8mm` in print (`24px` on screen).
  - **Chapter numeral zone (`.chapter-num`, `inline-end`, `28mm` fixed in print / `88px` on screen):** Displays the short label (`فصل` / `Chapter`, `8.5pt`) stacked over the large display numeral (`۰۲` / `02`, `38pt` print / `3.25rem` screen, `tabular-nums`, `line-height: 1.0`), aligned cleanly to the top edge of the title zone.
- **Print immunity:** Because screen breakpoints are scoped to `@media screen`, this two-zone lockup **never collapses in A4 print**.
- **Phone collapse (`screen`, `≤ 679px` only):** `.chapter-num` moves above the title zone, aligned to `inline-start`, with label and numeral (`2rem`) set inline so narrow phone widths leave `100%` width for the `H1` title.
- **Opener closure & lead paragraph:** A structural bottom rule sits `4.5mm` beneath the metadata line, followed by `5mm` of vertical space before `.doc-lead` (full `148mm` measure). An optional epigraph (`blockquote`) follows `5mm` below `.doc-lead`, and Section `۲.۱` (`H2`) begins `8mm` below that.

### 5.2 Other Page Types (Multi-Chapter Booklets)
- **Cover / Title Page:** Dedicated `@page cover` named page with `break-after: page`. Asymmetric book-title grid aligned to `inline-start` across the `148mm` measure: series/course label at top (`40mm` from top margin), main booklet title (`28pt`) + subtitle (`13pt`) in the upper optical third, and author / institution / term / edition anchored in the lower quarter (`30mm` above bottom margin).
- **Table of Contents (3+ chapters):** Single-column `148mm` measure with `break-after: page`. Each entry pairs chapter number (`14mm` fixed `inline-start` column), canonical title (`1fr`), and right/end-aligned `tabular-nums` page number (`16mm` column). Optional `H2` sub-entries indent `14mm` from `inline-start`.
- **Body Pages:** Continuous linear flow inside the `148mm` measure. Formal callouts (`.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-example`) indent `5mm` from `inline-start` (leaving `143mm` inner width) with `5mm` vertical clearance above and below, keeping them visually aligned to the main margin without floating out into dead space.
- **Chapter Summary (`.callout-summary`):** Full `148mm` width capstone block with `5mm` inner padding and `7mm` clearance above. Flows naturally after the final section without forcing a wasteful page break.
- **Exercises (`.exercises`):** Opens with an `H3` heading (`8mm` above, `3.5mm` below, `break-after: avoid`). Numbered list spans `148mm` with a `7mm` hanging indent for Persian/Arabic exercise numerals and `3.5mm` vertical gap between items. Never forces a blank page before Exercises unless the author explicitly inserts `---pagebreak---`.

---

## 6. Pagination & Page-Break Rules

| Element / Situation | Break Rule | Reason |
|---|---|---|
| **Headings (`h1`, `h2`, `h3`) & `.doc-header`** | `break-after: avoid` | Guarantees no heading or chapter opener ever strands at the bottom of a page. |
| **Formal block titles (`.callout-title`), table `caption`** | `break-after: avoid` | Keeps theorem/example/table titles locked to their opening line or header row. |
| **Prose (`p`, `li`, `blockquote`, `.proof`)** | `orphans: 3; widows: 3` | Prevents single- or two-line stubs at page tops and bottoms. |
| **Short atomic blocks:** `.callout-tip`, `.callout-warning`, `<figure>`, `.margin-note`, `<blockquote>`, `.exercises li`, `tr` | `break-inside: avoid` | Keeps compact units, diagrams with captions, and single table rows intact without creating large half-page gaps. |
| **Long splittable blocks:** `<table>`, `.callout-example`, `.proof`, `.callout-note` (multi-paragraph), `.callout-summary`, `<ol>`, `<ul>` | `break-inside: auto` (allow breaks between internal paragraphs/steps/rows) | Prevents half-page empty voids when a worked example, long proof, or multi-row table starts in the lower half of a page. |
| **Manual break (`.page-break`)** | `break-before: page` | Honors explicit `---pagebreak---` dividers between Cover, TOC, and Chapters. |

---

## 7. Edge-Case Layout Specifications

### 7.1 Long Multi-Page Tables
- **Pagination:** Outer `<table>` MUST allow page breaks (`break-inside: auto`). `<thead>` uses table-header-group so column headers repeat cleanly at the top of every continuation page; `<tfoot>` uses table-footer-group. Individual `<tr>` rows use `break-inside: avoid` so no cell splits mid-line.
- **Caption placement:** `<caption>` sits above the table (`break-after: avoid`) with `2.5mm` clearance before the top rule.
- **Width & density:** Spans the full `148mm` text block in print (`9.5pt` text, `4.5pt 5.5pt` cell padding). Descriptive text columns wrap naturally; short numeric/formula columns use `tabular-nums` and `nowrap`. If a dense comparison exceeds 5 columns, step table size down to `8.5pt` (floor: `8pt`) before allowing narrow columns to wrap aggressively.
- **Screen overflow:** Wrapped in a keyboard-focusable horizontal scroll container (`.table-scroll`, `tabindex="0"`) on viewports `< 680px`; in print, overflow resets to visible so nothing clips.

### 7.2 Tall & Wide Formulas (`.callout-formula` & Display Math)
- **BiDi isolation:** Every display equation and inline math span is strictly LTR (`dir="ltr"`, isolated) regardless of document direction.
- **Equation-number track:** Each `.formula-row` uses a two-part horizontal layout across the `148mm` text block (minus `4mm` inner horizontal padding = `140mm` usable):
  - Math expression track (`124mm` in print / `1fr` on screen), centered or `ltr`-start aligned.
  - Equation number track (`16mm` in print / `auto` on screen) at the **document's `inline-end`** (left edge in RTL `(۲.۱)`, right edge in LTR `(2.1)`), matching standard Persian and English mathematical press conventions.
- **Tall formulas (integrals, summations, `cases`, matrices):** Each individual `.formula-row` has `break-inside: avoid` and `3.5mm` vertical padding so tall limits and fractions never clip or collide with horizontal rules. Multi-equation `.callout-formula` blocks (4+ equations) allow page breaks *between* `.formula-row` items while keeping the block title attached to the first equation.
- **Wide formulas:** On screen, the math track scrolls horizontally inside its row without pushing the equation number off-screen. In print (`124mm` math width), authors should break equations longer than `124mm` across two aligned lines at binary operators (`=`, `+`, `−`); as a safety net, print display math scales down to `10pt` (floor: `9pt`) before wrapping—never overflowing the outer margin.

### 7.3 Wide Code Listings (`<pre><code>`)
- **BiDi isolation:** Strictly LTR (`dir="ltr"`, isolated) in both RTL and LTR booklets.
- **Measure & capacity:** Spans the full `148mm` text block with `4mm` horizontal inner padding (`140mm` inner width). At `8.75pt` monospace (`line-height: 1.48`), `140mm` accommodates **74–78 characters per line** without wrapping—sufficient for clean academic Python/MATLAB/C listings.
- **Overflow protection:**
  - **Screen:** Horizontal scroll (`overflow-x: auto`) preserves exact indentation and code readability.
  - **Print:** Soft-wrap long lines (`pre-wrap` / `break-word`) inside the `140mm` box so lines exceeding 78 characters never clip at the page trim edge.
- **Pagination:** Standard short listings (up to ~18 lines) keep `break-inside: avoid` so a 10-line numerical verification stays whole. Longer listings allow breaks between lines so they never push half a page blank.

### 7.4 Margin Notes (`.margin-note`) & Collision Prevention
- **Print (`A4`) & Tablet/Phone (`screen < 1120px`):** `.margin-note` renders as an **inset scholium** in normal vertical document flow directly after the paragraph containing its superscript `.note-ref`:
  - Indented `10mm` from `inline-start` (leaving `138mm` width in print), with `4mm` clearance above and `4.5mm` below, `break-inside: avoid`.
  - Because inset scholia participate in normal vertical flow, **collision with body prose, tables, figures, formulas, or adjacent notes is structurally impossible**, and pages without notes carry **zero empty margin column**.
- **Wide Desktop (`screen ≥ 1120px`):** `.margin-note` floats into the `200px` outer marginalia lane (`32px` gap outside the centered `660px` reading column):
  - `float: inline-end` paired with `clear: inline-end` and `16px` bottom margin guarantees that consecutive notes anchored in the same or adjacent short paragraphs stack vertically in reading order and **never overlap each other**.
  - The `32px` gutter strictly separates notes from body prose.
  - Figures, tables, formula blocks, and code blocks remain strictly within the `660px` reading column on desktop so they **never collide** with floated marginalia in the outer lane.

---

## 8. Quick Reference Summary (Print A4 vs. Desktop Screen)

| Dimension | Print (A4 Portrait) | Wide Desktop (`≥ 1120px`) | Phone (`≤ 679px`) |
|---|---|---|---|
| **Canvas / Trim** | `210mm × 297mm` | Fluid viewport | Fluid viewport |
| **Margins / Padding** | `24mm` T · `34mm` inner · `26mm` B · `28mm` outer | Centered shell, `32px` outer padding | `16px` horizontal padding |
| **Text Block Width** | `148mm` (`66–73 ch`) | `660px` (`68ch`) | `100% − 32px` |
| **Body Type / Leading** | `11.5pt` · `1.85` (RTL) / `1.55` (LTR) | `16.5px` / `17px` · `1.85` / `1.65` | `16px` · `1.82` / `1.62` |
| **Chapter Opener** | `112mm` title + `8mm` gap + `28mm` `.chapter-num` | `1fr` title + `24px` gap + `88px` `.chapter-num` | Stacked (`.chapter-num` above title) |
| **Margin Notes** | Inset scholium (`10mm` start indent, normal flow) | Floated `200px` outer lane (`32px` gap, `clear: inline-end`) | Inset scholium (full width, normal flow) |
| **Running Head / Folio** | `8.5pt` localized head (`@page :first` suppressed) / `9pt` bare folio | Hidden | Hidden |

# `spark` — Book & Page Layout Specification

**Template:** `spark` (*مرور سریع و فرمول‌نامه* — Quick Revision & Formula Sheet)<br>
**Target dials:** `FORMALITY: 6 | DENSITY: 7 | ORNAMENT: 1`<br>
**Primary direction:** Persian (RTL) first, with exact logical symmetry for English (LTR), Arabic, and bilingual STEM sheets.<br>
**Target renderer:** Chromium / Playwright PDF (with full compatibility for WeasyPrint and responsive web/tablet viewing).

---

## 1. Layout Architecture & Differentiation

The previous `spark` edition compressed six dense sections onto two A4 sides using `8.2pt` print body text (`line-height: 1.32`) and CSS multi-column flow (`column-count: 2`). In multi-page print, CSS `column-count` caused cramped `~88mm` columns, clipped Persian phrases, broken formulas, and unpredictable column-to-page splits.

The redesigned `spark` replaces fragile multi-column flow with an **Index-Rail Reference Grid**:
- **No CSS `column-count` anywhere** (print or screen).
- **Comfortable `11pt` print body** with calm Persian leading (`1.72`), achieving Density 7 through horizontal ledger alignment, structured grouping, and compact tables rather than microscopic text.
- **Target length:** **3–4 calm A4 pages** for a single-unit revision sheet (e.g., the 5-section Classical Mechanics sample flows cleanly across **4 A4 pages**).
- **Distinct from all other Lumi templates:**
  - `breeze`: 760px single-column screen-first brief.
  - `folio`: Asymmetric `148mm` university-press monograph (`24mm / 34mm / 26mm / 28mm` margins) with outer scholia.
  - `chalk`: 1-problem-per-page monochrome sheet with paired reasoning/calculation columns and handwriting space.
  - `margin`: 30% / 70% Cornell cue/notes split with a vertical self-test fold line.
  - `sketch`: Practice workbook with ISO corner title block and lined/grid answer pads.
  - **`spark`:** `176mm` A4 reference sheet built on a **`16mm` leading Index Rail + `4mm` gutter + `156mm` content field**, anchoring section numbers (`۰۱`–`۰۵`) and formula codes (`۱.۱`–`۳.۶`) on a single vertical scan axis while splitting every **Indexed Formula–Condition Ledger** into explicit horizontal CSS Grid tracks.

---

## 2. Page Format, Binding Side & Margins

### 2.1 Print Page Geometry (A4 Portrait)

| Property | RTL (Persian / Arabic — Primary) | LTR (English — Twin) | Rationale |
|---|---|---|---|
| **Trim size** | `210mm × 297mm` (A4 portrait) | `210mm × 297mm` (A4 portrait) | Standard academic & photocopy paper size across schools and universities. |
| **Binding side (spine)** | **Right** (`inline-start`) | **Left** (`inline-start`) | Persian/Arabic booklets bind on the right and open right-to-left; English binds on the left. |
| **Top margin** | `18mm` | `18mm` | Holds the running header band (`8mm–13mm` from top trim) plus `5mm` clear air above the type area. |
| **Bottom margin** | `18mm` | `18mm` | Holds the centered folio (`9mm–13mm` from bottom trim) plus `5mm` clear air below the type area. |
| **Inner (binding) margin** | `20mm` (Right) | `20mm` (Left) | Clears 2-ring binder punches (`12mm` hole center + `4mm` clearance), corner staples, and spiral coils in multi-sheet packs. |
| **Outer (fore-edge) margin** | `14mm` (Left) | `14mm` (Right) | Safely clears `5–6mm` office laser/copier dead zones (fixing old Spark's `9mm` clipping risk) while keeping `176mm` of horizontal lookup width. |
| **Printable type area** | `176mm × 261mm` | `176mm × 261mm` | `83.8%` page width × `87.9%` page height — wide enough for 3-track formula ledgers and 5-column lookup tables without shrinking prose. |

### 2.2 Standalone Sheets vs. Duplex Multi-Unit Packs (Spreads)

- **Standalone revision sheets (3–4 pages, default):** Use uniform inner/outer margins (`20mm` binding / `14mm` outer) on every page via direction-scoped named pages (`rtl-page` for RTL, `ltr-page` / default for LTR). This prevents horizontal page-jumping when students read on tablets or print single-sided handouts.
- **Duplex-printed multi-unit exam packs (optional spread mode):** Mirror inner (`20mm`) and outer (`14mm`) margins on facing pages:
  - **RTL spreads:** Recto (odd) pages sit on the **left** of an open spread (spine on the **right**, so `20mm` right / `14mm` left); verso (even) pages sit on the **right** of an open spread (spine on the **left**, so `20mm` left / `14mm` right).
  - **LTR spreads:** Recto (odd) pages sit on the **right** (`20mm` left / `14mm` right); verso (even) pages sit on the **left** (`20mm` right / `14mm` left).

### 2.3 Screen Page & Responsive Breakpoints

All responsive breakpoints must be strictly isolated to **screen media only** so Chromium/Playwright A4 print rendering (`~794px` CSS viewport width at 96 dpi) is never hijacked by tablet or phone layout rules.

| Viewport Tier | Width Range | Sheet Width & Padding | Grid Behavior |
|---|---|---|---|
| **Desktop / Laptop** | `≥ 900px` | Centered sheet container, `max-width: 880px`, `32px` horizontal padding (`816px` inner grid), `36px` vertical padding | Full 3-track Index-Rail Reference Grid (`64px` rail + `16px` gutter + `736px` field), matching A4 print proportions. |
| **Tablet** | `640px – 899px` | Fluid `100%` width, `24px` horizontal padding, `28px` vertical padding | Index Rail narrows to `48px` (`12px` gutter); Formula Ledger stays 3-track (`48px` code + `1.12fr` equation + `1fr` condition); tables stay full width or scroll smoothly if needed. |
| **Phone** | `< 640px` | Fluid `100%` width, `16px` horizontal padding, `20px` vertical padding | Single-column flow: `H2` index sits inline beside title (`36px` min width); Formula Ledger rows stack (`[Code + Equation]` on row 1, `Condition/Note` on row 2); callouts and prose span `100%`; tables scroll inside a keyboard-focusable horizontal wrapper; code scrolls horizontally. |

---

## 3. Structural Grid & Column Geometry

### 3.1 The `176mm` Index-Rail Reference Grid (Print)

The `176mm` type area is divided into two logical zones using explicit CSS Grid tracks (never `position: absolute` or negative margin floats):

| Zone | Print Width | Screen Width (Desktop) | Logical Position | Role |
|---|---|---|---|---|
| **Index Rail** | `16mm` | `64px` | `inline-start` (Right in RTL, Left in LTR) | Dedicated vertical scan lane for two-digit section indices (`۰۱`–`۰۵`) and formula codes (`۱.۱`–`۳.۶`). |
| **Rail Gutter** | `4mm` | `16px` | Between rail and field | Clean visual separation preventing index numbers from touching titles or equations. |
| **Primary Content Field** | `156mm` | `736px` | `inline-end` | Main reading and lookup field aligned to a single vertical plumb line (`20mm` from `inline-start` of type area). |
| **Total Type Area** | **`176mm`** | **`816px`** | Full sheet span | Spanned by Sheet Opener, `H2` rules, Formula Ledgers, Tables, Figures, Worked Micro-Checks, Code, and 60-Second Recaps. |

### 3.2 Horizontal Alignment by Component

| Component | Span | Inner Text Width (Print) | Approx. Measure (CPL at `11pt`) | Rationale |
|---|---|---|---|---|
| Sheet Opener (`.doc-header`) | `176mm` (full) | `176mm` | N/A (title + 1–2 line conventions) | Anchors the top of Page 1 cleanly across the entire sheet. |
| Section Heading (`H2`) | `176mm` (`16mm` + `4mm` + `156mm`) | `156mm` title | 2–5 words | Index numeral locks onto the `16mm` rail; title aligns with prose below. |
| Orientation Prose & Drills | `156mm` (inset `20mm` from `inline-start`) | `156mm` (max `148mm` prose measure) | `68–75` CPL (Persian & English) | Honors `criteria.md`'s 55–75 CPL reading comfort while keeping the `16mm` Index Rail clean. |
| Short Callouts (`NOTE`, `TIP`, `WARNING`) | `156mm` (inset `20mm` from `inline-start`) | `146mm` (`5mm` inline padding each side) | `65–72` CPL | Keeps the `16mm` Index Rail unobstructed for rapid section/formula scanning; keeps 2–4 line boxes crisp. |
| **Formula–Condition Ledger (`FORMULA`)** | `176mm` (full) | Explicit 3-track grid (see §3.3) | Paired equation + short note | Uses full sheet width so equations and conditions sit side-by-side without wrapping. |
| Comparison Tables (`table`) | `176mm` (full) | `176mm` across 3–5 columns | Concise cell phrases | Gives 5-column lookup tables `28–42mm` per column so cells stay 1–2 lines tall. |
| Schematic Figures (`figure`) | `176mm` (full) | `176mm` max diagram width | Caption `156mm` | Prevents tiny cramped vector labels on diagrams such as inclined-plane FBDs. |
| Worked Micro-Check (`EXAMPLE`) | `176mm` (full) | `166mm` (`5mm` inline padding) | Wide display equations + 3 steps | Prevents multi-term substitution equations from breaking mid-expression. |
| Numerical Verification (`pre`) | `176mm` (full) | `166mm` (`5mm` inline padding) | `~82` monospace chars at `9.5pt` | Fits standard 75–80 character Python verification lines on a single print line. |
| 60-Second Recap (`SUMMARY`) | `176mm` (full) | `166mm` (`5mm` inline padding) | 3–4 single-sentence bullets | Acts as a full-width closing anchor before the Rapid Self-Check drills. |

### 3.3 Signature Element Geometry: Indexed Formula–Condition Ledger

Every `> [!FORMULA]` block is structured as a unified container (`176mm` print / `100%` screen) composed of three stacked bands:

1. **Ledger Header Band:**
   - Full `176mm` width (`padding: 2.2mm 4mm` print; `8px 14px` screen).
   - Displays the formula range and canonical topic group title (e.g., *فرمول‌های ۱.۱ تا ۱.۴ · معادلات حرکت با شتاب ثابت*).
2. **Equation Rows (Explicit 3-Track Grid — One Grid Row per Formula):**
   - **Track 1 — Formula Code (`inline-start`):** `16mm` fixed (`64px` desktop, `48px` tablet). Displays tabular code `(۱.۱)` / `(1.1)` vertically aligned with the `H2` Index Rail.
   - **Gap 1:** `4mm` (`16px` desktop, `12px` tablet).
   - **Track 2 — Canonical Equation:** `80mm` (`minmax(0, 1.12fr)` screen). Always isolated LTR (`dir="ltr"`), left-aligned inside the track so stacked equations share a crisp vertical start edge. Minimum row height `9.5mm` (`2.2mm` top/bottom padding) so fractions and superscripts breathe.
   - **Gap 2:** `4mm` (`16px` desktop, `12px` tablet).
   - **Track 3 — Selector / Missing-Variable Note (`inline-end`):** `72mm` (`minmax(0, 1fr)` screen). Concise RTL/LTR note stating the missing variable or operational trigger (e.g., *کمیت غایب: زمان $t$*).
   - **Check:** `16mm + 4mm + 80mm + 4mm + 72mm = 176mm` exact fit.
   - **Graceful Markdown fallback:** If raw Markdown emits a plain `<ul><li>` list inside `.callout-formula` without explicit row sub-elements, the list renders inside the `156mm` content field (`20mm` inset) with `2.2mm` vertical item spacing so nothing breaks.
3. **Validity & SI Units Footer Strip:**
   - Full `176mm` width (`padding: 2.5mm 4mm` print; `10px 14px` screen), separated from the final equation row by a horizontal rule.
   - Two clearly delineated compact lines at `9.5pt` (`14px` screen):
     - Line 1: **Validity condition** (*شرط اعتبار / Valid when*).
     - Line 2: **SI variable & unit key** (*کلید یکاها / SI units*).

---

## 4. Typography Scale & Vertical Rhythm (Measurements Only)

*Note: Font families and color tokens are owned by the Graphic Designer and Typesetter; this section fixes the dimensional scale required to guarantee readability, 55–75 CPL measure, and a 3–4 page A4 budget.*

| Element | Print Size | Print Line-Height (RTL / LTR) | Screen Size (Desktop / Phone) | Print Spacing (Before / After) | Rationale |
|---|---|---|---|---|---|
| **Body prose** | **`11pt`** | **`1.72` / `1.50`** | `16px` / `15px` | `0 / 2.5mm` | Meets `criteria.md` `11–12.5pt` floor and `1.7–1.9` Persian leading; rescues `spark` from old `8.2pt` eye strain. |
| **`H1` Sheet Title** | `18pt` | `1.30` / `1.20` | `26px` / `22px` | `1.5mm / 2.5mm` | Authoritative opener that stays compact (`1–2` lines) on Page 1. |
| **`H2` Section Heading** | `13pt` | `1.35` / `1.25` | `19px` / `17px` | `7.5mm / 3mm` | Clear visual pause between topics without wasting half-pages. |
| **`H3` Sub-group** | `11pt` | `1.40` / `1.30` | `16px` / `15px` | `4.5mm / 2mm` | Subordinate anchor for Rapid Self-Check or split tables. |
| **Ledger Equations** | `11.5pt` | `1.45` (LTR) | `17px` / `16px` | `2.2mm` row pad | Slightly larger than prose so subscripts (`v_0`, `μ_s`) and fractions survive B&W photocopying. |
| **Validity Strip, Tables, Captions, Quick Key** | `9.5pt` | `1.55` / `1.40` | `14px` / `13.5px` | `1.8mm–2.2mm` cell pad | Dense reference tier: compact enough for 5-column matrices while staying crisp in print and photocopy. |
| **Code Verification (`pre`)** | `9.5pt` | `1.45` (LTR) | `14px` / `13px` | `3mm / 4mm` | Fits `~82` chars across `166mm` inner width without wrapping. |
| **Running Heads & Folios** | `8.5pt` | `1.30` | Hidden on screen | In `18mm` page margins | Quiet peripheral orientation that never competes with body copy. |

---

## 5. Openings, Running Heads & Folios

### 5.1 Page Types & Opening Geometry

| Page Type | Margin Rule | Running Head | Bottom Folio | Opening Structure |
|---|---|---|---|---|
| **Cover** *(multi-unit pack only)* | `24mm` all sides (`@page cover`) | Suppressed | Suppressed | Course/exam title, subtitle, unit list, edition; forced page break after. |
| **Formula Index / Contents** *(multi-unit pack only)* | Standard (`18mm / 20mm / 18mm / 14mm`) | Suppressed on first index page | Shown | Structured index table (`Unit #`, `Topic`, `Formula Range`, `Page`); forced page break before Sheet 01. |
| **Page 1 — Sheet Opener** *(every standalone sheet)* | Standard (`@page :first`) | **Suppressed** | **Shown** | Single-band `176mm` `.doc-header` (`~32–38mm` tall): meta + sheet code row, `H1` title, and 1–2 line **Conventions & Units** baseline. Section `۰۱` begins immediately below (`6mm` gap). |
| **Pages 2+ — Reference Body** | Standard (`rtl-page` / `ltr-page`) | **Shown** | **Shown** | Natural multi-page flow across Sections `۰۱`–`۰۵` with zero forced breaks between sections. |

### 5.2 Running Head & Folio Placement (Pages 2+)

Running heads sit inside the `18mm` top margin (`8mm–13mm` from the top trim edge, leaving `5mm` of air above the type area). Folios sit inside the `18mm` bottom margin (`9mm–13mm` from the bottom trim edge, leaving `5mm` of air below the type area).

| Margin Box | RTL (`@page rtl-page`) | LTR (`@page ltr-page` / default) |
|---|---|---|
| **`@top-right`** | Sheet title & code (e.g., *مکانیک کلاسیک · برگهٔ مرور ۰۱*) | Unit scope (e.g., *Units 1–3 · Formula Reference*) |
| **`@top-left`** | Unit scope (e.g., *فصل‌های ۱ تا ۳ · فرمول‌نامه*) | Sheet title & code (e.g., *Classical Mechanics · Revision Sheet 01*) |
| **`@bottom-center`** | Localized Persian pagination (*صفحهٔ ۲ از ۴* using Persian numerals) | Localized English pagination (*Page 2 of 4*) |

**Rationale:** Placing the sheet title at `inline-start` (`@top-right` in RTL, `@top-left` in LTR) and the unit scope at `inline-end` mirrors natural reading order in both directions. Centering the folio at `@bottom-center` aligns with `templates/DESIGN.md` Section 5 and stays stable in both single-sided printouts and tablet PDF viewers.

### 5.3 Estimated Page Flow (5-Section Sample Sheet)

With `261mm` printable height per page at `11pt` body / `1.72` RTL leading:
- **Page 1 (`~220mm` used):** Sheet Opener (`36mm`) + Section `۰۱` Linear Kinematics (`~180mm`: intro, Formula Ledger `۱.۱–۱.۴`, Table `۱.۱`, Exam Trap).
- **Page 2 (`~240mm` used):** Section `۰۲` Newton's Laws (`~240mm`: intro, Core Principle note, Formula Ledger `۲.۱–۲.۵`, Figure `۲.۱` FBD schematic, Exam Trap).
- **Page 3 (`~215mm` used):** Section `۰۳` Work, Energy & Power (`~215mm`: intro, Formula Ledger `۳.۱–۳.۶`, Table `۳.۱`, Formula Selector tip).
- **Page 4 (`~245mm` used):** Section `۰۴` Worked Micro-Check (`~135mm`: 3-step numerical check + 6-line Python verification) + Section `۰۵` 60-Second Recap & Rapid Self-Check (`~110mm`: summary bullets + 3 drills + Quick Check Key).

Total: **4 calm, balanced A4 pages** (zero crammed pages, zero orphan half-lines, `~15–40mm` natural breathing room per page).

---

## 6. Pagination, Break Rules & Collision Prevention

### 6.1 General Break & Orphan/Widow Rules

- **Paragraphs & list items:** `orphans: 3; widows: 3;` to eliminate single-line stragglers at page tops or bottoms.
- **Headings (`H1`, `H2`, `H3`):** Strictly `break-after: avoid` so no heading ever sits alone at a page bottom.
- **No forced breaks between standard sections (`H2`):** Sections flow naturally to prevent half-empty voids. Explicit author breaks (`---pagebreak---` → `.page-break`) are honored in print (`break-before: page`) and collapse to a quiet divider on screen.
- **Short callouts & self-check items:** `.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-summary`, and individual `.exercise-item`s enforce `break-inside: avoid` (all are 2–5 lines tall and must remain whole).

### 6.2 Edge-Case Protection Rules

| Edge Case | Print Behavior | Screen Behavior | Rationale |
|---|---|---|---|
| **Long tables** (`> 6` rows or spanning a page break) | **Never** apply `break-inside: avoid` to `<table>`. Enforce `thead` as repeating table header group, `tfoot` as repeating footer group, and `break-inside: avoid` on every `<tr>`. Keep `<caption>` bound to the table (`break-before: avoid` when placed below; `break-after: avoid` when above). Max 5 columns on `176mm` (`≥ 24mm` per column); if 6+ columns occur, drop cell text to `9pt` and horizontal padding to `2mm` or split into two stacked tables. | Wrapped in a keyboard-focusable horizontal scroll container (`overflow-x: auto`) on narrow viewports so cells never crush into unreadable 1-word vertical columns. | Prevents giant half-page whitespace gaps while guaranteeing column headers remain visible on continuation pages. |
| **Long Formula–Condition Ledgers** (`> 6` rows or `> 130mm` tall) | Standard ledgers (`≤ 6` rows) use `break-inside: avoid` so equations and their Validity/Units strip never separate. For long ledgers (`> 6` rows, `.formula-ledger--long`), allow breaks **between** rows (`break-inside: auto` on outer container) while keeping `break-after: avoid` on the header, `break-inside: avoid` on every `.formula-row`, and `break-before: avoid` on the Validity & Units footer strip. | Continuous vertical stack; zero clipping. | Keeps short 4–6 formula groups intact while preventing 10+ row tables (e.g., trig/integral sheets) from creating half-page blanks. |
| **Tall or wide formulas** (multi-line fractions, matrices, piecewise cases, long derivations) | Inside a Formula Ledger, wide/tall equations use a stacked row layout (`.formula-row--wide`): Track 1 (`16mm`) holds the code, Track 2 expands across the full `156mm` content field for the equation, and Track 3 (condition note) drops to a full-width sub-line immediately beneath inside the same `break-inside: avoid` row. Inside Worked Micro-Checks (`.callout-example`), allow breaks between numbered steps while enforcing `break-inside: avoid` on each step and every display equation. | Equations wrap inside a horizontally scrollable math container if wider than phone viewport (`< 640px`), preventing page-wide overflow. | Eliminates overlapping stacked fractions and prevents a single long equation from crushing the condition column. |
| **Wide code blocks** (`<pre><code>`) | Always isolated LTR (`dir="ltr"`), spanning full `176mm` (`166mm` inner width → `~82` chars at `9.5pt`). Enable soft-wrapping (`pre-wrap` / `overflow-wrap`) in print as a safety net so lines beyond 82 characters wrap cleanly instead of clipping at the page margin. `break-inside: avoid` for short snippets (`≤ 10` lines); `break-inside: auto` for longer blocks. | `overflow-x: auto` with keyboard focusability (`tabindex="0"`) so code stays single-line scannable on phones without breaking viewport width. | Guarantees zero right-edge text clipping in Playwright PDFs while preserving clean horizontal scrolling on mobile. |
| **Side notes & margin annotations colliding with body** | `spark` intentionally omits outer margin scholia (reserved for `folio`). The `16mm` Index Rail is built with explicit CSS Grid tracks (never `position: absolute` or negative margins), making overlap with body prose structurally impossible at any zoom or font metric. Inline `.source-tag` citations stay inline at sentence end. If legacy Markdown emits a `.margin-note`, it degrades to a normal-flow block aligned to the `156mm` content field (`break-inside: avoid`), never floating over text or into the `14mm` outer margin. | Same grid/normal-flow discipline; collapses cleanly to `100%` width on phones. | Zero risk of colliding text, overlapping annotations, or clipped margin text on photocopy edges. |
| **Schematic figures & diagrams** (`<figure>`) | Full `176mm` max-width; recommended schematic height `50mm–85mm` so a diagram pairs comfortably with a Formula Ledger on the same page. Enforce `break-inside: avoid` on `<figure>` so diagram and `<figcaption>` never separate. | Scales proportionally to `100%` container width (`height: auto`). | Preserves vector legibility and prevents orphaned captions. |

---

## 7. Handoff Notes for Downstream Agents

- **Graphic Designer:** Style the `16mm` Index Rail numerals (`۰۱`–`۰۵` and `۱.۱`–`۳.۶`), the 3-band Indexed Formula–Condition Ledger, and the hairline horizontal rules using `spark`'s restrained palette discipline (`ORNAMENT: 1`, zero status pills, zero decorative icons, photocopy-safe contrast `≥ 4.5:1`).
- **Typesetter:** Implement the `176mm` Index-Rail Reference Grid using logical properties (`margin-inline-start`, `padding-inline`, `border-inline-start`) so one shared `template.css` serves both RTL and LTR without forking. Scope all responsive breakpoints strictly inside `@media screen` so A4 print never collapses into tablet/mobile rules, and configure `@page rtl-page` / `@page ltr-page` + `@page :first` with localized running heads and folios.

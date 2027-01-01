# `margin` — Visual Design Specification

**Booklet archetype:** Active-recall Cornell study sheet and lecture-note booklet (*برگهٔ یادگیری فعال و یادداشت‌برداری کرنل*).
**Primary reading direction:** Persian (RTL) first, with full logical parity (`inline-start` / `inline-end`) for English (LTR), Arabic, and bilingual STEM/technical notes.
**Upstream inputs:** [`editorial-spec.md`](./editorial-spec.md) and [`layout-spec.md`](./layout-spec.md) (zero structural conflicts; all page geometry, `52mm / 126mm` Cornell tracks, `70.0mm` fold-line placement, `7.5mm` writing-rule pitch, and type sizes adhere strictly to `layout-spec.md`).

---

## 1. Visual Identity & Suite Differentiation

`margin` is the **writable stationery active-recall notebook** in the 6-template Lumi suite—calm, tactile, and purpose-built for folding, pencil annotation, and classroom photocopying:

| Template | Archetype | Persian Fonts | LTR Fonts | Default Palette |
|---|---|---|---|---|
| `breeze` | Screen technical brief | Estedad + Vazirmatn | Estedad + Vazirmatn | `glacier` (pale blue) |
| `folio` | Formal academic book / monograph | Markazi Text | Source Serif 4 + IBM Plex Mono | `oxford` (oxblood on `#FFFFFF`) |
| `chalk` | Photocopiable worked problems | Sahel Black + Sahel Regular | Sahel Black + Sahel Regular | `graphite` (zero-fill B&W) |
| `spark` | 2-column A4 cheatsheet | IBM Plex Sans Arabic | Barlow Condensed + Barlow + JetBrains Mono | `amber` (vermilion) |
| `sketch` | Engineering workbook | Vazirmatn + IBM Plex Sans Arabic | Outfit + DM Sans + Space Mono | `cobalt` (vellum & blueprint) |
| **`margin`** | **Active-recall Cornell sheet** | **Verified OFL-1.1 humanist sans (see §2 — zero overlap)** | **`Source Sans 3` + `Inconsolata`** | **`linen` (pure `#FFFFFF` notes + writable light sage cue margin & deep pine `#1F4E3D` structural ink)** |

**Core visual discipline (`FORMALITY: 4 | DENSITY: 6 | ORNAMENT: 1`):**
- **Writable, photocopy-safe cue margin (no dark slab):** The previous `margin` filled 29% of the page with a solid dark `#1F4E3D` slab—unusable for pencil stars/notes and muddy in B&W photocopy. The redesigned `margin` keeps pure `#FFFFFF` notes paper paired with a calm, writable light cue margin (`--cue-bg: #F5F8F6` in Option 1, <4% ink coverage; or pure `#FFFFFF` in Options 2–3), anchored by deep pine (`#1F4E3D`) structural ink, a crisp `1pt` dashed fold line at `70.0mm`, and `7.5mm` ruled writing lines in `.is-blank-cues` class mode.
- **Zero SaaS bloat:** Zero `9999px` pill badges, zero icon callout cards, zero drop shadows, zero `!important`.
- **Distinct bundled OFL-1.1 typography:** Every font ships locally in `templates/margin/fonts/` with **at most 2 prose/display families per direction + 1 monospace for code** (`criteria.md`) and **zero overlap** with `breeze`, `folio`, `chalk`, `spark`, or `sketch`.
- **B&W photocopy proof:** Every component is distinguished by geometry, rule weight, stroke pattern, indentation, and typographic marker—never colour alone.

---

## 2. Three Visual & Typographic Directions (For Selection)

All three options source Persian type exclusively from verified **OFL-1.1** fonts in `persian-free-fonts.json` with confirmed GitHub / Google Fonts downloadable WOFF2/TTF releases, pair with **`Source Sans 3`** (OFL-1.1, Variable `200..900`) for LTR and **`Inconsolata`** (OFL-1.1, `400`/`600`) for code, preserve `linen` (`#1F4E3D` pine + `#9A4A2E` warm rust strictly for pitfalls) as default, and support all 5 shared Lumi palettes (`sky`, `matcha`, `latte`, `berry`, `coral`).

### Side-by-Side Comparison

| Dimension | Option 1 *(Recommended)*: Botanical Stationery Notebook | Option 2: Calligraphic Study Sheet | Option 3: Swiss-Modern Active Workbook |
|---|---|---|---|
| **Persian Vibe** | دفترچهٔ مطالعهٔ آرام و مدرن (warm humanist stationery) | جزوهٔ مطالعاتی با گرمای خوشنویسانه (subtle calligraphic nib warmth) | کاربرگ یادگیری فعال سوئیسی-مدرن (crisp structured workbook) |
| **RTL Display & Cue Anchors** | `Arad` (آراد — OFL-1.1, Variable `100..900`, `MohamadDarvishi/Arad` v2.5.2) | `Mikhak` (میخک — OFL-1.1, Variable `100..900`, `aminabedi68/Mikhak` v3.4) | `Normal Sans` (نرمال سنس — OFL-1.1, Variable + Static, `AzadQalam/normal-sans` v1.0.0) |
| **RTL Notes Prose & Cue Questions** | `Arad` (unified single Persian variable family, `400`–`700`) | `Mikhak` (unified single Persian variable family, `400`–`700`) | `Noto Sans Arabic` (OFL-1.1, Variable `100..900`, Google Fonts) |
| **LTR Display & Prose** | `Source Sans 3` (OFL-1.1, Variable `200..900`) | `Source Sans 3` (OFL-1.1, Variable `200..900`) | `Source Sans 3` (OFL-1.1, Variable `200..900`) |
| **Code / Monospace** | `Inconsolata` (OFL-1.1, `400` / `600`) | `Inconsolata` (OFL-1.1, `400` / `600`) | `Inconsolata` (OFL-1.1, `400` / `600`) |
| **Total Type Families** | **2** (`Arad` + `Source Sans 3`) + 1 Mono | **2** (`Mikhak` + `Source Sans 3`) + 1 Mono | **3** (2 RTL + 1 LTR; max 2 per direction) + 1 Mono |
| **Writable Cue Margin Surface** | Whisper-light sage wash (`--cue-bg: #F5F8F6`, <4% ink) + `2.5pt solid --primary` binding spine | Pure `#FFFFFF` paper (0% background ink) + `18mm` solid `--primary` overbar above `.cue-index` | Pure `#FFFFFF` paper + `0.75pt solid --border-strong` outer frame + square `2px` `--primary` index chip (`[۰۱]`) |
| **Fold Line (`70.0mm`)** | `1pt dashed --primary` + quiet `✂` fold mark in `.cornell-fold-bar` | `1.25pt dashed --primary` + minimal `┆` fold ticks | `1pt dashed --rule-ink` + corner fold triangle `▸` in `.cornell-fold-bar` |
| **Callout Geometry (in Notes)** | Unboxed `inline-start` press-rules on `#FFFFFF` (solid / dashed / double / `▲`+overbar) | Unboxed top-and-bottom horizontal stationery bands (maximizes `120mm` horizontal room) | Crisp `0.75pt` hairline-framed stationery boxes (`2px` radius, `#FFFFFF` fill) with `2.5pt` role bar |
| **Bundle Footprint** | **Smallest (~240 KB WOFF2 total)** | **Small (~250 KB WOFF2 total)** | Medium (~340 KB WOFF2 total) |

### Detailed Option Profiles

#### Option 1 *(Recommended)* — Botanical Stationery Notebook (`Arad` + `Source Sans 3` + `Inconsolata`)
- **Why it works best for `margin`:** `Arad` (آراد) is a purpose-built contemporary Persian humanist sans-serif (`OFL-1.1`, variable `100..900`, Farsi digits supported) with open counters and calm stroke modulation that stays effortless to read at `11pt` notes prose and `9.5pt` cue questions while giving `18pt` session titles warm, non-corporate clarity. Pairing a single variable Persian family (`Arad`) with `Source Sans 3` in LTR delivers seamless bilingual optical weight and keeps the local bundle compact.
- **Visual character:** Fine botanical notebook stationery—pure `#FFFFFF` notes paper beside a whisper-light sage cue margin (`#F5F8F6`) anchored by a crisp `2.5pt` deep-pine (`#1F4E3D`) binding spine and a `1pt` dashed fold line at `70.0mm`. Pencil marks read effortlessly on top of `#F5F8F6`, and monochrome photocopiers drop the whisper tint cleanly to paper-white while preserving the sharp spine and dashed fold seam.
- **Trade-off:** Uses a very light tint (`#F5F8F6`) in colour print (~3–4% coverage) rather than strict 0% ink in the cue zone (though still dramatically cleaner and more economical than the legacy solid `#1F4E3D` slab).

#### Option 2 — Calligraphic Study Sheet (`Mikhak` + `Source Sans 3` + `Inconsolata`)
- **Why consider it:** `Mikhak` (میخک, `OFL-1.1`, variable `100..900`) introduces gentle calligraphic nib terminals that give Persian study sheets unmistakable warmth without slipping into formal textbook Naskh (`folio`). Pure `#FFFFFF` paper across *both* Cue and Notes columns achieves 0% background ink overhead for heavy classroom photocopying, and top-and-bottom horizontal callout bands keep the full `120mm` notes column visually wide open.
- **Trade-off:** With zero surface tint differentiating Cue from Notes, screen readers rely solely on the dashed fold line and `.cue-index` overbars to parse the two columns.

#### Option 3 — Swiss-Modern Active Workbook (`Normal Sans` + `Noto Sans Arabic` + `Source Sans 3` + `Inconsolata`)
- **Why consider it:** Separates structural hierarchy from body prose in Persian: `Normal Sans` (`OFL-1.1`) provides crisp geometric authority for session titles, cue anchors, fold bar, and table headers, while `Noto Sans Arabic` (`OFL-1.1`, variable) handles dense `11pt` STEM notes and `9.5pt` cue prompts with rock-solid Persian/Arabic glyph shaping. High-contrast square (`2px`) pine index chips (`۰۱`–`۰۵`) make scanning row numbers instantaneous during timed fold-to-test drills.
- **Trade-off:** Ships two Persian font families instead of one, and hairline-framed callout cards add slightly more visual structure inside the `120mm` notes column than Option 1's unboxed press-rules.

#### Candidates Evaluated & Excluded
- **`Playpen Sans Arabic` (OFL-1.1):** Clean handwritten vibe, but its playful, irregular baseline reduces scanning speed in `11pt` STEM/algorithm notes and clashes with dense formulas and comparison tables; better reserved for primary-school worksheets than university/konkoor study sheets.
- **`Shabnam` & `Samim`:** Mixed licensing (`OFL-1.1` Arabic glyphs + `Bitstream Vera / Apache-2.0` Latin glyphs) and limited static weight ranges compared to variable `OFL-1.1` families like `Arad` and `Mikhak`.
- **`Vazirmatn Soft`:** Visually too close to `Vazirmatn` (already used in `breeze` and `sketch`), weakening suite differentiation.

> **Sample Preview Plan:** Before locking `template.css`, the Typesetter can render the same 3 pages of [`sample-content.fa.md`](./sample-content.fa.md) and [`sample-content.en.md`](./sample-content.en.md) across Options 1, 2, and 3 for direct side-by-side comparison. `tokens.css` implements **Option 1 (Recommended)** as the baseline.

---

## 3. Semantic Colour Tokens & Computed WCAG 2.2 Contrast

`margin` implements all **12 core Lumi semantic tokens** (`--bg`, `--surface`, `--surface-tonal`, `--primary`, `--primary-soft`, `--secondary`, `--secondary-soft`, `--accent`, `--accent-soft`, `--text`, `--text-muted`, `--border`) plus 7 stationery-precision tokens (`--cue-bg`, `--primary-hover`, `--secondary-ink`, `--accent-ink`, `--rule-ink`, `--border-strong`, `--mark-bg`).

### 3.1 Signature Palette: `linen` (Option 1 Default — Botanical Pine & Warm Rust on White)

All contrast ratios below are **mathematically computed** using the WCAG 2.2 relative luminance formula:

| Token | Hex | Role | Contrast vs `#FFFFFF` | Contrast vs `--cue-bg` (`#F5F8F6`) | Contrast vs `--surface-tonal` (`#F3F6F4`) | WCAG Level |
|---|---|---|---|---|---|---|
| `--bg` | `#FFFFFF` | Pure white notes paper canvas (screen & print) | Base | — | — | — |
| `--surface` | `#FFFFFF` | Formula strips, figures, controls | Base | — | — | — |
| `--cue-bg` | `#F5F8F6` | Writable whisper-sage cue margin (Option 1; `#FFFFFF` in Options 2–3 & forced-colors) | Surface | Base | — | — |
| `--surface-tonal` | `#F3F6F4` | Quiet fill for code blocks, formula strips & summary capstone | Surface | — | Base | — |
| `--text` | `#1B221E` | Primary body copy & cue-question ink | **16.23:1** | **15.18:1** | **14.91:1** | AAA |
| `--text-muted` | `#4E5A53` | Metadata, captions, fold-bar hint, running heads, source tags | **7.21:1** | **6.75:1** | **6.63:1** | AAA / AA+ |
| `--primary` | `#1F4E3D` | Deep pine: cue binding spine, fold line, `.cue-index`, cue `H2`, `NOTE`/`EXAMPLE` rules, links | **9.48:1** | **8.87:1** | **8.71:1** | AAA |
| `--primary-hover` | `#15382B` | Pressed link state & diagram primary label text | **12.86:1** | **12.03:1** | **11.82:1** | AAA |
| `--primary-soft` | `#E9F2EC` | Text selection, active focus tint & primary diagram node fill *(never callout fill)* | Surface tint | — | — | — |
| `--secondary` | `#4E5A53` | Pine-slate: `TIP` dashed rule, secondary diagram stroke, fold-bar border | **7.21:1** | **6.75:1** | **6.63:1** | AAA / AA+ |
| `--secondary-ink` | `#38433D` | Deepened slate: `TIP` title & diagram secondary text | **10.30:1** | **9.64:1** | **9.47:1** | AAA |
| `--secondary-soft` | `#F3F6F4` | Secondary diagram node fill | Surface tint | — | — | — |
| `--accent` | `#9A4A2E` | Warm rust/terracotta: strictly `WARNING` / Common Pitfall rule, `▲` sigil & title | **6.19:1** | **5.79:1** | **5.69:1** | AA+ |
| `--accent-ink` | `#73341E` | Deepened rust: diagram accent text | **9.38:1** | **8.77:1** | **8.62:1** | AAA |
| `--accent-soft` | `#F7ECE6` | Diagram accent node fill only | Surface tint | — | — | — |
| `--rule-ink` | `#25302A` | Header closure rule, Booktabs top/mid/bottom rules, summary capstone, diagram edges | **13.68:1** | **12.80:1** | **12.57:1** | AAA |
| `--border` | `#D4DCD7` | Row-to-row hairlines, table body dividers, blank-cue & answer-box writing lines | Decorative (1.39:1) | — | — | Non-essential writing/row guide |
| `--border-strong` | `#66756C` | Code frame, blockquote rule, checkboxes, interactive controls, diagram neutral stroke | **4.85:1** | **4.54:1** | **4.46:1** | AA (UI ≥ 3:1) |
| `--mark-bg` | `#E1EFE6` | Key-term `<mark>` highlight (`--text` contrast **13.67:1**, paired with `1pt dotted --primary` underline) | Surface tint | — | — | AAA text |

**Diagram & Chip Contrast Verification (`linen`):**
- `--diag-primary-text` (`#15382B`) on `--diag-primary-fill` (`#E9F2EC`): **11.26:1** (AAA)
- `--diag-secondary-text` (`#38433D`) on `--diag-secondary-fill` (`#F3F6F4`): **9.47:1** (AAA)
- `--diag-accent-text` (`#73341E`) on `--diag-accent-fill` (`#F7ECE6`): **8.08:1** (AAA)
- `#FFFFFF` on `--primary` (`#1F4E3D`, used on active screen buttons and Option 3 index chips): **9.48:1** (AAA)

### 3.2 Shared Lumi Palettes (`data-palette="sky|matcha|latte|berry|coral"`)

All 5 shared palettes preserve `--bg: #FFFFFF` (pure white notes paper) and map each palette's whisper-light `--surface` tint from `templates/DESIGN.md` to `--cue-bg` so the writable cue margin adapts harmoniously without ever becoming dark or unwritable. Every text token passes **WCAG 2.2 AA (≥ 4.5:1)** across `#FFFFFF`, `--cue-bg`, and `--surface-tonal`:

| Palette | `--cue-bg` | `--primary` (vs `#FFF` / `--cue-bg`) | `--secondary` (vs `#FFF`) | `--accent` (vs `#FFF`) | `--text` (vs `#FFF` / `--cue-bg`) | `--text-muted` (vs `#FFF` / `--cue-bg`) | `--border-strong` (vs `#FFF`) |
|---|---|---|---|---|---|---|---|
| `sky` | `#F3F8FD` | `#0369A1` (**5.93:1** / **5.55:1**) | `#334E68` (**8.64:1**) | `#9A3412` (**7.31:1**) | `#0F1B2A` (**17.35:1** / **16.24:1**) | `#46586C` (**7.31:1** / **6.84:1**) | `#62768A` (**4.69:1**) |
| `matcha` | `#F4F9F5` | `#2E6041` (**7.33:1** / **6.88:1**) | `#3E5447` (**8.19:1**) | `#9A3412` (**7.31:1**) | `#17221B` (**16.39:1** / **15.39:1**) | `#4A5A4E` (**7.33:1** / **6.88:1**) | `#647668` (**4.85:1**) |
| `latte` | `#FAF6F0` | `#7A4B2E` (**7.31:1** / **6.79:1**) | `#594D43` (**8.18:1**) | `#9A3412` (**7.31:1**) | `#261E18` (**16.39:1** / **15.22:1**) | `#5E5045` (**7.75:1** / **7.20:1**) | `#776A5D` (**5.24:1**) |
| `berry` | `#FAF6F8` | `#7A2454` (**9.51:1** / **8.88:1**) | `#544650` (**8.87:1**) | `#991B1B` (**8.31:1**) | `#221920` (**17.10:1** / **15.96:1**) | `#5A4B56` (**8.15:1** / **7.61:1**) | `#756570` (**5.45:1**) |
| `coral` | `#FDF6F4` | `#B8402C` (**5.51:1** / **5.16:1**) | `#594642` (**8.83:1**) | `#991B1B` (**8.31:1**) | `#241917` (**17.12:1** / **16.03:1**) | `#5D4B47` (**8.19:1** / **7.67:1**) | `#7A6763` (**5.32:1**) |

---

## 4. Typography Scale & Spacing Scale

### 4.1 Type Scale (Synchronized with `layout-spec.md` §4.2)

| Role | Token | Screen Size | Print Size | Weight (RTL / LTR) | Line-Height (RTL / LTR) | Style Notes |
|---|---|---|---|---|---|---|
| **Cover Course Title** | `--fs-cover-title` | `2.125rem` (`34px`) | `24pt` | `700` / `700` | `1.30` / `1.18` | `--text`, `inline-start` aligned |
| **Session Title (`H1`)** | `--fs-h1` | `1.65rem` (`26.5px`) | `18pt` | `700` / `700` | `1.32` / `1.20` | Canonical noun phrase, `--text` |
| **Notes Sub-Anchor (`H3`)** | `--fs-h3` | `1.05rem` (`16.8px`) | `11.5pt` | `700` / `600` | `1.45` / `1.30` | Rare mid-row division, `--text` |
| **Notes Prose (`p`)** | `--fs-body` | `1rem` (`16px`) | `11pt` | `400` / `400` | `1.80` / `1.55` | `58–68 ch` print (`62–70 ch` desktop) |
| **Cue Topic Anchor (`H2`)** | `--fs-cue-h2` | `1rem` (`16px`) | `11pt` | `700` / `600` | `1.45` / `1.30` | Non-spoiling anchor in `--primary` |
| **Essential Q / Intro / Callout / Summary** | `--fs-sub` | `0.9375rem` (`15px`) | `10.5pt` | `400` / `400` | `1.70` / `1.48` | Calm step-down inside `120mm` notes |
| **Cue Recall Questions** | `--fs-cue-q` | `0.875rem` (`14px`) | `9.5pt` | `400` / `400` | `1.60` / `1.42` | `--text` inside `44mm` cue measure |
| **Tables & Captions** | `--fs-table` | `0.85rem` (`13.5px`) | `9pt` | `400` (`600` `th`) | `1.42` / `1.32` | `tabular-nums` in numeric cells |
| **Code (`pre code`)** | `--fs-code` | `0.825rem` (`13.2px`) | `8.5pt` | `400` | `1.45` | Strictly `dir="ltr"`, `--font-mono` |
| **Cue Index / Fold Bar / Metadata** | `--fs-meta` | `0.8rem` (`12.8px`) | `8.5pt` | `600` / `500` | `1.30` / `1.30` | `tabular-nums` on `.cue-index`; `letter-spacing: 0` in RTL |
| **Running Head / Source Tag** | `--fs-micro` | `0.75rem` (`12px`) | `8pt` | `400` | `1.20` | `--text-muted` |

**RTL & BiDi Typographic Rules:**
- `letter-spacing: 0` strictly enforced on all `[dir="rtl"]`, `:lang(fa)`, and `:lang(ar)` text—never track connected Persian glyphs.
- `hyphens: none; overflow-wrap: break-word;` in RTL.
- `font-variant-numeric: tabular-nums;` on `.cue-index`, table numeric columns, session numbers, and cover page numbers.
- Inline code, URLs, and mathematical formulas always isolate LTR (`unicode-bidi: isolate; direction: ltr;`).
- Never apply synthetic `font-style: italic` to Persian prose; differentiate cues, labels, and emphasis with weight (`600`/`700`), guillemets (`«...»`), or `--primary` / `--text-muted`.

### 4.2 Spacing Scale, Writing Pitch & Radii

| Token | Screen Value | Print Equivalent | Usage |
|---|---|---|---|
| `--space-1` | `0.25rem` (`4px`) | `1mm–1.5mm` | Tight inline gaps, sigil-to-label gap, `.cue-index` bottom gap |
| `--space-2` | `0.5rem` (`8px`) | `2mm–2.5mm` | Caption clearance, cue-question gap, `.cornell-fold-bar` padding |
| `--space-3` | `0.75rem` (`12px`) | `3mm–3.5mm` | Paragraph bottom gap, callout padding & margin, `.doc-essential-q` indent |
| `--space-4` | `1rem` (`16px`) | `4.5mm` | `.cornell-cue` & `.cornell-notes` vertical padding, summary inner padding |
| `--space-5` | `1.25rem` (`20px`) | `5mm` | Summary top clearance, tablet outer gutter |
| `--space-6` | `1.5rem` (`24px`) | `6mm` | `.cornell-notes` fold-side crease clearance (`6mm` print / `24px` desktop) |
| `--space-8` | `2rem` (`32px`) | `8mm` | Desktop outer shell padding |
| `--write-pitch` | `28px` | `7.5mm` (`21.3pt`) | Blank-cue `.is-blank-cues` ruled lines & `.answer-box` writing pitch |

**Radii (Crisp Stationery Geometry — Zero SaaS Pills):**
- `--radius-none: 0px` — `.cornell-grid`, `.cornell-cue`, `.cornell-notes`, `.cornell-summary`, unboxed callouts, Booktabs tables, `.answer-box`.
- `--radius-sm: 2px` — `<pre><code>` blocks, diagram nodes (`--diag-radius`), interactive screen toolbar buttons, and print checkboxes. Never `border-radius: 9999px`.

---

## 5. Component Visual Grammar (Colour & Black-and-White Proof)

Every component carries a **distinct structural silhouette** (position, rule weight, stroke pattern, indentation, and typographic marker) so a student reading a 1-bit black-and-white photocopy can recognize every element instantly without colour.

| Component | Fill | Rule / Frame Geometry | Typographic Marker | B&W Photocopy Distinction | Reason for Every Rule |
|---|---|---|---|---|---|
| **Session Header (`.doc-header`)** | None (`#FFFFFF`) | `1.5pt solid --rule-ink` full-width bottom closure rule; Essential Question gets `2pt solid --primary` `inline-start` bar (`3mm` indent) | Plain `8.5pt` metadata line (no pills), `18pt` `H1`, bold `پرسش محوری جلسه:` / `Essential Question:` lead-in | Heavy closure rule + indented Essential Question bar | Frames the session's retrieval goal cleanly before Row 01 |
| **Fold-to-Test Column Bar (`.cornell-fold-bar`)** | `--surface-tonal` (`#F3F6F4`) | `0.75pt solid --rule-ink` top & bottom full-width rules; vertical `1pt dashed --primary` seam aligned at `70.0mm` | Bold `8.5pt` column titles (`پرسش‌های یادآوری` / `یادداشت‌های درس`) + **`✂`** fold cue (`aria-hidden="true"`) + fold instruction | Full-width top/bottom rules + `✂` fold mark right on the dashed seam | Tells the student exactly where to crease the A4 sheet |
| **Writable Cue Cell (`.cornell-cue`)** | `--cue-bg` (`#F5F8F6`, <4% ink; `#FFFFFF` in B&W/high-contrast) | `2.5pt solid --primary` `inline-start` binding spine + `1pt dashed --primary` `inline-end` fold line (`70.0mm`) + `0.5pt solid --border` row bottom divider | Tabular `.cue-index` (`۰۱`–`۰۵`) + `11pt` non-spoiling `H2` in `--primary` + `9.5pt` `.cue-questions` with `4mm` hanging indent & quiet `◦` marker (writable target for pencil tick/star) | **Binding spine + dashed fold seam + tabular row index + open white/near-white writing space** | Anchors cues to the binder spine, marks the physical fold, and leaves open room for pencil annotation |
| **Blank-Cue Class Mode (`.is-blank-cues`)** | `#FFFFFF` (always pure white) | Same `2.5pt` spine & `1pt` dashed fold line; repeating `0.5pt solid --border` horizontal writing rules at **`7.5mm`** pitch (`4mm` side insets, min `45mm` / 6 lines) | Row index (`۰۱`) + optional `H2` topic anchor at top; `.cue-questions` hidden | **Horizontal notebook ruling inside the cue column** | Turns the cue column into a live handwritten note-taking pad |
| **Core Definition / Invariant (`.callout-note`)** | None (`#FFFFFF`) | `2.5pt solid --primary` `inline-start` rule + `0.5pt solid --border` top & bottom brackets; `3mm` inner pad | Bold title (`ناوردای اصلی · ...` / `Core Invariant · ...`) in `--primary` | **Thick solid sidebar + top/bottom hairline brackets** | Isolates verbatim definitions/invariants without heavy box fill |
| **Memory / Study Heuristic (`.callout-tip`)** | None (`#FFFFFF`) | `1.5pt dashed --secondary` `inline-start` rule; `3mm` inner pad | Bold title (`قاعدهٔ یادآوری · ...` / `Memory Heuristic · ...`) in `--secondary-ink` | **Dashed `1.5pt` sidebar** (distinct from `NOTE`'s thick solid + brackets) | Signals a mental shortcut or decision rule lightly |
| **Common Pitfall (`.callout-warning`)** | None (`#FFFFFF`) | `2.5pt solid --accent` (`#9A4A2E`) `inline-start` rule + `20mm` short top overbar (`1.5pt solid --accent`); `3mm` inner pad | **`▲`** warning sigil (`aria-hidden="true"`) + bold title (`دام رایج · ...` / `Common Pitfall · ...`) in `--accent` | **`▲` geometric sigil + top overbar + thick sidebar** | Unmistakable exam-trap warning even in 1-bit B&W photocopy |
| **Worked Example (`.callout-example`)** | None (`#FFFFFF`) | `3pt double --primary` `inline-start` rule; `3mm` inner pad | Bold title (`مثال حل‌شده · ...` / `Worked Example · ...`) + bold run-in step lead-ins (`گام ۱.`) | **Double-line sidebar + numbered step lead-ins** | Separates concrete step-by-step traces from rules and pitfalls |
| **Formula Strip (`.callout-formula`)** | `--surface-tonal` (`#F3F6F4`) | `0.75pt solid --border-strong` top & bottom full-width rules (zero side borders); `3mm 3.5mm` pad | `8.5pt` label in `--primary` + centered/start-aligned strictly `dir="ltr"` math + 1-line variable caption | **Top/bottom crisp rules + isolated LTR formula** | Keeps equations scannable inside `113mm` without box clutter |
| **Code Snippet (`<pre><code>`)** | `--surface-tonal` (`#F3F6F4`) | `0.75pt solid --border-strong` full `2px` frame (survives B&W when tonal tint drops out) | `8.5pt` `Inconsolata`, strictly `dir="ltr"` | **Full hairline frame + monospace type** | Protects Python/algorithm indentation inside `113mm` |
| **Comparison Table (`table`)** | None (`#FFFFFF`) | **Booktabs horizontal-only:** `1.5pt solid --rule-ink` top, `0.75pt solid --rule-ink` below `<thead>`, `0.5pt solid --border` between body rows, `1.5pt solid --rule-ink` bottom. **Zero vertical rules.** | Numbered `<caption>` above table; `600` headers; `tabular-nums` in complexity/numeric cells | Classic Booktabs horizontal hierarchy | Eliminates grid clutter in narrow `120mm` notes column |
| **Diagram / Figure (`figure`)** | `#FFFFFF` | `0.5pt solid --border` subtle frame only when diagram lacks own bounding axes; none otherwise | Bold `شکل ۱.` / `Figure 1.` caption below | Numbered caption + crisp monochrome-safe vector strokes | Keeps compact schematics clean inside `120mm` |
| **Key-Term `<mark>` & `.source-tag`** | `<mark>`: `--mark-bg` (`#E1EFE6`); `.source-tag`: none | `<mark>`: **`1pt dotted --primary` bottom underline** (survives B&W photocopy!); `.source-tag`: none | `.source-tag`: `8pt` `--text-muted` bracketed `[منبع: ...]` | Dotted underline on `<mark>`; bracketed small text on `.source-tag` | Prevents `==key term==` highlights from vanishing on a B&W copier |
| **Session Synthesis (`.cornell-summary`)** | `--surface-tonal` (`#F3F6F4`) on synthesis band only; `#FFFFFF` behind `.answer-box` & `.task-list` | `1.5pt solid --rule-ink` top capstone rule spanning full `178mm` (breaks out of 2-column grid) + `0.75pt solid --border-strong` bottom rule | `11pt` bold section title (`جمع‌بندی جلسه` / `Session Synthesis`) | **Full-width `178mm` breakout + heavy top capstone rule** | Signals transition from 2-column capture to full-width synthesis |
| **Write-In Recall Box (`.answer-box`)** | Pure `#FFFFFF` | `0.75pt solid --border-strong` outer frame (`0px` radius) + repeating `0.5pt solid --border` writing rules at **`7.5mm`** pitch | Preceded by focused 1–2 line prompt (`.answer-box-sm`: 3 lines, `.answer-box`: 5 lines, `.answer-box-lg`: 8 lines) | **Framed ruled writing pad** | Invites immediate active recall by hand without cluttering the body rows |
| **Mastery Self-Check (`.task-list`)** | None (`#FFFFFF`) | `10px × 10px` (`3mm` print) crisp square checkbox (`1pt solid --border-strong`, `1.5px` radius) in `6mm` hanging indent; checked state fills `--primary` with crisp check mark | Action-verb checkpoints (`می‌توانم ...` / `I can ...`) + spaced-review boxes (`☐ ۲۴ ساعت` · `☐ ۷ روز`) | **Crisp square print checkboxes** | Binary self-verification and spaced-repetition tracking on paper |
| **Legacy `.doc-badge` Fallback** | None | None (rendered as quiet unboxed inline label in `--text-muted` separated by `·`) | Plain `8.5pt` text | Plain inline metadata | Preserves `export_document.py` compatibility with zero SaaS pill clutter |

**Decorative Element Audit:** Zero icon libraries, zero drop shadows, zero gradients, zero pill badges, zero decorative flourishes. Every rule, dashed seam, overbar, and sigil (`✂`, `▲`, `◦`, `☐`) performs a concrete functional or B&W-disambiguation job.

---

## 6. Cover / Session Index Visual Spec (Multi-Session Course Binders)

Aligned strictly to `layout-spec.md` §5.3 (`@page cover`, `178mm` content area, running heads and folios suppressed):

- **Top Stationery Band:** `2.5pt solid --primary` full-width `178mm` top rule (`24mm` below top margin) with the course code and term (`10pt`, `--primary`, `600`) set `3.5mm` beneath it.
- **Course Title Block:** Course title (`24pt`, `700`, `--text`, `inline-start` aligned), instructor & institution metadata (`10pt`, `--text-muted`, `3mm` below), followed by a `1.5pt solid --rule-ink` closure rule (`5mm` below).
- **Session Index Table (`.session-index`):** Full `178mm` Booktabs table with 4 columns:
  1. Session number (`16mm`, `tabular-nums`, `--primary`, `700`, e.g. `۰۱`–`۱۲`)
  2. Session title (`10.5pt`, `600`, `--text`) + optional Essential Question (`9pt`, `--text-muted`, 1 line below)
  3. Page number (`16mm`, `tabular-nums`, `--text-muted`, `inline-end` aligned)
  4. Spaced-review tracker (`22mm`: two crisp `3mm` square checkboxes `☐ 24h  ☐ 7d` / `☐ ۲۴س  ☐ ۷ر`)
- **B&W Safety:** Pure `#FFFFFF` cover—zero dark flood fills, 100% photocopiable and binder-ready.

---

## 7. Icons, Illustration & Diagram System (`--diag-*` + Mermaid)

- **Icons:** No third-party icon libraries. Only functional typographic marks: `✂` (fold-line indicator in `.cornell-fold-bar`, `aria-hidden="true"`), `▲` (Common Pitfall sigil, `aria-hidden="true"`), `◦` (writable cue-question bullet), `☐` / `☑` (spaced-review checkboxes), `·` (metadata interpunct).
- **Illustration & Diagram Style:** Crisp stationery schematics on pure `#FFFFFF` canvas (`--diag-bg`), `2px` corner radius (`--diag-radius`), `1.35px` node stroke (`--diag-stroke-w`), `1.5px` edge weight (`--diag-edge-w`). Optimal/highlighted paths in graph diagrams (such as Sample Figure 1's `S → B → A → C → T`) use **`--diag-primary-stroke` (`#1F4E3D`) at `2.25px` solid weight**, while non-optimal edges use **`--diag-edge-muted` at `1.25px` dashed**—so the shortest path remains unmistakable in 1-bit B&W photocopy!
- **Diagram Tokens:** All **23 `--diag-*` CSS custom properties** and all **19 `.diag-*` SVG classes** from `templates/DESIGN.md` §5 are defined in `tokens.css` and re-tokenized automatically across `linen`, `sky`, `matcha`, `latte`, `berry`, and `coral`.
- **Mermaid Configuration (`linen` default — Option 1):**

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Arad', 'Source Sans 3', system-ui, sans-serif",
    fontSize: '13px',
    background: '#FFFFFF',
    primaryColor: '#E9F2EC',
    primaryBorderColor: '#1F4E3D',
    primaryTextColor: '#15382B',
    secondaryColor: '#F3F6F4',
    secondaryBorderColor: '#4E5A53',
    secondaryTextColor: '#38433D',
    tertiaryColor: '#F7ECE6',
    tertiaryBorderColor: '#9A4A2E',
    tertiaryTextColor: '#73341E',
    lineColor: '#25302A',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#D4DCD7',
    textColor: '#1B221E'
  }
});
```

---

## 8. Print, Black-and-White Photocopy & Accessibility Behavior

- **`@media print`:**
  - `print-color-adjust: exact` preserves the crisp `--primary` spine, dashed fold line, and whisper-light `--cue-bg` on colour printers.
  - Because `--cue-bg` (`#F5F8F6`) has relative luminance `0.935`, monochrome laser printers and classroom photocopiers render the cue column virtually pure white—zero muddy gray fog, 100% writable in pencil.
  - `<mark>` retains its `1pt dotted --primary` bottom underline so highlighted key terms stay visible even if background tints are disabled in browser print settings.
  - Screen-only toolbar controls (palette switcher, direction toggle, blank-cue mode toggle, `.skip-link`) are hidden in print.
- **WCAG 2.2 AA & High-Contrast Modes (zero `!important`):**
  - `@media (prefers-contrast: more)` elevates `--cue-bg` to `#FFFFFF`, deepens `--border` to `#4E5A53`, and thickens focus outlines to `2.5px`.
  - `@media (forced-colors: active)` maps rules to `CanvasText` / `Highlight` so the dashed fold line, binding spine, checkboxes, and callout borders remain visible in Windows High Contrast.
  - `@media (prefers-reduced-motion: reduce)` disables toolbar/button transitions cleanly.

---

## 9. Style Guide Contents (`style-guide-rtl` & `style-guide-ltr`)

Both `style-guide-rtl.html` (Persian, `dir="rtl"`) and `style-guide-ltr.html` (English, `dir="ltr"`) share the exact same `template.css` and present all six sections in native prose (never translated stub placeholders):

1. **Identity, Palette Switcher & Contrast Audit:** Live screen switcher for all 6 palettes (`linen`, `sky`, `matcha`, `latte`, `berry`, `coral`) + static swatch grid showing all 12 core semantic tokens, `--cue-bg`, and stationery support tokens with hex codes, roles, and computed WCAG contrast ratings (`AAA` / `AA`) on `#FFFFFF` and `--cue-bg`.
2. **Typography Scale & BiDi Specimen:** Complete live specimen from `24pt` Cover Title and `18pt` Session `H1` down to `8pt` running heads, showing print `pt` and screen `px/rem` values, RTL (`1.80`) vs. LTR (`1.55`) leading, `tabular-nums`, isolated LTR math/code inside Persian prose, and Persian ZWNJ/punctuation integrity.
3. **Spacing Scale, Writing Pitch & A4 Cornell Grid Diagram:** Visual ruler of `--space-1` through `--space-8` + `7.5mm` (`28px`) handwriting pitch bar, paired with a scaled vector diagram of the A4 Cornell sheet (`210×297mm`, `18mm` binding punch zone + `52mm` writable Cue track = **`70.0mm` exact 1/3 fold line**, `10.5mm` crease safety corridor, `126mm` Notes track, `14mm` outer margin, `20mm` top/bottom chrome).
4. **Stationery Rules, Marks & Diagram Kit:** Side-by-side reference of all rule weights/patterns (spine `2.5pt`, fold `1pt dashed`, Booktabs, `NOTE` brackets, `TIP` dashed, `EXAMPLE` double, `WARNING` `▲` + overbar), typographic marks (`✂`, `▲`, `◦`, `☐`), and a live `.diag-*` SVG flowchart/graph demonstrating every node/edge class (including B&W-safe solid-vs-dashed path emphasis).
5. **Complete Component Gallery (With Mode Variants & B&W Proof):** Live rendered examples of every component in §5—Session Header + Essential Question, Fold-to-Test Bar, **Filled-Cue Row vs. Blank-Cue Class Mode (`.is-blank-cues`) toggleable live**, `.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-example`, `.callout-formula`, `<pre><code>`, Booktabs `<table>`, `<figure>`, `<mark>` + `.source-tag`, `.cornell-summary` with `.answer-box-sm` / `.answer-box` and `.task-list` spaced-review bar, plus a miniature Cover / Session Index specimen.
6. **Print, Photocopy & Accessibility Checklist:** Concise summary of `@page` / `@page rtl-page` chrome, `break-inside: auto` row continuation across pages, B&W photocopy verification, and WCAG 2.2 AA compliance.

# `folio` — Visual Design Specification

**Booklet archetype:** Formal, book-like academic study booklet and monograph chapter (*جزوهٔ رسمی و کتاب‌گونه*).
**Primary reading direction:** Persian (RTL) first, with full structural and visual parity for English (LTR), Arabic, and bilingual technical prose.
**Upstream inputs:** [`editorial-spec.md`](./editorial-spec.md) and [`layout-spec.md`](./layout-spec.md) (zero structural conflicts; all page geometry and sizing in this spec adhere strictly to `layout-spec.md`).

---

## 1. Visual Identity & Suite Differentiation

`folio` is the **sole serif/Naskh university-press book archetype** in the 6-template Lumi suite:

| Template | Archetype | Persian Fonts | LTR Fonts | Default Palette |
|---|---|---|---|---|
| `breeze` | Screen technical brief | Estedad + Vazirmatn | Estedad + Vazirmatn | `glacier` (pale blue) |
| `chalk` | Photocopiable worked problems | Sahel Black + Sahel Regular | Sahel Black + Sahel Regular | `graphite` (zero-fill B&W) |
| `spark` | 2-column A4 cheatsheet | IBM Plex Sans Arabic | Barlow Condensed + Barlow | `amber` (vermilion) |
| `sketch` | Engineering workbook | Vazirmatn + IBM Plex Sans Arabic | Outfit + DM Sans | `cobalt` (vellum & blueprint) |
| `margin` | Cornell active-recall sheet | Amiri + Vazirmatn | Source Sans 3 | `linen` (pine cue band) |
| **`folio`** | **Formal academic book / monograph** | **Verified OFL-1.1 Naskh (see §2)** | **`Source Serif 4` (sole fully-serif LTR)** | **`oxford` (oxblood on pure `#FFFFFF`)** |

**Core visual discipline (`FORMALITY: 9 | DENSITY: 6 | ORNAMENT: 2`):**
- **Pure `#FFFFFF` paper canvas** in both screen and print; deep oxblood ink (`#7C2D36`) carries all warmth so the page never reads as a beige web blog.
- **Unshaded academic blocks:** Theorems, proofs, remarks, cautions, and worked examples stay fill-free (`background: transparent`) and distinguish themselves through press-rule weight, stroke pattern, indentation, and academic numbering—never tinted SaaS cards.
- **Bundled OFL-1.1 typography:** Every font ships locally in `templates/folio/fonts/` (replacing the old 6-family remote Google Fonts stack) with **at most 2 type families per direction + 1 monospace for code**.
- **Photocopy-proof clarity:** Every component remains unmistakable when printed or photocopied in black and white.

---

## 2. Three Visual & Typographic Directions (For Selection)

All three options source Persian type exclusively from verified **OFL-1.1** fonts in `persian-free-fonts.json`, pair with **`Source Serif 4`** (OFL-1.1) for LTR and **`IBM Plex Mono`** (OFL-1.1) for code, maintain pure `#FFFFFF` paper and `oxford` oxblood (`#7C2D36`) as default, and have **zero font overlap** with `breeze`, `chalk`, `spark`, `sketch`, or `margin`.

### Side-by-Side Comparison

| Dimension | Option 1 *(Recommended)*: Contemporary University Press | Option 2: Classical Iranian Book Press | Option 3: Modernist Editorial Monograph |
|---|---|---|---|
| **Persian Vibe** | انتشارات دانشگاهی معاصر (refined, unified scholarly Naskh) | نشر کلاسیک ایرانی — سامت و فاطمی (heritage book press) | تک‌نگاری مدرن تحریریه (crisp architectural contrast) |
| **RTL Display** | `Markazi Text` (OFL-1.1, Variable `600–700`) | `Mirza` (OFL-1.1, `600–700`) | `Mikhak` (OFL-1.1, Variable `600–700`) |
| **RTL Prose & Tables** | `Markazi Text` (OFL-1.1, Variable `400–600`) | `Parastoo` (OFL-1.1, `400` / `700`) | `Noto Naskh Arabic` (OFL-1.1, Variable `400–600`) |
| **LTR Display & Prose** | `Source Serif 4` (OFL-1.1, Variable `opsz,wght`) | `Source Serif 4` (OFL-1.1, Variable `opsz,wght`) | `Source Serif 4` (OFL-1.1, upright + small-caps UI) |
| **Code / Monospace** | `IBM Plex Mono` (`400`, `500`) | `IBM Plex Mono` (`400`, `500`) | `IBM Plex Mono` (`400`, `500`) |
| **Total Type Families** | **2** (`Markazi Text` + `Source Serif 4`) + 1 Mono | **3** (2 RTL + 1 LTR; max 2 per direction) + 1 Mono | **3** (2 RTL + 1 LTR; max 2 per direction) + 1 Mono |
| **Secondary Press Ink** | Antique Brass (`#8A6232` rule / `#6E4C23` text) | Warm Slate (`#3D4A56` rule / `#2C3740` text) | Graphite Neutral (`#4A4642` rule / `#363330` text) |
| **Body Ink (`--text`)** | Warm Charcoal `#1C1917` (17.49:1) | Carbon Ink `#181716` (17.90:1) | Neutral Near-Black `#1A1918` (17.56:1) |
| **Chapter Opener Rule** | Single `1.5pt` `--rule-ink` closure rule | Double `3px double` `--rule-ink` rule + framed `.chapter-num` | Crisp `1pt` `--rule-ink` overbar + `0.5pt` bottom rule |
| **Theorem Style** | `2.5pt` solid primary `inline-start` rule + `0.5pt` top/bottom hairlines | Full `0.75pt` perimeter frame + `2.5pt` primary `inline-start` bar | `2pt` solid primary top rule + `0.5pt` bottom hairline (no sidebar) |
| **Proof Style** | `1pt` dashed secondary `inline-start` rule + solid `∎` | Unbordered `6mm` indent + `6mm` vertical starter tick + solid `∎` | `0.75pt` muted `inline-start` rule + hollow `□` or solid `∎` |
| **Bundle Footprint** | **Smallest (~260 KB WOFF2 total)** | Medium (~340 KB WOFF2 total) | Medium (~350 KB WOFF2 total) |

### Detailed Option Profiles

#### Option 1 *(Recommended)* — Contemporary University Press (`Markazi Text` + `Source Serif 4`)
- **Why it works best for `folio`:** `Markazi Text` was purpose-built for contemporary Persian academic and editorial publishing by Borna Izadpanah and Florian Runge. As a variable Naskh family (`wght 400..700`), it handles `22pt` chapter titles, `11.5pt` long-form prose, and `9.5pt` tables/scholia with seamless optical unity—matching `Source Serif 4`'s single-family authority in LTR. Together with `IBM Plex Mono`, the entire bilingual template ships only **2 prose/display families + 1 mono**.
- **Visual character:** Warm, unhurried Oxford press—Deep Oxblood (`#7C2D36`) for chapter anchors and theorem rules, Antique Brass (`#6E4C23` / `#8A6232`) for scholarly remarks and proofs, Venetian Rust (`#8C3218`) strictly for analytical cautions.
- **Trade-off:** Less calligraphic flourish on `H1` chapter titles than `Mirza`, prioritizing crisp mathematical clarity over literary ornamentation.

#### Option 2 — Classical Iranian Book Press (`Mirza` + `Parastoo` + `Source Serif 4`)
- **Why consider it:** Pairs `Mirza` (traditional Iranian book-title Naskh) with Saber Rastikerdar's `Parastoo` (familiar to Iranian university students from classic Fatemi / SAMT / Nashr-e Daneshgahi textbooks). Warm Slate (`#3D4A56`) replaces antique brass so remarks/proofs carry higher tonal contrast in grayscale photocopy, and theorems receive a classical full hairline frame (`0.75pt`) anchored by a `2.5pt` oxblood spine.
- **Trade-off:** `Parastoo` ships only two static weights (`400` and `700`, no `500`/`600` semi-bold), making intermediate hierarchy (`H3`, formal block titles) rely more on size and rule structure than weight steps.

#### Option 3 — Modernist Editorial Monograph (`Mikhak` + `Noto Naskh Arabic` + `Source Serif 4`)
- **Why consider it:** Creates sharp typographic separation between structure and prose in Persian: `Mikhak` (calligraphic-geometric sans, unused by any other Lumi template) drives headings, chapter numerals, block titles, and dense comparison tables, while `Noto Naskh Arabic` carries serene long-form prose. Top-anchored horizontal rules (instead of sidebars) for theorems and remarks maximize horizontal width and give a crisp Swiss-Oxford monograph look.
- **Trade-off:** Introduces a sans-serif display voice in Persian while LTR remains fully serif (`Source Serif 4`), slightly softening the strictly traditional "all-serif/Naskh book" parity.

> **Sample Preview Plan:** Before finalizing `template.css`, the Typesetter can render the same 2–3 pages of [`sample-content.fa.md`](./sample-content.fa.md) and [`sample-content.en.md`](./sample-content.en.md) across all three token/font sets so the owner can compare Option 1, Option 2, and Option 3 side by side. `tokens.css` currently implements **Option 1 (Recommended)** as the ready-to-build baseline.

---

## 3. Semantic Colour Tokens & Computed WCAG 2.2 Contrast

`folio` preserves all **12 Lumi semantic tokens** (`--bg`, `--surface`, `--surface-tonal`, `--primary`, `--primary-soft`, `--secondary`, `--secondary-soft`, `--accent`, `--accent-soft`, `--text`, `--text-muted`, `--border`) plus 5 press-precision tokens (`--primary-hover`, `--secondary-ink`, `--accent-ink`, `--rule-ink`, `--border-strong`).

### 3.1 Signature Palette: `oxford` (Option 1 Default — Oxblood & Antique Brass on Pure White)

All contrast ratios below are **mathematically computed** using the WCAG 2.2 relative luminance formula:

| Token | Hex | Role | Contrast vs `#FFFFFF` | Contrast vs `--surface-tonal` (`#F6F5F3`) | WCAG Level |
|---|---|---|---|---|---|
| `--bg` | `#FFFFFF` | Pure white book paper canvas | Base | — | — |
| `--surface` | `#FFFFFF` | Formula strips, figures, controls | Base | — | — |
| `--surface-tonal` | `#F6F5F3` | Quiet whisper fill for code listings & Chapter Summary only | Surface | Base | — |
| `--text` | `#1C1917` | Primary body copy ink (charcoal press ink) | **17.49:1** | **16.05:1** | AAA |
| `--text-muted` | `#57504A` | Metadata, captions, running heads, scholia, source tags | **7.92:1** | **7.27:1** | AAA |
| `--primary` | `#7C2D36` | Deep oxblood: `.chapter-num`, `H2` numbers, theorem/example rules, `∎`, links | **9.19:1** | **8.43:1** | AAA |
| `--primary-hover` | `#5E2028` | Pressed link state & diagram primary label text | **12.26:1** | **11.25:1** | AAA |
| `--primary-soft` | `#F6ECEB` | Text selection, `<mark>` highlight & diagram primary node fill *(never callout fill)* | Surface tint | — | — |
| `--secondary` | `#8A6232` | Antique brass: remark & proof press rules, diagram secondary stroke | **5.42:1** | **4.98:1** | AA (UI & text) |
| `--secondary-ink` | `#6E4C23` | Deepened brass: remark titles, proof lead-ins, diagram secondary text | **7.72:1** | **7.08:1** | AAA |
| `--secondary-soft` | `#F5EFE4` | Diagram secondary node fill only | Surface tint | — | — |
| `--accent` | `#8C3218` | Venetian rust: analytical caution rule, sigil & title | **8.13:1** | **7.46:1** | AAA |
| `--accent-ink` | `#6B2410` | Deepened rust: diagram accent text | **11.14:1** | **10.22:1** | AAA |
| `--accent-soft` | `#F9ECE7` | Diagram accent node fill only | Surface tint | — | — |
| `--rule-ink` | `#2C2622` | Booktabs top/mid/bottom rules, opener & summary rules, diagram edges | **14.92:1** | **13.69:1** | AAA |
| `--border` | `#DFDBD4` | Hairline row separators, formula dividers, group frames | Decorative (1.37:1) | — | Non-essential divider |
| `--border-strong` | `#766F66` | Interactive controls, code frame, blockquote rule, diagram neutral stroke | **4.96:1** | **4.55:1** | AA (UI ≥ 3:1) |

**Diagram Node Text-on-Tint Contrast (`oxford`):**
- `--diag-primary-text` (`#5E2028`) on `--diag-primary-fill` (`#F6ECEB`): **10.57:1** (AAA)
- `--diag-secondary-text` (`#6E4C23`) on `--diag-secondary-fill` (`#F5EFE4`): **6.74:1** (AA+ / large AAA)
- `--diag-accent-text` (`#6B2410`) on `--diag-accent-fill` (`#F9ECE7`): **9.64:1** (AAA)

### 3.2 Shared Lumi Palettes (`data-palette="sky|matcha|latte|berry|coral"`)

All 5 shared palettes preserve `--bg: #FFFFFF` and `--surface: #FFFFFF` (pure paper) while matching the exact 12-token contract in `templates/DESIGN.md`. Every text token meets **WCAG 2.2 AA (≥ 4.5:1)** on both `#FFFFFF` and `--surface-tonal`:

| Palette | `--primary` (vs `#FFF`) | `--secondary` (vs `#FFF`) | `--accent` (vs `#FFF`) | `--text` (vs `#FFF`) | `--text-muted` (vs `#FFF`) | `--border-strong` (vs `#FFF`) |
|---|---|---|---|---|---|---|
| `sky` | `#0369A1` (**5.93:1**) | `#334E68` (**8.64:1**) | `#9A3412` (**7.31:1**) | `#0F1B2A` (**17.35:1**) | `#46586C` (**7.31:1**) | `#667A8E` (**4.43:1**) |
| `matcha` | `#2E6041` (**7.33:1**) | `#3E5447` (**8.19:1**) | `#9A3412` (**7.31:1**) | `#17221B` (**16.39:1**) | `#4A5A4E` (**7.33:1**) | `#687A6C` (**4.58:1**) |
| `latte` | `#7A4B2E` (**7.31:1**) | `#594D43` (**8.18:1**) | `#9A3412` (**7.31:1**) | `#261E18` (**16.39:1**) | `#5E5045` (**7.75:1**) | `#7A6D60` (**5.02:1**) |
| `berry` | `#7A2454` (**9.51:1**) | `#544650` (**8.87:1**) | `#991B1B` (**8.31:1**) | `#221920` (**17.10:1**) | `#5A4B56` (**8.15:1**) | `#786873` (**5.22:1**) |
| `coral` | `#B8402C` (**5.51:1**) | `#594642` (**8.83:1**) | `#991B1B` (**8.31:1**) | `#241917` (**17.12:1**) | `#5D4B47` (**8.19:1**) | `#7D6A66` (**5.09:1**) |

---

## 4. Typography Scale & Spacing Scale

### 4.1 Type Scale (Synchronized with `layout-spec.md` §3.2)

| Role | Token | Screen Size | Print Size | Weight (RTL / LTR) | Line-Height (RTL / LTR) | Style Notes |
|---|---|---|---|---|---|---|
| **Chapter Numeral** | `--fs-chapter-num` | `3.25rem` (`52px`) | `38pt` | `700` / `600` | `1.0` / `1.0` | `tabular-nums`, `--primary` |
| **Cover Title** | `--fs-cover-title` | `2.5rem` (`40px`) | `28pt` | `700` / `700` | `1.30` / `1.18` | `--text`, `inline-start` aligned |
| **Chapter Title (`H1`)** | `--fs-h1` | `2rem` (`32px`) | `22pt` | `700` / `700` | `1.32` / `1.22` | Canonical noun phrase, `--text` |
| **Major Section (`H2`)** | `--fs-h2` | `1.35rem` (`21.5px`) | `15pt` | `700` / `600` | `1.45` / `1.30` | Section number in `--primary` |
| **Subsection (`H3`)** | `--fs-h3` | `1.125rem` (`18px`) | `12.5pt` | `600` / `600` | `1.45` / `1.35` | `--text` |
| **Subtitle** | `--fs-subtitle` | `1.06rem` (`17px`) | `12pt` | `400` / `400` | `1.55` / `1.40` | Italic in LTR, regular muted in RTL |
| **Body Prose (`p`)** | `--fs-body` | `16.5px` (RTL) / `17px` (LTR) | `11.5pt` | `400` / `400` | `1.85` / `1.55` | `66–73 ch` measure |
| **Formal Block Title** | `--fs-block-title` | `0.95rem` (`15px`) | `11pt` | `700` / `600` | `1.40` / `1.35` | Role ink (`--primary` / `--secondary-ink` / `--accent`) |
| **Table & Scholium** | `--fs-note` | `0.875rem` / `0.85rem` | `9.5pt` | `400` / `400` | `1.65` / `1.45` | `tabular-nums` in numeric cells |
| **Code (`pre code`)** | `--fs-code` | `0.85rem` (`13.5px`) | `8.75pt` | `400` | `1.48` | Strictly `dir="ltr"`, `--font-mono` |
| **Metadata / Running Head** | `--fs-meta` | `0.85rem` (`13.5px`) | `8.5pt–9pt` | `400` / `500` | `1.40` / `1.20` | `--text-muted`; `letter-spacing: 0` in RTL |

**RTL & BiDi Typographic Rules:**
- `letter-spacing: 0` strictly enforced on all `[dir="rtl"]` and `:lang(fa)` / `:lang(ar)` text (never track joined Persian glyphs).
- `hyphens: none; overflow-wrap: break-word;` in RTL.
- `font-variant-numeric: tabular-nums;` on `.chapter-num`, equation numbers, table numeric cells, and TOC page numbers.
- Inline code, URLs, and mathematical formulas always isolate LTR (`unicode-bidi: isolate; direction: ltr;`).
- Never apply synthetic `font-style: italic` to Persian prose; use weight (`600`/`700`), guillemets (`«...»`), or `--text-muted` for emphasis and titles.

### 4.2 Spacing Scale & Radii

| Token | Screen Value | Print Equivalent | Usage |
|---|---|---|---|
| `--space-1` | `0.25rem` (`4px`) | `1.5mm` | Tight inline gaps, sigil-to-label gap |
| `--space-2` | `0.5rem` (`8px`) | `2.5mm` | Caption-to-table/figure clearance, block title bottom gap |
| `--space-3` | `0.75rem` (`12px`) | `3.5mm` | Paragraph bottom spacing, exercise item gap, formula row padding |
| `--space-4` | `1rem` (`16px`) | `4.5mm` | Block inner padding, code vertical margin, scholium clearance |
| `--space-5` | `1.25rem` (`20px`) | `5mm` | Callout indent (`inline-start`) & vertical clearance, table margin |
| `--space-6` | `1.5rem` (`24px`) | `6.5mm` | `H3` top clearance, opener lockup gap |
| `--space-8` | `2rem` (`32px`) | `8mm–9mm` | `H2` top clearance, Exercises top clearance, desktop outer gutter |
| `--space-10` | `2.5rem` (`40px`) | `10mm` | Inset scholium `inline-start` indent |

**Radii (Crisp Book Press Geometry):**
- `--radius-none: 0px` — all formal callouts, Booktabs tables, chapter opener rules, and chapter summary plates.
- `--radius-sm: 2px` — code listings, diagram nodes, and interactive screen controls only. Never pill badges or rounded SaaS cards.

---

## 5. Component Visual Grammar (Colour & Black-and-White Proof)

Every component carries a **distinct structural silhouette** (rule weight, stroke pattern, indentation, and typographic marker) so a student reading a 1-bit black-and-white photocopy can identify every block at a glance without colour.

| Component | Fill | Rule / Frame Geometry | Typographic Marker | B&W Photocopy Distinction | Reason for Every Rule |
|---|---|---|---|---|---|
| **Chapter Opener (`.doc-header`)** | None | `1.5pt solid --rule-ink` full-width closure rule beneath metadata | `38pt` `.chapter-num` at `inline-end` over `8.5pt` label (`فصل` / `Chapter`) | Unique 2-zone header lockup + `38pt` numeral | Separates chapter title block from opening lead prose |
| **Theorem / Definition (`.callout-note`)** | None | `2.5pt solid --primary` on `inline-start` + `0.5pt solid --border` top & bottom brackets; `5mm` indent | Bold numbered title (`قضیهٔ ۲.۱ · ...`) in `--primary` | **Thick solid sidebar + top/bottom hairline brackets** | Anchors citable formal statements without heavy box ink |
| **Formal Proof (`.proof`)** | None | `1pt dashed --secondary` on `inline-start`; `5mm` indent | Bold/italic run-in `اثبات.` / `Proof.` in `--secondary-ink` + inline-end solid **`∎`** | **Dashed sidebar + closing `∎` tombstone** | Visually links proof to preceding theorem while clearly marking termination |
| **Numbered Equations (`.callout-formula`)** | None | `0.5pt solid --border` top and bottom full-width hairlines; zero side rules | Centered LTR math + inline-end `(۲.۱)` in `tabular-nums` | **Full-width top/bottom hairlines + marginal equation numbers** | Isolates canonical display math from prose and aligns equation references |
| **Worked Example (`.callout-example`)** | None | `3.5pt double --primary` on `inline-start` (`double` rule); `5mm` indent | Bold numbered title (`مثال ۲.۱ · ...`) + bold run-in step labels (`گام ۱.`); **never `∎`** | **Double-line sidebar + bold step labels (no `∎`)** | Clearly separates concrete worked calculations from deductive proofs |
| **Scholarly Remark (`.callout-tip`)** | None | `1pt solid --secondary` on `inline-start`; `5mm` indent | Medium-bold title (`تذکر ۲.۱ · ...`) in `--secondary-ink` | **Thin `1pt` solid sidebar** (lighter than Theorem's `2.5pt` + brackets) | Subordinates side commentary without interrupting theorem flow |
| **Analytical Caution (`.callout-warning`)** | None | `2.5pt solid --accent` on `inline-start` + `24mm` short top overbar (`1.5pt solid --accent`); `5mm` indent | **`▲`** typographic warning sigil (`aria-hidden="true"`) + bold title (`هشدار علمی · ...`) in `--accent` | **`▲` geometric sigil + top overbar + thick sidebar** | Unmistakable hazard signal even when oxblood/rust flattens to gray |
| **Epigraph / Quotation (`blockquote`)** | None | `1.5pt solid --border-strong` on `inline-start`; `8mm` indent | Guillemets (`«...»`) in RTL / italic in LTR + em-dash `<cite>` | Deeper indent + attribution em-dash (`—`) | Distinguishes primary historical voice from author's prose |
| **Margin Note / Inset Scholium (`.margin-note`)** | None | Print: `10mm` `inline-start` indent + `0.5pt` top hairline (`28mm` short press-mark in `--primary`). Desktop (`≥1120px`): floated in `200px` outer lane under `28px` oxblood press-mark | Bracketed numeral **`[۱]`** matching superscript `.note-ref` + `9.5pt` muted prose | **Deepest indent (`10mm`) + short top press-mark + `[۱]` numeral** | Signals non-essential historical/bibliographic aside with zero dead columns |
| **Figure / Plate (`figure`)** | `#FFFFFF` | `0.5pt solid --border` frame around SVG/image only when plot lacks own axes; none otherwise | Bold `شکل ۲.۱.` / `Figure 2.1.` lead-in beneath plate | Numbered caption below graphic | Keeps scientific plates crisp and unboxed like university press figures |
| **Comparison Table (`table`)** | None | **Booktabs horizontal-only:** `1.5pt solid --rule-ink` top, `0.75pt solid --rule-ink` below `<thead>`, `0.5pt solid --border` between body rows, `1.5pt solid --rule-ink` bottom. **Zero vertical rules.** | Numbered `<caption>` above table; `600` header cells | Classic Booktabs horizontal hierarchy | Eliminates prison-grid clutter and prints crisply at 300 dpi |
| **Code Listing (`pre code`)** | `--surface-tonal` (`#F6F5F3`) | `0.75pt solid --border-strong` crisp `2px` frame (survives B&W photocopy when tonal tint drops out) | `8.75pt` `IBM Plex Mono`, strictly `dir="ltr"` | **Crisp full hairline frame + monospace type** | Protects code indentation and separates computational checks from prose |
| **Source Tag (`.source-tag`) & `<mark>`** | `<mark>`: `--primary-soft` + `1pt` bottom dotted underline | None on `.source-tag`; `1pt dotted --primary` bottom rule on `<mark>` (so highlights stay visible in B&W!) | `8.5pt` `--text-muted` bracketed `[منبع: ...]` | Dotted underline on `<mark>`; bracketed small text on `.source-tag` | Ensures `==key term==` never disappears on a monochrome copier |
| **Chapter Summary (`.callout-summary`)** | `--surface-tonal` (`#F6F5F3`) | `1.5pt solid --rule-ink` top and bottom full-width Booktabs rules (zero side borders) | `11pt` bold title + concise bulleted takeaways | **Full-width heavy top/bottom Booktabs capstone rules** | Marks chapter closure cleanly before Exercises |
| **Exercises (`.exercises`)** | None | `0.75pt solid --border` top rule above `H3` heading | Hanging bold exercise numerals (`۲.۱.` / `2.1.`) in `--primary` | Hanging bold numerals in `7mm` gutter | Separates problem set from exposition without workbook boxes |
| **Cut-Component Fallbacks** | None | `task-list`: plain list with `□` / `☑` text glyphs, no SaaS toggles; `answer-box`: quiet `0.75pt solid --border-strong` blank frame (`0px` radius, no lines/grid) | Plain text | Minimal unstyled fallback | Preserves `export_document.py` compatibility without breaking book voice |

**Decorative Element Audit:** Zero icons, zero drop shadows, zero gradients, zero pill badges, zero corner flourishes (in Option 1). Every single rule above has a direct structural or B&W-disambiguation role.

---

## 6. Cover / Title Page & Table of Contents Visual Spec

Aligned strictly to `layout-spec.md` §5.2 (`@page cover`, `148mm` text block, running heads and folios suppressed):

- **Cover / Title Page (`.book-cover`):**
  - **Top rule:** `2pt solid --primary` spanning `148mm` at top of the type area (`40mm` below top margin), with the course/series name (`10pt`, `--primary`, medium weight, `letter-spacing: 0.08em` in LTR / `0` in RTL) set `4mm` beneath it.
  - **Title block (upper optical third):** Main booklet title (`28pt`, `700`, `--text`, `inline-start` aligned) + subtitle (`13pt`, `--text-muted`, `4mm` below) + short `32mm` horizontal press rule (`1pt solid --rule-ink`, `6mm` below).
  - **Colophon / Imprint block (lower quarter, anchored `30mm` above bottom margin):** `0.75pt solid --border` top rule followed by author/instructor (`11.5pt`, `600`, `--text`), institution, academic term, and edition/revision date (`9.5pt`, `--text-muted`).
  - **B&W safety:** Pure `#FFFFFF` cover with crisp typographic hierarchy—never a full-bleed dark cover that wastes toner or turns blotchy on a photocopier.
- **Table of Contents (`.book-toc`):**
  - Heading (`H1`, `22pt`) + `1.5pt solid --rule-ink` bottom rule.
  - Entries use dot-leader or subtle `0.5pt dotted --border` bottom rules connecting chapter number (`14mm` fixed `inline-start` column in `--primary`), canonical title (`1fr`, `--text`), and `tabular-nums` page number (`16mm` `inline-end` column). `H2` sub-entries indent `14mm` in `10pt` `--text-muted`.

---

## 7. Icons, Illustration & Diagram System (`--diag-*` + Mermaid)

- **Icons:** No icon libraries (no Lucide/Heroicons/FontAwesome). Only semantic Unicode/typographic press marks: `∎` (Q.E.D. tombstone), `▲` (Analytical Caution sigil, `aria-hidden="true"`), `·` (interpunct metadata separator), `—` (citation em-dash).
- **Illustration & Scientific Plate Style:** Clean university-press schematic vector graphics on `#FFFFFF` canvas, `2px` corner radius (`--diag-radius`), `1.25px` node stroke (`--diag-stroke-w`), `1.4px` edge weight (`--diag-edge-w`).
- **Diagram Tokens:** All **23 `--diag-*` CSS custom properties** and all **19 `.diag-*` SVG classes** from `templates/DESIGN.md` §5 are implemented in `tokens.css` and re-tokenized automatically across `oxford`, `sky`, `matcha`, `latte`, `berry`, and `coral`.
- **Mermaid Configuration (`oxford` default):**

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

## 8. Style Guide Contents (`style-guide-rtl` & `style-guide-ltr`)

Both `style-guide-rtl.html` (Persian, `dir="rtl"`) and `style-guide-ltr.html` (English, `dir="ltr"`) share the exact same `template.css` and must present all six sections in native prose (never mirrored placeholder text):

1. **Identity & Palette Switcher:** Live palette switcher (`oxford`, `sky`, `matcha`, `latte`, `berry`, `coral`) on screen, plus static colour swatch grid showing all 12 semantic tokens + press tokens, hex codes, roles, and computed WCAG contrast badges (`AAA` / `AA`).
2. **Typography Scale & BiDi Specimen:** Complete specimen of every heading and text level (`38pt` `.chapter-num` down to `8.5pt` metadata), displaying both print `pt` and screen `px/rem` values, RTL/LTR leading, `tabular-nums`, inline LTR math/code isolation inside Persian prose, and ZWNJ/punctuation integrity.
3. **Spacing Scale & A4 Book Grid:** Visual ruler of `--space-1` through `--space-10` and a scaled vector diagram of the A4 book grid (`210×297mm`, `34mm` binding / `28mm` outer / `24mm` top / `26mm` bottom, `148×247mm` text block, single-sided vs. duplex spread).
4. **Press Rules, Typographic Marks & Diagram Kit:** Side-by-side display of all press-rule patterns (solid, double, dashed, hairline, Booktabs, press-mark), typographic sigils (`∎`, `▲`), and a live SVG diagram using the `.diag-*` kit (`.diag-node`, `.diag-node-primary`, `.diag-node-secondary`, `.diag-node-accent`, `.diag-decision`, `.diag-group`, `.diag-edge`, `.diag-arrow`).
5. **Complete Component Gallery (With Variants & B&W Check):** Live rendered examples of every component from §5—Chapter Opener, Theorem/Definition/Proposition (`.callout-note`), Formal Proof (`.proof`), Numbered Equations (`.callout-formula`, single & multi-line), Worked Example (`.callout-example`), Scholarly Remark (`.callout-tip`), Analytical Caution (`.callout-warning`), Epigraph (`blockquote`), Inset Scholium / Margin Note (`.margin-note` + `.note-ref`), Figure (`figure`), Booktabs Table (`table`), Code Listing (`pre code`), Inline `<mark>` & `.source-tag`, Chapter Summary (`.callout-summary`), Exercises (`.exercises`), plus Cover & TOC miniature specimens.
6. **Print & Accessibility Checklist:** Summary of `@page` running head/folio rules, break-avoidance behavior, and WCAG 2.2 AA baseline (`prefers-contrast: more`, `forced-colors: active`, keyboard focus).

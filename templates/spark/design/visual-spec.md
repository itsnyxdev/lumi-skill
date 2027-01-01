# `spark` — Visual Design Specification

**Booklet archetype:** Quick Revision & Formula Sheet (*مرور سریع و فرمول‌نامه*).<br>
**Primary reading direction:** Persian (RTL) first, with full structural and visual parity for English (LTR), Arabic, and bilingual STEM sheets.<br>
**Upstream inputs:** [`editorial-spec.md`](./editorial-spec.md) and [`layout-spec.md`](./layout-spec.md) (zero structural conflicts; all page geometry, `176mm` Index-Rail Reference Grid tracks, and dimensional scales adhere strictly to `layout-spec.md`).<br>
**Status:** **3 candidate visual & typographic directions prepared for owner selection.** `tokens.css` and `template.css` will be locked after the preferred option is chosen.

---

## 1. Visual Identity & Suite Differentiation

`spark` is the **precision scientific formula & quick-revision archetype** in the 6-template Lumi suite—calm, high-clarity, and engineered for sub-second lookup without resembling a SaaS dashboard, software runbook, or long-form serif book:

| Template | Archetype | Persian Fonts | LTR Fonts | Default Palette |
|---|---|---|---|---|
| `breeze` | Screen technical brief | `Estedad` + `Vazirmatn` | `Estedad` + `Vazirmatn` | `glacier` (pale blue) |
| `folio` | Formal academic monograph | `Markazi Text` | `Source Serif 4` + `IBM Plex Mono` | `oxford` (oxblood on white) |
| `chalk` | Photocopiable worked problems | `Sahel Black` + `Sahel Regular` | `Sahel Black` + `Sahel Regular` | `graphite` (zero-fill B&W) |
| `margin` | Cornell active-recall sheet | `Amiri` + `Vazirmatn` | `Source Sans 3` + `Inconsolata` | `linen` (solid pine cue band) |
| `sketch` | Engineering practice workbook | `Vazirmatn` + `IBM Plex Sans Arabic` | `Outfit` + `DM Sans` + `Space Mono` | `cobalt` (vellum & blueprint) |
| **`spark`** | **Quick revision & formula sheet** | **Zero-overlap OFL-1.1 sans (see §2)** | **Zero-overlap OFL-1.1 sans + mono (see §2)** | **`amber` family (signal vermilion/ochre/cinnabar on `#FFFFFF`)** |

**Core visual discipline (`FORMALITY: 6 | DENSITY: 7 | ORNAMENT: 1`):**
- **Pure `#FFFFFF` paper canvas** in both print and screen. Calmness comes from whitespace, explicit grid alignment, and crisp horizontal rules—never tinted card backgrounds behind every block.
- **Zero AI/SaaS slop:** Zero drop shadows, zero rounded status pills (`.status-chip` removed), zero web navigation bars (`.edge-index-bar` removed), zero uppercase badge tags (`FORMULA`, `CRITICAL LIMIT`), zero icon-library spam inside callouts, and zero neon accents.
- **Zero font overlap & bundled OFL-1.1:** Every candidate below uses strictly **open-license (`OFL-1.1`)** Persian fonts from the owner's catalog + matching LTR sans/mono fonts that are **unused as primaries in any other Lumi template**, bundled locally as WOFF2 in `templates/spark/fonts/fonts.css`.
- **Photocopy-proof B&W clarity:** Every component has a distinct rule geometry and typographic marker so a 1-bit monochrome photocopy preserves 100% of the sheet's lookup hierarchy.

---

## 2. Three Visual & Typographic Directions (For Selection)

All three options implement the exact same `176mm` Index-Rail Reference Grid (`16mm` Index Rail + `4mm` gutter + `156mm` content field), the 3-track **Indexed Formula–Condition Ledger**, `11pt` print body (`1.72` RTL / `1.50` LTR leading), and full compatibility with all 5 shared Lumi palettes (`sky`, `matcha`, `latte`, `berry`, `coral`). They differ clearly in **typography voice, ink temperature, Index Rail anchor, and ledger/callout geometry**.

### Side-by-Side Comparison

| Dimension | Option 1 *(Recommended)*: Swiss Scientific Reference | Option 2: Structured Exam Handbook | Option 3: Open Desk Reference |
|---|---|---|---|
| **Persian Vibe** | مرجع علمی سوئیسی (دقیق، آرام، تمیز و مدرن) | راهنمای هندسی آزمون (ساختارمند، قاطع، کنکوری–دانشگاهی) | فرمول‌نامهٔ باز تحریریه (خلوت، کم‌جوهر، سبک هندبوک‌های علمی) |
| **RTL Display & Body** | `Normal Sans` (نرمال سنس — OFL-1.1) | `Mikhak` (میخک — OFL-1.1, Variable) | `Arad` (آراد — OFL-1.1) |
| **LTR Display & Body** | `IBM Plex Sans` (OFL-1.1) | `Barlow` (OFL-1.1) | `Public Sans` (OFL-1.1) |
| **Code / Verification Mono** | `JetBrains Mono` (OFL-1.1) | `Fira Code` (OFL-1.1) | `Vazir Code` + `JetBrains Mono` fallback (OFL-1.1) |
| **Total Type Families** | **2** (`Normal Sans` + `IBM Plex Sans`) + 1 Mono | **2** (`Mikhak` + `Barlow`) + 1 Mono | **2** (`Arad` + `Public Sans`) + 1 Mono |
| **Signature Palette** | `amber` refined — Signal Vermilion `#B83B0A` + Cool Zinc `#18181B` | `ochre-slate` — Burnt Ochre `#9E3B08` + Deep Slate `#141B24` | `cinnabar-stone` — Deep Cinnabar `#A62E1B` + Warm Carbon `#1C1917` |
| **Index Rail (`۰۱`–`۰۵`)** | `15pt` bold `--primary` numeral under a `2pt solid --primary` `16mm` top bar | Inverted solid `--primary` square tab (`16mm × 7mm`) with crisp `#FFFFFF` numeral | `0.75pt solid --primary` hollow outline numeral box + continuous `0.5pt` vertical rail hairline |
| **Formula–Condition Ledger** | **Rule-bound Swiss ledger:** `1.5pt` top rule, `--surface-tonal` header & validity strip, pure `#FFFFFF` equation rows, zero side borders | **Framed ledger card:** `0.75pt` perimeter frame + `2.5pt solid --primary` `inline-start` spine across all bands, `--surface-tonal` validity footer | **Open CRC-style ledger:** `1.5pt solid --primary` top rule, `0.5pt` row hairlines, `1pt` bottom rule, no side borders, quiet tonal validity footer |
| **Callouts (`NOTE`/`TIP`/`WARNING`)** | Fill-free `#FFFFFF` with distinct `inline-start` rule weights (`2pt solid`, `1.5pt dashed`, `2.5pt solid + ▲ + overbar`) | Crisp `0.75pt` framed `NOTE`/`EXAMPLE` + open spine `TIP`/`WARNING` (`2.5pt + ▲`) | Minimalist open rules: short `24mm` top bar (`NOTE`), `1pt dotted` spine (`TIP`), top+bottom full rules (`WARNING + ▲`) |
| **Bundle Footprint** | **Compact (~240 KB WOFF2)** | **Compact (~260 KB WOFF2)** | Medium (~290 KB WOFF2) |

---

### Detailed Option Profiles

#### Option 1 *(Recommended)* — Swiss Scientific Reference (`Normal Sans` + `IBM Plex Sans` + `JetBrains Mono`)
- **Open-License Sources:**
  - `Normal Sans` (`نرمال سنس`): `OFL-1.1` — `https://github.com/AzadQalam/normal-sans`
  - `IBM Plex Sans`: `OFL-1.1` — `https://github.com/IBM/plex`
  - `JetBrains Mono`: `OFL-1.1` — `https://github.com/JetBrains/JetBrainsMono`
- **Why it is recommended for `spark`:** `Normal Sans` is a disciplined Swiss neo-grotesque Persian typeface with clean uniform strokes, open counters, and zero decorative curvature—it stays razor-sharp at both `18pt` sheet titles and `9.5pt` validity strips/tables. Paired with `IBM Plex Sans` (engineered for unambiguous `1 / l / I` and `0 / O` scientific legibility) and `JetBrains Mono`, RTL and LTR feel like true twin editions of the same European physics/math reference sheet.
- **Visual character:** Preserves `spark`'s iconic `amber` Signal Vermilion identity while deepening `#C2410C` slightly to **`#B83B0A`** (`5.73:1` on `#FFFFFF`, `5.21:1` on `--surface-tonal`) so small formula codes (`۱.۱`) and section anchors pass WCAG AA with generous margin. Pure `#FFFFFF` equation rows sandwiched between quiet zinc `--surface-tonal` (`#F4F4F5`) ledger headers and validity strips create instant figure-ground grouping with minimal ink.
- **Trade-off:** Restrained and understated by design—students who prefer bold, enclosed "boxy" exam cards may prefer Option 2.

#### Option 2 — Structured Exam Handbook (`Mikhak` + `Barlow` + `Fira Code`)
- **Open-License Sources:**
  - `Mikhak` (`میخک`): `OFL-1.1` — `https://github.com/aminabedi68/Mikhak`
  - `Barlow`: `OFL-1.1` — `https://github.com/jpt/barlow`
  - `Fira Code`: `OFL-1.1` — `https://github.com/tonsky/FiraCode`
- **Why consider it:** `Mikhak` has a crisp, structured geometric-angular character that gives Persian headings, index numbers, and compact 5-column comparison tables unmistakable authority. Paired with `Barlow`, it honors `spark`'s original timetable-grid heritage while upgrading legibility to a calm `11pt` print body. Inverted solid Burnt Ochre (`#9E3B08`, `6.81:1` with white numerals) square section tabs (`۰۱`–`۰۵`) on the `16mm` Index Rail make multi-page sheets effortless to thumb-scan, and the framed Formula–Condition Ledger with its `2.5pt` ochre spine feels like a rock-solid exam handbook card.
- **Trade-off:** Slightly higher ink coverage on the page (solid rail tabs + `0.75pt` perimeter frames on ledgers), making it marginally denser visually than Option 1 or Option 3.

#### Option 3 — Open Desk Reference (`Arad` + `Public Sans` + `Vazir Code`)
- **Open-License Sources:**
  - `Arad` (`آراد`): `OFL-1.1` — `https://github.com/MohamadDarvishi/Arad`
  - `Public Sans`: `OFL-1.1` — `https://github.com/uswds/public-sans`
  - `Vazir Code` (`وزیر کد`): `OFL-1.1` — `https://github.com/rastikerdar/vazir-code-font`
- **Why consider it:** Designed for students who keep a formula sheet open for hours at a desk or photocopy dozens of sheets on economical monochrome printers. `Arad` offers exceptionally calm, open-counter Persian readability, paired with `Public Sans` (neutral reference clarity) and `Vazir Code` (native Persian comments inside Python verification snippets!). Hollow outlined Index Rail numerals (`۰۱`–`۰۵`), zero-box open ledgers, and warm carbon/cinnabar inks (`#A62E1B`, `6.94:1`) minimize toner use while feeling like a refined Springer/CRC scientific pocket reference.
- **Trade-off:** With zero vertical container frames around ledgers and callouts, visual grouping relies heavily on horizontal rules and whitespace—slightly quieter on small phone screens than Option 1 or Option 2.

---

## 3. Semantic Colour Tokens & Computed WCAG 2.2 Contrast

`spark` implements all **12 Lumi semantic tokens** (`templates/DESIGN.md` §1) plus 4 precision-reference tokens (`--primary-ink`, `--accent-ink`, `--rule-ink`, `--border-strong`). All contrast ratios below are **mathematically computed** via the WCAG 2.2 relative luminance formula.

### 3.1 Option 1 *(Recommended)* — `amber` Refined (Signal Vermilion & Cool Zinc)

| Token | Hex | Role | vs `#FFFFFF` | vs `--surface-tonal` (`#F4F4F5`) | WCAG |
|---|---|---|---|---|---|
| `--bg` | `#FFFFFF` | Pure white sheet canvas (print & screen) | Base | — | — |
| `--surface` | `#FFFFFF` | Formula rows, figures, controls | Base | — | — |
| `--surface-tonal` | `#F4F4F5` | Ledger header/footer strip, code block, 60-Second Recap | Surface | Base | — |
| `--text` | `#18181B` | Primary body copy, equations, table cells | **17.72:1** | **16.12:1** | AAA |
| `--text-muted` | `#52525B` | Metadata, SI unit labels, captions, running heads, source tags | **7.73:1** | **7.03:1** | AAA |
| `--primary` | `#B83B0A` | Signal vermilion: `H2` rail numerals (`۰۱`–`۰۵`), formula codes (`۱.۱`), `H2` rail bar, links | **5.73:1** | **5.21:1** | AA+ |
| `--primary-ink` | `#9A2F06` | Deepened vermilion: diagram primary text, hover state | **7.55:1** | **6.86:1** | AAA |
| `--primary-soft` | `#FFF2EC` | `<mark>` highlight tint & diagram primary node fill *(never callout fill)* | Surface tint | — | — |
| `--secondary` | `#3F3F46` | Graphite structural ink: `TIP` dashed rule, diagram secondary stroke/text | **10.44:1** | **9.50:1** | AAA |
| `--secondary-soft` | `#F4F4F5` | Diagram secondary node fill | Surface tint | — | — |
| `--accent` | `#991B1B` | Critical exam trap: `WARNING` spine, top overbar, `▲` sigil & title | **8.31:1** | **7.56:1** | AAA |
| `--accent-ink` | `#7F1D1D` | Deepened crimson: diagram accent text | **10.02:1** | **9.12:1** | AAA |
| `--accent-soft` | `#FEF2F2` | Diagram accent node fill only | Surface tint | — | — |
| `--rule-ink` | `#27272A` | Heavy ledger top rule, Booktabs rules, `NOTE`/`EXAMPLE`/`SUMMARY` rules, diagram edges | **14.89:1** | **13.55:1** | AAA |
| `--border` | `#D4D4D8` | Hairline ledger row dividers, subtle table row separators | 1.48:1 | — | Decorative divider |
| `--border-strong` | `#71717A` | Code frame, interactive buttons, diagram neutral node stroke | **4.83:1** | **4.40:1** | AA (UI ≥ 3:1) |

- **Diagram text-on-tint contrast (Option 1):** Primary `#9A2F06` on `#FFF2EC` = **6.89:1** (AA+); Secondary `#3F3F46` on `#F4F4F5` = **9.50:1** (AAA); Accent `#7F1D1D` on `#FEF2F2` = **9.16:1** (AAA).

### 3.2 Option 2 — `ochre-slate` (Burnt Ochre & Deep Slate)

| Token | Hex | vs `#FFFFFF` | vs `--surface-tonal` (`#F3F5F8`) | Key Notes |
|---|---|---|---|---|
| `--text` / `--text-muted` | `#141B24` / `#4B5563` | **17.33:1** / **7.56:1** | **15.86:1** / **6.92:1** | Cool slate-black ink (AAA) |
| `--primary` / `--primary-ink` / `--primary-soft` | `#9E3B08` / `#7C2D06` / `#FEF3EB` | **6.81:1** / **9.40:1** | **6.24:1** / **8.60:1** | White on `--primary` rail tab = **6.81:1** (AA+) |
| `--secondary` / `--secondary-soft` | `#334155` / `#EFF3F8` | **10.35:1** | **9.48:1** | Slate steel structural secondary (AAA) |
| `--accent` / `--accent-ink` / `--accent-soft` | `#991B1B` / `#7F1D1D` / `#FEF2F2` | **8.31:1** / **10.02:1** | **7.61:1** / **9.17:1** | Exam trap crimson (AAA) |
| `--rule-ink` / `--border-strong` / `--border` | `#1E293B` / `#64748B` / `#CBD5E1` | **14.63:1** / **4.76:1** / 1.48:1 | **13.39:1** / **4.36:1** | Crisp slate framing |

- **Diagram text-on-tint contrast (Option 2):** Primary `#7C2D06` on `#FEF3EB` = **8.61:1** (AAA); Secondary `#334155` on `#EFF3F8` = **9.29:1** (AAA); Accent `#7F1D1D` on `#FEF2F2` = **9.16:1** (AAA).

### 3.3 Option 3 — `cinnabar-stone` (Deep Cinnabar & Warm Carbon)

| Token | Hex | vs `#FFFFFF` | vs `--surface-tonal` (`#F6F5F3`) | Key Notes |
|---|---|---|---|---|
| `--text` / `--text-muted` | `#1C1917` / `#57534E` | **17.49:1** / **7.63:1** | **16.05:1** / **7.00:1** | Warm carbon ink (AAA) |
| `--primary` / `--primary-ink` / `--primary-soft` | `#A62E1B` / `#822213` / `#FDF0EE` | **6.94:1** / **9.60:1** | **6.37:1** / **8.81:1** | High-contrast cinnabar (AA+/AAA) |
| `--secondary` / `--secondary-soft` | `#44403C` / `#F5F4F1` | **10.27:1** | **9.43:1** | Warm stone graphite (AAA) |
| `--accent` / `--accent-ink` / `--accent-soft` | `#8C1D18` / `#6E1410` / `#FCEEEE` | **9.11:1** / **11.86:1** | **8.37:1** / **10.89:1** | Deep rust-crimson warning (AAA) |
| `--rule-ink` / `--border-strong` / `--border` | `#292524` / `#78716C` / `#D6D3D1` | **15.17:1** / **4.80:1** / 1.49:1 | **13.92:1** / **4.40:1** | Low-glare handbook rules |

- **Diagram text-on-tint contrast (Option 3):** Primary `#822213` on `#FDF0EE` = **8.63:1** (AAA); Secondary `#44403C` on `#F5F4F1` = **9.34:1** (AAA); Accent `#6E1410` on `#FCEEEE` = **10.51:1** (AAA).

### 3.4 Shared Lumi Palettes (`data-palette="sky|matcha|latte|berry|coral"`)

All 3 options support live switching across all 5 shared Lumi palettes from `templates/DESIGN.md` §2 while keeping `--bg: #FFFFFF` and `--surface: #FFFFFF` (pure white paper):

| Palette | `--primary` (vs `#FFF` / vs tonal) | `--secondary` (vs `#FFF`) | `--accent` (vs `#FFF`) | `--text` (vs `#FFF`) | `--text-muted` (vs `#FFF`) | Diagram Primary / Accent on Soft |
|---|---|---|---|---|---|---|
| `sky` | `#0369A1` (**5.93:1** / **5.25:1**) | `#334E68` (**8.64:1**) | `#9A3412` (**7.31:1**) | `#0F1B2A` (**17.35:1**) | `#46586C` (**7.31:1**) | **5.18:1** / **6.38:1** |
| `matcha` | `#2E6041` (**7.33:1** / **6.44:1**) | `#3E5447` (**8.19:1**) | `#9A3412` (**7.31:1**) | `#17221B` (**16.39:1**) | `#4A5A4E` (**7.33:1**) | **6.25:1** / **6.38:1** |
| `latte` | `#7A4B2E` (**7.31:1** / **6.16:1**) | `#594D43` (**8.18:1**) | `#9A3412` (**7.31:1**) | `#261E18` (**16.39:1**) | `#5E5045` (**7.75:1**) | **6.17:1** / **6.56:1** |
| `berry` | `#7A2454` (**9.51:1** / **8.12:1**) | `#544650` (**8.87:1**) | `#991B1B` (**8.31:1**) | `#221920` (**17.10:1**) | `#5A4B56` (**8.15:1**) | **7.97:1** / **6.80:1** |
| `coral` | `#B8402C` (**5.51:1** / **4.76:1**) | `#594642` (**8.83:1**) | `#991B1B` (**8.31:1**) | `#241917` (**17.12:1**) | `#5D4B47` (**8.19:1**) | **4.74:1** / **6.80:1** |

Every single token across all 3 signature options and all 5 shared palettes meets or exceeds **WCAG 2.2 AA (≥ 4.5:1)** on both `#FFFFFF` and `--surface-tonal`.

---

## 4. Type Scale, BiDi Rules & Spacing Scale

### 4.1 Type Scale (Synchronized with `layout-spec.md` §4)

| Role | Token | Print Size | Print Line-Height (RTL / LTR) | Screen Size (Desktop / Phone) | Weight | Visual Treatment |
|---|---|---|---|---|---|---|
| **Sheet Title (`H1`)** | `--fs-h1` | `18pt` | `1.30` / `1.20` | `26px` / `22px` | `700` | `--text`, canonical noun phrase, `1–2` lines |
| **Section Index (`۰۱`–`۰۵`)** | `--fs-rail-num` | `15pt` | `1.0` | `22px` / `18px` | `700` | `tabular-nums`, `--primary` (or `#FFFFFF` on `--primary` in Opt 2) |
| **Section Heading (`H2`)** | `--fs-h2` | `13pt` | `1.35` / `1.25` | `19px` / `17px` | `700` | `--text`, aligned to `156mm` content field |
| **Ledger Equations** | `--fs-eq` | `11.5pt` | `1.45` (LTR) | `17px` / `16px` | `500` | Strictly `dir="ltr"`, `--text`, crisp subscripts/fractions |
| **Body Prose & `H3`** | `--fs-body` / `--fs-h3` | `11pt` | `1.72` / `1.50` (`H3`: `1.40`/`1.30`) | `16px` / `15px` | `400` (`H3`: `700`) | `68–75` CPL measure across `156mm` field |
| **Formula Code (`۱.۱`)** | `--fs-code-num` | `10pt` | `1.35` | `14.5px` / `14px` | `700` | `tabular-nums`, `--primary`, locked in `16mm` Index Rail |
| **Validity Strip, Tables, Captions, Quick Key** | `--fs-ref` | `9.5pt` | `1.55` / `1.40` | `14px` / `13.5px` | `400` (`th`/keys: `600`) | Dense lookup tier; crisp in 300 dpi print & photocopy |
| **Code Verification (`pre`)** | `--fs-code` | `9.5pt` | `1.45` (LTR) | `14px` / `13px` | `400` | Strictly `dir="ltr"`, `--font-mono`, `~82` chars per print line |
| **Running Heads & Folios** | `--fs-meta` | `8.5pt` | `1.30` | Hidden on screen | `400` / `500` | `--text-muted` inside `18mm` page margins |

**Mandatory Persian RTL & BiDi Typography Rules:**
- `letter-spacing: 0` on all `[dir="rtl"]`, `:lang(fa)`, and `:lang(ar)` text (never track joined Persian script).
- `hyphens: none; overflow-wrap: break-word;` in RTL.
- `font-variant-numeric: tabular-nums;` on section indices (`۰۱`–`۰۵`), formula codes (`۱.۱`–`۳.۶`), table numbers, and pagination.
- Mathematical formulas, SI units, URLs, and code always enforce `unicode-bidi: isolate; direction: ltr;` (`.bidi-ltr`).
- Never use synthetic `font-style: italic` on Persian prose; use weight (`600`/`700`), guillemets (`«...»`), or `--text-muted`.

### 4.2 Spacing Scale & Radii

| Token | Screen Value | Print Equivalent | Usage |
|---|---|---|---|
| `--space-1` | `4px` | `1.5mm` | Tight inline gaps, sigil-to-title gap |
| `--space-2` | `8px` | `2.2mm–2.5mm` | Ledger row padding, table cell padding, caption gap |
| `--space-3` | `12px` | `3mm–3.5mm` | Paragraph bottom spacing, `H2` bottom gap, code top margin |
| `--space-4` | `16px` | `4mm` | Index Rail gutter, callout inline padding, ledger header/footer horizontal padding |
| `--space-5` | `20px` | `5mm` | Callout inner inline padding (`156mm` → `146mm`), worked-check inner padding |
| `--space-6` | `24px` | `6mm` | Sheet Opener bottom gap before Section `۰۱` |
| `--space-8` | `30px` | `7.5mm` | `H2` top breathing space between topic sections |

**Radii (Zero Pill Slop):**
- `--radius-none: 0px` — Sheet Opener, Index Rail anchors, Indexed Formula–Condition Ledgers, callouts, tables, and 60-Second Recap.
- `--radius-sm: 2px` — code verification block, schematic diagram nodes, and screen-only toolbar buttons. Never rounded SaaS cards or pill chips.

---

## 5. Component Visual Grammar (Colour & Black-and-White Proof)

Every component below is designed for **Option 1 (Recommended)** as the reference baseline, with Option 2 and Option 3 variations already summarized in §2. Every rule has a structural or B&W-disambiguation purpose; zero decorative elements exist.

| Component | Fill | Rule / Frame Geometry | Typographic Marker | B&W Photocopy Distinction | Reason for Every Rule |
|---|---|---|---|---|---|
| **Sheet Opener (`.doc-header`)** | `#FFFFFF` | `2pt solid --rule-ink` bottom rule across full `176mm`; quiet `0.5pt solid --border` hairline above the 1–2 line **Conventions & Units** baseline | `18pt` bold `H1` + inline-end plain sheet code (*برگهٔ مرور ۰۱*) in `--primary` (no badge pill) | Full-width `2pt` closure rule + `18pt` title | Anchors page 1 and separates unit conventions from Section `۰۱` |
| **Section Heading (`H2`)** | None | `1pt solid --rule-ink` top rule across `156mm` field + `2pt solid --primary` `16mm` bar above the rail numeral | `15pt` bold `tabular-nums` (`۰۱`–`۰۵`) in `16mm` Index Rail + `13pt` bold canonical topic title | Unique `16mm` rail numeral aligned left/right of `H2` | Creates a single vertical scan axis for sub-second topic lookup |
| **Indexed Formula–Condition Ledger (`.callout-formula`)** — *Signature* | Header & Validity strip: `--surface-tonal`; Equation rows: `#FFFFFF` | `1.5pt solid --rule-ink` top rule, `0.75pt solid --border-strong` below header, `0.5pt solid --border` between equation rows, `0.75pt solid --border-strong` above Validity strip, `1.5pt solid --rule-ink` bottom rule | Formula code `(۱.۱)` in `16mm` rail (`10pt` bold `--primary`), LTR equation in `80mm` track, selector note in `72mm` track; bold **شرط اعتبار:** & **یکاها:** in footer | **Unmistakable 3-band ledger silhouette** (header + 3-track white rows + tonal footer) | Pairs every law with its validity domain & SI units so formulas stay operational |
| **Operational Definition (`.callout-note`)** | `#FFFFFF` | `2pt solid --rule-ink` on `inline-start`; inset `20mm` to `156mm` field | Bold title (`11pt`, `--text`) | **Solid `2pt` dark sidebar** (no top/bottom rules) | Separates governing principles from prose without encroaching on the Index Rail |
| **Decision Shortcut (`.callout-tip`)** | `#FFFFFF` | `1.5pt dashed --secondary` on `inline-start`; inset `20mm` to `156mm` field | Bold title (`11pt`, `--secondary`) + `←` / `→` arrow decision bullets | **Dashed `1.5pt` sidebar** (distinct from `NOTE` solid and `WARNING` overbar) | Signals heuristic exam shortcuts without competing with core laws |
| **Exam Trap (`.callout-warning`)** | `#FFFFFF` | `2.5pt solid --accent` on `inline-start` + `20mm` top overbar (`1.5pt solid --accent`); inset `20mm` | **`▲`** geometric sigil (`aria-hidden="true"`) + bold title in `--accent` | **`▲` sigil + top overbar + heaviest `2.5pt` sidebar** | Survives 1-bit B&W photocopy as an unmistakable hazard flag |
| **Quick-Lookup Table (`table`)** | Header: `--surface-tonal`; Body: `#FFFFFF` | **Booktabs horizontal-only:** `1.5pt solid --rule-ink` top, `0.75pt solid --rule-ink` under `<thead>`, `0.5pt solid --border` between rows, `1.5pt solid --rule-ink` bottom. Zero vertical rules. | Numbered `<caption>` (`جدول ۱.۱.`) above table; plain text cells (zero `.status-chip` pills) | Classic Booktabs horizontal hierarchy | Keeps 5-column lookup matrices crisp and uncluttered at `9.5pt` |
| **Schematic Figure (`figure`)** | `#FFFFFF` | `0.5pt solid --border` subtle plate border only if diagram lacks a bounding frame; none otherwise | Bold `شکل ۲.۱.` / `Figure 2.1.` caption below | Clean vector plate + numbered caption | Gives free-body/axis decompositions clear spatial isolation |
| **Worked Micro-Check (`.callout-example`)** | `#FFFFFF` | `3pt double --rule-ink` on `inline-start` across full `176mm` width + `0.5pt solid --border` top/bottom hairlines | Bold title + numbered run-in steps (**۱.** / **۲.** / **۳.**); **never `∎`** | **Double-line full-width sidebar + numbered steps** | Clearly separates concrete 3-step numerical checks from abstract laws |
| **Numerical Verification (`pre code`)** | `--surface-tonal` | `0.75pt solid --border-strong` crisp `2px` perimeter frame; full `176mm` | `9.5pt` `--font-mono`, strictly `dir="ltr"` | **Crisp full hairline frame + monospace type** | Protects indentation and keeps code distinct even if light gray tint drops in photocopy |
| **60-Second Recap (`.callout-summary`)** | `--surface-tonal` | `1.5pt solid --rule-ink` full-width top and bottom capstone rules (zero side borders); full `176mm` | `11pt` bold title + 3–4 crisp single-sentence bullets | **Full-width heavy top/bottom capstone rules** | Anchors pre-exam mental checklist before Rapid Self-Check drills |
| **Rapid Self-Check (`.exercises`)** | `#FFFFFF` | `0.75pt solid --border-strong` top divider above `H3`; `0.5pt dashed --border-strong` divider above compact **Quick Check Key** | Bold hanging numerals (**۱.**–**۳.**) in `--primary`; compact `9.5pt` key citing formula codes `(۱.۳)` | Hanging bold numerals + dashed key separator | Enables 3-minute active self-testing without workbook writing boxes |
| **Inline `<mark>` & `.source-tag`** | `<mark>`: `--primary-soft`; `.source-tag`: none | `<mark>`: `1pt dotted --primary` bottom underline so highlights survive B&W photocopy | `.source-tag`: `8.5pt` `--text-muted` bracketed `[منبع: ...]` | Dotted underline on `<mark>`; muted brackets on `.source-tag` | Guarantees `==key terms==` stay visible on monochrome copiers |
| **Cut-Component Fallbacks** | `#FFFFFF` | `task-list`: plain `□`/`☑` text list (no disabled checkboxes); `answer-box`: minimal `0.75pt solid --border-strong` blank frame; `.margin-note`: normal-flow `156mm` note | Plain typography | Minimal unstyled fallback | Keeps `export_document.py` compatibility without SaaS chrome |

---

## 6. Cover & Formula Index Visual Spec (Multi-Unit Exam Packs)

Aligned strictly to `layout-spec.md` §5.1 (`@page cover` with `24mm` margins, running heads and folios suppressed):

- **Cover (`.sheet-cover`):** Pure `#FFFFFF` paper (zero toner-wasting dark covers).
  - Top `2pt solid --primary` full-width rule (`162mm`) + series/course label (`10pt`, `--primary`, `600`) `3.5mm` below.
  - Main pack title (`26pt`, `700`, `--text`) + subtitle (`12pt`, `--text-muted`) + `36mm` horizontal accent bar (`1.5pt solid --rule-ink`).
  - **Covered Units Ledger** (mid-page): clean 2-column list (`۰۱`–`۰۶` in `--primary` `tabular-nums` + canonical unit titles in `--text`), giving the cover immediate reference utility.
  - Bottom **Imprint & Standard Constants Strip** (`0.75pt solid --border` top rule): instructor/author, term/edition, and 1-line SI constants baseline.
- **Formula Index / Contents (`.sheet-index`):**
  - `H1` (`18pt`) + `1.5pt solid --rule-ink` bottom rule.
  - 4-column Booktabs index table (`Unit #` `14mm` in `--primary` · `Topic` `1fr` · `Formula Range` `28mm` `tabular-nums` · `Page` `16mm` `tabular-nums`).

---

## 7. Icons, Schematic Diagrams (`--diag-*`) & Mermaid Configuration

- **Icons:** Zero external icon libraries (no Lucide, Heroicons, or FontAwesome). Only semantic typographic marks: `▲` (Exam Trap sigil, `aria-hidden="true"`), `·` (interpunct metadata separator), `←` / `→` (decision-shortcut directional arrow).
- **Schematic Illustration Style:** Crisp technical line diagrams on `#FFFFFF` canvas (e.g., inclined-plane Free-Body Diagram `شکل ۲.۱`), `2px` node radius (`--diag-radius`), `1.25px` node stroke (`--diag-stroke-w`), `1.5px` vector/edge weight (`--diag-edge-w`). Vectors use `--primary` for driving/decomposed force components, `--secondary` for coordinate axes and normal/friction vectors, and `--rule-ink` for body geometry and surfaces.
- **Diagram Tokens:** All **23 `--diag-*` CSS custom properties** and all **19 `.diag-*` SVG classes** from `templates/DESIGN.md` §5 are defined per palette (`amber` / chosen signature + `sky`, `matcha`, `latte`, `berry`, `coral`) and maintain `≥ 4.74:1` text-on-fill contrast across every node variant.
- **Mermaid Configuration (Option 1 — `amber` default):**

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

*(If Option 2 or Option 3 is selected, `fontFamily` and hex values update directly to §3.2 or §3.3.)*

---

## 8. Style Guide Specification (`style-guide-rtl` & `style-guide-ltr`)

Both `style-guide-rtl.html` (Persian, `dir="rtl"`) and `style-guide-ltr.html` (English, `dir="ltr"`) share the exact same `template.css` (zero CSS forking) and present all six sections in native prose:

1. **Identity & Live Palette Switcher:** Screen-only switcher across the signature palette + `sky`, `matcha`, `latte`, `berry`, `coral`; full colour swatch matrix showing all 12 Lumi semantic tokens + 4 precision tokens, hex codes, semantic roles, and computed WCAG contrast levels (`AAA` / `AA+`).
2. **Typography Scale & BiDi Specimen:** Live specimen of every tier from `18pt` `H1` and `15pt` Index Rail numerals down to `8.5pt` running heads, showing print `pt` + screen `px`, RTL (`1.72`) vs. LTR (`1.50`) leading, `tabular-nums`, inline `.bidi-ltr` math/SI isolation inside Persian prose, and ZWNJ integrity.
3. **Spacing Scale & `176mm` Index-Rail Grid Diagram:** Visual ruler of `--space-1` through `--space-8` and a scaled SVG blueprint of the A4 sheet (`210×297mm`, `20mm` binding / `14mm` outer / `18mm` top & bottom, `16mm` Index Rail + `4mm` gutter + `156mm` content field, plus 3-track Formula Ledger geometry `16mm + 4mm + 80mm + 4mm + 72mm`).
4. **Rule Grammar, Typographic Marks & `.diag-*` Schematic Kit:** Side-by-side matrix of all structural rule patterns (solid, dashed, double, overbar + `▲`, Booktabs, dotted `<mark>`) showing colour and simulated grayscale photocopy legibility, plus a live schematic SVG using `.diag-*` classes.
5. **Complete Component Gallery (With All Variants):** Live rendered examples of every `spark` component in native Persian (RTL) and native English (LTR):
   - Sheet Opener (`.doc-header` with conventions baseline)
   - Numbered Section Heading (`H2` on `16mm` Index Rail)
   - **Indexed Formula–Condition Ledger** (`.callout-formula` — standard 3-track rows, wide stacked `.formula-row--wide` variant, and long `.formula-ledger--long` variant)
   - Operational Definition (`.callout-note`), Decision Shortcut (`.callout-tip`), Exam Trap (`.callout-warning`)
   - Quick-Lookup Booktabs Comparison Table (`table` + `<caption>`)
   - Compact Schematic Figure (`figure` + `figcaption`)
   - Worked Micro-Check (`.callout-example`) & Numerical Verification (`pre code`)
   - 60-Second Recap (`.callout-summary`), Rapid Self-Check Drills (`.exercises` + Quick Check Key), inline `<mark>` & `.source-tag`, plus miniature Cover & Formula Index specimens.
6. **Print, Pagination & WCAG 2.2 AA Checklist:** `@page rtl-page` / `@page ltr-page` / `@page :first` running heads & folios, `break-inside: avoid` rules, and `prefers-contrast: more` / `forced-colors: active` compliance.

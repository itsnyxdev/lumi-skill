# Lumi `spark` — Design system & DOC specification

**Identity:** Vermilion Index 2-column exam cheatsheet  
**Mode:** Operate (high-density technical lookup under time pressure)  
**Deliverable:** Print-ready HTML / PDF (`A4 portrait`, 10mm margins)  
**Stylesheet:** `./template.css` (standalone, zero external CSS dependencies)  
**Default direction:** LTR (`dir="ltr"`) with full native RTL mirroring (`dir="rtl"`)

---

## 0. Dials (`antislop-docs` A.1)

| Dial | Value | Justification |
|---|---|---|
| **FORMALITY** | `7 / 10` | Academic-technical register: direct, exact, zero colloquial fluff, never stiff or bureaucratic. |
| **DENSITY** | `9 / 10` | High by design: a 2-column A4 quick-reference exam sheet maximizes scannable rules, formulas, and tables per printed face. Because density exceeds 7, the layout enforces a top **BLUF takeaway bar**, numbered section anchors (`01`–`06`), and a discreet footer with print pagination. |
| **ORNAMENT** | `1 / 10` | Sober editorial restraint: zero shadows, zero gradients on chrome, zero decorative icons or emojis, zero saturated ribbon fills. Hierarchy relies strictly on hairline rules, weight, and the vermilion index numeral. |

---

## 1. Structure & BLUF discipline (`antislop-docs` A.2)

- **BLUF first:** Every sheet opens immediately below `.doc-header` with `.sheet-bluf` — one compact, high-yield claim containing concrete thresholds and a cited source. Zero windup, zero "This document covers...", zero prompt restatement.
- **No conclusion summary:** Closing blocks deliver a diagnostic next action or verification trigger, never a recap of earlier sections.
- **Titles that inform (sentence case):** Every `h2` states the section's rule or takeaway in sentence case (e.g., `Composite keys obey equality, sort, then range`), never a generic Title Case label (`Composite Index & Leftmost Prefix`) and never ALL CAPS.
- **Section earns its place:** Each numbered `.sheet-section` answers one lookup question. If a block does not change how a reader answers an exam problem or debugs a query, cut it.
- **Two-column flow:** `.doc-body` uses `column-count: 2` with a `26px` gap and `1px` vertical hairline rule (`12px` gap in print), collapsing cleanly to 1 column at `<= 680px` (covering `<= 640px` and `375px` viewports with zero horizontal overflow).

---

## 2. Signature element (`antislop-docs` A.8 — mandatory, exactly one)

**The Vermilion Index Ledger** — *Every section opens with a hairline-ruled double-bar header (`1px` graphite top rule, `1.5px` vermilion bottom rule) pairing a tabular vermilion index numeral (`01`–`06`) with a sentence-case informative title and a right-aligned monospace anchor tag (such as `7 stages` or `BUFFERS`), owned by high-speed exam lookup where the eye must jump straight to a numbered rule.*

**Sustained in:**
- `template.css` (`h2`, `.sec-num`, `.sec-meta`, `.fig-num`, `.sheet-bluf`)
- `sample.html` (sections `01`–`06` and `Figure 1.`)
- `style-guide.html` (sections `01`–`06` and `Figure 1.` anatomy specimen)

---

## 3. Voice & writing rules (`antislop-docs` A.3, A.4, A.6)

- **Sentence case everywhere:** Document titles, `h2`/`h3` headings, table headers (`thead th`), badges (`.doc-badge`), and buttons use sentence case. `text-transform: uppercase` is disabled globally.
- **Sparse, deliberate bold:** Bold marks only a lead rule name or a critical numeric threshold on first mention. Never bold-bomb full clauses or every list item lead-in.
- **Prose vs. scannable reference:** Short crisp prose explains mechanisms and trade-offs. Tables, formula strips, and parallel verb-led checklists handle lookup data. Never chain one-line bullets into a chopped paragraph.
- **Parallel lists:** Every item inside a checklist or list shares the same grammatical form (for example, all imperative verbs: `Confirm...`, `Strip...`, `Compare...`, `Check...`, `Test...`, `Drop...`).
- **Banned connectors & cliches:** `Furthermore`, `Moreover`, `Additionally`, `It is important to note`, `In today's world`, `Delve`, `Leverage`, `Robust`, `Seamless`, `Elevate`, `Various benefits`, `Several advantages`.
- **Punctuation & symbols:** No em-dash overuse (prefer periods, colons, or parentheses). Zero emojis, zero clipart, zero decorative unicode bullets. Consistent straight/curly quotes and `×` only for math/multipliers.
- **Concrete, cited data:** Use real specification defaults (for example, PostgreSQL 16 `8 KB` pages, default fillfactors `90%`/`75%`, `pages_per_range = 128`, `seq_page_cost = 1.0`, `random_page_cost = 4.0`). Cite sources inline with `.source-tag` and in every figure caption. Never invent fake round numbers or placeholder names.
- **Varied sentence rhythm:** Mix short directive sentences with slightly longer explanatory clauses.

---

## 4. Color tokens & verified WCAG 2.1 contrast

Every text/background pair meets **WCAG AA (>= 4.5:1)**; most exceed **AAA (>= 7.0:1)**. Decorative hairlines (`--border`) are strictly separated from interactive control strokes (`--border-strong`).

| Token | Hex | Role | Contrast ratio check |
|---|---|---|---|
| `--bg` | `#FFFFFF` | Page canvas (screen & print) | Base surface |
| `--surface` | `#FFFFFF` | Primary container & callout ground | Base surface |
| `--surface-tonal` | `#F4F4F5` | Table headers, code blocks, tip/summary callouts | `1.10:1` tint shift from `#FFFFFF` |
| `--primary` | `#C2410C` | Vermilion index numeral, ledger bottom rule, focus ring | **5.18:1** on `#FFFFFF` (AA) · **4.71:1** on `#F4F4F5` (AA) · **4.70:1** on `#FFF1EC` (AA) |
| `--primary-strong` | `#9A3412` | Deep vermilion links, keywords, hover text, labels | **7.31:1** on `#FFFFFF` (AAA) · **6.65:1** on `#F4F4F5` (AA) · **6.63:1** on `#FFF1EC` (AA) |
| `--primary-soft` | `#FFF1EC` | Formula strips, highlights (`<mark>`), hot pipeline steps | **16.07:1** with `--text` (AAA) |
| `--primary-muted` | `#7C2D12` | Hue-tinted secondary text on `--primary-soft` | **8.50:1** on `#FFF1EC` (AAA) |
| `--secondary` | `#3F3F46` | Slate `h3` headings, citations, blockquotes, SQL functions | **10.44:1** on `#FFFFFF` (AAA) · **9.50:1** on `#F4F4F5` (AAA) |
| `--secondary-soft` | `#F4F4F5` | Tip callout & neutral chip wash | **16.12:1** with `--text` (AAA) |
| `--accent` | `#991B1B` | Critical warning/pitfall ink, error borders, bad SQL tokens | **8.31:1** on `#FFFFFF` (AAA) · **7.60:1** on `#FEF2F2` (AAA) · **7.56:1** on `#F4F4F5` (AAA) |
| `--accent-soft` | `#FEF2F2` | Warning callouts, error state wash, fail chips | **16.20:1** with `--text` (AAA) |
| `--accent-muted` | `#7F1D1D` | Hue-tinted inline code / secondary text on `--accent-soft` | **9.16:1** on `#FEF2F2` (AAA) |
| `--pass` | `#115E59` | Pass / optimal scan chips & good SQL tokens | **7.27:1** on `#F0FDFA` (AAA) · **6.90:1** on `#F4F4F5` (AA) |
| `--pass-soft` | `#F0FDFA` | Pass chip background | **7.27:1** with `--pass` (AAA) |
| `--text` | `#18181B` | Primary graphite body & heading ink | **17.72:1** on `#FFFFFF` (AAA) · **16.12:1** on `#F4F4F5` (AAA) |
| `--text-muted` | `#52525B` | Metadata, captions, source tags, comments | **7.73:1** on `#FFFFFF` (AAA) · **7.03:1** on `#F4F4F5` (AAA) |
| `--border` | `#D4D4D8` | Decorative hairlines, internal table rows, column rule | `1.48:1` on `#FFFFFF` *(non-essential dividers only)* |
| `--border-strong` | `#71717A` | Interactive control borders, callout frames, checkboxes | **4.83:1** on `#FFFFFF` (AA UI >= 3:1) |
| `--ink-rule` | `#18181B` | Header top/bottom ledger rules, `thead` underline | **17.72:1** on `#FFFFFF` |

> **Hue-tinted secondary rule:** On `--primary-soft` (`#FFF1EC`), secondary annotations use `--primary-muted` (`#7C2D12`). On `--accent-soft` (`#FEF2F2`), nested inline code uses `--accent-muted` (`#7F1D1D`). Neutral gray is never placed on tinted surfaces.

---

## 5. Typography & font pairing

| Role | LTR family | RTL family | Size / weight | Line height / tracking |
|---|---|---|---|---|
| Display / title (`.doc-title`) | `Space Grotesk` | `Vazirmatn` | `clamp(1.35rem, 2.2vw, 1.75rem)` / `700` | `1.18` / `-0.025em` (LTR), `1.3` / `0` (RTL) |
| Document heading (`h1`) | `Space Grotesk` | `Vazirmatn` | `1.35rem` / `700` | `1.25` / `-0.02em` |
| Section heading (`h2`) | `Space Grotesk` | `Vazirmatn` | `1.0625rem` (`17px`) / `700` | `1.25` / `-0.015em` |
| Index numeral (`.sec-num`) | `Space Grotesk` | `Vazirmatn` | `0.94em` / `700` (`tabular-nums`) | `1.25` / `0.02em` |
| Subheading (`h3`) | `Space Grotesk` | `Vazirmatn` | `0.875rem` (`14px`) / `700` | `1.25` / `0.005em` |
| Body copy (`p`, `li`) | `IBM Plex Sans` | `Vazirmatn` | `0.875rem` / `14px` screen (`9.5px` print) / `400` | `1.45` (LTR) / `1.62` (RTL) |
| Table header (`thead th`) | `Space Grotesk` | `Vazirmatn` | `0.78rem` / `12.5px` / `600` | `1.35` / `0` (sentence case) |
| Table body (`td`) | `IBM Plex Sans` | `Vazirmatn` | `0.8125rem` / `13px` (`tabular-nums`) / `400` | `1.38` |
| Code / SQL / formulas (`pre`, `code`) | `JetBrains Mono` | `JetBrains Mono` | `12px` block (`7pt` print), `0.86em` inline / `400–600` | `1.5` (`direction: ltr`) |
| Captions, meta & source tags | `IBM Plex Sans` / `JetBrains Mono` | `Vazirmatn` / `JetBrains Mono` | `0.72rem–0.78rem` (`rem`-locked) / `400–600` | `1.35` (`tabular-nums`) |

**Fallback stacks:** System sans (`system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif`), Arabic/Persian sans (`'Noto Sans Arabic', Tahoma, sans-serif`), and system mono (`'Vazir Code', ui-monospace, SFMono-Regular, Menlo, monospace`).

**Browser surface theming:** `::selection` uses `#FFF1EC` / `#9A3412`; `caret-color` uses `#C2410C`; scrollbars use `#71717A` thumb on `#F4F4F5` track; links use `text-underline-offset: 3px`.

---

## 6. Spacing, radii, strokes & elevation

### Spacing scale (`4px` Swiss micro-grid)
| Token | Value | Primary usage |
|---|---|---|
| `--space-1` | `0.25rem` (`4px`) | Tight heading-to-content gaps, inline badges |
| `--space-2` | `0.5rem` (`8px`) | Callout margins, table margins, control padding |
| `--space-3` | `0.75rem` (`12px`) | Mobile shell padding, header vertical rhythm |
| `--space-4` | `1rem` (`16px`) | Section bottom separation, grid row gap |
| `--space-5` | `1.25rem` (`20px`) | Desktop shell inline/top padding |
| `--space-6` | `1.5rem` (`24px`) | Explicit `.doc-grid` column gap, page-break spacing |
| `--space-8` | `2rem` (`32px`) | Bottom canvas breathing room |

### Radii & strokes
- `--radius-none: 0px` (`h2`, `pre`, `blockquote`, `.sheet-bluf`, `.callout-summary`, `.sheet-fig`)
- `--radius-sm: 2px` (callouts, `.doc-badge`, `.doc-control`, `code`, `mark`, `.source-tag`, `.answer-box`, checkboxes)
- `--radius-md: 4px`, `--radius-lg: 6px`, `--radius-pill: 9999px` (reserved; avoid overuse)
- **Elevation:** Flat hairline architecture (`--shadow-none: none`). Zero drop shadows. Focus rings use `outline: 2px solid var(--primary); outline-offset: 2px;`.
- **Stroke tokens:** `--stroke-hairline: 1px`, `--stroke-rule: 1.5px`, `--stroke-ledger: 2px`.

---

## 7. Components, figures & data

| Component / class | Structure & visual semantics |
|---|---|
| `.doc-shell` | Centered container (`max-width: 1120px`, `padding: 1.25rem 1.25rem 2rem`, full-bleed in print). |
| `.doc-header` | White ground, `2px` top / `1px` bottom `#18181B` ledger rules. Flex row with `.doc-title`, `.doc-subtitle`, `.doc-meta`, `.doc-badge` (sentence case), and `.doc-control`. |
| `.sheet-bluf` | Top takeaway strip immediately below `.doc-header`. Neutral `#F4F4F5` ground, `1px` top/bottom `#18181B` rules, inline `.bluf-label` in `#9A3412`. |
| `.doc-body` | Balanced 2-column layout (`column-count: 2`, `column-gap: 26px`, `column-rule: 1px solid #D4D4D8`). Collapses to 1 column at `<= 680px`. |
| `.span-all` | Spans both columns inside `.doc-body` (used for the `01` pipeline strip). |
| `.sheet-section` | Logical wrapper (`break-inside: avoid`) keeping `h2` attached to its content across column and page breaks. |
| `h2` + `.sec-num` + `.sec-meta` | **Signature Element (Vermilion Index Ledger).** `1px` graphite top rule, `1.5px` vermilion bottom rule, tabular vermilion numeral, sentence-case informative title, right-aligned mono cue. |
| `.exec-strip` | 7-step horizontal CSS Grid pipeline (`4-col` <= `820px`, `2-col` <= `680px`, `7-col` in print). `.exec-step--hot` tints high-leverage stages in `#FFF1EC`. |
| `.sheet-fig` + `figcaption` | Numbered editorial figure frame with `1px` hairline top/bottom rules, responsive inline SVG (`max-width: 100%`), `.fig-num` in vermilion, assertive takeaway caption, and `.fig-source` citation. |
| `table` / `.table-wrap` | Horizontal-rule ledger table (zero cell box borders): `#F4F4F5` header with `1.5px solid #18181B` bottom rule, sentence-case `th`, `.cell-num` right-aligned tabular mono numerals. Wrap in `.table-wrap` for safe horizontal scroll at `375px`. |
| `.callout-*` | Uniform perimeter frame (`2px` radius) + semantic tint + leading inline SVG icon (`note`, `tip`, `warning`, `example`, `formula`, `summary`). Zero thick left-stripe bars. |
| `.formula-strip` | Standalone horizontal formula bar (`#FFF1EC` fill, `1px` top/bottom `#C2410C` rules). |
| `.status-chip` | Monospace micro-tag with `1px solid currentColor` border (`--pass`, `--warn`, `--fail`, `--neutral`). |
| `pre` / `.code-label` | `#F4F4F5` code block with `1.5px solid #18181B` top rule, LTR direction preserved inside RTL prose. |
| `.kv-list` | 2-column hairline key-value grid collapsing to stacked rows at `<= 680px`. |
| `ul.task-list` | Hairline-separated checklist with native `15px` checkboxes (`accent-color: #C2410C`). |
| `.answer-box` | Ruled scratch area (`-sm`: `48px`, default: `96px`, `-lg`: `168px`) with `1.5px dashed #71717A` frame. |
| `.doc-footer` | Discreet closing ledger bar with `1px solid #18181B` top rule. |

---

## 8. RTL / LTR & print rules

- **Logical BiDi:** Uses CSS logical properties (`margin-inline`, `padding-inline`, `border-inline-start`, `border-block`, `text-align: start`). `<html dir="rtl" lang="fa">` activates `Vazirmatn`, raises `--leading-body` from `1.45` to `1.62`, and mirrors columns and pipeline order automatically.
- **BiDi isolation:** Technical tokens (`pre`, `code`, `.formula-expr`, `.source-tag`, `.bidi-ltr`) enforce `unicode-bidi: isolate; direction: ltr;`.
- **Print (`@media print`):** `@page { size: A4 portrait; margin: 10mm; }` with subtle bottom-right page counter (`counter(page) " / " counter(pages)`). Forces `#FFFFFF` canvas, `9.5px` body copy (`1.35` leading), `7.2pt` tables/chips/meta, `7pt` wrapped code blocks, 2-column layout (`12px` gap), hides `.no-print`, and prevents mid-block splits.

---

## 9. Anti-patterns (banned)

- Intro paragraph that restates the prompt or task.
- Closing "In conclusion" / "Summary" paragraph that recaps earlier points.
- Bold-bombing clauses or bold-lead-in bullet chains replacing a table or prose.
- AI connector cliches (`Furthermore`, `Moreover`, `Additionally`, `It is important to note`, `Delve`, `Leverage`, `Robust`, `Seamless`, `Elevate`).
- Title Case or ALL CAPS in headers, table headers, or badges.
- Box-bordered table cells or dark inverse table headers competing with section rules.
- Thick single-side stripe bars on rounded callout boxes.
- Emojis, clipart, or decorative unicode bullets.
- Fake round numbers, uncited claims, or placeholder names (`Acme`, `John Doe`).
- `!important` overrides anywhere in CSS.

---

## 10. Pre-flight checklist (`antislop-docs` Part C)

- [x] **BLUF:** Core takeaway sits in `.sheet-bluf` right below `.doc-header`, not at the end.
- [x] No intro restating the prompt; no conclusion-summary recapping earlier sections.
- [x] Titles inform and use sentence case (headers, `thead th`, badges, controls).
- [x] Prose by default for explanations; tables and parallel verb-led lists where reference density demands it.
- [x] No bold-bombing; bold reserved for sparse signposting.
- [x] Zero AI connector cliches or vague filler without data.
- [x] Varied sentence rhythm and crisp technical voice.
- [x] Real editorial pairing (`Space Grotesk` + `IBM Plex Sans` + `JetBrains Mono` + `Vazirmatn`), zero Calibri/Times defaults.
- [x] Consistent hierarchy, hairline ledger rules, horizontal-rule tables with right-aligned mono `.cell-num`.
- [x] Figures numbered (`Figure 1.`) with assertive caption, cited source, and inline SVG using exact palette tokens.
- [x] **Single Signature Element sustained:** Vermilion Index Ledger declared and applied across `DESIGN.md`, `template.css`, `sample.html`, and `style-guide.html`.
- [x] Zero emojis/clipart; clean `@media print` and zero horizontal overflow at `375px`.

---

## 11. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

Swiss high-density schematic theme (`0px` corners, `1.25px` strokes, vermilion hot-path) in `./template.css`:

- **Colors:** Default `#F4F4F5`/`#71717A`, Primary `#FFF1EC`/`#C2410C` (ink `#7C2D12`), Secondary `#F4F4F5`/`#3F3F46` (ink `#18181B`), Accent `#FEF2F2`/`#991B1B` (ink `#7F1D1D`), Group `#FAFAFA`/`#D4D4D8`, Edge `#3F3F46`.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'IBM Plex Sans', 'IBM Plex Sans Arabic', sans-serif",
    fontSize: '11px',
    background: '#FFFFFF',
    primaryColor: '#FFF1EC',
    primaryBorderColor: '#C2410C',
    primaryTextColor: '#7C2D12',
    secondaryColor: '#F4F4F5',
    secondaryBorderColor: '#3F3F46',
    secondaryTextColor: '#18181B',
    tertiaryColor: '#FEF2F2',
    tertiaryBorderColor: '#991B1B',
    tertiaryTextColor: '#7F1D1D',
    lineColor: '#3F3F46',
    clusterBkg: '#FAFAFA',
    clusterBorder: '#D4D4D8',
    textColor: '#18181B'
  }
});
```

## 12. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `IBM Plex Sans Arabic` (primary compact RTL display, body, tables, labels 400–700) with `Vazirmatn` fallback, RTL leading `1.62`, `letter-spacing: 0` across RTL headings/labels/`[lang="fa"]`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`10mm` margins, Letter-safe), running `@top-left`/`@top-right` headers + `@page :first` suppression, `orphans: 2; widows: 2`, `thead { display: table-header-group; }`, `tr` break protection (outer `table` flows smoothly), `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `28px+` toggle targets, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, and `forced-colors: active`.

---
name: Lumi Margin — Cornell Notes
description: Archival warm-linen 3-zone Cornell note system with a deep-pine indexed margin spine, Fraunces/Source Sans 3/Vazirmatn/JetBrains Mono pairing, and logical RTL/LTR symmetry.
dials:
  formality: 6
  density: 6
  ornament: 2
colors:
  linen-canvas: "#F9F7F2"
  herbarium-white: "#FFFFFF"
  pressed-linen: "#F2EFE6"
  botanical-pine: "#1F4E3D"
  pine-hover: "#163A2D"
  pine-active: "#102B21"
  pine-soft: "#EAF2EE"
  pine-border: "#B7CBC1"
  pine-muted: "#3A5A4D"
  burnt-sienna: "#9A4A2E"
  sienna-active: "#F0DCD3"
  sienna-soft: "#F7ECE7"
  sienna-border: "#DCBFB4"
  sienna-muted: "#6E4030"
  botanical-ochre: "#824513"
  ochre-soft: "#FBF1E4"
  ochre-border: "#DFC6A6"
  ochre-muted: "#6B421D"
  error-rust: "#8C2D2D"
  error-soft: "#F9EBEB"
  error-border: "#C44545"
  charcoal-olive: "#1E2420"
  moss-muted: "#525C55"
  linen-rule: "#D5CFC0"
  linen-stroke-strong: "#8A8270"
  sage-mark: "#DCEAE2"
  code-wash: "#EFECE3"
  disabled-ink: "#5B635D"
  disabled-surface: "#EFECE5"
typography:
  display:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "2.25rem"
    fontWeight: 600
    lineHeight: 1.18
    letterSpacing: "-0.02em"
  heading:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "1.45rem"
    fontWeight: 600
    lineHeight: 1.24
    letterSpacing: "-0.015em"
  cue-heading:
    fontFamily: "Fraunces, Georgia, serif"
    fontSize: "1.125rem"
    fontWeight: 600
    lineHeight: 1.28
    letterSpacing: "-0.01em"
  body-ltr:
    fontFamily: "Source Sans 3, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "0.96875rem"
    fontWeight: 400
    lineHeight: 1.5
  body-rtl:
    fontFamily: "Vazirmatn, Sahel, Noto Sans Arabic, Tahoma, sans-serif"
    fontSize: "0.96875rem"
    fontWeight: 400
    lineHeight: 1.78
  mono:
    fontFamily: "JetBrains Mono, Vazir Code, ui-monospace, monospace"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.5
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
  pill: "9999px"
spacing:
  space-1: "4px"
  space-2: "8px"
  space-3: "12px"
  space-4: "16px"
  space-5: "20px"
  space-6: "24px"
  space-8: "32px"
  space-10: "40px"
  space-12: "48px"
---

# Doc & Design System: Lumi Margin — Cornell Notes

## 0. Dials
FORMALITY: 6 | DENSITY: 6 | ORNAMENT: 2

- **Formality 6:** Clear, direct scholarly prose. No stiff academic padding, no casual chat.
- **Density 6:** High-signal study notes with comfortable margins, one inline figure, and one data table per lecture sheet.
- **Ornament 2:** Flat tonal planes and hairline rules only. Zero drop shadows, gradients, emojis, or decorative icons.

## 1. Format and engine
Deliverable: standalone HTML + CSS printable to A4 PDF | Engine: `./template.css` (zero external CSS dependencies).
Logical layout: 3-zone Cornell sheet (`doc-header` -> `28% / 72%` cue/notes grid -> offset `cornell-summary`).

## 2. Structure (BLUF)
Every document opens with the single most important claim inside `.doc-bluf` directly beneath the title. No windup paragraphs, no prompt-restating intros.

- **Zone 1 (`.doc-header`):** Course/lecture badges, direction toggle, sentence-case informing title, one-sentence BLUF thesis, and tabular metadata.
- **Zone 2 (`.cornell-col-headers` + `.cornell-grid`):** One sentence-case header bar above `28% / 72%` rows. Each cue heading states that section's takeaway in sentence case; notes carry prose paragraphs first, tables/figures with captions and sources, and sparse callouts.
- **Zone 3 (`.cornell-summary`):** Bottom synthesis band states **implications, failure modes, and next study actions**. It never repackages the rows above.

## 3. Signature element (mandatory, exactly one)
**The Deep-Pine Indexed Margin Spine** — a continuous `2px solid #1F4E3D` logical rule dividing the 28% cue margin from the 72% notes sheet, punctuated on each row by a hanging tabular-mono index (`01`, `02`, `03`, `04`) aligned to the cue heading. It comes directly from archival marginalia and Cornell recall indexing, flips automatically between LTR and RTL via logical properties, and folds into a top divider on mobile cards (`<= 680px`).

Sustained in: `template.css` (`.cornell-col-label-cue`, `.cornell-cue`, `.cue-index`), `sample.html` (all rows in both English LTR and Persian RTL views), and `style-guide.html` (live anatomy specimen).

## 4. Voice
- **BLUF first:** Lead with the claim and its quantitative anchor.
- **Prose by default:** Explain mechanisms and arguments in paragraphs. Reserve lists for genuinely parallel, scannable items (3–7 items: recall questions, active-recall checklists). Never chain one-line bullets into a chopped paragraph.
- **Sparse bolding:** Bold only a key term on first introduction or a critical figure. Never bold-bomb bullet lead-ins.
- **Sentence case headings:** Every `h1`, `h2`, `h3`, column label, and callout title uses sentence case and states a point. No Title Case spam, no ALL CAPS.
- **Banned connectors and filler:** `Furthermore`, `Moreover`, `Additionally`, `It is important to note`, `In today's`, `Delve`, `Leverage`, `Robust`, `Seamless`, `Elevate`, `effortlessly`, `utilize`, `various`, `several`, `numerous`.
- **Varied rhythm:** Mix short declarative sentences with longer explanatory ones. Avoid em-dash crutches.
- **Zero emojis or clipart.** Cite concrete edition, section, and page numbers.

## 5. Colors & WCAG 2.1 contrast
All text pairs meet WCAG 2.1 AA (`>= 4.5:1`); primary reading inks meet AAA (`>= 7:1`). Colored washes pair with hue-tinted muted inks (`--pine-muted`, `--sienna-muted`, `--accent-muted`), never cool gray.

| Foreground / Background Pair | Token Pair | Ratio | Level |
|---|---|---|---|
| `#1E2420` on `#F9F7F2` | `--text` / `--bg` | 14.77:1 | AAA |
| `#1E2420` on `#FFFFFF` | `--text` / `--surface` | 15.81:1 | AAA |
| `#1E2420` on `#F2EFE6` | `--text` / `--surface-tonal` | 13.75:1 | AAA |
| `#1E2420` on `#EAF2EE` | `--text` / `--primary-soft` | 13.88:1 | AAA |
| `#1F4E3D` on `#F9F7F2` | `--primary` / `--bg` | 8.85:1 | AAA |
| `#1F4E3D` on `#FFFFFF` | `--primary` / `--surface` | 9.48:1 | AAA |
| `#1F4E3D` on `#F2EFE6` | `--primary` / `--surface-tonal` | 8.24:1 | AAA |
| `#3A5A4D` on `#F2EFE6` | `--pine-muted` / `--surface-tonal` | 6.64:1 | AA |
| `#3A5A4D` on `#EAF2EE` | `--pine-muted` / `--primary-soft` | 6.70:1 | AA |
| `#525C55` on `#F9F7F2` | `--text-muted` / `--bg` | 6.49:1 | AA |
| `#525C55` on `#FFFFFF` | `--text-muted` / `--surface` | 6.95:1 | AA |
| `#9A4A2E` on `#F7ECE7` | `--secondary` / `--secondary-soft` | 5.34:1 | AA |
| `#6E4030` on `#F7ECE7` | `--sienna-muted` / `--secondary-soft` | 7.42:1 | AAA |
| `#824513` on `#FFFFFF` | `--accent` / `--surface` | 7.47:1 | AAA |
| `#8C2D2D` on `#F9EBEB` | `--error` / `--error-soft` | 7.16:1 | AAA |
| `#5B635D` on `#EFECE5` | `--disabled-fg` / `--disabled-bg` | 5.25:1 | AA |
| `#8A8270` on `#F9F7F2` | `--border-strong` / `--bg` | 3.56:1 | UI AA |
| `#C44545` on `#FFFFFF` | `--error-border` / `--surface` | 4.90:1 | UI AA |

## 6. Typography and layout
- **Pairing:** `Fraunces` (optical serif) for display, headings, and cue titles; `Source Sans 3` (humanist sans) for LTR prose; `Vazirmatn` for Persian/Arabic RTL prose with zero tracking compression; `JetBrains Mono` strictly for numeric table data (`.num`), formulas, code, and `.cue-index` numerals.
- **Measure & leading:** `60–68ch` max-width on prose paragraphs, blockquotes, and list items inside the 72% notes pane; leading `1.5` (LTR) and `1.78` (RTL for Vazirmatn ascenders/descenders).
- **Heading hierarchy:** More space above than below (`h2`: 32px / 12px; `h3`: 20px / 8px). Column labels use sentence case (`0.875rem`, weight `600`, zero uppercase transform).
- **Container & breakpoints:** `.doc-shell` max-width `920px`. Collapses cleanly to single-column cards at `<= 680px` and tightens padding/scroll safety down to `375px`.
- **Logical CSS only:** `margin-inline`, `padding-inline`, `border-inline-end`, `text-align: start` / `end`. Wrap equations, code, and English citations inside RTL prose with `.bidi-ltr`.
- **Print (`@media print`):** A4 portrait, `14mm` margin, white `#FFFFFF` background, restores `28% / 72%` grid, removes `.dir-toggle` / `.no-print`, keeps `.cornell-row`, `figure`, `table`, `.callout`, and `.cornell-summary` intact with `break-inside: avoid`.

## 7. Figures and data
- **Tables:** Booktabs horizontal rules only (`1.5px` header/total rules, `1px` row dividers, zero vertical box borders). Every table includes a numbered `<caption>`, right-aligned (`text-align: end`) monospace tabular numbers in `td.num`, and a cited `.table-source` note.
- **Figures:** Inline crisp SVG charts or diagrams colored exclusively with palette tokens inside `<figure class="doc-figure">`, paired with a numbered `<figcaption>` stating the takeaway and citing the source.

## 8. Anti-patterns (BANNED)
- Intro paragraphs that restate the assignment or prompt.
- Conclusion bands that lazily repeat bullet points from the notes grid.
- Title Case or ALL CAPS headers, labels, or cue titles.
- Bold-bombing or bold lead-in bullet lists replacing prose.
- Chopped-paragraph bullets; AI connector cliches; em-dash crutches.
- Box-bordered tables or left-aligned/proportional numbers in data columns.
- Unnumbered figures or tables without assertive captions and cited sources.
- Drop shadows, side-stripe accent bars on rounded boxes, emojis, clipart, or decorative unicode.
- Physical CSS properties (`margin-left`, `border-right`, `padding-right`) for layout.
- Low-contrast neutral grays (`< 4.5:1`) on tinted surfaces.

## 9. Pre-flight checklist
- [ ] BLUF thesis appears in `.doc-bluf` inside the header, not buried at the end.
- [ ] Bottom `.cornell-summary` delivers implications, failure modes, and next actions (not a recap).
- [ ] All headings, column labels, and callout titles use sentence case and inform.
- [ ] Prose is the default; lists are parallel, 3–7 items, and scannable.
- [ ] Sparse bolding; zero AI connector cliches; zero em-dash crutches; zero emojis.
- [ ] Measure stays within `60–68ch` in the 72% notes pane; leading is `1.5` LTR / `1.78` RTL.
- [ ] Tables use horizontal rules only, numbered `<caption>`, mono tabular right-aligned `.num`, and source.
- [ ] Figure 1 is numbered, has an assertive caption, and cites edition/section/page.
- [ ] Signature element (**Deep-Pine Indexed Margin Spine**) appears consistently across all 4 files.
- [ ] Logical CSS flips LTR/RTL cleanly; mobile collapses down to `375px`; `@media print` restores `28% / 72%`.

## 10. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

Archival botanical plate schematic theme (`4px` corners, `1.5px` strokes, pine/sienna/ochre accents) in `./template.css`:

- **Colors:** Default `#F2EFE6`/`#8A8270`, Primary `#EAF2EE`/`#1F4E3D` (ink `#163A2D`), Secondary `#F7ECE7`/`#9A4A2E` (ink `#6E4030`), Accent `#FBF1E4`/`#824513` (ink `#6B421D`), Group `#F9F7F2`/`#D5CFC0`, Edge `#525C55`.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Source Sans 3', 'Vazirmatn', sans-serif",
    fontSize: '12px',
    background: '#FFFFFF',
    primaryColor: '#EAF2EE',
    primaryBorderColor: '#1F4E3D',
    primaryTextColor: '#163A2D',
    secondaryColor: '#F7ECE7',
    secondaryBorderColor: '#9A4A2E',
    secondaryTextColor: '#6E4030',
    tertiaryColor: '#FBF1E4',
    tertiaryBorderColor: '#824513',
    tertiaryTextColor: '#6B421D',
    lineColor: '#525C55',
    clusterBkg: '#F9F7F2',
    clusterBorder: '#D5CFC0',
    textColor: '#1E2420'
  }
});
```

## 11. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `Amiri` (display titles & Cornell cue headings 400–700) + `Vazirmatn` (notes body, tables, labels 400–700), RTL leading `1.82`, `letter-spacing: 0` across RTL headings/labels/`[lang="fa"]`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`14mm`), running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `tr` break protection (outer `table` flows cleanly), `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `32px` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, and `forced-colors: active`.

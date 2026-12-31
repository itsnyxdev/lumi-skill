# Doc & Design Specification: `breeze` — Modern Technical Brief

Standalone specification for Lumi `breeze` (`./template.css`). Zero dependency on shared legacy CSS files. Built as a crisp, digital-first technical brief anchored by a single framed thesis plate, large tabular key figures, one glacier blue accent, and unboxed indented editorial notes.

## 0. Dials

`FORMALITY: 6 | DENSITY: 6 | ORNAMENT: 2`

- **Formality 6:** Crisp engineering clarity. Direct subject-verb-object prose with concrete numbers and zero filler.
- **Density 6:** Tight, scannable brief rhythm that fits comfortably onto 3–4 A4 pages without page-1 gaps or card sprawl.
- **Ornament 2:** One framed element (`.thesis-plate`) plus pure typographic hierarchy and hairlines. Zero rounded card grids, zero drop-shadow clutter, zero decorative callout icons.

## 1. Format, engine & visual direction

- **Deliverable / Engine:** Standalone HTML/CSS technical brief for screen reading and tight A4 portrait printing (`@media print`).
- **Mode:** **Read** — screen-native digital clarity that prints cleanly with zero ink-heavy dark boxes.
- **Palette character (`glacier` — single-blue discipline):** Crisp white paper canvas (`#FFFFFF`), whisper glacier tint (`#F2F7FB`) reserved strictly for the framed `.thesis-plate` and light tonal code blocks, one structural blue (`#035E8C` / ink `#064769`), and a cool slate neutral ramp (`#0F1D2B`, `#334E68`, `#46586B`). Zero teal or ochre callouts to keep the identity unmistakable.

## 2. Structure (BLUF)

1. Flush sans title (`.doc-title`) in sentence case stating the core technical conclusion.
2. Compact hairline metadata bar (`.doc-meta`) with course tag, citation, and direction control.
3. **Signature Element (`.thesis-plate`)** — the sole framed surface on the page, pairing the one-sentence BLUF claim with **three oversized tabular key figures** (`clamp(1.6rem, 3.2vw, 2.2rem)`).
4. Tightly paced sections with informative sentence-case headings and unboxed indented callouts (short label + indented prose).
5. Closing implications band (`.callout-summary`) delivering concrete next actions.

## 3. Signature element (mandatory, exactly one)

**The Framed Thesis Plate with Oversized Tabular Key Figures (`.thesis-plate`).** Every `breeze` brief opens with a single glacier-tinted, crisp-bordered plate (`border-block-start: 3px solid var(--primary)`) containing the one-sentence thesis above three large-scale tabular key metrics (`Fira Code` / `Plus Jakarta Sans`). Because all other callouts are set as unboxed indented text with short labels, the thesis plate stands alone as the page's visual anchor.

- **Sustained in:** `template.css` (`.thesis-plate`, `.thesis-claim`, `.thesis-metrics`, `.thesis-metric-value`), `sample.html` (opening Raft quorum/timing plate), and `style-guide.html` (opening spec plate and live specimen).

## 4. Voice & writing anti-slop

- **BLUF first:** Core claim and bounds appear immediately inside `.thesis-plate`.
- **Informative sentence-case headings:** State the technical invariant; zero Title Case or ALL CAPS.
- **Prose over bullet soup:** Paragraphs carry reasoning; lists appear only for parallel scannable items (3–7 items).
- **Sparse bold, zero AI connectors:** No *Furthermore*, *Moreover*, *Additionally*, *Delve*, *Leverage*, *Robust*, *Seamless*, *Elevate*. Zero emojis or generic SaaS callout icons.

## 5. Color tokens & verified WCAG 2.2 contrast

### Signature palette (`glacier` — single-blue + slate ramp)

| Token | Hex | Role | Contrast reference |
|---|---|---|---|
| `--bg` | `#FFFFFF` | Page canvas (screen & print) | Base canvas |
| `--surface` | `#F4F8FB` | Sole framed `.thesis-plate` ground | Tinted plate |
| `--surface-tonal` | `#EEF3F7` | Light tonal code blocks, formula strips, table headers | Recessed plane |
| `--text` | `#0F1D2B` | Primary ink | **16.95:1** on `#FFFFFF` (AAA) |
| `--text-muted` | `#46586B` | Metadata, captions, figure notes | **7.25:1** on `#FFFFFF` (AAA) |
| `--primary` | `#035E8C` | Sole hue accent: thesis top rule, oversized figures, H2 ink, links | **6.97:1** on `#FFFFFF` (AA+) |
| `--primary-ink` | `#064769` | Deepened glacier ink on tinted surfaces | **8.62:1** on `--primary-soft` (AAA) |
| `--primary-soft` | `#E3F1F8` | Subtle highlight / badge / primary diagram fill | Surface tint |
| `--secondary` | `#334E68` | Cool slate-navy for tip labels & secondary diagram strokes | **8.55:1** on `#FFFFFF` (AAA) |
| `--accent` | `#0F1D2B` | Heavy ink-slate for critical pitfall emphasis (no ochre/teal) | **16.95:1** on `#FFFFFF` (AAA) |
| `--border` | `#D1DCE5` | Hairline dividers and table rules | Decorative divider |
| `--border-strong` | `#9FB3C3` | Plate perimeter and formula borders | Framing rule |
| `--border-control` | `#64788C` | Interactive borders, checkboxes, dashed boxes | **4.52:1** on `#FFFFFF` (AA UI) |

### Shared palettes (`data-palette="sky|matcha|latte|berry|coral"`)

`./template.css` defines `:root[data-palette="..."]` overrides for all five shared Lumi palettes (`sky`, `matcha`, `latte`, editorial mulberry `berry`, and `coral`), preserving Breeze's single-accent + neutral-slate discipline across surfaces, text, callout labels, and `--diag-*` diagram tokens.

## 6. Typography, spacing & layout

| Role | LTR family | RTL family | Fallback |
|---|---|---|---|
| Display, headings, oversized metrics | `Plus Jakarta Sans` (600, 700, 800) | `Vazirmatn` (700, 800) | `system-ui, -apple-system, sans-serif` |
| Body prose | `Public Sans` (400, 500, 600, 700) | `Vazirmatn` (400, 500, 600, 700) | `system-ui, -apple-system, sans-serif` |
| Tables, metadata, UI | `Public Sans` / `Plus Jakarta Sans` | `IBM Plex Sans Arabic` | `system-ui, sans-serif` |
| Code, formulas, numeric cells | `Fira Code` (400, 500, 600) | `Fira Code` (`bidi-ltr`) | `ui-monospace, Menlo, monospace` |

- **Tight vertical rhythm:** `.doc-shell` caps at `740px`; prose caps at `68ch`; `h2` uses `margin-block: 1.75rem 0.5rem`; `p` uses `0 0.7rem`.
- **Unboxed callouts:** `.callout-note`, `.callout-tip`, `.callout-warning`, and `.callout-example` render as indented blocks (`padding-inline-start: 1.15rem`, `border-inline-start: 2px solid`, transparent background, `0px` radius) with a concise typographic label—never `14px` rounded cards.
- **Light tonal code blocks:** `<pre>` uses `--surface-tonal` (`#EEF3F7`) with `1px solid var(--border)` and light-mode syntax tokens so screen and print match seamlessly without heavy black ink blocks.

## 7. Anti-patterns (banned)

- No serif headings (`Newsreader`, `Georgia`, `Times New Roman`) and no `Inter` or `Calibri`.
- No `14px` rounded callout cards competing with `.thesis-plate`.
- No teal or ochre secondary callout tints that dilute the single-blue identity.
- No heavy dark/black code blocks on a light technical brief.
- No generic Lucide/Feather info/bulb/warning-triangle icons inside callouts.
- No `!important` overrides in CSS.

## 8. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

Single-blue + cool slate schematic kit (`6px` radius, `1.5px` stroke) in `./template.css`:

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Public Sans', 'IBM Plex Sans Arabic', 'Vazirmatn', sans-serif",
    fontSize: '12.5px',
    background: '#FFFFFF',
    primaryColor: '#E3F1F8',
    primaryBorderColor: '#035E8C',
    primaryTextColor: '#064769',
    secondaryColor: '#EEF3F7',
    secondaryBorderColor: '#334E68',
    secondaryTextColor: '#1F354A',
    tertiaryColor: '#E3E9F0',
    tertiaryBorderColor: '#0F1D2B',
    tertiaryTextColor: '#0F1D2B',
    lineColor: '#46586B',
    clusterBkg: '#F4F8FB',
    clusterBorder: '#9FB3C3',
    textColor: '#0F1D2B'
  }
});
```

## 9. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `Vazirmatn` (display/body) + `IBM Plex Sans Arabic` (UI, metadata, tables, diagram labels), RTL leading `1.82`, `letter-spacing: 0`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`14mm 16mm`), `9.5pt` body, `17pt` thesis key figures, `@page` running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus`, `32px+` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

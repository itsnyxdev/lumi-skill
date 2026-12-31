# Design System and DOC.md: Lumi `sketch` — Engineering Drawing Pad

Standalone specification for Lumi **`sketch`** (`./template.css`). A tactile technical drafting workbook with a corner engineering title block, `Outfit` + `DM Sans` + `Space Mono` typography, three answer-area modes (`lined`, `5mm grid`, `blank`), unbroken exercise blocks, margin annotations instead of colored cards, mark-based difficulty notation, and a perforated tear-off Answer Key.

## 0. Dials

`FORMALITY: 5 | DENSITY: 5 | ORNAMENT: 2`

- **Formality 5:** Direct studio/lab workbook voice.
- **Density 5:** Generous writing and sketching space with strict `break-inside: avoid` on every `.exercise-block` so no question splits away from its answer area across pages.
- **Ornament 2:** Technical drafting hairlines, corner title block, and mono numbering—zero colored callout boxes, zero traffic-light dots, zero SaaS icons.

## 1. Signature Element (mandatory, exactly one)

**The Engineering Title Block & Ruled Drafting Spec** — an ISO-style corner drawing title block (`.title-block` / `.workbook-meta-strip`) paired with `Space Mono` section/exercise tabs (`§01`, `01`–`03`) and three precision drawing/writing zones (`30px` lined, `5mm` square grid, and open blank drafting frame with corner registration ticks), ending at a perforated tear-off Answer Key.

- **Sustained in:** `.title-block`, `.section-index`, `.ex-num`, `.answer-box`, `.answer-box-grid`, `.answer-box-blank`, `.page-break`, and `.answer-key-item` across `template.css`, `sample.html`, and `style-guide.html`.

## 2. Typography (Technical Sans + Mono Numbering — Zero Serif Overlap)

| Role | LTR family | RTL family | Purpose |
|---|---|---|---|
| Display & headings (`h1`, `h2`, `h3`) | `Outfit` (600, 700) | `Vazirmatn` (700) | Clean geometric engineering sans (replaces `Newsreader`) |
| Body prose & prompts | `DM Sans` (400, 500, 600) | `Vazirmatn` (400, 600) | Crisp workbook legibility |
| Title block, indices, marks, formulas | `Space Mono` (400, 700) | `Space Mono` (`bidi-ltr`) / `IBM Plex Sans Arabic` | Drafting-pad numbering & technical precision |

## 3. Color System & Shared Palettes (WCAG 2.2 AA/AAA)

### Signature palette (`cobalt` — Drafting Vellum & Blueprint Ink)

| Token | Hex | Role | Contrast check |
|---|---|---|---|
| `--bg` | `#F8F7F2` | Warm drafting vellum (`#FFFFFF` print) | Base canvas |
| `--surface` | `#FFFFFF` | Drawing title block, answer pads, figure plates | Raised sheet |
| `--surface-tonal` | `#EEF1F5` | Code blocks, formula strips, table headers | Recessed plane |
| `--primary` | `#1D4ED8` | Blueprint cobalt: margin indices, links, primary button, focus | **6.25:1** on `--bg` (AA+) |
| `--primary-hover` | `#1E3A8A` | Deep blueprint ink | **9.21:1** on `--primary-soft` (AAA) |
| `--secondary` | `#047857` | Checked box state & answer key verification ink | **5.21:1** on `--bg` (AA) |
| `--accent` | `#B91C1C` | Error & critical trap hairline ink | **6.14:1** on `--bg` (AA) |
| `--text` | `#151E2E` | Primary technical ink | **15.57:1** on `--bg` (AAA) |
| `--text-muted` | `#465468` | Captions, annotations, metadata | **7.18:1** on `--bg` (AAA) |
| `--border-ui` | `#6B7A8C` | Checkboxes, dashed pads, title block rules | **4.09:1** on `--bg` (AA UI) |

### Shared palettes (`data-palette="sky|matcha|latte|berry|coral"`)

`./template.css` defines `:root[data-palette="..."]` overrides for all 5 shared Lumi palettes, re-tokenizing surfaces, blueprint inks, and `--diag-*` schematic variables cohesively.

## 4. Answer-Area Modes & Anti-Patterns

- **Three answer pads:** `.answer-box` (`30px` lined), `.answer-box-grid` (`5mm` square engineering grid for structures/graphs), `.answer-box-blank` (open unruled frame with corner ticks for freehand sketches).
- **Unboxed margin annotations:** `.callout-note`, `.callout-tip`, and `.callout-warning` render as quiet indented annotations with a `Space Mono` margin label—never blue, green, or red filled boxes.
- **Difficulty as marks:** Exercises display mark allocation and mono tier ticks (`[4 pts · I]`, `[6 pts · II]`, `[10 pts · III]`) rather than colored traffic-light dots.
- **No split exercises:** `.exercise-block` enforces `break-inside: avoid` so questions always stay attached to their diagrams and answer pads in print.

## 5. Diagram, Shape & Flowchart Theme (`--diag-*` + Mermaid)

Blueprint drafting schematic theme (`4px` corners, `1.5px` strokes):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'DM Sans', 'IBM Plex Sans Arabic', 'Vazirmatn', sans-serif",
    fontSize: '12px',
    background: '#FFFFFF',
    primaryColor: '#EBF2FE',
    primaryBorderColor: '#1D4ED8',
    primaryTextColor: '#1E3A8A',
    secondaryColor: '#E8F8F1',
    secondaryBorderColor: '#047857',
    secondaryTextColor: '#065F46',
    tertiaryColor: '#FDEEEE',
    tertiaryBorderColor: '#B91C1C',
    tertiaryTextColor: '#7F1D1D',
    lineColor: '#465468',
    clusterBkg: '#F8F7F2',
    clusterBorder: '#94A3B8',
    textColor: '#151E2E'
  }
});
```

## 6. Persian Typography, Dual-Engine PDF & WCAG 2.2 AA

- **Persian pairing:** `Vazirmatn` (headings/body) + `IBM Plex Sans Arabic` (title block, exercise labels, tables), RTL leading `1.85`, `letter-spacing: 0`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`14mm 15mm`), unbroken `.exercise-block`, hard `break-before: page` on `.page-break` before Answer Key, running headers + `@page :first` suppression, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus`, `32px+` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

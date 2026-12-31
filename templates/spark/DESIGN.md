# Lumi `spark` — Transit-Timetable Reference Specification

**Identity:** High-density 2-column Swiss transit-timetable exam reference  
**Mode:** Operate (rapid lookup under time pressure; prints onto two A4 sides at `>= 8pt`)  
**Stylesheet:** `./template.css` (standalone, zero external dependencies, zero `!important`)

---

## 0. Dials

`FORMALITY: 7 | DENSITY: 9 | ORNAMENT: 1`

- **Formality 7:** Crisp operational precision; zero conversational windup.
- **Density 9:** 2-column A4 grid tuned for two printed sides (front & back of one sheet) at a readable `8.2pt` print body size.
- **Ornament 1:** Zero drop shadows, zero callout icons, zero decorative accent washes. Signal vermilion is reserved strictly for section index tabs and critical limits.

---

## 1. Signature Element (mandatory, exactly one)

**Page-Edge Vermilion Index Tabs (`01`–`06`)** — every numbered section locks its tabular numeral into a solid vermilion edge tab flush with the sheet boundary and paired with a `1.5px` carbon top ledger rule, so readers can flick through a dense two-sided reference sheet and land on the right section in under a second.

- **Sustained in:** `template.css` (`h2`, `.sec-num`, `.edge-tab`, automatic CSS counter fallback for raw Markdown), `sample.html` (sections `01`–`06`), and `style-guide.html`.

---

## 2. Color Tokens & Vermilion Restraint (WCAG 2.2 AA/AAA)

Vermilion (`#C2410C`) is **strictly reserved** for section numbers/edge tabs and critical limits/warnings—never used as a fill behind formulas, execution pipeline steps, or routine status chips.

| Token | Hex | Role | Contrast check |
|---|---|---|---|
| `--bg` / `--surface` | `#FFFFFF` | Stark white timetable canvas | Base |
| `--surface-tonal` | `#F4F4F5` | Formula strips, code blocks, table headers, neutral chips | Surface tint |
| `--text` | `#18181B` | Carbon primary ink | **17.72:1** on `#FFFFFF` (AAA) |
| `--text-muted` | `#52525B` | Metadata, captions, source tags | **7.73:1** on `#FFFFFF` (AAA) |
| `--primary` | `#C2410C` | **Strictly** section tabs, edge numbers, critical limit callouts | **5.18:1** on `#FFFFFF` (AA) · **5.18:1** white-on-vermilion |
| `--primary-strong` | `#9A3412` | Deepened vermilion text on light surfaces | **7.31:1** on `#FFFFFF` (AAA) |
| `--primary-soft` | `#FFF1EC` | Diagram primary node & critical-limit tint only | Surface tint |
| `--secondary` | `#3F3F46` | Slate secondary headers & diagram strokes | **10.44:1** on `#FFFFFF` (AAA) |
| `--accent` | `#991B1B` | Critical error / bad-query highlight | **8.31:1** on `#FFFFFF` (AAA) |
| `--border` | `#D4D4D8` | Hairline internal dividers & column rule | Decorative |
| `--border-strong` | `#71717A` | Interactive strokes & callout borders | **4.83:1** on `#FFFFFF` (AA UI) |

### Shared Palettes (`data-palette="sky|matcha|latte|berry|coral"`)

`./template.css` defines `:root[data-palette="..."]` overrides for all 5 shared Lumi palettes while preserving Spark's strict restraint (accent reserved for index tabs & critical limits).

---

## 3. Typography (Replaces Space Grotesk; Condensed Sans for Tables)

| Role | LTR family | RTL family | Purpose |
|---|---|---|---|
| Display, section headers, index tabs | `Barlow Condensed` (600, 700) | `IBM Plex Sans Arabic` (600, 700) | Transit-timetable authority without Space Grotesk cliché |
| Tables & narrow data cells | `Barlow Condensed` (500, 600) | `IBM Plex Sans Arabic` (400, 600) | Prevents operators and code from wrapping inside narrow 2-col tables |
| Body copy | `Barlow` (400, 500, 600) | `IBM Plex Sans Arabic` / `Vazirmatn` | Crisp high-density legibility (`14px` screen, **`8.2pt` print**) |
| Code / SQL / formulas | `JetBrains Mono` (400, 500, 600) | `JetBrains Mono` (`bidi-ltr`) | Tabular alignment & BiDi isolation |

---

## 4. Anti-Patterns (BANNED)

- No `Space Grotesk`, `Inter`, or `Calibri`.
- No vermilion washes behind formula blocks, routine pipeline steps, or non-critical status chips.
- No print body size under `8pt` and no uncontrolled 3-page spillover on a 2-sided cheatsheet.
- No decorative Lucide/Feather icons inside callouts; no `!important` rules.

---

## 5. Diagram, Shape & Flowchart Theme (`--diag-*` + Mermaid)

Swiss transit schematic theme (`0px` corners, `1.25px` strokes, carbon default + vermilion critical path):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Barlow Condensed', 'IBM Plex Sans Arabic', sans-serif",
    fontSize: '11.5px',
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

## 6. Persian Typography, Dual-Engine PDF & WCAG 2.2 AA

- **Persian pairing:** `IBM Plex Sans Arabic` (primary compact RTL display, tables, body) + `Vazirmatn` fallback, RTL leading `1.58`, `letter-spacing: 0`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`8mm 9mm`), **`8.2pt`** print body (`>= 8pt`), 2-column balanced flow fitting 2 printed sides, running headers + `@page :first` suppression, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus`, `28px+` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

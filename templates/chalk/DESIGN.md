# Doc & Design System: Lumi `chalk` — Bold Photocopy Sheet

`chalk` is a locked-monochrome, zero-fill print study sheet engineered for laser printers, photocopiers, and toner-save draft output. Every surface stays pure white (`#FFFFFF`). Visual hierarchy comes from **heavy black sans weight** (`Work Sans 800/900`) and **exaggerated copier-proof stroke styles**—never background shading, never competing boxes around inline variables or code.

## 0. Editorial dials

`FORMALITY: 7 | DENSITY: 6 | ORNAMENT: 1`

## 1. Format, palette lock & signature element

- **Palette lock:** Always resolves to zero-fill `graphite` (`#FFFFFF` paper + `#000000` / `#1A1A1A` / `#4A4A4A` / `#666666` ink ramp), even if another `data-palette` attribute is supplied.
- **Signature Element — The Toner-Free Stroke Key Bar (`.stroke-key`):** A compact single-row legend directly under the masthead pairing zero-fill stroke swatches with six exaggerated, copier-proof border styles:
  1. **Definition (`.callout-note`):** `5px solid #000000` inline-start bar
  2. **Law / Formula (`.callout-formula`):** `6px double #000000` full frame
  3. **Pitfall (`.callout-warning`):** `2.5px dashed #000000` full frame
  4. **Heuristic (`.callout-tip`):** `3px dotted #000000` full frame
  5. **Worked case (`.callout-example`):** `1.5px solid #1A1A1A` L-bracket (inline-start + bottom)
  6. **Next action (`.callout-summary`):** `3px solid #000000` top & bottom rules

## 2. Typography (Heavy Black Sans Weight + Crisp Print Prose)

Without color, **weight is the strongest typographic lever**:

| Role | LTR family | RTL family | Weight |
|---|---|---|---|
| Document title & headings (`h1`–`h3`, `.callout-title`) | `Work Sans` | `Vazirmatn` | `800`–`900` (heavy black) |
| Body prose (`p`, `li`) | `Literata` | `Noto Naskh Arabic` | `400` (`1.5` LTR / `1.85` RTL) |
| Tables, labels, metadata | `Work Sans` | `Vazirmatn` | `500`–`700` |
| Equations, inline variables, line-numbered code | `Source Code Pro` | `Source Code Pro` (`bidi-ltr`) | `500`–`600` |

## 3. Unboxed Inline & Code Discipline

- **Inline `code` and `.source-tag` carry ZERO borders:** tiny gray boxes around inline variables and citations compete with the stroke grammar. Inline variables distinguish themselves via bold `Source Code Pro`; citations use clean muted `Work Sans`.
- **Code blocks (`pre`) are UNBOXED with line numbers:** removing the rectangular border from `pre` guarantees that any framed rectangle on the sheet unambiguously signals a semantic callout (law, pitfall, or heuristic).

## 4. Anti-patterns (BANNED)

- Never add background tints or gray fills (every surface stays `#FFFFFF`).
- Never draw boxes around inline `code`, `.source-tag`, or `pre` code blocks.
- Never use thin `1px` dashed/dotted borders that collapse into muddy gray on photocopiers.
- Never use `Inter`, `Calibri`, serif headings, emojis, or `!important`.

## 5. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

Zero-fill monochrome stroke grammar (`0px` corners, strictly `#FFFFFF` fills):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Work Sans', 'Vazirmatn', sans-serif",
    fontSize: '12px',
    background: '#FFFFFF',
    primaryColor: '#FFFFFF',
    primaryBorderColor: '#000000',
    primaryTextColor: '#000000',
    secondaryColor: '#FFFFFF',
    secondaryBorderColor: '#4A4A4A',
    secondaryTextColor: '#1A1A1A',
    tertiaryColor: '#FFFFFF',
    tertiaryBorderColor: '#000000',
    tertiaryTextColor: '#000000',
    lineColor: '#1A1A1A',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#666666',
    textColor: '#1A1A1A'
  }
});
```

## 6. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian pairing:** `Vazirmatn` (heavy 800/900 headings & UI) + `Noto Naskh Arabic` (body prose), RTL leading `1.85`, `letter-spacing: 0`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`16mm 18mm`), zero-fill `#FFFFFF` print, running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus`, `32px+` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

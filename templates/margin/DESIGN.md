# Doc & Design System: Lumi `margin` — Active-Recall Sheet (Cornell Notes)

Standalone specification for Lumi **`margin`** (`./template.css`). A functional 3-zone Cornell active-recall study sheet set in humanist sans (`Source Sans 3`) on pure white paper (`#FFFFFF`) with **one solid deep-pine cue band**, a physical **fold line** for self-testing, an optional **blank-cue class mode**, plain scannable cues (zero keyword pills or icon callouts), natural multi-page row flow, and full bilingual EN/FA logical mirroring.

## 0. Dials

`FORMALITY: 6 | DENSITY: 6 | ORNAMENT: 1`

## 1. Signature Element (mandatory, exactly one)

**The Solid Pine Cue Band & Self-Test Fold Line** — a single continuous deep-pine (`#1F4E3D`) 28% cue column set against pure `#FFFFFF` white notes, paired with tabular row indices (`01`–`04`) and a dashed **fold line** down the spine (`Fold along line to test recall`) so students can fold the printed sheet to hide the notes and quiz themselves directly from the cues. Toggling `.is-blank-cues` converts the band into a white lined write-in cue column for live lecture note-taking.

- **Sustained in:** `.cornell-cue`, `.cornell-fold-bar`, `.cue-index`, `.is-blank-cues` across `template.css`, `sample.html`, and `style-guide.html`.

## 2. Typography (Humanist Sans on White — Eliminates Fraunces-on-Cream Cliché)

| Role | LTR family | RTL family | Purpose |
|---|---|---|---|
| Display, headings, cues, body | `Source Sans 3` (400, 600, 700) | `Amiri` (display/cues) + `Vazirmatn` (notes/UI) | Clean humanist clarity without serif-on-cream AI tells |
| Row numbers, formulas, numeric cells | `Inconsolata` (500, 700) | `Inconsolata` (`bidi-ltr`) | Tabular alignment |

## 3. Colors & Shared Palettes (WCAG 2.2 AA/AAA)

| Token | Hex | Role | Contrast check |
|---|---|---|---|
| `--bg` / `--surface` | `#FFFFFF` | Pure white paper & notes sheet | Base |
| `--surface-tonal` | `#F3F6F4` | Subtle neutral wash for tables/code/summary | Surface tint |
| `--primary` | `#1F4E3D` | **Solid pine cue band** & spine | **9.48:1** vs `#FFFFFF` (AAA) |
| `--cue-text` | `#FFFFFF` | Cue headings & questions on solid pine band | **9.48:1** on `#1F4E3D` (AAA) |
| `--cue-muted` | `#CFE3D8` | Tabular row index (`01`–`04`) on solid pine band | **6.82:1** on `#1F4E3D` (AA+) |
| `--text` | `#1B221E` | Notes body ink | **16.05:1** on `#FFFFFF` (AAA) |
| `--text-muted` | `#4E5A53` | Metadata, captions, fold guide | **7.02:1** on `#FFFFFF` (AAA) |
| `--border-strong` | `#728078` | Fold line, interactive controls | **4.02:1** on `#FFFFFF` (AA UI) |

### Shared Palettes (`data-palette="sky|matcha|latte|berry|coral"`)

`./template.css` defines `:root[data-palette="..."]` overrides for all 5 shared Lumi palettes; every palette maintains `>= 5.6:1` AA+ contrast for `#FFFFFF` cue text on the solid cue band.

## 4. Print & Pagination Discipline

- **Long rows break cleanly across pages:** `.cornell-row` deliberately omits `break-inside: avoid` so long lecture sections flow across A4 pages without leaving giant empty white gaps.
- **Proper print title size:** `.doc-title` prints at `18pt` (`line-height: 1.2`) with `string-set: doc-title content()`.
- **Functional fold line & blank-cue print:** The dashed fold line prints visibly along the 28%/72% seam; `.is-blank-cues` prints white ruled cue cells so students can fill in cues by hand in class.

## 5. Anti-Patterns (BANNED)

- No `Fraunces` on cream/linen background.
- No keyword pill clusters (`.cue-keywords` / `.cue-term`) cluttering the cue column.
- No icon callout boxes inside notes—notes callouts use clean indented text with short labels.
- No `break-inside: avoid` on `.cornell-row` (prevents page-break voids).
- No `!important` overrides in CSS.

## 6. Diagram, Shape & Flowchart Theme (`--diag-*` + Mermaid)

Clean botanical-pine schematic on pure white (`3px` corners, `1.5px` strokes):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'Source Sans 3', 'Vazirmatn', sans-serif",
    fontSize: '12px',
    background: '#FFFFFF',
    primaryColor: '#E9F2EC',
    primaryBorderColor: '#1F4E3D',
    primaryTextColor: '#163A2D',
    secondaryColor: '#F3F6F4',
    secondaryBorderColor: '#4E5A53',
    secondaryTextColor: '#1B221E',
    tertiaryColor: '#F7ECE6',
    tertiaryBorderColor: '#9A4A2E',
    tertiaryTextColor: '#6E3520',
    lineColor: '#4E5A53',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#CBD4CE',
    textColor: '#1B221E'
  }
});
```

## 7. Persian Typography, Dual-Engine PDF & WCAG 2.2 AA

- **Persian pairing:** `Amiri` (display titles & cue headings) + `Vazirmatn` (notes prose, tables, UI), RTL leading `1.82`, `letter-spacing: 0`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`14mm`), `18pt` print title, natural multi-page `.cornell-row` pagination, running headers + `@page :first` suppression, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus`, `32px+` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

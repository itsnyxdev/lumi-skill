# `margin` — Botanical Stationery Notebook (Design System)

**Archetype:** Active-recall Cornell study sheet and lecture-note booklet (*برگهٔ یادگیری فعال و یادداشت‌برداری کرنل*).
**Design direction:** Option 1 — *Botanical Stationery Notebook* (`FORMALITY: 4 | DENSITY: 6 | ORNAMENT: 1`).
**Primary direction:** Persian (RTL) first, with full logical mirroring (`inline-start` / `inline-end`) for English (LTR), Arabic, and bilingual STEM study notes. Single shared stylesheet (`template.css`) — never forked.

---

## 1. Visual & Pedagogical Identity

`margin` is built for the two-phase active-recall study loop:
1. **Capture & comprehension:** Structured lecture notes in the `126mm` (`70.8%`) Notes column paired with non-spoiling topic anchors and targeted recall questions in the `52mm` (`29.2%`) Cue column—or **Blank-Cue Class Mode** (`.is-blank-cues`) with `7.5mm` ruled handwriting lines for live note-taking.
2. **Fold-to-test & spaced review:** Folding an A4 sheet along the vertical dashed seam at **`70.0mm`** (exact 1/3 A4 from the binding edge) hides the notes cleanly while keeping cues readable and writable in pencil.

**Core visual discipline:**
- **Writable, photocopy-safe cue margin:** Pure `#FFFFFF` notes paper paired with a whisper-light sage cue margin (`--cue-bg: #F5F8F6`, <4% ink, relative luminance `0.935`), anchored by a `2.5pt solid --primary` (`#1F4E3D`) binding spine and a `1pt dashed --primary` fold line. Drops cleanly to white on B&W classroom photocopiers so students can star, tick, and annotate cues in pencil.
- **Zero SaaS bloat:** No `9999px` pill badges, no icon callout cards, no drop shadows, no `!important`.
- **B&W photocopy proof:** Every component has a distinct geometric silhouette (solid + brackets for `NOTE`, dashed for `TIP`, `▲` + `20mm` overbar for `WARNING`, double rule for `EXAMPLE`, Booktabs horizontal rules for tables, dotted underline under `<mark>`).

---

## 2. CDN-hosted OFL 1.1 typography

The stylesheet [fonts.css](fonts.css) references versioned CDN files for all three families.

| Role | Family | Weight |
|---|---|---|
| RTL display and prose | Arad | 100–900 |
| LTR display and prose | Source Sans 3 | 200–900, upright and italic |
| Code and formulas | Inconsolata | 200–900 |

**RTL & BiDi discipline:**
- `letter-spacing: 0` strictly enforced on `html[dir="rtl"]` and `[dir="rtl"]`.
- `hyphens: none; overflow-wrap: break-word;` in RTL; no synthetic `italic` on Persian prose (weight `600` + `--primary` instead).
- Code (`<pre>`, `<code>`), formulas (`.formula-expr`, `.math-inline`), and `.bidi-ltr` spans isolate LTR (`direction: ltr; unicode-bidi: isolate;`).
- `font-variant-numeric: tabular-nums;` on `.cue-index`, numeric table cells, and session indices.

---

## 3. Print Geometry & Page Specifications (ISO A4 Portrait)

| Parameter | Print (A4 Portrait) | Desktop (`≥ 960px`) | Tablet (`680–959px`) | Phone (`≤ 679px`) |
|---|---|---|---|---|
| **Trim / Shell** | `210mm × 297mm` | `940px` max | Fluid `100%` | Fluid `100%` |
| **Margins / Padding** | `20mm` T · `18mm` inner · `20mm` B · `14mm` outer | `32px` | `20px` | `16px` |
| **Content Width** | `178mm` | `~876px` | `100% − 40px` | `100% − 32px` |
| **Cornell Split** | `52mm` (`29.2%`) / `126mm` (`70.8%`) | `29.2%` / `70.8%` | `30%` / `70%` | Stacked `100%` / `100%` |
| **Physical Fold Line** | **`70.0mm`** from binding edge (`18mm + 52mm`) | Vertical dashed | Vertical dashed | Hidden |
| **Notes Text Measure** | `120mm` (`58–68 ch` at `11pt`) | `~615px` (`62–70 ch`) | Fluid | `40–52 ch` |
| **Body Type / Leading** | `11pt` · `1.80` (RTL) / `1.55` (LTR) | `16px` · `1.80` / `1.58` | `16px` | `15.5px` · `1.78` / `1.55` |
| **Writing Rule Pitch** | `7.5mm` (`21.3pt`) | `28px` | `28px` | `28px` |

- **Pagination discipline:** `.cornell-row`, `<table>`, `.callout-example`, and `.cornell-summary` stay `break-inside: auto` so long topics flow across page boundaries without blank voids. Headings, `.cornell-fold-bar`, `.callout-title`, and `caption` use `break-after: avoid`. Atomic blocks (`.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-formula`, `<figure>`, `.answer-box`, `tr`, `.task-list`) use `break-inside: avoid`. `thead` uses `table-header-group`.
- **Running heads & folios:** `@page` (LTR) and `@page rtl-page` (RTL with `counter(page, persian)`), suppressed on `:first` and `@page cover`. Each document injects localized `@page` running-head strings for Chromium/Playwright compatibility alongside WeasyPrint `string-set`.

---

## 4. Semantic Tokens & WCAG 2.2 Contrast Table

### Default Palette: `linen` (Botanical Pine & Warm Rust on `#FFFFFF`)

| Token | Hex | Role | vs `#FFFFFF` | vs `--cue-bg` (`#F5F8F6`) | WCAG 2.2 |
|---|---|---|---|---|---|
| `--bg` / `--surface` | `#FFFFFF` | Notes paper canvas, figures, controls | Base | — | — |
| `--cue-bg` | `#F5F8F6` | Writable whisper-sage cue margin | Surface | Base | — |
| `--surface-tonal` | `#F3F6F4` | Code, formulas, fold bar, synthesis band | Surface | — | — |
| `--text` | `#1B221E` | Primary prose & cue-question ink | **16.23:1** | **15.18:1** | AAA |
| `--text-muted` | `#4E5A53` | Metadata, captions, running heads, tags | **7.21:1** | **6.75:1** | AAA |
| `--primary` | `#1F4E3D` | Spine, fold line, `.cue-index`, cue `H2`, links | **9.48:1** | **8.87:1** | AAA |
| `--primary-hover` | `#15382B` | Pressed links & primary diagram text | **12.86:1** | **12.03:1** | AAA |
| `--primary-soft` | `#E9F2EC` | Selection & primary diagram node fill | Surface tint | — | — |
| `--secondary` | `#4E5A53` | `TIP` dashed rule & secondary diagram stroke | **7.21:1** | **6.75:1** | AAA |
| `--secondary-ink` | `#38433D` | `TIP` title & secondary diagram text | **10.30:1** | **9.64:1** | AAA |
| `--secondary-soft` | `#F3F6F4` | Secondary diagram node fill | Surface tint | — | — |
| `--accent` | `#9A4A2E` | Strictly `WARNING` / Common Pitfall | **6.19:1** | **5.79:1** | AA+ |
| `--accent-ink` | `#73341E` | Accent diagram text | **9.38:1** | **8.77:1** | AAA |
| `--accent-soft` | `#F7ECE6` | Accent diagram node fill | Surface tint | — | — |
| `--rule-ink` | `#25302A` | Header closure, Booktabs, summary capstone | **13.68:1** | **12.80:1** | AAA |
| `--border` | `#D4DCD7` | Row hairlines, table body rules, writing lines | 1.39:1 | — | Decorative |
| `--border-strong` | `#66756C` | Code frame, checkboxes, UI controls | **4.85:1** | **4.54:1** | AA (≥ 3:1 UI) |
| `--mark-bg` | `#E1EFE6` | `<mark>` fill (`--text` contrast **13.67:1**) | Surface tint | — | AAA text |

All 5 shared Lumi palettes (`:root[data-palette="sky|matcha|latte|berry|coral"]`) keep `--bg: #FFFFFF`, adapt `--cue-bg` to a whisper-light writable tint, and re-tokenize all 23 `--diag-*` tokens with ≥ 4.5:1 text contrast.

---

## 5. Diagram Kit & Mermaid `themeVariables`

`template.css` defines all **23 `--diag-*` tokens** and all **19 `.diag-*` SVG classes**. Optimal paths use solid `--diag-primary-stroke` (`2.25px`) while non-optimal edges use dashed `--diag-edge-muted` (`1.25px`) so diagrams remain legible in 1-bit B&W photocopy.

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

## 6. `export_document.py` Compatibility & Accessibility

- Preserves every hook emitted by `scripts/export_document.py`: `.cornell-intro`, `.cornell-grid`, `.cornell-row`, `.cornell-cue`, `.cornell-notes`, `.cornell-summary`, `.cornell-summary-title`, `.callout-note`, `.callout-tip`, `.callout-warning`, `.callout-example`, `.callout-formula`, `.source-tag`, `.answer-box` (`-sm`/`-lg`), `.task-list`, `.page-break`, and quiet `.doc-badge` fallback.
- WCAG 2.2 AA compliance: `.skip-link`, `#main-content`, `.sr-only`, `aria-live="polite"` (`#dirStatus`), `th[scope="col"|"row"]`, accessible `<svg role="img">` with `<title>` and `<desc>`, plus `prefers-reduced-motion: reduce`, `prefers-contrast: more`, and `forced-colors: active` (zero `!important`).

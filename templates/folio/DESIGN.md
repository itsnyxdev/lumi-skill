# `folio` Design & Document Specification (`DOC.md` + `DESIGN.md`)

Single source of truth for Lumi **`folio`**: a contemporary university press academic textbook format built on crisp white paper with deep oxblood ink, an outer-margin chapter numeral, `8.5pt` ruled marginalia, unshaded theorem/remark press rules, and the **only fully serif LTR typography** in the Lumi suite.

---

## 0. Editorial Dials

`FORMALITY: 8 | DENSITY: 6 | ORNAMENT: 2`

- **FORMALITY 8 (institutional scholarly):** Authoritative, plain, and precise.
- **DENSITY 6 (textbook reading):** `66ch` prose measure paired with a dedicated `216px` / `46mm` outer marginalia lane.
- **ORNAMENT 2 (press rules & typography):** Crisp white paper, oxblood rules, indents, numbering, and Q.E.D. tombstones—zero tinted theorem boxes, zero rounded SaaS cards, zero drop shadows.

---

## 1. Format, Engine & Structure (BLUF)

- **Deliverable & engine:** Print-first A4 HTML/CSS textbook (`template.css` + `@media print`). Zero external template dependencies.
- **White paper canvas:** Pure `#FFFFFF` background lets the oxblood (`#7C2D36`) ink carry all the warmth and separates Folio cleanly from warm-tinted themes.
- **Outer-margin chapter focal point:** `.doc-header` aligns its title column with the `66ch` prose measure and sets a large oxblood `.chapter-num` (`clamp(3.25rem, 6vw, 4.75rem)`) directly in the outer inline-end margin gutter.
- **Unshaded theorems & remarks:** `.callout-note`, `.callout-tip`, `.callout-warning`, and `.callout-example` use `background: transparent` and rely strictly on press rules, indentation, and numbered scholarly titles—never pink or beige tint boxes.

---

## 2. Signature Element (mandatory, exactly one)

**The Ruled Oxblood Marginalia Gutter & Outer Chapter Numeral** — a reserved inline-end outer lane (`216px` desktop, `46mm` A4 print) anchored at the top by an oversized oxblood chapter numeral and populated along the chapter by `8.5pt` marginalia notes beneath a short `28px` oxblood press-mark linked to superscript numerals in the prose.

- **Sustained in:** `.chapter-num`, `.margin-note`, `.margin-note::before`, `.note-ref`, `.note-num` across `template.css`, `sample.html`, `style-guide.html`, RTL mirroring, mobile inline collapse (`<= 860px`), and A4 print.

---

## 3. Visual Direction & Color Tokens (WCAG 2.2 AA/AAA)

### Signature palette (`oxford` — Pure White Paper & Oxblood Ink)

| Token | Hex | Role | Contrast vs `#FFFFFF` |
|---|---|---|---|
| `--bg` | `#FFFFFF` | Pure white book paper canvas | Base |
| `--surface` | `#FFFFFF` | Formula strips, figures, controls, answer pads | Base |
| `--surface-tonal` | `#F6F5F3` | Quiet whisper tint for code listings & capstone only | Surface |
| `--text` | `#1C1917` | Charcoal press ink | **17.49:1** (AAA) |
| `--text-muted` | `#57504A` | Captions, metadata, marginalia | **7.92:1** (AAA) |
| `--primary` | `#7C2D36` | Deep oxblood chapter numeral, titles, rules, note marks, Q.E.D. | **9.19:1** (AAA) |
| `--primary-hover` | `#5E2028` | Pressed oxblood | **12.26:1** (AAA) |
| `--primary-soft` | `#F6ECEB` | Text selection & primary diagram node fill only (never callout fill) | Surface tint |
| `--secondary` | `#8A6232` | Antique brass remark/proof press rules | **5.42:1** (AA) |
| `--secondary-ink` | `#6E4C23` | Deepened brass for remark & proof titles | **7.72:1** (AAA) |
| `--accent` | `#8C3218` | Venetian rust for cautions & errata rules | **8.12:1** (AAA) |
| `--rule-ink` | `#2C2622` | Booktabs top/mid/bottom rules & capstone rules | **14.87:1** (AAA) |
| `--border` | `#DFDBD4` | Hairline row separators | Decorative |
| `--border-strong` | `#7E766C` | Interactive control strokes & framing rules | **4.43:1** (AA UI) |

### Shared palettes (`data-palette="sky|matcha|latte|berry|coral"`)

`./template.css` defines `:root[data-palette="..."]` overrides for all five shared Lumi palettes while preserving Folio's crisp `#FFFFFF` paper canvas and unshaded theorem/remark rule system.

---

## 4. Typography Scale & Font Pairing (Sole Fully-Serif Theme)

- **LTR display & prose (`--font-serif-ltr`):** `'Source Serif 4', 'Iowan Old Style', Georgia, serif`
- **LTR UI, tables, captions, marginalia (`--font-sans-ltr`):** `'IBM Plex Sans', system-ui, -apple-system, sans-serif`
- **RTL display (`--font-rtl-display`):** `'Amiri', 'Noto Naskh Arabic', 'Vazirmatn', Georgia, serif`
- **RTL prose (`--font-rtl-body`):** `'Noto Naskh Arabic', 'Vazirmatn', 'Amiri', serif`
- **RTL UI/tables/marginalia (`--font-rtl-ui`):** `'Vazirmatn', 'Noto Sans Arabic', sans-serif`
- **Math, code & tabular table data (`--font-mono`):** `'IBM Plex Mono', 'Vazir Code', ui-monospace, monospace`

- Marginalia size: **`0.85rem`** on screen and **`8.5pt`** in `@media print` (raised from `7.5pt` so substantive commentary reads comfortably).
- Measure: `--measure: 66ch`, leading `1.50` LTR / `1.92` RTL.

---

## 5. Anti-Patterns (BANNED)

- No cream/beige page background (pure `#FFFFFF` paper lets oxblood carry the warmth).
- No pink, rose, or beige background washes behind `.callout-note`, `.callout-tip`, `.callout-warning`, or `.callout-example`.
- No `Inter`, `Calibri`, or default `Times New Roman`.
- No vertical grid borders on Booktabs tables, no SaaS icons inside callouts, and no `!important` rules.

---

## 6. Diagram, Shape & Flowchart Theme (`--diag-*` + Mermaid)

University press plate schematic theme (`2px` radius, `1.25px` stroke, white canvas):

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'IBM Plex Sans', 'Vazirmatn', sans-serif",
    fontSize: '12.5px',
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

## 7. Persian Typography, Dual-Engine PDF & WCAG 2.2 AA

- **Persian pairing:** `Amiri` (display/headings) + `Noto Naskh Arabic` (long-form prose) + `Vazirmatn` (tables/marginalia/UI), RTL leading `1.92`, `letter-spacing: 0`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`19mm 15mm 21mm 17mm`), `string(doc-title)` running header + `@page :first` suppression, `8.5pt` printed marginalia in a `46mm` outer gutter, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus`, `32px+` controls, `<th scope="col">`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, `forced-colors: active`.

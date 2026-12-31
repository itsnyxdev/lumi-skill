# `folio` Design & Document Specification (`DOC.md` + `DESIGN.md`)

Single source of truth for the enhanced Lumi **`folio`** template: a university press academic textbook format built for sustained reading, mathematical precision, marginal annotations, and A4 monograph printing. This file folds the `antislop-docs` `DOC.md` specification directly into `DESIGN.md` to keep the four-file template contract (`DESIGN.md`, `template.css`, `sample.html`, `style-guide.html`).

---

## 0. Editorial Dials (`antislop-docs` A.1)

`FORMALITY: 8 | DENSITY: 6 | ORNAMENT: 2`

- **FORMALITY 8 (institutional scholarly):** Authoritative, plain, and precise. Direct subject-verb-object sentences replace stiff windups and filler.
- **DENSITY 6 (textbook reading):** Dense enough for definitions, proofs, figures, and Booktabs data tables while preserving a `66ch` reading measure and open outer margin gutter.
- **ORNAMENT 2 (sober editorial):** Flat press rules, tonal paper washes, and one signature element. Zero shadows, rounded SaaS cards, emojis, or decorative icons.

---

## 1. Format, Engine & Structure (BLUF)

- **Deliverable & engine:** Print-first A4 HTML/CSS textbook and monograph (`template.css` + `@media print`). Zero external template dependencies.
- **BLUF opening:** The first paragraph (`.doc-lead`) states the chapter's central theorem, claim, or design rule immediately. No windup, no prompt-restating intro.
- **Informative sentence-case titles:** Every heading states the section's point in sentence case (for example, `2.4 Smoothness sets coefficient decay while jumps lock an 8.95% overshoot`), never a generic label in Title Case or ALL CAPS.
- **Forward capstone instead of recap:** `.callout-summary` delivers the next step, implication, or follow-up problem rather than repeating earlier paragraphs.

---

## 2. Signature Element (mandatory, exactly one)

**The Ruled Oxblood Marginalia Gutter** — a reserved inline-end outer lane (`216px` desktop, `46mm` A4 print) where every note begins beneath a short `28px` oxblood press-mark anchored to its matching oxblood superscript numeral in the body prose.

- **Why it belongs here:** University press monographs place provenance, historical context, and caveats beside the sentence they annotate so readers never lose their place flipping to endnotes.
- **Sustained in:** `.margin-note` + `.margin-note::before` + `.note-ref` + `.note-num` in `template.css`, desktop and A4 print margins, RTL left-side flip via CSS logical properties, inline tonal gloss collapse on narrow viewports (`<= 860px`), `sample.html` notes 1–3, and `style-guide.html` specimen notes 1–2.

---

## 3. Voice Rules & Anti-Patterns (BANNED)

- **Prose by default:** Arguments, derivations, and explanations run as paragraphs. Lists appear only when items are parallel and scannable (3–7 items with uniform grammar).
- **Sparse bold:** Reserve `<strong>` for rare signposting (figure labels, occasional step markers, first-use defined terms). Never bold-bomb sentences.
- **Banned connectors and clichés:** Never use *Furthermore*, *Moreover*, *Additionally*, *It is important to note*, *In today's world*, *Delve*, *Leverage*, *Robust*, *Seamless*, *Elevate*, or vague quantifiers without numbers (*several*, *various benefits*, *numerous advantages*).
- **Rhythm and punctuation:** Vary sentence length. Avoid em-dash crutches; use colons, parentheses, or separate sentences.
- **Zero decorative clutter:** Zero emojis, clipart, or decorative unicode. Only the functional mathematical Q.E.D. tombstone (`∎`, U+220E) is retained to close formal proofs in `.callout-example`.
- **Banned visual tells:** Never use Calibri, Times New Roman, or Inter defaults; never wrap `.doc-shell` in a boxed screen border; never draw vertical grid borders on tables; never place uppercase eyebrow kickers above titles; never invent fake round numbers or uncited figures.

---

## 4. Visual Direction & Color Tokens (WCAG 2.1)

- **Mode:** Read (long-form academic textbook and monograph prose).
- **Aesthetic anchor:** Warm ivory rag paper (`#FCFBF8`), deep oxblood press ink (`#7C2D36`), antique brass secondary accents (`#8A6232`), and charcoal body ink (`#1C1917`).
- Body copy targets **≥ 4.5:1** (most pairs exceed AAA **7:1**); UI strokes target **≥ 3.0:1**.

| Token | Hex | Role | Contrast Reference | Ratio | Grade |
|---|---|---|---|---|---|
| `--bg` | `#FCFBF8` | Warm ivory rag paper page canvas | Surface | — | Surface |
| `--surface` | `#FFFFFF` | Formula strips, figures, controls, answer pads | Surface | — | Surface |
| `--surface-tonal` | `#F4F0E8` | Code blocks, capstone wash, inline mobile notes, row hover | Surface | — | Surface |
| `--text` | `#1C1917` | Primary charcoal body ink | on `--bg` / `--surface` / `--surface-tonal` | **16.90:1** / **17.49:1** / **15.39:1** | AAA |
| `--text-muted` | `#57504A` | Captions, metadata, source citations, marginalia | on `--bg` / `--surface` / `--surface-tonal` | **7.65:1** / **7.92:1** / **6.97:1** | AAA |
| `--primary` | `#7C2D36` | Deep oxblood titles, theorems, links, note marks, Q.E.D. | on `--bg` / `--surface` / `--primary-soft` | **8.88:1** / **9.19:1** / **7.93:1** | AAA |
| `--primary-hover` | `#5E2028` | Link and control hover / pressed oxblood | on `--bg` | **11.85:1** | AAA |
| `--primary-soft` | `#F6ECEB` | Theorem wash, quiet badge fill, text selection | `--text` on `--primary-soft` | **15.09:1** | AAA |
| `--secondary` | `#8A6232` | Antique brass remark/proof rules & chart accent | on `--bg` / `--secondary-soft` | **5.24:1** / **4.74:1** | AA |
| `--secondary-ink` | `#6E4C23` | Deepened brass for small labels & markers | on `--bg` / `--secondary-soft` | **7.46:1** / **6.74:1** | AAA |
| `--secondary-soft` | `#F5EFE4` | Remark wash & `<mark>` highlight | `--text` on `--secondary-soft` | **15.28:1** | AAA |
| `--accent` | `#8C3218` | Venetian rust for cautions, pitfalls, errata | on `--bg` / `--accent-soft` | **7.85:1** / **7.03:1** | AAA |
| `--accent-soft` | `#F9ECE7` | Caution & error block background wash | `--text` on `--accent-soft` | **15.14:1** | AAA |
| `--success` | `#2D5A3D` | Library green for verified states | on `--bg` / `--success-soft` | **7.68:1** / **7.05:1** | AAA |
| `--success-soft` | `#ECF3EE` | Soft sage wash for verified states | Surface | — | Surface |
| `--rule-ink` | `#2C2622` | Booktabs top/mid/bottom rules & capstone frame | on `--bg` | **14.37:1** | AAA |
| `--border` | `#DDD6C9` | Decorative rag hairlines & row separators | on `--bg` | 1.40:1 | Decorative only |
| `--border-strong` | `#8A8073` | Interactive controls, checkboxes, dashed answer boxes | on `--bg` / `--surface` | **3.75:1** / **3.88:1** | AA UI |

---

## 5. Typography Scale & Font Pairing

- **LTR prose & headings (`--font-serif-ltr`):** `'Source Serif 4', 'Iowan Old Style', Georgia, serif`
- **LTR UI, tables, captions, marginalia (`--font-sans-ltr`):** `'IBM Plex Sans', system-ui, -apple-system, 'Segoe UI', sans-serif`
- **RTL prose, headings & UI (`--font-rtl`):** `'Vazirmatn', 'Sahel', 'Noto Sans Arabic', Tahoma, sans-serif`
- **Math, code & tabular table data (`--font-mono`):** `'IBM Plex Mono', 'Vazir Code', ui-monospace, SFMono-Regular, Menlo, monospace`

| Role | Token | Size | Weight | Line Height | Tracking |
|---|---|---|---|---|---|
| Chapter title (`.doc-title`) | `--text-3xl` | `clamp(1.9rem, 3.2vw, 2.45rem)` | `650` | `1.22` (RTL `1.38`) | `-0.02em` (RTL `0`) |
| Section `h1` | `--text-2xl` | `1.65rem` | `600` | `1.28` | `-0.015em` |
| Section `h2` | `--text-xl` | `1.32rem` | `600` | `1.28` | `-0.01em` |
| Subsection `h3` | `--text-lg` | `1.125rem` | `600` | `1.28` | `0` |
| Lead / BLUF (`.doc-lead`) | custom | `1.06rem` | `400` | `1.5` (RTL `1.78`) | `0` |
| Body copy (`p`, `li`) | `--text-base` | `1rem` (`16px` desktop / `15.5px` mobile) | `400` | `1.48` (RTL `1.78`) | `0` |
| Tables & formula labels | `--text-sm` | `0.86rem` | `400` / `600` | `1.5` | `0` |
| Marginalia, captions, meta | `--text-xs` | `0.78rem` | `400` / `600` | `1.44` (RTL `1.6`) | `0` |

- Body measure is constrained to `--measure: 66ch` on desktop.
- Headings keep substantially more space above than below (for example, `h2` uses `2.25rem` top and `0.75rem` bottom).
- Numeric table cells (`td.num`) align to `end` in `--font-mono` with `font-variant-numeric: tabular-nums`.

---

## 6. Layout, Components & Print Rules

- **Desktop (`> 1040px`):** `--shell-max: 1020px`, `--measure: 66ch`, `--margin-col: 216px`, `--margin-gap: 44px`.
- **Compact desktop (`861px–1040px`):** `--margin-col: 184px`, `--margin-gap: 28px`, horizontal shell padding `1.5rem`.
- **Tablet & mobile (`<= 860px`):** `.doc-body` drops `padding-inline-end`; `.margin-note` unfloats into an inline tonal gloss block preserving the `28px` oxblood top mark.
- **Phone (`<= 680px`):** `15.5px` body copy, `1rem` outer padding, stacked `.formula-row` equations, horizontal scroll wrapper `.table-scroll`. Zero horizontal overflow at `375px`.
- **Print (`@media print`):** A4 portrait (`210 × 297mm`), margins `20mm 16mm 22mm 18mm`, running headers (`Academic Folio` / `Lumi Press`, suppressed on `@page :first`), `@bottom-center` pagination (`Page X of Y`), and a `46mm` outer margin gutter with printed oxblood press-marks.
- **BiDi / RTL:** All spacing, borders, floats, and alignments use CSS logical properties (`margin-inline`, `padding-inline-end`, `border-block-start`, `float: inline-end`, `inset-inline-start`). Formulas, code blocks, and English citations inside RTL text carry `.bidi-ltr`.

| Component | Selectors | Treatment |
|---|---|---|
| Chapter header | `.doc-header`, `.doc-title`, `.doc-subtitle`, `.doc-meta`, `.doc-badge` | Full-width `3px` oxblood top rule, `1px` `--border-strong` bottom rule, unbordered sentence-case badge |
| Marginalia (signature) | `.margin-note`, `.margin-note::before`, `.margin-note-label`, `.note-ref`, `.note-num` | Logical inline-end gutter float, `28px` oxblood top press-mark, tabular numerals |
| Theorem / remark / caution | `.callout-note`, `.callout-tip`, `.callout-warning` | Unrounded, top-and-bottom press rules with oxblood, antique brass, or Venetian rust accents |
| Formula strip | `.callout-formula`, `.formula-row`, `.formula-expr`, `.eq-num` | White `--surface` strip between `1px` `--border-strong` rules, end-aligned equation index |
| Proof / worked example | `.callout-example`, `.qed`, `.qed-end` | Open rag paper, brass top rule, inline-end Q.E.D. tombstone `∎` |
| Forward capstone | `.callout-summary` | `--surface-tonal` framed by symmetric `2px` `--rule-ink` rules for next step or further reading |
| Booktabs table | `.table-scroll > table`, `caption`, `th.num`, `td.num` | Horizontal rules only, zero vertical borders, right-aligned mono `td.num` |
| Academic figure | `.doc-figure`, `svg`, `figcaption` | Numbered, assertive caption, explicit source line, white canvas between `1px` rules |

---

## 7. Pre-Flight Checklist (`antislop-docs` Part C)

- [x] **BLUF:** Core claim opens the first paragraph (`.doc-lead`) in both `sample.html` and `style-guide.html`.
- [x] **No prompt-restating intro or recap conclusion:** Replaced summary recaps with forward next-step capstones.
- [x] **Informative sentence-case titles:** All chapter, section, callout, and badge headings use sentence case and state a point.
- [x] **Prose over bullet soup:** Prose carries explanations; lists are strictly parallel (3–4 items).
- [x] **Sparse bold:** Removed bold-bombing from style-guide prose and kept signposting minimal.
- [x] **Clean voice:** Zero banned connectors (*Furthermore*, *Moreover*, *Additionally*, *seamless*, *leverage*, *robust*, *delve*, *elevate*), varied sentence rhythm, no em-dash crutches.
- [x] **Real typography & rhythm:** Source Serif 4 / IBM Plex Sans / IBM Plex Mono / Vazirmatn (no Calibri, Times New Roman, or Inter), `66ch` measure, `1.48` LTR leading (`1.78` RTL).
- [x] **Hierarchy, air & Booktabs tables:** More space above headings than below; horizontal rules only with right-aligned mono `td.num`.
- [x] **Figures & data:** Numbered SVG figure and tables carry assertive captions and explicit sources.
- [x] **Signature element sustained:** The Ruled Oxblood Marginalia Gutter is defined once and rendered consistently across desktop, mobile, RTL, and A4 print.
- [x] **Zero emojis / clipart:** Only the intentional mathematical proof mark `∎` remains.

---

## 8. Diagram, Shape & Flowchart Theme (`--diag-*` + Mermaid)

University press plate schematic theme defined in `./template.css`:

- **Geometry:** `2px` radius (`--diag-radius`), `1.25px` node stroke (`--diag-stroke-w`), `1.4px` edge stroke (`--diag-edge-w`).
- **Colors:** Default `#F4F0E8`/`#8A8073`, Primary `#F6ECEB`/`#7C2D36` (ink `#5E2028`), Secondary `#F5EFE4`/`#8A6232` (ink `#6E4C23`), Accent `#F9ECE7`/`#8C3218` (ink `#6B2410`), Group `#FCFBF8`/`#DDD6C9`, Edge `#2C2622`.
- **Classes:** `.diag-canvas`, `.diag-group`, `.diag-group-label`, `.diag-node`, `.diag-node-primary`, `.diag-node-secondary`, `.diag-node-accent`, `.diag-terminal`, `.diag-decision`, `.diag-io`, `.diag-badge`, `.diag-edge`, `.diag-edge-primary`, `.diag-edge-secondary`, `.diag-edge-accent`, `.diag-edge-dashed`, `.diag-arrow`, `.diag-title`, `.diag-label`, `.diag-sublabel`, `.diag-mono`.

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
    clusterBkg: '#FCFBF8',
    clusterBorder: '#DDD6C9',
    textColor: '#1C1917'
  }
});
```

## 9. Persian Typography, Dual-Engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `Amiri` (display/headings 700) + `Noto Naskh Arabic` (long-form textbook prose 400–700) + `Vazirmatn` (UI, Booktabs tables, marginalia, diagram labels 400–600), RTL leading `1.92`, `letter-spacing: 0` in RTL/`[lang="fa"]`, `hyphens: none`, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`20mm 16mm 22mm 18mm`, Letter-safe), running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `tr` & `.margin-note` break protection (outer `table` paginates cleanly), `bookmark-level: 1|2|3`.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `32px` toggle targets, `<th scope="col">`, keyboard-scrollable `.table-scroll`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, and `forced-colors: active`.

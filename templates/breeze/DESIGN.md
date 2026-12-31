# Doc & Design Specification: `breeze` — Digital Study Monograph

Standalone specification for the enhanced Lumi `breeze` template (`./template.css`). Zero dependency on legacy `_base.css` or `palettes.css`. Folds `antislop-docs` DOC.md metadata into the 4-file contract.

## 0. Dials

`FORMALITY: 7 | DENSITY: 5 | ORNAMENT: 2`

- **Formality 7:** Scholarly technical clarity. Direct subject-verb-object prose without chatty filler or stiff bureaucratic padding.
- **Density 5:** Balanced study monograph. Each section earns its space with one core claim, supported by concrete bounds, tables, or worked traces.
- **Ornament 2:** Sober editorial restraint. Hierarchy comes from scale, weight, whitespace, and hairline rules rather than shadows, gradients, or decorative cards.

## 1. Format, engine & visual direction

- **Deliverable / Engine:** Standalone HTML/CSS monograph rendered on screen and printed to A4 portrait via `@media print`.
- **Mode:** **Read** — calm technical study notes read in daylight or moderate room light, paired with clean printed review sheets.
- **Palette character:** Cool alabaster paper canvas (`#F8FAFB`) anchored by deep fjord cerulean (`#0B5E7A`), muted sea-glass (`#147A6F`), and warm ochre (`#B45309`).

## 2. Structure (BLUF)

Every `breeze` document opens with the core thesis and its quantitative bounds before proving or unpacking details:

1. Flush editorial title (`.doc-title`) in sentence case, stating the central finding rather than a vague topic label.
2. Single hairline-bounded metadata bar (`.doc-meta`) with course badge, reading citation, and direction toggle.
3. **Signature Element (`.thesis-plate`)** containing the one-sentence BLUF thesis and three tabular monospace bounds.
4. Supporting sections whose H2 titles inform (sentence case, no Title Case, no ALL CAPS).
5. Closing band (`.callout-summary`) delivering **implications and next actions**, never a repackaged conclusion summary.

## 3. Signature element (mandatory, exactly one)

**Fjord-ruled thesis plate with tabular bounds.** Every monograph opens with an unboxed `.thesis-plate` anchored by a `2px` `#0B5E7A` top rule and `1px` bottom rule that pairs the single-sentence core claim (`Newsreader`) with three quantitative bounds in tabular `JetBrains Mono`, and closes with a matching `.callout-summary` implication band using the same rule geometry.

- **Memorable:** Visually distinct unboxed ledger that delivers the document's invariant and bounds before the first H2.
- **Owned:** Built specifically for technical study monographs where bounds, quorums, or complexity classes govern the prose that follows.
- **Sustained in:** `template.css` (`.thesis-plate`, `.thesis-claim`, `.thesis-metrics`, `.callout-summary`), `sample.html` (opening thesis plate and closing implications band), and `style-guide.html` (opening spec plate and live component section).

## 4. Voice & writing anti-slop

- **BLUF first:** First sentence states the main claim. No windup ("In today's world", "This document aims to").
- **Sentence-case informative headings:** "Strict majority overlap prevents two leaders in the same term", not "Quorum Safety & Timing Invariant".
- **Prose over bullet soup:** Arguments and explanations run in paragraphs. Lists appear only for parallel, scannable items (3 to 7 items, identical grammatical shape).
- **Sparse bold:** Bold marks a key term on first mention or a single decisive bound. Never bold entire clauses or every row label.
- **No connector cliches:** Ban "Furthermore", "Moreover", "Additionally", "It is important to note", "Delve", "Leverage", "Robust", "Seamless", "Elevate".
- **Concrete, cited data:** Organic, real figures and named primary readings (e.g., Ongaro & Ousterhout, 2014). No placeholder names or fabricated round numbers.
- **Varied rhythm & restrained punctuation:** Mix short and medium sentences. Avoid em-dash crutches. Zero emojis, clipart, or decorative unicode.

## 5. Color tokens & verified WCAG contrast ratios

### Core surface & ink tokens

| Token | Hex | Role | Contrast reference |
|---|---|---|---|
| `--bg` | `#F8FAFB` | Cool alabaster canvas (`#FFFFFF` in print) | Base canvas |
| `--surface` | `#FFFFFF` | Worked-example body, diagram frames, answer boxes | Raised surface |
| `--surface-tonal` | `#EEF4F6` | Formula plates, table headers, source tags | Recessed plane |
| `--surface-hover` | `#F3F7F9` | Table row hover wash | Pointer feedback |
| `--text` | `#102027` | Primary prose and display ink | 15.95:1 on `--bg` (AAA) · 16.69:1 on `--surface` (AAA) |
| `--text-muted` | `#4A606A` | Metadata, captions, pull quotes, hints | 6.32:1 on `--bg` (AA) · 6.62:1 on `--surface` (AA) |
| `--border` | `#D3DFE4` | Row hairlines and quiet dividers | Structural divider |
| `--border-strong` | `#B6C9D1` | Framing rules, pull-quote and plate edges | Framing divider |
| `--border-control` | `#6A8590` | Interactive controls, checkboxes, dashed boxes | 3.91:1 on `--surface` (WCAG 1.4.11) |

### Semantic accent tokens

| Family | Token | Hex | Verified contrast |
|---|---|---|---|
| Primary (Fjord cerulean) | `--primary` | `#0B5E7A` | 6.93:1 on `--bg` · 7.25:1 on `--surface` |
| | `--primary-ink` | `#08475C` | 8.75:1 on `--primary-soft` (AAA) |
| | `--primary-soft` | `#E4F0F4` | Background for `.callout-note`, `.doc-badge`, `.trace-tag` |
| | `--primary-border` | `#BDD5DE` | Full perimeter hairline for `.callout-note` |
| | `--primary-muted` | `#2E5260` | 7.25:1 on `--primary-soft` |
| Secondary (Sea-glass) | `--secondary` | `#147A6F` | 4.96:1 on `--bg` · 4.52:1 on `--secondary-soft` |
| | `--secondary-ink` | `#0E5C54` | 6.82:1 on `--secondary-soft` (AA) |
| | `--secondary-soft` | `#E4F2F0` | Background for `.callout-tip` |
| | `--secondary-border` | `#B8DAD5` | Full perimeter hairline for `.callout-tip` |
| | `--secondary-muted` | `#2A5752` | 7.07:1 on `--secondary-soft` |
| Accent (Warm ochre) | `--accent` | `#B45309` | 4.80:1 on `--bg` · 4.60:1 on `--accent-soft` |
| | `--accent-ink` | `#8A3E06` | 6.94:1 on `--accent-soft` (AA) |
| | `--accent-soft` | `#FCF4E8` | Background for `.callout-warning` |
| | `--accent-border` | `#E5C8A0` | Full perimeter hairline for `.callout-warning` |
| | `--accent-muted` | `#6E4623` | 7.51:1 on `--accent-soft` |
| Danger (Error) | `--danger` | `#9F1239` | Error title, invalid border, `.field-error` |
| | `--danger-soft` | `#FDF2F4` | Background for `.callout-error` and `.answer-box-error` |
| | `--danger-border` | `#E6BCC6` | Full perimeter hairline for `.callout-error` |
| Highlight | `--mark-bg` | `#DCEEF3` | 13.97:1 with `--text` |

### Code surface (`#102027` deep fjord ink)

| Token | Hex | Role | Contrast on `#102027` |
|---|---|---|---|
| `--code-surface-inline` | `#E8F0F3` | Inline `<code>` chip (`--text` ink) | 15.03:1 ref |
| `--code-bg` | `#102027` | Fenced `<pre>` surface (screen) | Base |
| `--code-text` | `#E6EFF2` | Default code ink | 14.30:1 (AAA) |
| `--tok-kw` | `#7BC4DD` | Keywords | 8.57:1 (AAA) |
| `--tok-fn` | `#76D3C5` | Function names | 9.46:1 (AAA) |
| `--tok-str` | `#A8DBC8` | Strings | 10.84:1 (AAA) |
| `--tok-num` | `#F2C17D` | Numbers and constants | 10.10:1 (AAA) |
| `--tok-cmt` | `#93AAB3` | Comments and header label | 6.87:1 (AA) |
| `--tok-op` | `#B6CAD2` | Operators and punctuation | 9.83:1 (AAA) |

## 6. Typography, spacing & layout

| Role | LTR family | RTL family | Fallback |
|---|---|---|---|
| Display, headings, pull quotes | `Newsreader` (500, 600, 700, italic 400) | `Vazirmatn` (700, 800) | `Georgia, 'Times New Roman', serif` |
| Body copy | `IBM Plex Sans` (400, 500, 600, 700) | `Vazirmatn` (400, 500, 600, 700) | `system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` |
| Code, formulas, numeric cells | `JetBrains Mono` (400, 500, 600) | `JetBrains Mono` (`bidi-ltr` isolated) | `ui-monospace, SFMono-Regular, Menlo, monospace` |

- **Measure & leading:** `.doc-shell` caps at `760px` (`clamp(1.125rem, 4vw, 2.25rem)` inline padding). Prose paragraphs cap at `68ch` (`li` at `65ch`). Body leading is `1.5` LTR and `1.8` RTL (`Vazirmatn`).
- **Heading hierarchy:** Always more space above than below (`margin-block: 2.5rem 0.75rem` on `h2`, `2rem 0.5rem` on `h3`), `text-wrap: balance`, `break-after: avoid`. No ALL CAPS headers.
- **Tables & figures:** Horizontal rules only (`border-block-start: 1.5px solid #102027`, body row `1px solid #D3DFE4`, bottom `1.5px solid #6A8590`). Quantitative columns use `th.num, td.num` (right-aligned, `JetBrains Mono`, `tabular-nums`). Figures are numbered with assertive captions and explicit sources.
- **Print & RTL:** CSS logical properties throughout, BiDi isolation on `.bidi-ltr`, `code`, `pre`, `.formula-expr`, `.trace-tag`, `.thesis-metric-value`, and `.source-tag`. `@media print` sets A4 portrait (`18mm 18mm 20mm`), hides `.doc-control`, and inverts dark `<pre>` blocks to `#F4F7F8` paper tint.

## 7. Anti-patterns (banned)

- No intro that restates the task or opens with "In today's world".
- No "Conclusion" section that merely repeats earlier paragraphs.
- No bold-bombing, AI connector cliches, or vague filler without data.
- No bullet soup or one-line chopped-paragraph bullets.
- No Title Case or ALL CAPS in headings or component titles.
- No Calibri, Times New Roman default, or generic Inter-only stack.
- No box-bordered tables with vertical grid lines.
- No uniform `4px` left-border stripes on rounded callout boxes.
- No boxed white `.doc-header` cards, drop shadows, or decorative emojis/clipart.
- No `!important` overrides in print or reduced-motion rules.

## 8. Pre-flight checklist

- [x] BLUF thesis and quantitative bounds appear inside `.thesis-plate` before the first H2.
- [x] Zero prompt-restating intros; closing `.callout-summary` delivers next actions, not repetition.
- [x] All headings and component titles inform in sentence case (zero Title Case / ALL CAPS).
- [x] Prose is the default; lists appear only where parallel and scannable (3 to 7 items).
- [x] Bold is sparse and deliberate; zero connector cliches or em-dash crutches.
- [x] Typography pairs `Newsreader` (serif display) + `IBM Plex Sans` (body) + `JetBrains Mono` (code/data) + `Vazirmatn` (RTL).
- [x] Measure caps at `68ch` with `1.5` LTR / `1.8` RTL leading; headings sit closer to following text.
- [x] Tables use horizontal rules only with right-aligned mono `tabular-nums` data columns.
- [x] Figures are numbered with assertive captions and cited sources.
- [x] Single Signature Element (fjord-ruled thesis plate with tabular bounds) is declared and sustained across all 4 files.
- [x] Zero emojis, clipart, dead CSS tokens, or unclosed tags; responsive down to `375px`.

## 9. Diagram, shape & flowchart theme (`--diag-*` + Mermaid)

All flowcharts, state machines, and schematic shapes consume the fjord `--diag-*` token set and `.diag-*` SVG classes in `./template.css`:

- **Geometry:** `8px` node radius (`--diag-radius`), `1.5px` node stroke (`--diag-stroke-w`), `1.6px` connector stroke (`--diag-edge-w`).
- **Colors:** Default `#EEF4F6`/`#6A8590`, Primary `#E4F0F4`/`#0B5E7A` (ink `#08475C`), Secondary `#E4F2F0`/`#147A6F` (ink `#0E5C54`), Accent `#FCF4E8`/`#B45309` (ink `#8A3E06`), Group `#F8FAFB`/`#B6C9D1`, Edge `#4A606A`.
- **Classes:** `.diag-canvas`, `.diag-group`, `.diag-group-label`, `.diag-node`, `.diag-node-primary`, `.diag-node-secondary`, `.diag-node-accent`, `.diag-terminal`, `.diag-decision`, `.diag-io`, `.diag-badge`, `.diag-edge`, `.diag-edge-primary`, `.diag-edge-secondary`, `.diag-edge-accent`, `.diag-edge-dashed`, `.diag-arrow`, `.diag-title`, `.diag-label`, `.diag-sublabel`, `.diag-mono`.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: "'IBM Plex Sans', 'IBM Plex Sans Arabic', 'Vazirmatn', sans-serif",
    fontSize: '13px',
    background: '#FFFFFF',
    primaryColor: '#E4F0F4',
    primaryBorderColor: '#0B5E7A',
    primaryTextColor: '#08475C',
    secondaryColor: '#E4F2F0',
    secondaryBorderColor: '#147A6F',
    secondaryTextColor: '#0E5C54',
    tertiaryColor: '#FCF4E8',
    tertiaryBorderColor: '#B45309',
    tertiaryTextColor: '#8A3E06',
    lineColor: '#4A606A',
    clusterBkg: '#F8FAFB',
    clusterBorder: '#B6C9D1',
    textColor: '#102027'
  }
});
```

## 10. Persian typography, dual-engine PDF & WCAG 2.2 AA

- **Persian font pairing:** `Vazirmatn` (display 700–800, body 400–600) + `IBM Plex Sans Arabic` (UI, metadata, tables, diagram labels 400–600), RTL leading `1.82`, `letter-spacing: 0` across RTL headings/labels/`[lang="fa"]`, `hyphens: none`, ZWNJ-safe wrapping, `.bidi-ltr` isolation.
- **PDF (Chromium/Playwright + WeasyPrint):** A4 portrait (`18mm 18mm 20mm`, Letter-safe), `@page` running headers + `@page :first` suppression, `orphans: 3; widows: 3`, `thead { display: table-header-group; }`, `tr` break protection (outer `table` flows smoothly across pages), `bookmark-level: 1|2|3`, light-paper code block inversion.
- **WCAG 2.2 AA:** `.skip-link` -> `#main-content`, `.sr-only` + `#dirStatus` (`aria-live="polite"`), `32px` toggle targets, `<th scope="col">`, keyboard-scrollable `.table-wrap`, accessible SVGs (`role="img"`, `<title>`, `<desc>`), `prefers-reduced-motion`, `prefers-contrast: more`, and `forced-colors: active`.

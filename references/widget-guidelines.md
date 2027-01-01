# Material Design 3 Expressive Guidelines for `/lumi-widget`

Lumi interactive learning widgets are **single-file, zero-dependency, offline-safe HTML** artifacts inspired by **Material Design 3 Expressive** ([next.md3.io](https://next.md3.io/)). They complement static SVG diagrams (`/lumi-map`) by turning concepts into tactile, **topic-native** active-learning micro-apps.

For copy-ready HTML/CSS/JS component recipes, see [widget-components.md](./widget-components.md).

---

## 1. Design Philosophy: Topic-Native, Not Fixed Templates

Never force every topic into a rigid 3-tab (`Explore / Step / Check`) box. Instead, compose each widget from three independent layers:

1. **Layout Shell** — choose the spatial frame that fits the subject.
2. **Blueprint or Custom Domain Micro-App** — start from a pedagogical pattern *or* invent a custom topic-specific tool.
3. **MD3 Expressive Component Kit** — pick only the components from [widget-components.md](./widget-components.md) that directly serve the learning interaction.

---

## 2. Active Learning Loop & Grounding (Mandatory)

Every widget — regardless of layout — must support:
1. **Manipulate / Predict**: Change a parameter, toggle inputs, step through a state, inspect a diagram node, or commit to a hypothesis before seeing the outcome.
2. **Observe**: Update the visual representation, metrics, SVG/Canvas, or explanation immediately.
3. **Check Understanding**: Provide a quick diagnostic prompt, prediction challenge, or self-check with immediate, source-grounded feedback. This can live inline, inside a native `<dialog>` / bottom-sheet, or as a challenge toggle — it does **not** need a dedicated tab.

Tag factual claims clearly (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, `MODEL_GENERATED`, or `[Source: ...]`) using a `data-grounding="..."` attribute on the root/metadata element and a **human-readable learner label** (e.g., `برآورد آموزشی`, `نتیجهٔ ریاضی`, `منبع: فصل ۳`) placed in the footer or quiet utility bar — never as a raw machine token or eyebrow pill above the `<h1>`.

---

## 3. Layout Shells (Choose One)

| Shell | Structure | Best For |
|---|---|---|
| **Single-Stage Studio** | Compact top bar + one focal interactive stage + inline controls + `<dialog>` quick check | Focused single-concept simulators, formula labs, flashcards |
| **Split Workbench** *(inspired by `next.md3.io` 2-column hero/demo)* | Controls & parameters in the start column, live visual/SVG/table stage in the end column (stacks vertically `< 760px`) | Logic circuits, parameter + live graph labs, anatomy/diagram explorers, regex/SQL sandboxes |
| **Guided Sequence Flow** | Wavy progress bar at top + progressive step card + Connected Button Group navigation | Algorithms, proofs, derivations, historical timelines, biological cycles |
| **Multi-View Workspace** | Primary Tabs or Connected Button Group switching between distinct modes | Only when the subject genuinely needs separate views (e.g., Compare vs. Sandbox vs. Quiz) |

---

## 4. Blueprints & Custom Domain Micro-App Mode

Use these 6 blueprints as starting points — or combine them freely in **Custom Domain Micro-App** mode:

1. **Parameter & Formula Lab**: Expressive thick/centered/range sliders, live SVG/Canvas plot, equation breakdown, Split Button for presets.
2. **Algorithm / Process Tracer**: Step-by-step playback, play/pause + speed Connected Button Group, live state inspector, highlighted cells/nodes.
3. **Interactive Concept Canvas**: Clickable SVG diagram (anatomy, architecture, circuit, map, timeline) + Filter Chips to isolate layers + detail card/sheet.
4. **Compare & Trade-off Studio**: Filter Chips + side-by-side tonal cards/bars + scenario Switches showing how choices shift outcomes.
5. **Active-Recall Drill & Builder**: Ordering/sequencing, matching pairs, tap-to-place construction, or predict-before-reveal cards with wavy mastery progress and Snackbar feedback.
6. **Custom Domain Micro-App (Freeform Composition)**: Explicitly design a bespoke micro-app tailored to the domain when standard patterns fall short — e.g., Boolean Logic Gate & Truth-Table Sandbox (Digital Logic), Sentence/Conjugation Builder (Languages), pH Titration / Vector Lab (Chemistry/Physics), Compound Interest / Cash-Flow Explorer (Finance), or Live Regex / SQL Join Visualizer (CS).

---

## 5. MD3 Expressive Color System (Light, Dark & High Contrast)

For night mode inline [the AndroidX neutral roles](widget/dark-surfaces.css) after palette styles. Follow [the rendering contract](widget/DESIGN.md) for surfaces and offline MathML. Derive light colors and accents from the active Lumi palette (`sky`, `matcha`, `latte`, `berry`, `coral`, or a template signature palette) using the **`next.md3.io` tonal surface ladder** (replacing legacy surface-tint overlays):

### Required Core Roles
- **Tonal Surface Ladder** (6 steps):
  - `--md-sys-color-surface`
  - `--md-sys-color-surface-container-lowest`
  - `--md-sys-color-surface-container-low`
  - `--md-sys-color-surface-container`
  - `--md-sys-color-surface-container-high`
  - `--md-sys-color-surface-container-highest`
- **Ink & Outlines**:
  - `--md-sys-color-on-surface` / `--md-sys-color-on-surface-variant`
  - `--md-sys-color-outline` / `--md-sys-color-outline-variant`
- **Accent & Semantic Containers**:
  - `--md-sys-color-primary` / `--md-sys-color-on-primary`
  - `--md-sys-color-primary-container` / `--md-sys-color-on-primary-container`
  - `--md-sys-color-secondary-container` / `--md-sys-color-on-secondary-container`
  - `--md-sys-color-tertiary-container` / `--md-sys-color-on-tertiary-container`
  - `--md-sys-color-error-container` / `--md-sys-color-on-error-container`
- **Harmonized Status Roles** *(optional when needed)*:
  - `--md-sys-color-success-container` / `--md-sys-color-on-success-container`
  - `--md-sys-color-warning-container` / `--md-sys-color-on-warning-container`
- **Scrim / Shadow Ink**:
  - `--md-sys-color-scrim` (off-black `#10161F` / `#090D12`, never pure `#000000`)

### State Layers & Contrast
- Use **`color-mix(in srgb, ...)`** for translucent state layers rather than separate `-rgb` variables:
  - Hover: `8%` (`color-mix(in srgb, var(--md-sys-color-on-surface) 8%, transparent)`)
  - Focus / Pressed: `10%`
  - Dragged / Emphasized tint: `16%`
- Support built-in **Light / Dark toggle** (`data-theme="light"` | `"dark"`) and **High Contrast** (`data-contrast="high"` + `@media (prefers-contrast: more)` boosting outline visibility and text contrast >= 7:1).
- Keep the widget header chrome minimal (`next.md3.io` style): title + concise lead directly on the open canvas (`--md-sys-color-surface`), paired with a quiet utility cluster (Light/Dark + optional compact palette/contrast menu), so the learning stage remains the hero. Never wrap the header inside a bordered card or place an eyebrow pill above the `<h1>`.

---

## 6. 10-Step Expressive Shape Scale & Morphing

Define the `next.md3.io` corner tokens:

| Token | Value | Typical Use |
|---|---|---|
| `--md-sys-shape-corner-none` | `0px` | Sharp dividers / flush strips |
| `--md-sys-shape-corner-xs` | `4px` | Inner seam of Split Buttons, small tooltips |
| `--md-sys-shape-corner-sm` | `8px` | Pressed button morph target, inline code badges, Filter Chips |
| `--md-sys-shape-corner-md` | `12px` | Square buttons, compact cards, table containers |
| `--md-sys-shape-corner-lg` | `16px` | Unselected inner corners of Connected Button Groups, nested cards |
| `--md-sys-shape-corner-lg-inc` | `20px` | Secondary panels, dialogs |
| `--md-sys-shape-corner-xl` | `28px` | Outer hero/workbench cards, bottom sheets |
| `--md-sys-shape-corner-xl-inc` | `32px` | Expressive focal stage containers |
| `--md-sys-shape-corner-xxl` | `48px` | Large display callout containers |
| `--md-sys-shape-corner-full` | `9999px` | Static pills and badges only |

### Button shapes

Use the [five size rows](widget-components.md). Round corners equal half the painted height. Selection swaps round and square. Press takes priority over both. Group expansion stays within the row.

## 7. Motion and interaction

Follow [DESIGN.md](widget/DESIGN.md) for every element. Component-specific rules override family defaults. Inline [motion.css](widget/motion.css) and [motion.js](widget/motion.js) in the HTML. Preserve velocity on interruption. Include the animation inventory and browser checks in the delivery report.

## 8. Anti-Slop & Craft Contract (Mandatory)

Apply these bias-correction rules to keep every generated widget crisp, domain-owned, and free of generic AI tells:

### Design Dials (Baseline for Learning Widgets)
- **VARIANCE: 6** | **MOTION: 5** | **DENSITY: 5** — adjust to the topic (e.g., dense truth-table/formula reference can raise `DENSITY` to 6–7; single-concept exploration keeps it calm).

### Single Signature Element
- Declare **one** memorable, domain-owned focal element in an HTML comment at the top of `<main>` (e.g., `<!-- signature: live O(n) vs O(log n) curve with halving ruler -->`). Two competing gimmicks = zero character. Never rely on decorative gradients, glows, or card chrome as the signature.

### Banned AI Tells (Never Emit)
- **No pure `#000` / `#000000`**: use `--md-sys-color-scrim` (off-black `#10161F` / `#090D12`) or `var(--md-sys-color-on-surface)` in shadows and backdrops.
- **No `Inter` font** and no decorative serif inside interactive controls or dashboards. Pair verified Persian/Arabic + Latin sans (`Vazirmatn`, `Sahel`, `IBM Plex Sans Arabic`) with monospace + `font-variant-numeric: tabular-nums` on live numeric readouts and code.
- **No `100vh`**: always use `min-height: 100dvh` to avoid mobile viewport jumps.
- **Explicit transitions only**: animate only explicit properties (`transform`, `opacity`, `border-radius`, `background-color`, `color`, `border-color`).
- **No nested bordered cards or box soup**: declare elevation once (tonal fill **or** border **or** shadow). Place headers directly on the open canvas, and separate internal groups with hairline `border-block-start` rules or generous whitespace.
- **No rigid 3-tab box** and **no three identical cards in a row** when an asymmetric split or stacked focal stage serves the topic better.
- **No eyebrow/kicker pills above `<h1>`**, and no decorative `01 / 02 / 03` section numbers unless sequence carries meaning.
- **No emojis or raw Unicode arrow/check glyphs (`▾`, `✓`) as UI icons**: draw inline SVG icons with one consistent `stroke-width` (`1.75`, `stroke-linecap="round"`, `stroke-linejoin="round"`, `aria-hidden="true"`).
- **No neon/purple glows, gradient text on headings, or fake round placeholder numbers** where real/computed data fits.
- **No leaked scaffolding jargon or AI buzzwords in learner-facing copy**: never print `MD3 Expressive`, `Custom Domain Micro-App`, raw `MODEL_GENERATED`/`SOURCE_SUPPORTED`/`DERIVED` tokens, or hype verbs (`Elevate`, `Seamless`, `Unleash`, `Next-Gen`, `ارتقا`, `یکپارچه`) in visible prose. Put machine tags in `data-grounding="..."` attributes and show natural learner-language labels.

### Typography, Spacing & States
- Fluid display heading with `clamp()` (`clamp(1.35rem, 2.5vw, 1.95rem)`), tight LTR tracking (`-0.02em`; `0` in RTL), and `max-width: 65ch` on prose.
- Minimum `44px` (`min-block-size: 44px`) touch targets on interactive controls.
- Explicit `:focus-visible` ring (`2px solid var(--md-sys-color-primary); outline-offset: 2px`), tactile `:active` response, and clear initial / feedback / error states.

---

## 9. Hard Technical Constraints

- **Single self-contained `.html` file**: Inline all CSS inside `<style>` and all JS inside `<script>`.
- **Zero external dependencies**: No `npm`/React/Vite, no external `<script src="http...">`, no `<link href="http...">`, no `@import url("http...")`, and no `//cdn...` URLs.
- **RTL & LTR First-Class**: Set explicit `dir="rtl" lang="fa"` (for Persian) or `dir="ltr" lang="en"` (for English) on `<html>`. Use CSS logical properties (`margin-inline`, `padding-inline`, `border-start-start-radius`, `inset-inline-start`) so components mirror automatically. Isolate code, formulas, and numeric tokens with `dir="ltr"` and `unicode-bidi: isolate`.
- **Responsive Viewport**: Include `<meta name="viewport" content="width=device-width, initial-scale=1">` and keep touch targets >= `44px` (`48px` ideal).
- **Deterministic Validation**: Validate every generated widget with `python3 scripts/validate_widget.py <widget.html>` (add `--rtl` for RTL widgets and `--strict` to verify full MD3 Expressive + anti-slop craft compliance).

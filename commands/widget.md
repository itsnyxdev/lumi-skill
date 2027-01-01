# `/lumi-widget` — Interactive Learning Widgets (M3 Expressive)

Generate zero-dependency, single-file interactive HTML learning widgets inspired by **Material Design 3 Expressive** ([next.md3.io](https://next.md3.io/)) to complement static SVG diagrams (`/lumi-map`).

Widgets are **topic-native and composable** — never force every subject into a fixed 3-tab shell.

## Composable Blueprints & Custom Mode

Pick a starting blueprint — or freely compose a custom micro-app tailored to the subject:

- **Parameter & Formula Lab**: Expressive thick/centered/range sliders, live SVG/Canvas plots, and preset Split Buttons.
- **Algorithm / Process Tracer**: Step-by-step playback, state inspector, and highlighted data structures or flows.
- **Interactive Concept Canvas**: Clickable SVG diagram/anatomy/map with Filter Chips and detail cards/sheets.
- **Compare & Trade-off Studio**: Side-by-side tonal cards, Filter Chips, and scenario Switches.
- **Active-Recall Drill & Builder**: Ordering, matching, construction, or prediction checks with wavy progress and Snackbar feedback.
- **Custom Domain Micro-App**: Design a bespoke topic-native interactive tool (e.g., logic-gate sandbox, grammar builder, titration/vector simulator, regex/SQL matcher) by mixing primitives from [references/widget-components.md](../references/widget-components.md).

## Layout Shells

Choose the shell that best fits the concept: **Single-Stage Studio**, **Split Workbench** (2-column controls + live stage), **Guided Sequence Flow**, or **Multi-View Workspace** (only when genuinely distinct views are needed).

## Execution Steps

Follow [workflows/widget-generation.md](../workflows/widget-generation.md), [references/widget-guidelines.md](../references/widget-guidelines.md), and [references/widget-components.md](../references/widget-components.md):
1. Check defaults via `python3 scripts/lumi_config.py show`.
2. Ground all explanations and check feedback in source material (or label `MODEL_GENERATED`).
3. Design a topic-native widget: choose the Layout Shell, Blueprint (or Custom Domain Micro-App), and only the MD3 Expressive components that serve the concept.
4. Build a single self-contained `.html` file with one domain-owned signature element, open-canvas header (no nested card soup or eyebrow pills), the M3 Expressive tonal surface ladder (no `#000`, `100dvh`, `clamp()`, `44px` tap targets, `:focus-visible`, inline SVG icons), localized grounding labels (`data-grounding="..."`, no leaked jargon), RTL/LTR logical CSS + BiDi safety, [mandatory motion and visual rules](../references/widget/DESIGN.md), and zero external CDN links.
5. Validate with `python3 scripts/validate_widget.py <widget.html> --strict` (add `--rtl` for Persian/Arabic widgets).

Inline [night surfaces](../references/widget/dark-surfaces.css). Typeset all equations as offline MathML, including live values and dialogs. Verify grouping and RTL in both themes.

Report the animation inventory (element, property, token, reason and conventions). Check slow playback and reduced motion in a browser before delivery.

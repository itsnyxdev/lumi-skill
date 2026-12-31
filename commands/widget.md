# `/lumi-widget` — Interactive Learning Widgets (M3 Expressive)

Generate zero-dependency, single-file interactive HTML learning widgets inspired by **Material Design 3 Expressive** to complement static SVG diagrams (`/lumi-map`).

## Supported Patterns

- **Parameter Explorer**: Live sliders and inputs demonstrating cause-and-effect.
- **Step-by-Step Stepper**: Next/Prev walkthroughs for algorithms, derivations, or processes.
- **Interactive Drill / Flashcard**: Flippable cards, predictions, and quick diagnostic checks.

## Execution Steps

Follow [workflows/widget-generation.md](../workflows/widget-generation.md) and [references/widget-guidelines.md](../references/widget-guidelines.md):
1. Check defaults via `python3 scripts/lumi_config.py show`.
2. Ground all explanations and check feedback in source material (or label `MODEL_GENERATED`).
3. Build a single self-contained `.html` file with M3 Expressive tonal colors, built-in Light/Dark toggle, RTL/LTR BiDi safety, and zero external CDN links.
4. Validate with `python3 scripts/validate_widget.py <widget.html>` (and `--rtl` for Persian/Arabic widgets).

# Workflow: Interactive Learning Widget Generation

1. **Check Config & Ground Content**:
   - Run `python3 scripts/lumi_config.py show` to respect language (`explain_lang`, `translation_target_lang`), `bilingual_terms`, and palette defaults.
   - Ground concepts in the provided source material (using [references/source-grounding.md](../references/source-grounding.md)), or mark `MODEL_GENERATED` when no source is provided.
2. **Choose SVG vs Interactive Widget**:
   - Use **`/lumi-map`** ([visual-generation.md](./visual-generation.md)) for **static** concept maps, hierarchies, and printable diagrams (`.svg`).
   - Use **`/lumi-widget`** for **interactive** cause-and-effect exploration, step-by-step walkthroughs, or active-recall drills (single-file `.html`).
3. **Select Widget Pattern**:
   - **Parameter Explorer** (sliders/inputs + live output)
   - **Step-by-Step Stepper** (Next/Prev state walkthrough)
   - **Interactive Drill / Flashcard** (prediction + instant feedback)
4. **Author Single-File M3 Expressive HTML**:
   - Follow [references/widget-guidelines.md](../references/widget-guidelines.md): M3 tonal color roles derived from the active Lumi palette, built-in Light/Dark toggle, expressive pill/card radii & segmented morphing, pure-CSS spring motion with `prefers-reduced-motion`, full RTL/LTR & BiDi isolation, and zero external dependencies.
   - Ensure the **Manipulate / Predict -> Observe -> Check understanding** loop is clearly structured.
5. **Validate Deterministically**:
   - Run `python3 scripts/validate_widget.py <widget.html>` (add `--rtl` for Persian/Arabic RTL widgets).
   - Fix any reported errors before presenting or delivering the widget.

# Workflow: Interactive Learning Widget Generation

1. **Check Config & Ground Content**:
   - Run `python3 scripts/lumi_config.py show` to respect language (`explain_lang`, `translation_target_lang`), `bilingual_terms`, and palette defaults.
   - Ground concepts in the provided source material (using [references/source-grounding.md](../references/source-grounding.md)), or mark `MODEL_GENERATED` when no source is provided.
2. **Choose SVG vs Interactive Widget**:
   - Use **`/lumi-map`** ([visual-generation.md](./visual-generation.md)) for **static** concept maps, hierarchies, and printable diagrams (`.svg`).
   - Use **`/lumi-widget`** for **interactive** cause-and-effect exploration, simulations, step-by-step tracers, or custom domain sandboxes (single-file `.html`).
3. **Design Topic-Native Widget Architecture** *(Do NOT default to a rigid 3-tab box)*:
   - **Pick a Layout Shell** from [references/widget-guidelines.md](../references/widget-guidelines.md): `Single-Stage Studio`, `Split Workbench`, `Guided Sequence Flow`, or `Multi-View Workspace`.
   - **Pick a Blueprint or Custom Domain Micro-App**: `Parameter & Formula Lab`, `Algorithm / Process Tracer`, `Interactive Concept Canvas`, `Compare & Trade-off Studio`, `Active-Recall Drill & Builder`, or a bespoke `Custom Domain Micro-App` tailored to the topic.
   - **Select Components**: Pick only the MD3 Expressive primitives needed from [references/widget-components.md](../references/widget-components.md) (e.g., Connected Button Group, Split Button, Expressive Thick/Centered Slider, Wavy Progress, Switch, Filter Chips, Cards, Native `<dialog>`, Snackbar).
4. **Author Single-File MD3 Expressive HTML (Anti-Slop Clean)**:
   - Follow [references/widget-guidelines.md](../references/widget-guidelines.md): declare **one** domain-owned signature element (`<!-- signature: ... -->`), use the 6-step `surface-container-*` tonal ladder with an open-canvas header (no nested bordered card soup or eyebrow pills), `color-mix()` state layers using `--md-sys-color-scrim` (never `#000`), `100dvh`, `clamp()` headings, `44px` tap targets, `:focus-visible` accent rings, consistent inline SVG icons (`stroke-width: 1.75`), [mandatory motion and visual rules](../references/widget/DESIGN.md), logical RTL/LTR CSS with BiDi isolation, and zero external dependencies.
   - Keep learner-facing copy clean and domain-native: store machine grounding tags in `data-grounding="..."` attributes and never leak scaffolding jargon (`MD3 Expressive`, `Custom Domain Micro-App`, raw `MODEL_GENERATED`) into visible prose.
   - Structure the **Manipulate / Predict -> Observe -> Check Understanding** loop naturally for the topic (inline, via `<dialog>`, or as a challenge mode).
5. **Validate Deterministically**:
   - Run `python3 scripts/validate_widget.py <widget.html> --strict` (add `--rtl` for Persian/Arabic RTL widgets) to verify M3 Expressive tokens, dark mode, and anti-slop craft checks.
   - Fix any reported errors before presenting or delivering the widget.

Inline [night surfaces](../references/widget/dark-surfaces.css). Typeset all equations as offline MathML, including live values and dialogs. Verify grouping and RTL in both themes.

Report the animation inventory (element, property, token, reason and conventions). Check slow playback and reduced motion in a browser before delivery.

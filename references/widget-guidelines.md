# Material Design 3 Expressive Guidelines for `/lumi-widget`

Lumi interactive learning widgets are **single-file, zero-dependency, offline-safe HTML** artifacts inspired by **Material Design 3 Expressive**. They complement static SVG diagrams (`/lumi-map`) by turning concepts into tactile active-learning experiences.

---

## 1. Active Learning Loop (Mandatory)

Every widget must guide the learner through:
1. **Manipulate / Predict**: Change a parameter, step through a state, or choose a hypothesis before revealing the outcome.
2. **Observe**: Update the visual representation, metrics, or explanation immediately.
3. **Check Understanding**: Provide a quick diagnostic prompt or self-check with immediate, source-grounded feedback.

Tag factual claims clearly (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, or `[Source: ...]`).

---

## 2. Core Widget Patterns

1. **Parameter Explorer**: Thick M3 Expressive sliders or numeric inputs showing live cause-and-effect (e.g., Big-O growth, physics kinematics, probability distributions, supply/demand).
2. **Step-by-Step Stepper**: Connected Prev / Next controls walking through algorithms, proofs, or biological/engineering cycles with state highlights.
3. **Interactive Drill / Flashcard**: Flippable cards, matching pairs, or micro-quizzes with instant feedback and rationale.

---

## 3. M3 Expressive Color Roles (Light & Dark)

Derive widget colors from the active Lumi palette (`sky`, `matcha`, `latte`, `berry`, `coral`, or a template signature palette) using M3 tonal surface tokens and support a built-in **Light / Dark toggle** (`data-theme="light"` | `"dark"`):

- `--md-sys-color-surface`
- `--md-sys-color-surface-container-low`
- `--md-sys-color-surface-container`
- `--md-sys-color-surface-container-high`
- `--md-sys-color-primary` / `--md-sys-color-on-primary`
- `--md-sys-color-primary-container` / `--md-sys-color-on-primary-container`
- `--md-sys-color-secondary-container` / `--md-sys-color-on-secondary-container`
- `--md-sys-color-tertiary-container` / `--md-sys-color-on-tertiary-container`
- `--md-sys-color-outline-variant`
- `--md-sys-color-error-container` / `--md-sys-color-on-error-container`

Never hardcode unreadable low-contrast text on tonal containers.

---

## 4. Expressive Shape & Morphing

- Outer widget cards: `border-radius: 24px` to `28px`.
- Nested tonal panels: `border-radius: 16px` to `20px`.
- Action buttons, chips, and badges: full pill (`border-radius: 9999px`).
- **Connected Segmented Controls**: Group mode tabs inside a soft pill container; morph the active segment's radius smoothly (`9999px` -> `12px`) to give tactile M3 Expressive emphasis.
- **Expressive Thick Sliders**: Tall rounded track (`10px–12px`) with live value bubble and high-contrast thumb.

---

## 5. Spring Motion & Reduced Motion

- Spatial transitions (tabs, cards, steppers, thumbs): `cubic-bezier(0.34, 1.56, 0.64, 1)`.
- Effects transitions (color, opacity, surface tint): `cubic-bezier(0.2, 0, 0, 1)`.
- Always include `@media (prefers-reduced-motion: reduce)` to disable non-essential transitions and animations.

---

## 6. Hard Technical Constraints

- **Single self-contained `.html` file**: Inline all CSS inside `<style>` and all JS inside `<script>`.
- **Zero external dependencies**: No `npm`/React/Vite, no external `<script src="http...">`, no `<link href="http...">`, no `@import url("http...")`, and no `//cdn...` URLs.
- **RTL & LTR First-Class**: Set explicit `dir="rtl" lang="fa"` (for Persian) or `dir="ltr" lang="en"` (for English) on `<html>`. Isolate code, math, and technical expressions with `dir="ltr"` and `unicode-bidi: isolate`.
- **Responsive Viewport**: Include `<meta name="viewport" content="width=device-width, initial-scale=1">` so widgets work in desktop browsers, mobile screens, and inline agent renderers.
- **Deterministic Validation**: Always validate generated widgets with `python3 scripts/validate_widget.py <widget.html>`.

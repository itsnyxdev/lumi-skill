# Lumi learning widgets

VARIANCE 6 · MOTION 5 · DENSITY 5

**Signature — change one input and see its consequence in the subject itself.**
Carry the same signal through each step and reset. In logic, illuminate the wire and match its truth row. In search, narrow the interval and mark its midpoint. Keep the result readable without motion or color.

Use the [Lumi palette and typography](../widget-guidelines.md) with one active accent per theme. Start from sky ink #0369A1 for actions and focus, graphite #10161F for text. Use Vazirmatn with system sans fallback, tabular monospace for measurements. Body ≥1rem, lines ≤65ch. Keep Persian tracking natural. Use weight and a fluid heading scale.

Place a question above the working surface. Use whitespace inside it, reserve shadows for overlays. Collapse columns below 768px. Keep 44px hit areas around smaller visual shapes. Above each input place a persistent label, below it a specific recovery action on error. Empty views teach the first action. Reserve actual layout dimensions while loading. Skip artificial loaders for synchronous data.

Never use invented statistics, generic hero copy, neon, gradient headings, emoji controls, Inter, pure black, repeated card grids or decorative movement.

## Night surfaces

Inline [dark-surfaces.css](dark-surfaces.css) after the palette rules, before high contrast. Lumi uses the static AndroidX baseline in dark mode. Palette choice changes accents. Keep the same neutral foundation through palette changes. This is one baseline, not a requirement for all dynamic Material schemes.

Use N4 for inset plots, N6 for the canvas and dim surface, N10 for the work area, N12 for controls, N17 for raised panels, N22 for the highest container and N24 for bright surfaces. Text uses N90 or NV80. Outlines use NV60 and NV30. Check every palette, high contrast and hover in both themes.

Sources — AndroidX [role assignments](https://android.googlesource.com/platform/frameworks/support/+/HEAD/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/ColorDarkTokens.kt) and [palette values](https://android.googlesource.com/platform/frameworks/support/+/HEAD/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/PaletteTokens.kt), Apache-2.0.

## Equations

Typeset every mathematical expression offline as native MathML. Convert input TeX at authoring time. Reserve code styling for source code. Use `<math dir="ltr">` with bidi isolation, `display="block"` for derivations and structural operators, fractions, powers and indices. Include a nearby explanation in the learner's language. Keep the math font and inherit the current ink color.

For live formulas update numeric nodes via textContent or clone trusted MathML templates for different structures. Never inject learner input as markup. Check the rendered formula at the smallest width and after changing inputs, including dialogs, in both themes. Check the scope of radicals, negation and grouping visually.

## Motion contract

Inline [tokens](motion.css) and the relevant [offline springs](motion.js) in the single file. No external runtime. Durations are sampled project values (mass 1, settlement 0.1%), not published Google timings. Each CSS property takes its own matching duration and curve. Use explicit properties only. Prefer transform and opacity. Reserve space for overshoot. Unsupported linear() means instant state.

FS/DS/SS are fast/default/slow spatial for geometry (including corners), FE/DE/SE are their monotone effects counterparts for opacity, color and shadow. Fast covers controls, default partial screens, slow full screens. The overrides below win (androidx d7a195c7, supplied mapping). Use JS springs with retained velocity for gestures, drag and interruptible changes. Reduced motion snaps geometry, stops loops and retains only a short FE fade. Ask for missing values.

| Element | Property and token | Reason |
|---|---|---|
| Button, icon, split | corners DE | press and return |
| Toggle | corners and border width FS, color DE | invert round/square when selected |
| Connected group | width FS | press grows 15%, siblings share cost |
| Segmented | selection FS, check opacity DE and scale FS | confirm selection |
| FAB, extended | width FS and opacity DE in, DS and FE out | expand and collapse |
| FAB menu | item width and toggle FS, opacity FE, stagger SE | sequence actions |
| Chip | corners FS, entry expansion FS and fade DE | selection and entry |
| Checkbox | mark DS, color FE or DE by state | confirm |
| Radio | dot FS, color DE | choose |
| Switch | thumb FS | change state |
| Text field | floating label FS if required, color FE, opacity FE or SE | focus |
| Search | fullscreen expansion SS, collapse DS, contained FS both ways | change scope |
| Tabs | indicator and scroll DS, color DE or FE | follow selection |
| Navigation bar, short rail | indicator size FS, opacity and color DE | selection |
| Navigation item | indicator and icon position DS, text color DE | selection |
| Wide rail | width DS (modal FS), fade DE | expose labels |
| Drawer | open DS, close FE | show navigation |
| Top app bar | color and snap DE | scroll |
| Bottom app bar | snap FS | scroll |
| Floating toolbar | expand and collapse FS | reveal tools |
| Bottom sheet | show and drag DS, hide FE, scrim DE | modal focus |
| Menu | scale FS, fade FE, item shape FS | open and focus |
| Tooltip, snackbar | scale FS, opacity FE | transient feedback |
| List item | shape and elevation FS, color DE | selection |
| Date picker | day color DE, position DS, fade in DE, out FE | switch view |
| Time picker | DS, screen change DE | adjust time |
| Pull to refresh | DE | refresh |
| Loading morph | ratio 0.6, stiffness 200 | special indicator |
| Continuous progress | linear rotation and travel | constant rate |
| Page navigation | linear fade out 90ms then fade in 210ms | sequential change |

Only page fades and progress indicators may use fixed times. Do not infer a missing curve or period.

### Project conventions and sample inventory

| Element | Property and token | Reason |
|---|---|---|
| Slider | immediate pointer tracking | direct manipulation |
| Determinate wave | width immediate | reflect exact step |
| Search cells | instantaneous state | preserve exact interval |
| Tool, choice, split and group buttons | fill, text or border color DE | show hover, answer and selection |
| Palette swatch (custom) | border color FE | mark active palette |
| Filter chip | corners FS, text, fill and border FE | toggle challenge or contrast |
| Logic switch | thumb position, size and icon scale FS, icon opacity, track, thumb and border colors FE | show input bit |
| Settings and preset menus | entry scale FS, opacity FE | expose options |
| Logic snackbar | scale FS, opacity FE | announce feedback |
| Dialog, truth table, live graph and wire paths (custom) | immediate | match current input exactly |
| Dialog, card, carousel, accordion, table, scroll reveal, custom | geometry FS/DS/SS and effects FE/DE/SE by extent if animated | project convention, report each use |
| Reduced motion | opacity FE only | keep feedback |

Use one shorthand per declaration with comma-separated entries, each written as property or animation name, duration variable, curve variable. Use explicit progress or page selectors for timing exceptions.

For each delivery list element, property, token and reason, explicitly identifying conventions. Scan CSS and JS for unpaired timings, blanket transitions, literal times and non-spring easing. Test slowed playback, rapid reversal, keyboard, narrow RTL and reduced motion in a browser.

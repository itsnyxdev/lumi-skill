# Chalk · Worked problems

Chalk is for a teacher handing out a solution that students can annotate and photocopy. A learner can cover the calculations and reconstruct them from the reasons. For a compact formula index use Spark. For extended reading use Breeze.

## Reading order

1. Start with a question and its conditions. Give each sheet enough context to circulate separately.
2. Place a short reason at the reading edge of each step. Align the calculation with it and keep every equation left to right. Below 680 px, read the reason before its calculation.
3. Mark the result once with a rule. State the meaning of the sign and the units.
4. Change one condition for independent practice. Leave writing space and put the answer key away from the prompt.

Definitions belong next to the first use. Put a warning at the exact step where the mistake occurs. Use direct words for these roles so students never need a border legend.

## Type and paper

- Set both languages in [Sahel](https://github.com/rastikerdar/sahel-font). Use Black (900) for headings and Regular (400) for prose. The two WOFF2 files load from Sahel’s upstream repository through jsDelivr. Code uses the system monospace.
- A4 portrait. Reserve 20 mm at the binding edge, 16 mm at the outer edge, 16 mm above and 18 mm below. Keep a reason and its calculation together across page breaks.
- Print Persian at 12 pt on 21 pt, English at 11.5 pt on 17 pt. Preserve Persian half-spaces and isolate Latin variables with `<bdi dir="ltr">`.
- Graphite is locked. Paper, diagram nodes and table surfaces stay white. Use black for the strongest text and #4A4A4A for secondary information. Keep plot labels next to the curve or axis they identify.

## Authoring

For ordinary Markdown exports, use a two-column table inside an example. Backticks isolate each calculation. See [the Persian source](design/example-fa.md) and [the English source](design/example-en.md). HTML exports reference both faces on jsDelivr.

For the complete sheet layout, start with [Persian](sample-rtl.html) or [English](sample-ltr.html). Keep the HTML next to `template.css` and `fonts.css`. The unsuffixed HTML files mirror English for existing tools.

## Diagrams

Use the shared `--diag-*` tokens for inline SVG. Provide a title, a description and a caption that explains the observation. For Mermaid, use this configuration.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: 'Sahel, sans-serif',
    fontSize: '15px',
    background: '#FFFFFF',
    primaryColor: '#FFFFFF',
    primaryBorderColor: '#000000',
    primaryTextColor: '#000000',
    secondaryColor: '#FFFFFF',
    secondaryBorderColor: '#4A4A4A',
    secondaryTextColor: '#1A1A1A',
    tertiaryColor: '#FFFFFF',
    tertiaryBorderColor: '#000000',
    tertiaryTextColor: '#000000',
    lineColor: '#1A1A1A',
    clusterBkg: '#FFFFFF',
    clusterBorder: '#4A4A4A',
    textColor: '#1A1A1A'
  }
});
```

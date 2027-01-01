# Sketch | Engineering drawing workbook

Use Sketch when a learner needs to draw, measure and check a result. The four A4 sheets share a drawing origin. Align the paper edges against a light source to compare a construction with the key.

## Drawing geometry

The sample reserves 170 × 130 mm for the drawing. A 5 mm pitch gives 34 columns and 26 rows. The plate starts 45 mm from the left and 40 mm above the bottom. Keep physical coordinates independent of text direction. Mirror the reading order of instructions and tables only.

Print at 100% on A4. Check the 50 mm line with a ruler before using the grid. A narrow screen scales the diagram for reading, so take measurements from the printed sheet.

Use a ruled answer for calculations, a square grid for locating centres, and an open field for reconstruction. Keep the short prompt with its field. For longer tasks, move background material to a preceding sheet. Preserve the scale of the drawing.

## Type and ink

Noto Kufi Arabic 700 sets Persian headings. Vazirmatn 400 sets instructions and Vazirmatn 700 sets Latin headings. The declarations in [fonts.css](fonts.css) reference versioned CDN files. Isolate dimensions, coordinates and code left to right. Use system monospace for code.

Use dark ink #152838 for the finished contour and cobalt #195594 for construction. Distinguish axes, hidden edges and contours by stroke pattern as well as colour. Limit the grid to the working area. Reserve the title block for information needed to identify or check the drawing.

## Diagram theme

Use dimensioned SVG for measured geometry. Mermaid is for supporting diagrams with no physical scale.

```js
mermaid.initialize({
  theme: 'base',
  themeVariables: {
    fontFamily: 'Vazirmatn, sans-serif',
    background: '#FFFFFF',
    primaryColor: '#E8F2FC',
    primaryBorderColor: '#195594',
    primaryTextColor: '#152838',
    secondaryColor: '#EDF3F6',
    secondaryBorderColor: '#334E68',
    secondaryTextColor: '#152838',
    tertiaryColor: '#FFEDD5',
    tertiaryBorderColor: '#9A3412',
    tertiaryTextColor: '#152838',
    lineColor: '#46586C',
    textColor: '#152838'
  }
});
```

See the [Persian editorial brief](design/DOC.md), [Persian sample](sample-rtl.html), [English sample](sample-ltr.html).

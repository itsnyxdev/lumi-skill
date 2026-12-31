# Workflow: Visual & Concept Map Generation

1. **Extract Relationships**: Identify concepts, hierarchy, and edges strictly from sources (or clearly mark `SUPPLEMENTARY`).
2. **Build Specification**: Define nodes, directed/undirected edges, and labels before drawing.
3. **Render SVG**: Produce clean, accessible SVG following [references/svg-guidelines.md](../references/svg-guidelines.md).
4. **Validate**: Run `python3 scripts/validate_svg.py <diagram.svg>` and verify zero XML/dimension errors.

> Need an interactive simulation, stepper, or drill instead of a static diagram? Use **`/lumi-widget`** ([widget-generation.md](./widget-generation.md)).

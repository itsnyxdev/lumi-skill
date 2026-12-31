# `/lumi-create` — Generate Educational Materials

Create structured study materials from sources or topics.

## Supported Output Types

- Educational textbook chapters (objectives, prerequisites, definitions, formulas, worked examples, exercises, summary, references)
- Exam revision notes (no fabricated exam predictions)
- Conceptual study notes (why it exists, how it works, relations, limitations)
- Practice workbooks (answers kept separate when requested)
- Bilingual learning materials (e.g., Persian-English with glossary)
- Formula sheets, cheat sheets, glossaries, comparison tables, study guides

## Execution Steps

Follow [workflows/content-generation.md](../workflows/content-generation.md):
1. Check defaults via `python3 scripts/lumi_config.py show` (explicit chat instructions override config).
2. Analyze provided sources with [workflows/source-analysis.md](../workflows/source-analysis.md) (clean text via `scripts/extract_source.py`; OCR/visual content defaults to the host agent's own Vision engine).
3. Clarify target format, depth, language, template (`breeze` | `folio` | `spark` | `chalk` | `sketch` | `margin`), and palette (`signature` or shared palette) only if ambiguous or set to `ask`.
4. Generate grounded content (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`).
5. Export using `scripts/export_document.py --template <name> --palette <name>` as an optional RTL-ready baseline/fallback, or use a user/agent-chosen renderer (Typst, LaTeX, Pandoc, Playwright/Chrome, or another PDF skill) mirroring [templates/DESIGN.md](../templates/DESIGN.md) per `export_mode`.
6. Run `scripts/generate_report.py` per `generation_report` (`substantial` | `always` | `never`).

# `/lumi-translate` — Educational Translation

Translate educational content while preserving technical accuracy, notation, and structure.

## Usage

`/lumi-translate <source> [--to fa|en|...] [--mode FAITHFUL|EDUCATIONAL|SIMPLIFIED|EXPLAINED|BILINGUAL]`

## Execution Steps

Follow [workflows/translation.md](../workflows/translation.md):
1. Check `translation_target_lang`, `bilingual_terms`, and `export_mode` via `python3 scripts/lumi_config.py show` when not explicitly passed in the command.
2. Extract source text and structure via [workflows/source-analysis.md](../workflows/source-analysis.md).
3. Apply the requested translation mode (default: `EDUCATIONAL`).
4. Preserve formulas, code, citations, and tables; flag ambiguous passages (`UNCERTAIN`).
5. For Persian (`fa`), follow [references/persian-typography.md](../references/persian-typography.md) and export RTL output using `scripts/export_document.py --rtl` (optional baseline/fallback) or a user/agent-chosen renderer (Typst, LaTeX, Pandoc, Playwright/Chrome) per `export_mode`.

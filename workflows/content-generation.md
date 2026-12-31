# Workflow: Educational Content Generation

1. **Check Config & Analyze Sources**:
   - Check active preferences via `python3 scripts/lumi_config.py show` (`export_mode`, `default_export_format`, `default_template`, `default_palette`, `explain_lang`, `bilingual_terms`, `generation_report`). Explicit chat instructions always override config.
   - Run [source-analysis.md](./source-analysis.md) on provided inputs (or note `MODEL_GENERATED` mode if no source was supplied).
2. **Confirm Output Type & Scope**:
   - Textbook chapter, exam revision notes, chapter summary, conceptual study notes, practice workbook, bilingual material, or cheat/formula sheet.
   - Confirm target language (including Persian RTL) and whether solutions should be separated from exercises.
3. **Draft with Grounding**:
   - Apply [references/source-grounding.md](../references/source-grounding.md): tag or distinguish `SOURCE_SUPPORTED`, `DERIVED`, and `SUPPLEMENTARY` material.
   - Apply [references/persian-typography.md](../references/persian-typography.md) for Persian or bilingual outputs.
   - Never fabricate exam predictions or missing source sections.
4. **Export & Validate**:
   - `scripts/export_document.py` is an **optional RTL-ready baseline/fallback**, not a hard requirement. Honor `export_mode`, `default_template`, and `default_palette`:
     - `internal`: export via `python3 scripts/export_document.py --template <name> --palette <name>` (`.md`, `.html`, or runtime-probed `.docx`/`.pdf`).
     - `agent_choice`: select the best available renderer (e.g., Typst, LaTeX, Pandoc, Playwright/Chrome, another PDF skill, or `export_document.py` as fallback), mirroring [templates/DESIGN.md](../templates/DESIGN.md).
     - `ask`: for plain `.md` output proceed directly; for formatted exports (`.pdf`, `.docx`, styled `.html`), ask whether to use `scripts/export_document.py` or a richer host/external renderer, and confirm template/palette when set to `ask`.
   - Every renderer must preserve Lumi's structure, source-grounding tags, semantic template/palette tokens ([templates/DESIGN.md](../templates/DESIGN.md)), and Persian/RTL typography rules.
   - Run [quality-audit.md](./quality-audit.md) and emit `generation-report.md` according to `generation_report` (`substantial` | `always` | `never`).

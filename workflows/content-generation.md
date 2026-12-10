# Workflow: Educational Content Generation

1. **Analyze Sources**: Run [source-analysis.md](./source-analysis.md) on provided inputs (or note `MODEL_GENERATED` mode if no source was supplied).
2. **Confirm Output Type & Scope**:
   - Textbook chapter, exam revision notes, chapter summary, conceptual study notes, practice workbook, bilingual material, or cheat/formula sheet.
   - Confirm target language (including Persian RTL) and whether solutions should be separated from exercises.
3. **Draft with Grounding**:
   - Apply [references/source-grounding.md](../references/source-grounding.md): tag or distinguish `SOURCE_SUPPORTED`, `DERIVED`, and `SUPPLEMENTARY` material.
   - Apply [references/persian-typography.md](../references/persian-typography.md) for Persian or bilingual outputs.
   - Never fabricate exam predictions or missing source sections.
4. **Export & Validate**:
   - Export via `python3 scripts/export_document.py` (`.md`, `.html`, or runtime-probed `.docx`/`.pdf`).
   - Run [quality-audit.md](./quality-audit.md) and emit `generation-report.md` for substantial outputs.

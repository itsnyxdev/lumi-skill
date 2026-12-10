# Feature Specification: Educational Content & Translation (v0.2.0)

**Feature Branch**: `feat/v0.2.0-educational-content`  
**Created**: 2026-12-10  
**Status**: Approved  
**Source**: `LUMI.md` §7, §8, §15, §18, §21, §26 (Phase 2)

## User Scenarios & Testing

### User Story 1 — Educational Content & Summaries (Priority: P1)
A learner invokes `/lumi-create` or `/lumi-summary` to generate textbooks, exam revision notes, conceptual study notes, practice workbooks, formula sheets, or multi-depth summaries.
- **Acceptance**:
  1. `commands/create.md` and `commands/summary.md` cover all `LUMI.md` §7 output types and summary depths.
  2. Generated content preserves source grounding (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`) and never invents exam predictions.

### User Story 2 — Educational Translation & Persian Support (Priority: P1)
A learner invokes `/lumi-translate` to translate study material with mode selection (`FAITHFUL`, `EDUCATIONAL`, `SIMPLIFIED`, `EXPLAINED`, `BILINGUAL`).
- **Acceptance**:
  1. `commands/translate.md`, `workflows/translation.md`, and `references/persian-typography.md` enforce natural Persian prose, ZWNJ half-space (`\u200c`), RTL layout, bidirectional math/Latin handling, and terminology consistency.
  2. `scripts/export_document.py` generates valid Markdown and RTL-aware HTML (`dir="rtl"`, `lang="fa"`, mixed-script `unicode-bidi` CSS) and probes optional `weasyprint`/`python-docx` before claiming PDF/DOCX export.

### User Story 3 — Multi-Source Notes Organization (Priority: P2)
A learner invokes `/lumi-notes` to combine textbooks, lecture slides, and personal notes.
- **Acceptance**:
  1. `commands/notes.md` enforces provenance labels (`PRIMARY_SOURCE`, `SECONDARY_SOURCE`, `PERSONAL_NOTE`) and surfaces source conflicts without silently overriding textbooks with personal notes.

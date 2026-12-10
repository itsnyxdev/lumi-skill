# Feature Specification: Active Learning, Flashcards & Visuals (v0.4.0)

**Feature Branch**: `feat/v0.4.0-active-learning`  
**Created**: 2026-12-10  
**Status**: Approved  
**Source**: `LUMI.md` §9, §10, §11, §12, §21, §26 (Phase 4)

## User Scenarios & Testing

### User Story 1 — Flashcards & Anki Export (Priority: P1)
A learner invokes `/lumi-cards` to generate active-recall flashcards and export them.
- **Acceptance**:
  1. Cards follow `LUMI.md` §9.3 quality rules (one concept per card, unambiguous, source-attributed).
  2. `scripts/generate_anki.py` supports `.tsv`, `.csv`, `.txt`, `.json` via stdlib, deduplicates exact/normalized duplicates, preserves Persian RTL, and probes `genanki` before claiming `.apkg` support (never renaming CSV/JSON to `.apkg`).

### User Story 2 — Quizzes & Progressive Practice (Priority: P1)
A learner invokes `/lumi-quiz` or `/lumi-practice`.
- **Acceptance**:
  1. `/lumi-quiz` distinguishes original generated questions, source-extracted questions, and verified past exam questions (never inventing past exams).
  2. `/lumi-practice` enforces 5 progressive assistance levels (hint → conceptual guidance → partial → step-by-step → full solution) without revealing full solutions prematurely.

### User Story 3 — Concept Maps & SVG Validation (Priority: P2)
A learner invokes `/lumi-map` to generate a concept map, flowchart, or diagram.
- **Acceptance**:
  1. `references/svg-guidelines.md` and `workflows/visual-generation.md` require source-grounded relationships (no fabricated data).
  2. `scripts/validate_svg.py` validates SVG XML structure, `<svg>` root, and dimensions.

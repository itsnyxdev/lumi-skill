# Feature Specification: Core Infrastructure & Foundation (v0.1.0)

**Feature Branch**: `feat/v0.1.0-core-infrastructure`  
**Created**: 2026-12-10  
**Status**: Approved  
**Source**: `LUMI.md` §4, §16, §17, §19, §21, §26 (Phase 1), §28

## User Scenarios & Testing

### User Story 1 — Discover & Invoke Lumi Skill (Priority: P1)
A user opens the repository in Antigravity (or another Agent Skills–compatible harness) and invokes `/lumi-help` or asks about Lumi's capabilities.
- **Acceptance**:
  1. `SKILL.md` exists at repository root and passes `agentskills.io` schema validation.
  2. `.agents/skills/lumi` resolves to the repository root without duplicating files.
  3. `/lumi-help` lists only commands implemented in v0.1.0 (`/lumi-help`, `/lumi-analyze`, `/lumi-audit`, `/lumi-report`).

### User Story 2 — Analyze Learning Sources with Grounding & Extraction Status (Priority: P1)
A learner provides a source file (Markdown, plain text, HTML, or PDF/DOCX if optional tools exist) via `/lumi-analyze`.
- **Acceptance**:
  1. `scripts/extract_source.py` probes available extractors at runtime.
  2. Each segment/page receives an explicit status (`EXTRACTED`, `OCR_PROCESSED`, `PARTIALLY_READABLE`, `UNREADABLE`, `VISUAL_ONLY`, `NEEDS_REVIEW`).
  3. Unsupported or unreadable inputs are never fabricated or silently skipped; limitations are reported explicitly.

### User Story 3 — Audit Coverage & Generate Processing Report (Priority: P2)
A learner runs `/lumi-audit` or `/lumi-report` on extracted/generated material.
- **Acceptance**:
  1. `references/source-grounding.md` and `commands/audit.md` define coverage statuses (`FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, `UNREADABLE`, `NOT_APPLICABLE`, `NEEDS_REVIEW`) and information classification (`SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, `UNVERIFIED`, `UNCERTAIN`).
  2. `scripts/generate_report.py` produces a valid `generation-report.md` matching `LUMI.md` §19.1.

## Functional Requirements

- **FR-001**: Root `SKILL.md` MUST satisfy `agentskills.io` frontmatter (`name: lumi`, `description` ≤ 1024 chars, `license`, `metadata`).
- **FR-002**: No nested `lumi/` Skill directory may exist inside the repository.
- **FR-003**: `commands/` MUST contain `help.md`, `analyze.md`, `audit.md`, and `report.md`.
- **FR-004**: `references/` MUST contain `source-grounding.md`, `quality-standards.md`, and `document-formats.md`.
- **FR-005**: `workflows/` MUST contain `source-analysis.md` and `quality-audit.md`.
- **FR-006**: `scripts/validate_skill.py` MUST validate `SKILL.md` frontmatter, relative links, and absence of nested duplicate Skills.
- **FR-007**: `scripts/extract_source.py` MUST extract `.txt`, `.md`, `.html` using Python stdlib and probe optional PDF/DOCX libraries gracefully.
- **FR-008**: `scripts/generate_report.py` MUST emit `generation-report.md` from structured JSON input.

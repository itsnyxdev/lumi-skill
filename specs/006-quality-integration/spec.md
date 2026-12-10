# Feature Specification: Advanced Quality & Integration (v0.6.0)

**Feature Branch**: `feat/v0.6.0-quality-integration`  
**Created**: 2026-12-10  
**Status**: Approved  
**Source**: `LUMI.md` §15.2, §17, §24, §26 (Phase 6), §27, §29

## User Scenarios & Testing

### User Story 1 — Deterministic Coverage Audit (Priority: P1)
A learner or educator runs `/lumi-audit` to compare a source extraction JSON against generated study material.
- **Acceptance**:
  1. `scripts/audit_coverage.py` inspects every source segment against the generated output and assigns `FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, or `UNREADABLE`.
  2. `UNREADABLE` segments are excluded from coverage claims and surfaced for manual review.
  3. Measured counts are reported cleanly without invented percentages.

### User Story 2 — End-to-End Integration & Platform Documentation (Priority: P1)
A user installs or validates Lumi across supported Agent Skills platforms.
- **Acceptance**:
  1. `tests/test_v0_6_0.py` verifies end-to-end pipelines from `LUMI.md` §27 (extraction → Persian RTL export → coverage audit → report generation; Anki + SVG validation).
  2. `README.md` documents exact platform compatibility, optional dependencies, and implemented vs. environment-dependent capabilities.

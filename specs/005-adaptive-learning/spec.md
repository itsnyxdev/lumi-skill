# Feature Specification: Adaptive Learning & Persistence (v0.5.0)

**Feature Branch**: `feat/v0.5.0-adaptive-learning`  
**Created**: 2026-12-10  
**Status**: Approved  
**Source**: `LUMI.md` §5.2–5.4, §13, §14, §21, §23.5, §26 (Phase 5)

## User Scenarios & Testing

### User Story 1 — Persistent Learning Sessions & Progress Tracking (Priority: P1)
A learner pauses and resumes a study session or runs `/lumi-progress`.
- **Acceptance**:
  1. `scripts/learning_state.py` persists subject, objectives, stage, completed/unfinished lessons, misconceptions, mastery estimates, and source references in JSON.
  2. Mastery scores are explicitly labeled as estimates based on recorded evidence, never self-reported confidence.

### User Story 2 — Spaced Repetition & Review (Priority: P1)
A learner runs `/lumi-review` to review due topics/cards.
- **Acceptance**:
  1. Failed recall resets/shortens the interval; successful recall expands it.
  2. Reviews are only recorded when confirmed by the learner.

### User Story 3 — Study Planning, Exam Prep & Learning Recovery (Priority: P2)
A learner runs `/lumi-plan` or `/lumi-exam`, or struggles repeatedly with a topic.
- **Acceptance**:
  1. `/lumi-plan` and `/lumi-exam` build realistic schedules and readiness estimates (with explicit uncertainty, never inventing exam predictions).
  2. `workflows/adaptive-learning.md` defines the 7-step learning recovery loop tracing weaknesses to prerequisites.

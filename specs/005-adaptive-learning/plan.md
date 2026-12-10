# Implementation Plan: Adaptive Learning & Persistence (v0.5.0)

**Branch**: `feat/v0.5.0-adaptive-learning` | **Spec**: [spec.md](./spec.md)

## Components
1. `workflows/{adaptive-learning,study-planning,progress-tracking}.md`
2. `commands/{plan,exam,progress,review}.md` + `SKILL.md` & `commands/help.md` (`0.5.0` — all 18 core `/lumi-*` commands complete)
3. `scripts/learning_state.py` — Stdlib JSON session persistence, knowledge map, evidence-based mastery estimate, and spaced repetition scheduler.
4. `tests/test_v0_5_0.py`

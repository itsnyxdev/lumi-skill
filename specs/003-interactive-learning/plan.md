# Implementation Plan: Interactive Learning Engine (v0.3.0)

**Branch**: `feat/v0.3.0-interactive-learning` | **Spec**: [spec.md](./spec.md)

## Components
1. `references/educational-methods.md` — Concise guide to all 10 teaching methodologies (`LUMI.md` §6).
2. `workflows/interactive-learning.md` — Interactive tutoring loop, learning modes, controls, misconception detection, and question discipline (`LUMI.md` §5, §20).
3. `commands/learn.md` & `commands/explain.md` — Phase 3 command guides.
4. `SKILL.md` & `commands/help.md` — Register `/lumi-learn` and `/lumi-explain`, bump version to `0.3.0`.
5. `tests/test_v0_3_0.py` — Validate Skill structure, links, command registration, and Phase 3 coverage.

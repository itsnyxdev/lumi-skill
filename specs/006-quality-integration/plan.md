# Implementation Plan: Advanced Quality & Integration (v0.6.0)

**Branch**: `feat/v0.6.0-quality-integration` | **Spec**: [spec.md](./spec.md)

## Components
1. `scripts/audit_coverage.py` — Stdlib deterministic coverage auditor comparing `extract_source.py` JSON against generated Markdown/HTML/text output.
2. `workflows/quality-audit.md` & `commands/audit.md` — Integrate `audit_coverage.py`.
3. `SKILL.md` (`0.6.0`), `README.md` (capability & compatibility matrix), `CHANGELOG.md`.
4. `tests/test_v0_6_0.py` — End-to-end integration tests (`LUMI.md` §27).

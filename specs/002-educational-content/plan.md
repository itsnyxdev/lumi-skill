# Implementation Plan: Educational Content & Translation (v0.2.0)

**Branch**: `feat/v0.2.0-educational-content` | **Spec**: [spec.md](./spec.md)

## Components
1. `references/persian-typography.md` — RTL, ZWNJ (`\u200c`), mixed Persian-Latin bidi rules, open-source font guidance (`LUMI.md` §8.3, §18.3–18.4).
2. `workflows/content-generation.md` & `workflows/translation.md` — End-to-end grounded generation and translation workflows.
3. `commands/{create,summary,translate,notes}.md` — Phase 2 command guides.
4. `scripts/export_document.py` — Stdlib-first exporter (`.md`, `.html` with RTL/LTR support; runtime-probed `.docx`/`.pdf`).
5. `SKILL.md` & `commands/help.md` — Register v0.2.0 commands and bump metadata version to `0.2.0`.
6. `tests/test_v0_2_0.py` — Verify exporter, RTL HTML output, capability probing, and Skill validation.

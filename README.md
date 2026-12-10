# Lumi — Personal Learning & Study Agent Skill

A standalone, repository-root [Agent Skill](https://agentskills.io/) implementing the **Lumi** Personal Learning & Study Agent defined in [LUMI.md](./LUMI.md).

## Architecture

The repository root **is** the Skill package (`SKILL.md` at root):

- `SKILL.md` — Concise Agent Skills entrypoint and `/lumi-*` command router.
- `LUMI.md` — Authoritative product requirements and technical specification.
- `commands/` — All 18 `/lumi-*` command guides (`LUMI.md` §21.1).
- `workflows/` — Modular engine workflows.
- `references/` — Source-grounding, educational methods, Persian typography, Anki, SVG, and quality standards.
- `scripts/` — Stdlib-first Python utilities (`validate_skill.py`, `extract_source.py`, `export_document.py`, `generate_anki.py`, `validate_svg.py`, `learning_state.py`, `audit_coverage.py`, `generate_report.py`).
- `tests/` — Automated unit and end-to-end verification suite.
- `.specify/` & `specs/` — GitHub Spec Kit constitution, specs, plans, and tasks.

## Platform Compatibility & Installation

- **Antigravity**: Discovered automatically via `.agents/skills/lumi -> ../..` (no duplicate copy).
- **Claude Code / Gemini CLI / Other Agent Skills Harnesses**: Symlink or copy this repository root into the target platform's skills directory (e.g., `~/.claude/skills/lumi` or `.gemini/skills/lumi`).
- **Requirements**: Python 3.10+ (`PyYAML` for `validate_skill.py`; all core runtime scripts use Python stdlib).

## Capability Matrix (Environment-Probed)

| Capability | Built-in (Stdlib) | Optional Enhancers (Probed at Runtime) |
|---|---|---|
| Input extraction | `.md`, `.txt`, `.html` | `.pdf` (`pymupdf`/`pdfplumber`/`pypdf`), `.docx` (`python-docx`), OCR (`tesseract`) |
| Document export | `.md`, RTL/LTR `.html` | `.pdf` (`weasyprint`), `.docx` (`python-docx`) |
| Flashcard / Anki export | `.tsv`, `.csv`, `.txt`, `.json` | `.apkg` (`genanki`) |
| Diagrams & validation | SVG XML/dimension validation | — |
| Learning state | JSON persistence (`.lumi-state.json`), SM-2-style spaced repetition | — |

Probe active environment capabilities anytime:
```bash
python3 scripts/extract_source.py --check-capabilities
python3 scripts/export_document.py --check-capabilities
python3 scripts/generate_anki.py --check-capabilities
```

## Implemented Commands (`v0.6.0`)

All 18 commands from `LUMI.md` §21.1 are implemented:
`/lumi-help`, `/lumi-analyze`, `/lumi-learn`, `/lumi-explain`, `/lumi-create`, `/lumi-summary`, `/lumi-translate`, `/lumi-notes`, `/lumi-cards`, `/lumi-quiz`, `/lumi-practice`, `/lumi-map`, `/lumi-plan`, `/lumi-exam`, `/lumi-progress`, `/lumi-review`, `/lumi-audit`, `/lumi-report`.

## Verification

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

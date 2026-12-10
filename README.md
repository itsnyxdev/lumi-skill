# Lumi — Personal Learning & Study Agent Skill

A standalone, repository-root [Agent Skill](https://agentskills.io/) implementing the **Lumi** Personal Learning & Study Agent defined in [LUMI.md](./LUMI.md).

## Architecture

The repository root **is** the Skill package (`SKILL.md` at root):

- `SKILL.md` — Concise Agent Skills entrypoint and `/lumi-*` command router.
- `LUMI.md` — Authoritative product requirements and technical specification.
- `commands/` — Progressive-disclosure command specifications.
- `workflows/` — Step-by-step engine workflows.
- `references/` — Source-grounding, quality-audit, and format-status rules.
- `scripts/` — Stdlib-first Python utilities (`validate_skill.py`, `extract_source.py`, `generate_report.py`).
- `tests/` — Automated verification suite.
- `.specify/` & `specs/` — GitHub Spec Kit constitution, specs, plans, and tasks.

## Platform Compatibility & Installation

- **Antigravity**: Automatically discovered via `.agents/skills/lumi -> ../..` (no duplicate copy).
- **Claude Code / Gemini CLI / Other Agent Skills Harnesses**: Symlink or copy this repository root into the target platform's skills directory (e.g., `~/.claude/skills/lumi` or `.gemini/skills/lumi`).
- **Requirements**: Python 3.10+ (stdlib-first; optional PDF/DOCX extractors are probed at runtime via `python3 scripts/extract_source.py --check-capabilities`).

## Implemented Commands (v0.5.0)

- `/lumi-help` — Display implemented commands and environment capabilities.
- `/lumi-analyze` — Analyze source documents with explicit per-segment extraction statuses.
- `/lumi-learn` — Start an interactive, adaptive learning session.
- `/lumi-explain` — Explain difficult concepts using tailored teaching methods.
- `/lumi-create` — Generate textbooks, revision notes, workbooks, and study guides.
- `/lumi-summary` — Generate multi-depth, source-grounded summaries.
- `/lumi-translate` — Translate educational content (with first-class Persian RTL).
- `/lumi-notes` — Combine and organize multi-source study notes with provenance.
- `/lumi-cards` — Generate active-recall flashcards and Anki decks.
- `/lumi-quiz` — Generate diagnostic quizzes and assessments.
- `/lumi-practice` — Interactive problem solving with progressive hints.
- `/lumi-map` — Generate and validate SVG concept maps and diagrams.
- `/lumi-plan` — Create personalized, adjustable study plans.
- `/lumi-exam` — Prepare for exams and estimate readiness.
- `/lumi-progress` — Review persistent progress and mastery estimates.
- `/lumi-review` — Conduct spaced-repetition review sessions.
- `/lumi-audit` — Audit source coverage and claim grounding.
- `/lumi-report` — Generate `generation-report.md` per `LUMI.md` §19.1.
- `/lumi-audit` — Audit source coverage and claim grounding.
- `/lumi-report` — Generate `generation-report.md` per `LUMI.md` §19.1.

See [CHANGELOG.md](./CHANGELOG.md) for the release roadmap (v0.1.0–v0.6.0).

## Verification

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

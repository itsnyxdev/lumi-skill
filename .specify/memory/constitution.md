# Lumi Skill Constitution

## Core Principles

### I. Repository-Root Skill Architecture
The repository root MUST be the standalone, independently distributable Lumi Agent Skill package (`SKILL.md` directly at root). Supporting `commands/`, `workflows/`, `references/`, `scripts/`, `assets/`, and `tests/` belong directly to the repository root. No nested `lumi/` Skill package or duplicated Skill copy may exist. Platform integrations (such as `.agents/skills/lumi` symlink for Antigravity) must point to the repository root without relocating the primary implementation.

### II. Source Grounding & Academic Honesty (Non-Negotiable)
Per `LUMI.md` §16 and §28, Lumi MUST NEVER fabricate unreadable source content, claim source support without an identifiable source, invent citations/page numbers/statistics/exam predictions, or present model-generated content as source-derived. Every significant claim must be classifiable as `SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, `UNVERIFIED`, or `UNCERTAIN`. Every page or segment must carry an explicit extraction status (`EXTRACTED`, `OCR_PROCESSED`, `PARTIALLY_READABLE`, `UNREADABLE`, `VISUAL_ONLY`, `NEEDS_REVIEW`).

### III. Progressive Disclosure & Minimalism
`SKILL.md` MUST remain concise and compliant with `agentskills.io` (`name`, `description`, optional `license`/`compatibility`/`metadata`). Detailed command guides, workflows, and technical references live in `commands/`, `workflows/`, and `references/` and are loaded only on demand. Deterministic scripts prefer Python stdlib first; optional external dependencies must be probed at runtime and never assumed present.

### IV. Truthful Validation & Reporting
Never claim a file was generated, a validation was performed, or a test passed unless actually executed and verified. `/lumi-help` must only advertise commands that are actually implemented in the current release. Every substantial content/analysis task must support generating `generation-report.md` matching `LUMI.md` §19.1.

### V. Spec-Driven Incremental Releases
All features follow `LUMI.md` §26 incremental releases using Semantic Versioning (`MAJOR.MINOR.PATCH`) and the Spec Kit lifecycle (`Constitution → Specify → Clarify → Plan → Checklist → Tasks → Analyze → Implement → Converge`).

## Git & Commit Standards

- **Branching**: `main` holds stable validated releases; work proceeds on focused branches (`feat/*`, `fix/*`, `docs/*`, `test/*`, `chore/*`, `release/vX.Y.Z`).
- **Commits**: Conventional Commits (`<type>(<scope>): <short description>`) with a blank line and a descriptive body explaining purpose, decisions, and validation.

## Governance

This constitution supersedes ad-hoc practices. Any deviation requires explicit justification and documentation in the relevant Spec Kit plan or release notes.

**Version**: 1.0.0 | **Ratified**: 2026-12-10 | **Last Amended**: 2026-12-10

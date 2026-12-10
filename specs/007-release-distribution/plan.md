# Implementation Plan: Skill Distribution, Release Packaging & v1.0.0 Release

**Branch**: `main` | **Date**: 2026-12-10 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/007-release-distribution/spec.md`

## Summary

Ensure Lumi is cleanly installable via `npx skills add itsnyxdev/lumi-skill`, document this installation method across all three supported READMEs (`README.md`, `README.fa.md`, `README.ar.md`) alongside `v1.0.0` badges, add a GitHub Actions release workflow (`.github/workflows/release.yml`) that builds `lumi-skill.zip` (excluding `/.specify`, `/.agents`, `/specs`, `/tests`, and `.git`), renames it to `lumi-skill.skill`, and attaches it to published GitHub Releases, then validate, commit, tag `v1.0.0`, and publish the GitHub Release.

## Technical Context

**Language/Version**: Python 3.10+ (validation/tests), YAML (GitHub Actions), Markdown (READMEs, CHANGELOG, SKILL.md)  
**Primary Dependencies**: Python stdlib, PyYAML (`scripts/validate_skill.py`), `zip` / `gh` CLI (GitHub Actions runner), `npx skills` CLI  
**Storage**: N/A  
**Testing**: `python3 scripts/validate_skill.py`, `python3 -m unittest discover -s tests -v`, `npx --yes skills add . --list`, local `zip` packaging dry-run  
**Target Platform**: GitHub Actions (`ubuntu-latest`), Agent Skills harnesses (`npx skills`)  
**Project Type**: Standalone Agent Skill package + CI/CD release automation  
**Constraints**: Must preserve repository-root `SKILL.md` architecture (Constitution Principle I); must exclude `/.specify`, `/.agents`, `/specs`, `/tests` (and `.git`) from `lumi-skill.skill`.

## Constitution Check

- **I. Repository-Root Skill Architecture**: PASS — `SKILL.md` remains at repository root; no nested `lumi/` directory created.
- **II. Source Grounding & Academic Honesty**: PASS — N/A for distribution/CI, all claims in docs/tests reflect verified files and commands.
- **III. Progressive Disclosure & Minimalism**: PASS — `SKILL.md` stays concise; only `metadata.version` updated to `"1.0.0"`.
- **IV. Truthful Validation & Reporting**: PASS — All validators, unit tests, `npx skills` discovery, and `zip` exclusion checks will be executed and verified before release.
- **V. Spec-Driven Incremental Releases**: PASS — Following Spec Kit lifecycle (`Specify → Plan → Tasks → Implement`) for `v1.0.0`.

## Project Structure

### Documentation (this feature)

```text
specs/007-release-distribution/
├── spec.md
├── plan.md
├── research.md
├── quickstart.md
├── checklists/
│   └── requirements.md
└── tasks.md
```

### Source Code (repository root)

```text
.github/
└── workflows/
    └── release.yml          # Automated lumi-skill.skill packaging & release upload
SKILL.md                     # Updated metadata.version to "1.0.0"
README.md                    # Updated with npx skills install, v1.0.0 badge, .github/workflows/
README.fa.md                 # Updated with npx skills install, v1.0.0 badge, .github/workflows/
README.ar.md                 # Updated with npx skills install, v1.0.0 badge, .github/workflows/
CHANGELOG.md                 # Added [1.0.0] release entry
tests/
└── test_v1_0_0.py           # Automated tests for workflow, README install docs, and .skill packaging
```

**Structure Decision**: Repository-root Skill architecture with `.github/workflows/release.yml` added for automated release asset packaging.

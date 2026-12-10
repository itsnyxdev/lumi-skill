# Research: Skill Distribution & Release Packaging

## 1. `npx skills add itsnyxdev/lumi-skill` Discovery

- **Decision**: Keep the repository-root `SKILL.md` architecture (`SKILL.md` at repo root) without creating a nested `skills/lumi/` duplicate.
- **Rationale**: Local verification with `npx --yes skills add . --list` confirmed that the `skills` CLI automatically detects `lumi` directly from the root `SKILL.md` (compliant with `agentskills.io` and Constitution Principle I).
- **Alternatives considered**:
  - Creating `skills/lumi/SKILL.md` or `skills.json`: Rejected because Constitution Principle I explicitly forbids nested/duplicated `SKILL.md` copies.

## 2. GitHub Actions `.skill` Archive Packaging

- **Decision**: Create `.github/workflows/release.yml` triggered on `release: [published]` with `contents: write` permission, packaging with `zip -r lumi-skill.zip . -x ...`, renaming `mv lumi-skill.zip lumi-skill.skill`, and uploading via `gh release upload "${{ github.event.release.tag_name }}" lumi-skill.skill --clobber`.
- **Rationale**:
  - `ubuntu-latest` runners include `zip` and `gh` pre-installed, avoiding unnecessary third-party action dependencies.
  - Explicit `-x` exclusions for `.git`, `.specify`, `.agents`, `specs`, and `tests` (both directory entries and contents) ensure only distributable skill files are included.
  - `--clobber` ensures idempotent re-runs on the same release tag.
- **Alternatives considered**:
  - `softprops/action-gh-release`: Unnecessary when `gh release upload` is built-in and `release: [published]` already created the release.

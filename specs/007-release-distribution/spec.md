# Feature Specification: Skill Distribution, Release Packaging & v1.0.0 Release

**Feature Branch**: `main` (or `release/v1.0.0`)  
**Created**: 2026-12-10  
**Status**: Approved  
**Input**: Make Lumi installable via `npx skills add itsnyxdev/lumi-skill`, document it in all supported README languages (`README.md`, `README.fa.md`, `README.ar.md`), automate `lumi-skill.skill` archive generation on GitHub Release publication via GitHub Actions, and publish `v1.0.0` with English release notes.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Install Lumi via `npx skills` CLI (Priority: P1)

A developer or student wants to install Lumi into their AI coding assistant using a single command: `npx skills add itsnyxdev/lumi-skill`, and find clear instructions for doing so in their preferred README language (English, Persian, or Arabic).

**Why this priority**: One-command installation dramatically lowers onboarding friction compared to manual cloning and symlinking, and documentation across all supported languages ensures equal accessibility.

**Independent Test**: Running `npx skills add . --list` at the repository root discovers the `lumi` skill cleanly, and `README.md`, `README.fa.md`, and `README.ar.md` all document `npx skills add itsnyxdev/lumi-skill` in their Quick Start sections.

**Acceptance Scenarios**:

1. **Given** the repository root contains a valid `SKILL.md`, **When** a user or `skills` CLI inspects `itsnyxdev/lumi-skill`, **Then** the `lumi` skill is discovered and installable without nested directory duplication.
2. **Given** a user reads `README.md`, `README.fa.md`, or `README.ar.md`, **When** they navigate to the Quick Start / Install section, **Then** `npx skills add itsnyxdev/lumi-skill` is clearly documented alongside existing installation methods and version badges reflect `v1.0.0`.

---

### User Story 2 - Automated `.skill` Archive on GitHub Release (Priority: P1)

Whenever a new GitHub Release is published, an automated CI workflow packages the distributable skill files into `lumi-skill.zip`, renames it to `lumi-skill.skill`, and attaches `lumi-skill.skill` to the published release alongside the source code archives.

**Why this priority**: Users who prefer downloading a self-contained `.skill` bundle from GitHub Releases need a clean archive free of development-only directories (`/.specify`, `/.agents`, `/specs`, `/tests`).

**Independent Test**: Triggering the packaging logic locally or via GitHub Actions produces `lumi-skill.skill` (a valid ZIP archive) containing all project files except `/.specify`, `/.agents`, `/specs`, `/tests`, and `.git`, and the workflow file validates cleanly.

**Acceptance Scenarios**:

1. **Given** a GitHub Release is published, **When** the release workflow runs, **Then** it compresses the repository into `lumi-skill.zip` excluding `/.specify`, `/.agents`, `/specs`, `/tests` (and `.git`), renames `lumi-skill.zip` to `lumi-skill.skill`, and uploads `lumi-skill.skill` to that release.
2. **Given** a user downloads and inspects `lumi-skill.skill` as a ZIP archive, **When** they list its contents, **Then** `SKILL.md`, `commands/`, `workflows/`, `references/`, `scripts/`, `assets/`, `README*.md`, and `LICENSE` are present, while `.specify/`, `.agents/`, `specs/`, and `tests/` are absent.

---

### User Story 3 - Publish v1.0.0 Release (Priority: P2)

Maintainers commit all distribution, documentation, and workflow changes, tag `v1.0.0`, push to GitHub, and publish the `v1.0.0` GitHub Release with clear English release notes, triggering the automated `.skill` asset upload.

**Why this priority**: Marks the first stable `1.0.0` milestone and validates the end-to-end release pipeline in production.

**Independent Test**: `git tag v1.0.0` points to the release commit on `main`, `gh release view v1.0.0` shows published English release notes, and the workflow run attaches `lumi-skill.skill` to the `v1.0.0` release.

**Acceptance Scenarios**:

1. **Given** all tests and validators pass, **When** changes are committed, tagged `v1.0.0`, pushed, and published via `gh release create v1.0.0`, **Then** the GitHub Release is live with English release notes and the GitHub Actions workflow attaches `lumi-skill.skill`.

---

### Edge Cases

- What happens if hidden files or directories (like `.gitignore` or `.github/`) exist at the root? Top-level exclusions must target `/.specify`, `/.agents`, `/specs`, `/tests` (and `.git`) specifically without accidentally excluding other root files or subdirectories.
- What happens if the workflow is re-run on an existing release? Uploading with `--clobber` (overwrite) ensures idempotency without failing on duplicate asset names.
- What happens if `SKILL.md` metadata version is out of sync? `SKILL.md` `metadata.version` and `README*.md` badges must all be updated to `1.0.0` / `v1.0.0`.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The repository root MUST remain directly discoverable and installable via `npx skills add itsnyxdev/lumi-skill` in compliance with Agent Skills and Constitution Principle I (no nested `lumi/` duplication).
- **FR-002**: `README.md`, `README.fa.md`, and `README.ar.md` MUST each document `npx skills add itsnyxdev/lumi-skill` in their Quick Start / Installation section, update their version badge to `v1.0.0`, and reflect `.github/workflows/` in their Project Structure tree.
- **FR-003**: A GitHub Actions workflow in `.github/workflows/` MUST trigger on `release` (`types: [published]`), compress project files into `lumi-skill.zip` excluding `/.specify`, `/.agents`, `/specs`, `/tests` (and `.git`), rename `lumi-skill.zip` to `lumi-skill.skill`, and upload `lumi-skill.skill` to the published GitHub Release.
- **FR-004**: `SKILL.md` (`metadata.version`) and `CHANGELOG.md` MUST be updated for `1.0.0`.
- **FR-005**: Automated validation (`scripts/validate_skill.py`, `unittest` suite including workflow & packaging verification) MUST pass before tagging `v1.0.0` and publishing the GitHub Release.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `npx skills add . --list` detects `lumi` at the repository root with zero errors.
- **SC-002**: All 3 README files (`README.md`, `README.fa.md`, `README.ar.md`) contain `npx skills add itsnyxdev/lumi-skill` and `v1.0.0` version badges.
- **SC-003**: Local dry-run of the archive packaging command produces a valid `lumi-skill.skill` ZIP file with 0 entries from `.specify/`, `.agents/`, `specs/`, `tests/`, or `.git/`.
- **SC-004**: 100% of unit and validation tests pass prior to release.
- **SC-005**: GitHub Release `v1.0.0` is published with English release notes and includes `lumi-skill.skill` as a downloadable release asset.

## Assumptions

- `itsnyxdev/lumi-skill` on GitHub has Actions enabled and `GITHUB_TOKEN` has `contents: write` permission when explicitly granted in the workflow.
- `gh` CLI is authenticated and `origin` points to `git@github.com:itsnyxdev/lumi-skill.git` (verified).

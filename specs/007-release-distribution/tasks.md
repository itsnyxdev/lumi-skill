# Tasks: Skill Distribution, Release Packaging & v1.0.0 Release

**Input**: Design documents from `/specs/007-release-distribution/`
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `quickstart.md`

## Phase 1: Setup & Metadata Alignment

- [X] T001 Update `metadata.version` to `"1.0.0"` in `SKILL.md`
- [X] T002 Create `.github/workflows/` directory structure

---

## Phase 2: User Story 1 - Install Lumi via `npx skills` CLI & Multilingual Docs (Priority: P1)

**Goal**: Ensure `npx skills add itsnyxdev/lumi-skill` works cleanly and is documented in English, Persian, and Arabic READMEs.

**Independent Test**: `npx --yes skills add . --list` detects `lumi`; all three READMEs document `npx skills add itsnyxdev/lumi-skill` and `v1.0.0`.

- [X] T003 [P] [US1] Document `npx skills add itsnyxdev/lumi-skill`, update version badge to `v1.0.0`, and add `.github/workflows/` to Project Structure in `README.md`
- [X] T004 [P] [US1] Document `npx skills add itsnyxdev/lumi-skill`, update version badge to `v1.0.0`, and add `.github/workflows/` to Project Structure in `README.fa.md`
- [X] T005 [P] [US1] Document `npx skills add itsnyxdev/lumi-skill`, update version badge to `v1.0.0`, and add `.github/workflows/` to Project Structure in `README.ar.md`

---

## Phase 3: User Story 2 - Automated `.skill` Archive on GitHub Release (Priority: P1)

**Goal**: Create a GitHub Actions workflow that packages `lumi-skill.zip` excluding `/.specify`, `/.agents`, `/specs`, `/tests` (and `.git`), renames it to `lumi-skill.skill`, and attaches it to published GitHub Releases.

**Independent Test**: Workflow YAML is valid, and local dry-run packaging produces `lumi-skill.skill` without excluded directories.

- [X] T006 [US2] Create `.github/workflows/release.yml` triggered on `release: [published]` to build `lumi-skill.zip`, rename to `lumi-skill.skill`, and upload to the GitHub Release
- [X] T007 [US2] Add automated tests for `release.yml`, `README*.md` `npx skills` documentation, and `.skill` archive exclusion logic in `tests/test_v1_0_0.py`

---

## Phase 4: User Story 3 - Publish v1.0.0 Release (Priority: P2)

**Goal**: Update `CHANGELOG.md`, run all validations, commit changes, tag `v1.0.0`, push to origin, and publish GitHub Release `v1.0.0` with English release notes.

**Independent Test**: `git tag v1.0.0`, `gh release view v1.0.0`, and GitHub Actions workflow run succeed with `lumi-skill.skill` attached.

- [X] T008 [US3] Add `[1.0.0] - 2026-12-10` release entry in `CHANGELOG.md`
- [X] T009 [US3] Run `python3 scripts/validate_skill.py`, `python3 -m unittest discover -s tests -v`, and `npx --yes skills add . --list`
- [X] T010 [US3] Commit changes, create and push tag `v1.0.0`, and publish GitHub Release `v1.0.0` with English release notes

---

## Dependencies & Execution Order

- **Phase 1 (T001–T002)** → blocks Phase 2 & Phase 3 validation.
- **Phase 2 (T003–T005)** and **Phase 3 (T006–T007)** can run in parallel across independent files.
- **Phase 4 (T008–T010)** runs after all implementation and tests pass.

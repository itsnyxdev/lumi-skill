# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.0-beta.2] - 2027-01-01

### Changed
- Refined Breeze, Folio, Margin, Sketch, Spark, and Chalk for distinct study and print workflows.
- Load template fonts from versioned CDN URLs with system fallback in offline HTML.
- Package runtime files only. Template previews and style guides are available in the repository.
- Align widget dark surfaces and motion with Material 3 Expressive.

### Fixed
- Removed flashing during widget hover transitions and added reduced-motion handling.
- Rendered widget formulas with native MathML, including on interactive updates.

## [1.3.0-beta.1] - 2026-12-31

### Added
- **`Template × Palette` Visual Design System (`templates/`)**: Added 6 distinct RTL/LTR-optimized templates (`breeze` default, `folio`, `spark`, `chalk` locked monochrome, `sketch`, `margin`), 5 shared palettes (`sky`, `matcha`, `latte`, `berry`, `coral`), 6 signature palettes (`glacier`, `oxford`, `amber`, `graphite`, `cobalt`, `linen`), `templates/_base.css`, `templates/palettes.css`, and unified Figma/Typst/LaTeX/HTML spec in `templates/DESIGN.md`.
- **Template Sample Outputs (`templates/samples/`)**: Added 12 self-contained HTML sample documents (Persian RTL bilingual + English LTR for all 6 templates).
- **M3 Expressive `/lumi-widget`**: Added `commands/widget.md`, `workflows/widget-generation.md`, `references/widget-guidelines.md`, `.agents/skills/lumi-widget/SKILL.md`, `.claude/commands/lumi-widget.md`, and `templates/samples/widget-m3-expressive-fa.html`.
- **Deterministic Widget Validator**: Added pure-stdlib `scripts/validate_widget.py` enforcing single-file offline safety, RTL/LTR attributes, interactive controls, M3/Lumi color tokens, and `prefers-reduced-motion`.
- **Test Suite**: Added `tests/test_v1_3_0.py` covering templates, palettes, `chalk` monochrome lock, Cornell auto-mapping, widget validation, and 20-command / 7-wrapper discovery integrity.
- **Template Audit Suite**: Added `tests/test_enhanced_templates.py` verifying standalone template suites, diagram tokens, font pairings, live palette overrides, and accessibility checks.

### Changed
- **Standalone Template Suites (`templates/<name>/`)**: Replaced legacy `templates/*.css` and `templates/samples/*-{en,fa}.html` with standalone `templates/<name>/{DESIGN.md,template.css,sample.html,style-guide.html}` suites featuring distinct design archetypes, zero-overlap typography stacks, distinct Persian font pairings with RTL tracking resets, live `[data-palette]` shared palette overrides, per-template `--diag-*` SVG/Mermaid diagram themes, PDF pagination/bookmark optimizations, WCAG 2.2 AA accessibility, and full exporter CSS parity.
- **`scripts/lumi_config.py`**: Added `default_template` (default `breeze`) and `default_palette` (default `signature`).
- **`scripts/export_document.py`**: Added `--template`, `--palette`, `--list-templates`, inline CSS bundling, callouts, task-list checkboxes, lined answer boxes, explicit page breaks, inline source tags/highlights, and automatic Cornell `H2 → Cue` alignment for `margin`.
- **`scripts/validate_skill.py`**: Added `templates` to `SCAN_DIRS` and `check_templates()` asset verification.
- **Docs & Metadata**: Bumped version to `1.3.0` and command count to `20` across `SKILL.md`, `commands/help.md`, `README.md`, `README.fa.md`, and `README.ar.md`.

### Breaking Changes
- Legacy `templates/*.css` and `templates/samples/*-{en,fa}.html` paths were replaced by `templates/<name>/{DESIGN.md,template.css,sample.html,style-guide.html}`.

## [1.2.0] - 2026-12-31

### Added
- **Two-Tier Configuration & `/lumi-config`**: Added stdlib-only `scripts/lumi_config.py` (`show`, `get`, `set`, `reset`) and `commands/config.md` supporting global (`~/.config/lumi/config.json`) and project (`.lumi/config.json`) preferences with precedence `chat > project > global > default`.
- **Hybrid Command Discovery**: Added 6 lightweight wrapper skills under `.agents/skills/` (`lumi-analyze`, `lumi-create`, `lumi-learn`, `lumi-quiz`, `lumi-translate`, `lumi-config`) and 19 native Claude Code command mappings under `.claude/commands/lumi-*.md`.
- **Discovery Validation**: Extended `scripts/validate_skill.py` to validate `.agents/skills/lumi-*/SKILL.md` frontmatter/names/links and `.claude/commands/lumi-*.md` parity/links.
- **Test Suite**: Added `tests/test_v1_2_0.py` covering `lumi_config.py`, OCR/export policy rules, and hybrid command discovery.

### Changed
- **User & Agent Choice for OCR & Export**: Defaulted `ocr_mode` to `agent_vision` so the host agent's native multimodal/Vision engine is used for visual/scanned sources and Lumi's internal OCR path is never used unless explicitly requested or configured (`ocr_mode = "internal"`). Reframed `scripts/export_document.py` as an optional RTL-ready baseline/fallback alongside user/agent-chosen renderers (Typst, LaTeX, Pandoc, Playwright/Chrome).
- **Release Packaging**: Excluded `.claude/` from `lumi-skill.skill` in `.github/workflows/release.yml`.
- **Docs & Metadata**: Bumped version to `1.2.0` and command count to `19` across `SKILL.md`, `commands/help.md`, `README.md`, `README.fa.md`, and `README.ar.md`.

## [1.1.1] - 2026-12-31

### Fixed
- `scripts/audit_coverage.py`: Kept `PARTIALLY_READABLE` and `NEEDS_REVIEW` source segments flagged as `NEEDS_REVIEW` even when recovered token overlap is high, while retaining `measured_token_overlap` (#1).
- `scripts/generate_anki.py`: Preserved optional deck-level `lang` in JSON exports so subsequent exports inherit the deck language instead of falling back to `fa` (#2).
- `scripts/extract_source.py`: Skipped whitespace-only introductions before the first Markdown heading so empty `Document Intro` segments are no longer created (#3).
- `.github/workflows/ci.yml` & `.github/workflows/release.yml`: Removed invalid `cache: false` from `setup-python` and upgraded `actions/checkout` (`v7`, #5) and `actions/setup-python` (`v7`, #4) to restore CI and SHA-256 repository checkout support.

### Security
- Added repository governance and security files (`.github/SECURITY.md`, `.github/PULL_REQUEST_TEMPLATE.md`, `.github/CODEOWNERS`, `.github/dependabot.yml`) and hardened GitHub Actions workflows (`concurrency`, `timeout-minutes`, `persist-credentials: false`, and safe env-var tag quoting).

## [1.1.0] - 2026-12-15

### Added
- **Pure-stdlib Skill Validation**: `scripts/validate_skill.py` now parses `SKILL.md` frontmatter without requiring `PyYAML` and validates relative links across `README.md`, `README.fa.md`, `README.ar.md`, and `CONTRIBUTING.md`.
- **Expanded Source Extraction**: `scripts/extract_source.py` now supports `.docx` (`python-docx`), `.pptx` (`python-pptx`), and `pdfplumber` fallback for `.pdf`.
- **Richer Document Export**: `scripts/export_document.py` now converts bold, italic, links, ordered lists, blockquotes, and GFM tables to HTML, and sets `<w:bidi/>` on RTL `.docx` paragraphs.
- **Coverage-Linked Reports**: `scripts/generate_report.py` accepts `--audit` to embed measured `audit_coverage.py` results directly into Section 10 of `generation-report.md`.
- **GitHub Actions CI**: Added `.github/workflows/ci.yml` to run `validate_skill.py` and the full `unittest` suite on `main` pushes and pull requests.
- **Regression Test Suite**: Added `tests/test_improvements.py` (47 total tests across `tests/`).

### Changed
- **Self-Contained Repository**: Removed `LUMI.md` references across `SKILL.md`, `README*.md`, `commands/`, `workflows/`, `references/`, and `CHANGELOG.md`.
- **RTL & Multi-Language Support**: `scripts/generate_anki.py` now escapes HTML safely, isolates inline code spans as LTR, and supports per-card/deck `lang` attributes (e.g., `ar`, `fa`).
- **Cross-Language & Persian Audit**: `scripts/audit_coverage.py` preserves Persian ZWNJ (`U+200C`) in word tokenization and flags cross-script translations with `cross_language_warning` (`NEEDS_REVIEW` instead of false `OMITTED`).

### Fixed
- `scripts/extract_source.py`: Prevented `#` comments inside fenced code blocks from splitting Markdown segments.
- `scripts/validate_svg.py`: Enforced required `xmlns="http://www.w3.org/2000/svg"` on `<svg>` root elements.
- `scripts/learning_state.py`: Added gentle ease adjustment for `Hard` (`rating=2`) reviews and clean error exit (`1`) when state files are missing.

### Removed
- Removed GitHub Spec Kit (`.specify/`, `specs/`, `.agents/skills/speckit-*`) and related workflow/packaging exclusions from `.github/workflows/release.yml` and `tests/test_v1_0_0.py`.

## [1.0.0] - 2026-12-10

### Added
- Support and documentation for one-command installation via `npx skills add itsnyxdev/lumi-skill` across `README.md`, `README.fa.md`, and `README.ar.md`.
- GitHub Actions release workflow (`.github/workflows/release.yml`) that packages project files into `lumi-skill.zip` (excluding `/.specify`, `/.agents`, `/specs`, `/tests`, and `.git`), renames it to `lumi-skill.skill`, and attaches it to published GitHub Releases.
- Spec Kit artifacts (`specs/007-release-distribution/{spec,plan,research,quickstart,tasks}.md`) and automated verification tests (`tests/test_v1_0_0.py`).

### Changed
- Updated `SKILL.md` (`metadata.version: "1.0.0"`) and version badges across all supported READMEs to `v1.0.0`.

## [0.9.0] - 2026-12-10

### Added
- Arabic README (`README.ar.md`) authored with natural Modern Standard Arabic and RTL best practices (`ux-writing-arabic`, `arabic-writing`, `arabic-rtl-fixer-ai-skill`), following the `readme-generator` layout and `#00A8FF` / `#0EA5E9` visual identity.

### Changed
- Added bidirectional language switcher links (`English · فارسی · العربية`), `README.ar.md` project structure entries, and `v0.9.0` version badges in `README.md` and `README.fa.md`.

## [0.8.0] - 2026-12-10

### Added
- Persian README (`README.fa.md`) following the `readme-generator` layout and `#00A8FF` / `#0EA5E9` visual identity.

### Changed
- Added bidirectional language switcher links (`English · فارسی`) and `README.fa.md` entry to `README.md`.

## [0.7.0] - 2026-12-10

### Added
- Visual banner asset: `assets/banner.png`.

### Changed
- Redesigned `README.md` with a centered hero header, `#00A8FF` / `#0EA5E9` badges, student- and developer-friendly feature overview, grouped `/lumi-*` command tables, quick-start guide, scripts & capabilities matrix, and project structure tree.

## [0.6.0] - 2026-12-10

### Added
- Script: `scripts/audit_coverage.py` for deterministic segment-level coverage auditing (`FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, `UNREADABLE`).
- Updated `workflows/quality-audit.md` and `commands/audit.md` to integrate `audit_coverage.py`.
- Updated `README.md` with full capability & platform compatibility matrix.
- Spec Kit artifacts: `specs/006-quality-integration/{spec,plan,tasks}.md`.
- End-to-end test suite: `tests/test_v0_6_0.py` (5 new tests; 34 total).

## [0.5.0] - 2026-12-10

### Added
- Phase 5 commands: `/lumi-plan`, `/lumi-exam`, `/lumi-progress`, `/lumi-review` (all 18 core commands now implemented).
- Workflows: `workflows/adaptive-learning.md`, `workflows/study-planning.md`, `workflows/progress-tracking.md`.
- Script: `scripts/learning_state.py` (JSON session persistence, evidence-based mastery estimates, misconception tracking, and spaced-repetition scheduling).
- Spec Kit artifacts: `specs/005-adaptive-learning/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_5_0.py` (4 new tests; 29 total).

## [0.4.0] - 2026-12-10

### Added
- Phase 4 commands: `/lumi-cards`, `/lumi-quiz`, `/lumi-practice`, `/lumi-map`.
- Workflows: `workflows/flashcard-generation.md`, `workflows/assessment.md`, `workflows/visual-generation.md`.
- References: `references/anki-format.md`, `references/svg-guidelines.md`.
- Scripts: `scripts/generate_anki.py` (`.tsv`/`.csv`/`.txt`/`.json` + duplicate detection + RTL + probed `genanki` `.apkg`) and `scripts/validate_svg.py`.
- Spec Kit artifacts: `specs/004-active-learning/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_4_0.py` (7 new tests; 25 total).

## [0.3.0] - 2026-12-10

### Added
- Phase 3 commands: `/lumi-learn` and `/lumi-explain`.
- Workflow: `workflows/interactive-learning.md` (Source-Based, Model-Based, Hybrid modes, diagnostic, one-lesson-at-a-time loop, misconception detection, learner controls).
- Reference: `references/educational-methods.md` (all 10 teaching methodologies).
- Spec Kit artifacts: `specs/003-interactive-learning/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_3_0.py` (4 new tests; 18 total).

## [0.2.0] - 2026-12-10

### Added
- Phase 2 commands: `/lumi-create`, `/lumi-summary`, `/lumi-translate`, `/lumi-notes`.
- Workflows: `workflows/content-generation.md`, `workflows/translation.md`.
- Reference: `references/persian-typography.md` (RTL, ZWNJ, mixed-script bidi rules, open-source font guidance).
- Exporter: `scripts/export_document.py` (Markdown, RTL-aware HTML, runtime-probed PDF/DOCX).
- Spec Kit artifacts: `specs/002-educational-content/{spec,plan,tasks}.md`.
- Test suite: `tests/test_v0_2_0.py` (6 new tests; 14 total).

## [0.1.0] - 2026-12-10

### Added
- Repository-root Agent Skill structure (`SKILL.md` compliant with `agentskills.io`).
- Antigravity discovery symlink (`.agents/skills/lumi -> ../..`).
- GitHub Spec Kit constitution (`.specify/memory/constitution.md`) and `001-core-infrastructure` spec/plan/tasks.
- Phase 1 commands: `/lumi-help`, `/lumi-analyze`, `/lumi-audit`, `/lumi-report`.
- Core references (`source-grounding.md`, `quality-standards.md`, `document-formats.md`) and workflows (`source-analysis.md`, `quality-audit.md`).
- Deterministic stdlib-first scripts: `validate_skill.py`, `extract_source.py`, `generate_report.py`.
- Unit and integration test suite (`tests/test_v0_1_0.py`).
- Project documentation: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `.gitignore`.

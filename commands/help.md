# `/lumi-help` — Command Discovery

Display only commands **actually implemented** in the current release (`v0.3.0`).

## Available Commands (v0.3.0)

| Command | Description | Example |
|---|---|---|
| `/lumi-help` | Show available commands, supported inputs, and status | `/lumi-help` |
| `/lumi-analyze` | Analyze a source document, probe extractors, and report segment statuses | `/lumi-analyze notes.md` |
| `/lumi-learn` | Start an interactive, adaptive learning session | `/lumi-learn "Big-O notation"` |
| `/lumi-explain` | Explain a difficult concept using tailored teaching methods | `/lumi-explain recursion --style analogy` |
| `/lumi-create` | Generate educational textbooks, revision notes, workbooks, and guides | `/lumi-create chapter1.md` |
| `/lumi-summary` | Generate multi-depth summaries (`one-page`, `concise`, `standard`, etc.) | `/lumi-summary lecture.md` |
| `/lumi-translate` | Translate educational content (`FAITHFUL`, `EDUCATIONAL`, `BILINGUAL`, etc.) | `/lumi-translate ch1.md --to fa` |
| `/lumi-notes` | Combine textbooks, slides, and personal notes with provenance | `/lumi-notes text.md mynotes.md` |
| `/lumi-audit` | Audit source coverage and claim grounding of study material | `/lumi-audit source.md summary.md` |
| `/lumi-report` | Generate a structured `generation-report.md` from analysis/audit data | `/lumi-report analysis.json` |

## Supported Formats (Current Environment)

- **Built-in Input**: Markdown (`.md`), Plain Text (`.txt`), HTML (`.html`, `.htm`).
- **Built-in Export**: Markdown (`.md`), RTL/LTR-aware HTML (`.html`, print-ready).
- **Optional (probed at runtime)**: PDF & DOCX input/export via `scripts/extract_source.py --check-capabilities` and `scripts/export_document.py --check-capabilities`.

## Not Yet Implemented (Planned in Roadmap)

Do not advertise these as active until their release ships:
- v0.4.0: `/lumi-cards`, `/lumi-quiz`, `/lumi-practice`, `/lumi-map`
- v0.5.0: `/lumi-plan`, `/lumi-exam`, `/lumi-progress`, `/lumi-review`

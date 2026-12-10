# `/lumi-help` — Command Discovery

Display only commands **actually implemented** in the current release (`v0.1.0`).

## Available Commands (v0.1.0)

| Command | Description | Example |
|---|---|---|
| `/lumi-help` | Show available commands, supported inputs, and status | `/lumi-help` |
| `/lumi-analyze` | Analyze a source document, probe extractors, and report segment statuses | `/lumi-analyze notes.md` |
| `/lumi-audit` | Audit source coverage and claim grounding of study material | `/lumi-audit source.md summary.md` |
| `/lumi-report` | Generate a structured `generation-report.md` from analysis/audit data | `/lumi-report analysis.json` |

## Supported Inputs (Current Environment)

- **Built-in**: Markdown (`.md`), Plain Text (`.txt`), HTML (`.html`, `.htm`).
- **Optional (probed at runtime)**: PDF (`.pdf` via `pymupdf`/`pdfplumber`/`pypdf`), Word (`.docx` via `python-docx`). Run `python3 scripts/extract_source.py --check-capabilities` to inspect active environment support.

## Not Yet Implemented (Planned in Roadmap)

Do not advertise these as active until their release ships:
- v0.2.0: `/lumi-create`, `/lumi-summary`, `/lumi-translate`, `/lumi-notes`
- v0.3.0: `/lumi-learn`, `/lumi-explain`
- v0.4.0: `/lumi-cards`, `/lumi-quiz`, `/lumi-practice`, `/lumi-map`
- v0.5.0: `/lumi-plan`, `/lumi-exam`, `/lumi-progress`, `/lumi-review`

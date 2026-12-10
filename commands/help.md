# `/lumi-help` — Command Discovery

Display only commands **actually implemented** in the current release (`v0.4.0`).

## Available Commands (v0.4.0)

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
| `/lumi-cards` | Generate active-recall flashcards and Anki decks (`.tsv`, `.csv`, `.json`, `.apkg`) | `/lumi-cards deck.json` |
| `/lumi-quiz` | Generate diagnostic quizzes and assessments | `/lumi-quiz chapter2.md` |
| `/lumi-practice` | Solve exercises with progressive hints | `/lumi-practice "Dynamic programming"` |
| `/lumi-map` | Generate and validate SVG concept maps and diagrams | `/lumi-map "HTTP lifecycle"` |
| `/lumi-audit` | Audit source coverage and claim grounding of study material | `/lumi-audit source.md summary.md` |
| `/lumi-report` | Generate a structured `generation-report.md` from analysis/audit data | `/lumi-report analysis.json` |

## Not Yet Implemented (Planned in Roadmap)

Do not advertise these as active until their release ships:
- v0.5.0: `/lumi-plan`, `/lumi-exam`, `/lumi-progress`, `/lumi-review`

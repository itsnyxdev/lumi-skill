# Workflow: Flashcard Generation & Export

1. **Extract & Select Concepts**: Analyze sources via [source-analysis.md](./source-analysis.md) and identify atomic concepts.
2. **Author Cards**: Apply [references/anki-format.md](../references/anki-format.md) (Basic, Reversed, Cloze `{{c1::...}}`, Definition, Formula).
3. **Deduplicate & Validate**:
   - Build a JSON deck (`cards`: `[{front, back, type, tags, source, rtl}]`) and run:
     ```bash
     python3 scripts/generate_anki.py deck.json --output deck.tsv
     ```
   - Review the duplicate count reported by the script.
   - Use `--format apkg` only if `--check-capabilities` reports `apkg_genanki: true`.

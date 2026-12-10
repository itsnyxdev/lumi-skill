# Implementation Plan: Active Learning, Flashcards & Visuals (v0.4.0)

**Branch**: `feat/v0.4.0-active-learning` | **Spec**: [spec.md](./spec.md)

## Components
1. `references/anki-format.md` & `references/svg-guidelines.md`
2. `workflows/{flashcard-generation,assessment,visual-generation}.md`
3. `commands/{cards,quiz,practice,map}.md` + `SKILL.md` & `commands/help.md` (`0.4.0`)
4. `scripts/generate_anki.py` (stdlib `.tsv`/`.csv`/`.txt`/`.json` + deduplication + RTL + probed `genanki` `.apkg`)
5. `scripts/validate_svg.py` (stdlib `xml.etree.ElementTree` SVG validator)
6. `tests/test_v0_4_0.py`

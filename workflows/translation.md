# Workflow: Educational Translation

1. **Check Config & Analyze Source**:
   - Check defaults via `python3 scripts/lumi_config.py show` (`translation_target_lang`, `bilingual_terms`, `export_mode`) when not explicitly specified in chat.
   - Extract segments via [source-analysis.md](./source-analysis.md) and preserve original headings, citations, tables, and math notation.
2. **Select Translation Mode**:
   - `FAITHFUL`: Closest preservation of original meaning and structure.
   - `EDUCATIONAL`: Natural, clear academic prose.
   - `SIMPLIFIED`: Accessible wording without dropping essential qualifications.
   - `EXPLAINED`: Includes brief inline/sidebar explanations for difficult terms.
   - `BILINGUAL`: Side-by-side or interleaved original + translation with bilingual glossary.
3. **Translate & Enforce Typography**:
   - Maintain consistent terminology; keep original English terms in parentheses on first use when `bilingual_terms` is `true` or helpful.
   - For Persian outputs, strictly apply [references/persian-typography.md](../references/persian-typography.md).
   - Flag ambiguous source passages (`UNCERTAIN`) instead of guessing.
4. **Export & Audit**:
   - Honor `export_mode`: use `scripts/export_document.py --rtl` as an optional RTL baseline/fallback, or use a user/agent-chosen renderer (Typst, LaTeX, Pandoc, Playwright/Chrome, or another PDF skill) while strictly preserving [references/persian-typography.md](../references/persian-typography.md).
   - Verify no sections were silently omitted and all math/code spans remain intact.

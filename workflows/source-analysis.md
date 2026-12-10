# Workflow: Source Analysis

1. **Identify Inputs**: Collect file paths or pasted text from the user.
2. **Probe Capabilities & Extract**:
   Run:
   ```bash
   python3 scripts/extract_source.py <path> [--out analysis.json]
   ```
   See [references/document-formats.md](../references/document-formats.md) for status codes.
3. **Inspect Extraction Status**:
   - Check every segment/page status (`EXTRACTED`, `PARTIALLY_READABLE`, `UNREADABLE`, `VISUAL_ONLY`, `NEEDS_REVIEW`).
   - If any part is `UNREADABLE` or an optional library is missing, report the exact limitation and affected location. Never guess missing text.
4. **Structure & Ground**:
   - Summarize detected headings/sections, language, and key concepts using labels from [references/source-grounding.md](../references/source-grounding.md).
5. **Report (Optional / Substantial Tasks)**:
   - Generate `generation-report.md` using `scripts/generate_report.py`.

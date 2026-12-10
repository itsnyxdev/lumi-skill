# `/lumi-analyze` — Source Document Analysis

Analyze an educational source before generating study materials or teaching.

## Usage

`/lumi-analyze <file-or-text>`

## Execution Steps

Follow [workflows/source-analysis.md](../workflows/source-analysis.md):

1. Run `python3 scripts/extract_source.py <file>` to inspect format, capabilities, headings, and per-segment extraction status.
2. Present:
   - Detected format, metadata, and environment capabilities.
   - Section/heading outline with line or page references.
   - Explicit extraction status per segment (`EXTRACTED`, `UNREADABLE`, etc.).
   - Any unreadable segments or missing optional dependencies (e.g. PDF library absent).
3. Do **not** guess or reconstruct unreadable content.

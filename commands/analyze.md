# `/lumi-analyze` — Source Document Analysis

Analyze an educational source before generating study materials or teaching.

## Usage

`/lumi-analyze <file-or-text>`

## Execution Steps

Follow [workflows/source-analysis.md](../workflows/source-analysis.md):

1. Check `ocr_mode` via `python3 scripts/lumi_config.py get ocr_mode` (default: `agent_vision`). Explicit chat instructions always override config.
2. Run `python3 scripts/extract_source.py <file>` to inspect format, capabilities, headings, and per-segment extraction status. Do **not** prompt unnecessarily on clean text files where all segments are `EXTRACTED`.
3. Present:
   - Detected format, metadata, and environment capabilities.
   - Section/heading outline with line or page references.
   - Explicit extraction status per segment (`EXTRACTED`, `OCR_PROCESSED`, `PARTIALLY_READABLE`, `UNREADABLE`, `VISUAL_ONLY`, `NEEDS_REVIEW`).
   - Any unreadable segments or missing optional dependencies (e.g. PDF library absent).
4. **OCR / Visual Content Rule:** For `VISUAL_ONLY`, scanned, or image-based segments (or missing PDF/Office extractors), use the **host agent's own native Vision/OCR engine** by default (`ocr_mode = "agent_vision"`). **Do NOT use Lumi's internal OCR engine unless the user explicitly requests it in chat or sets `ocr_mode = "internal"`.** If `ocr_mode = "ask"`, offer host agent Vision (recommended default), an external OCR tool/skill, or Lumi's internal path (only if explicitly selected).
5. Do **not** guess or reconstruct unreadable content.

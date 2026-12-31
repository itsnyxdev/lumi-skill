# Document Formats & Extraction Status

## Page / Segment Extraction Statuses

Every page or meaningful segment must carry one status:

- `EXTRACTED`: Successfully extracted.
- `OCR_PROCESSED`: Extracted via OCR.
- `PARTIALLY_READABLE`: Only partial content recovered.
- `UNREADABLE`: Content could not be reliably extracted.
- `VISUAL_ONLY`: Visual content exists (diagrams/formulas/scans) without reliable text interpretation.
- `NEEDS_REVIEW`: Extraction quality is uncertain.

## Capability Probing

Before claiming format support, probe what is actually available in the runtime via `scripts/extract_source.py`:

| Format | Built-in (Stdlib) | Optional Enhancers |
|---|---|---|
| `.txt`, `.md` | Yes (UTF-8 / fallback decode report) | — |
| `.html`, `.htm` | Yes (`html.parser`) | — |
| `.pdf` | No (reported as unsupported if libs absent) | `pymupdf` (`fitz`), `pdfplumber`, `pypdf` |
| `.docx` | No (reported as unsupported if libs absent) | `python-docx` |
| `.pptx` | No (reported as unsupported if libs absent) | `python-pptx` |
| Scanned PDFs / Images | No (marked `VISUAL_ONLY` by `extract_source.py`) | Host agent Vision engine (default), external OCR tool/skill, or explicit internal path |

## OCR & Export Renderer Policy

`scripts/extract_source.py` and `scripts/export_document.py` serve as **optional, stdlib-first RTL-ready baselines/fallbacks**—not mandatory barriers that override the user or host agent.

### OCR / Visual Reading Policy
- Clean text files (`.md`, `.txt`, `.html`, selectable-text `.pdf`, `.docx`, `.pptx`) are extracted directly with `scripts/extract_source.py` without extra prompts.
- When visual reading or OCR is needed (scanned PDFs, images, handwriting, diagrams, formulas, or missing extractors), the default engine is the **host agent's own native multimodal/Vision engine** (`ocr_mode = "agent_vision"`).
- **Do NOT use the skill's own internal OCR/fallback engine unless the user explicitly requests it in chat or sets `ocr_mode = "internal"` via `/lumi-config`.**
- External OCR tools/skills (e.g., Tesseract, PaddleOCR) may be used when requested or configured (`ocr_mode = "external"`).
- Regardless of the OCR engine chosen, every segment must carry an accurate status code (`OCR_PROCESSED`, `PARTIALLY_READABLE`, `VISUAL_ONLY`, `UNREADABLE`, `NEEDS_REVIEW`) and unreadable text must never be fabricated.

### Document Export Policy
- `scripts/export_document.py` provides an optional RTL-ready baseline/fallback for `.md`, `.html`, `.pdf`, and `.docx`.
- For formatted outputs (`.pdf`, `.docx`, styled `.html`), respect `export_mode` from `/lumi-config` (`ask` | `internal` | `agent_choice`) and allow the user or host agent to pick richer renderers (Typst, LaTeX, Pandoc, Playwright/Chrome, or another PDF skill).
- Every chosen renderer must still preserve Lumi's structure, source-grounding tags, and [persian-typography.md](./persian-typography.md) rules for Persian/RTL content.

# Workflow: Source Analysis

1. **Check Config & Identify Inputs**:
   - Collect file paths or pasted text from the user.
   - Check the active OCR preference via `python3 scripts/lumi_config.py get ocr_mode` (default: `agent_vision`; explicit chat instructions always take precedence).
2. **Probe Capabilities & Extract Clean Text**:
   Run:
   ```bash
   python3 scripts/extract_source.py <path> [--out analysis.json]
   ```
   See [references/document-formats.md](../references/document-formats.md) for status codes.
   - Do **not** prompt unnecessarily on clean text inputs (`.md`, `.txt`, `.html`, selectable-text `.pdf`, `.docx`, `.pptx`) when all segments are `EXTRACTED`.
3. **Inspect Extraction Status & Apply OCR Policy**:
   - Check every segment/page status (`EXTRACTED`, `OCR_PROCESSED`, `PARTIALLY_READABLE`, `UNREADABLE`, `VISUAL_ONLY`, `NEEDS_REVIEW`).
   - When segments are `VISUAL_ONLY`, `UNREADABLE`, or `PARTIALLY_READABLE` (scanned PDFs, images, diagrams, formulas, handwriting) or when optional PDF/Office libraries are missing:
     - **Default (`ocr_mode = "agent_vision"`):** Use the **host agent's own native multimodal/Vision engine**. **Do NOT use Lumi's internal OCR engine unless the user explicitly asks for it in chat or sets `ocr_mode = "internal"`.**
     - **`ocr_mode = "internal"` (or explicit user request):** Use Lumi's internal extraction/OCR path and report exact limitations and affected locations.
     - **`ocr_mode = "external"` (or explicit user request):** Use an external OCR tool/skill (e.g., Tesseract, PaddleOCR, or another installed skill).
     - **`ocr_mode = "ask"`:** Present the concise options — (1) host agent's native Vision engine (default), (2) external OCR tool/skill, or (3) Lumi's internal path (only if explicitly chosen).
   - Never guess or fabricate unreadable content, regardless of which OCR engine is used.
4. **Structure & Ground**:
   - Summarize detected headings/sections, language, and key concepts using labels from [references/source-grounding.md](../references/source-grounding.md).
5. **Report (Per Config / Substantial Tasks)**:
   - Respect `generation_report` (`substantial` | `always` | `never`) and generate `generation-report.md` using `scripts/generate_report.py`.

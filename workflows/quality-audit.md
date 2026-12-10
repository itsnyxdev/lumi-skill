# Workflow: Quality Audit

1. **Load Standards**: Apply [references/source-grounding.md](../references/source-grounding.md) and [references/quality-standards.md](../references/quality-standards.md).
2. **Map Source Units to Output**:
   - List source chapters, sections, definitions, formulas, examples, and qualifications.
   - Assign each unit a coverage status (`FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, `UNREADABLE`, `NOT_APPLICABLE`, `NEEDS_REVIEW`).
3. **Verify Claim Grounding**:
   - Check that claims in the generated output are tagged or traceable as `SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, `UNVERIFIED`, or `UNCERTAIN`.
   - Flag any unsupported claim, invented citation, or silently omitted unreadable section.
4. **Emit Report**:
   - Present a qualitative breakdown first. Include measured counts only when verified; never fabricate percentages.
   - Persist `generation-report.md` via `scripts/generate_report.py` when requested or for substantial outputs.

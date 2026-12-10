# Workflow: Quality Audit

1. **Load Standards**: Apply [references/source-grounding.md](../references/source-grounding.md) and [references/quality-standards.md](../references/quality-standards.md).
2. **Map Source Units to Output**:
   - Run `python3 scripts/audit_coverage.py <extract.json> <generated.md>` for deterministic segment-level coverage counts.
   - Review each unit (`FULLY_COVERED`, `PARTIALLY_COVERED`, `OMITTED`, `UNREADABLE`, `NOT_APPLICABLE`, `NEEDS_REVIEW`).
3. **Verify Claim Grounding**:
   - Check that claims in the generated output are tagged or traceable as `SOURCE_SUPPORTED`, `DERIVED`, `SUPPLEMENTARY`, `UNVERIFIED`, or `UNCERTAIN`.
   - Flag any unsupported claim, invented citation, or silently omitted unreadable section.
4. **Emit Report**:
   - Present a qualitative breakdown first. Include measured counts only when verified; never fabricate percentages.
   - Persist `generation-report.md` via `scripts/generate_report.py` when requested or for substantial outputs.

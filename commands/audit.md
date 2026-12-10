# `/lumi-audit` — Coverage & Grounding Audit

Evaluate how accurately and completely generated material represents its source(s).

## Usage

`/lumi-audit <source-file> <generated-file>`

## Execution Steps

Follow [workflows/quality-audit.md](../workflows/quality-audit.md):

1. Extract the source structure (`python3 scripts/extract_source.py <source-file> --out .tmp/extract.json`).
2. Run `python3 scripts/audit_coverage.py .tmp/extract.json <generated-file>` and review with [references/quality-standards.md](../references/quality-standards.md).
3. Classify claims using [references/source-grounding.md](../references/source-grounding.md).
4. Output a structured audit listing:
   - Covered, partially covered, omitted, and unreadable units.
   - Supplementary (non-source) additions.
   - Unsupported or unverified claims requiring manual review.

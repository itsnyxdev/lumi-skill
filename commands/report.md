# `/lumi-report` — Generation Report

Produce `generation-report.md` per `LUMI.md` §19.1.

## Usage

`/lumi-report <input-json-or-source> [--output generation-report.md]`

## Execution Steps

1. If given a source file, first run `python3 scripts/extract_source.py <source> --out .tmp/extract.json`.
2. Run:
   ```bash
   python3 scripts/generate_report.py <extract-json> --output generation-report.md
   ```
3. Verify `generation-report.md` exists and review its sections before reporting completion.

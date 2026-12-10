# Quickstart Validation: Skill Distribution & Release Packaging

## 1. Verify `npx skills` Discovery

```bash
npx --yes skills add . --list
```

Expected: Discovers `lumi` skill at repository root without errors.

## 2. Verify Skill & Unit Tests

```bash
python3 scripts/validate_skill.py
python3 -m unittest discover -s tests -v
```

Expected: `OK` from `validate_skill.py` and all unit tests passing (including `tests/test_v1_0_0.py`).

## 3. Verify Local `.skill` Archive Packaging

```bash
zip -r /tmp/lumi-skill.zip . -x ".git/*" ".git" ".specify/*" ".specify" ".agents/*" ".agents" "specs/*" "specs" "tests/*" "tests"
mv /tmp/lumi-skill.zip /tmp/lumi-skill.skill
unzip -l /tmp/lumi-skill.skill
```

Expected: Valid ZIP archive containing `SKILL.md`, `commands/`, `workflows/`, `references/`, `scripts/`, `assets/`, `README*.md`, `LICENSE`; zero entries under `.specify`, `.agents`, `specs`, `tests`, or `.git`.

## 4. Verify GitHub Release `v1.0.0`

```bash
gh release view v1.0.0
```

Expected: Release `v1.0.0` is published with English release notes and `lumi-skill.skill` attached as a release asset.

#!/usr/bin/env python3
"""Validate Lumi repository-root Skill structure, metadata, and relative links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\((\.[^)#\s]+)(?:#[^)]*)?\)")
SCAN_DIRS = ("commands", "workflows", "references")


def parse_frontmatter(text: str) -> dict:
    """Extract YAML frontmatter from SKILL.md."""
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter ('---').")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is missing closing '---'.")
    raw = text[4:end]
    try:
        import yaml  # type: ignore

        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("SKILL.md frontmatter must be a YAML mapping.")
        return data
    except ImportError as exc:
        raise RuntimeError("PyYAML is required to parse SKILL.md frontmatter.") from exc


def validate_frontmatter(meta: dict) -> list[str]:
    """Validate agentskills.io frontmatter constraints."""
    errors: list[str] = []
    name = meta.get("name")
    if not isinstance(name, str) or not (1 <= len(name) <= 64) or not NAME_RE.match(name):
        errors.append(
            "Invalid 'name': must be 1-64 lowercase alphanumeric/hyphen chars, "
            "not starting/ending with '-'."
        )

    desc = meta.get("description")
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024:
        errors.append("Invalid 'description': must be a non-empty string <= 1024 chars.")

    compat = meta.get("compatibility")
    if compat is not None and (not isinstance(compat, str) or len(compat) > 500):
        errors.append("Invalid 'compatibility': must be a string <= 500 chars.")

    return errors


def check_links(root: Path) -> list[str]:
    """Verify all relative markdown links in SKILL.md and skill subdirectories exist."""
    errors: list[str] = []
    md_files = [root / "SKILL.md"]
    for sub in SCAN_DIRS:
        sub_dir = root / sub
        if sub_dir.is_dir():
            md_files.extend(sorted(sub_dir.glob("*.md")))

    for md_file in md_files:
        content = md_file.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(content):
            rel_target = match.group(1)
            resolved = (md_file.parent / rel_target).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken link in {md_file.relative_to(root)}: {rel_target}"
                )
    return errors


def check_architecture(root: Path) -> list[str]:
    """Ensure repository-root Skill architecture with no nested duplicates."""
    errors: list[str] = []
    nested_lumi = root / "lumi" / "SKILL.md"
    if nested_lumi.exists():
        errors.append("Architecture violation: nested lumi/SKILL.md must not exist.")

    agy_link = root / ".agents" / "skills" / "lumi"
    if agy_link.exists():
        if (agy_link / "SKILL.md").resolve() != (root / "SKILL.md").resolve():
            errors.append(
                ".agents/skills/lumi/SKILL.md does not resolve to repository-root SKILL.md."
            )
    return errors


def validate_repo(root: Path) -> list[str]:
    """Run all validation checks and return a list of error messages."""
    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        return ["Missing required SKILL.md at repository root."]

    errors: list[str] = []
    try:
        meta = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
        errors.extend(validate_frontmatter(meta))
    except (ValueError, RuntimeError) as exc:
        errors.append(str(exc))

    errors.extend(check_architecture(root))
    errors.extend(check_links(root))
    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate_repo(root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print(f"OK: {root / 'SKILL.md'} passed Agent Skills & architecture validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

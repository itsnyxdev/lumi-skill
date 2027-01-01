#!/usr/bin/env python3
"""Build the installable Lumi Skill from runtime files."""

from __future__ import annotations

import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from validate_skill import REQUIRED_TEMPLATE_FILES, validate_repo


def package_skill(root: Path, output: Path) -> None:
    files = {"SKILL.md", "LICENSE", "templates/DESIGN.md"}
    files.update(
        f"templates/{name}" for name in REQUIRED_TEMPLATE_FILES
        if not name.endswith(("sample.html", "style-guide.html"))
    )
    for directory, suffixes in {
        "commands": {".md"}, "workflows": {".md"},
        "references": {".md", ".css", ".js"}, "scripts": {".py"},
    }.items():
        files.update(
            str(path.relative_to(root)) for path in (root / directory).rglob("*")
            if path.suffix in suffixes
        )

    errors = validate_repo(root, package=True)
    if errors:
        raise ValueError("\n".join(errors))
    with ZipFile(output, "w", ZIP_DEFLATED, compresslevel=9) as archive:
        for name in sorted(files):
            archive.writestr(name, (root / name).read_bytes())


if __name__ == "__main__":
    package_skill(
        Path(__file__).resolve().parent.parent,
        Path(sys.argv[1]) if len(sys.argv) > 1 else Path("lumi-skill.skill"),
    )

#!/usr/bin/env python3
"""Two-tier JSON configuration manager for Lumi Skill (global + project)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

DEFAULTS: dict[str, Any] = {
    "translation_target_lang": "fa",
    "explain_lang": "auto",
    "bilingual_terms": True,
    "ocr_mode": "agent_vision",
    "export_mode": "ask",
    "default_export_format": "md",
    "generation_report": "substantial",
    "default_template": "breeze",
    "default_palette": "signature",
}

ALLOWED_ENUMS: dict[str, tuple[str, ...]] = {
    "ocr_mode": ("agent_vision", "ask", "internal", "external"),
    "export_mode": ("ask", "internal", "agent_choice"),
    "default_export_format": ("md", "html", "pdf", "docx"),
    "generation_report": ("substantial", "always", "never"),
    "default_template": ("breeze", "folio", "spark", "chalk", "sketch", "margin", "ask"),
    "default_palette": ("signature", "sky", "matcha", "latte", "berry", "coral", "ask"),
}

BOOL_TRUE = {"true", "yes", "1"}
BOOL_FALSE = {"false", "no", "0"}


def default_global_path() -> Path:
    """Return the default global config path (~/.config/lumi/config.json)."""
    xdg = os.environ.get("XDG_CONFIG_HOME")
    base = Path(xdg) if xdg else Path.home() / ".config"
    return base / "lumi" / "config.json"


def default_project_path(cwd: Path | None = None) -> Path:
    """Return the default project config path (<cwd>/.lumi/config.json)."""
    return (cwd or Path.cwd()) / ".lumi" / "config.json"


def _resolve_paths(
    global_path: Path | None = None,
    project_path: Path | None = None,
) -> tuple[Path, Path]:
    return (
        Path(global_path) if global_path is not None else default_global_path(),
        Path(project_path) if project_path is not None else default_project_path(),
    )


def load_layer(path: Path) -> dict[str, Any]:
    """Load a single config JSON layer; return {} if the file does not exist."""
    if not path.is_file():
        return {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Malformed JSON in config file {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise ValueError(f"Config file {path} must contain a JSON object at the top level.")
    return raw


def validate_key(key: str) -> str:
    """Ensure a configuration key is known."""
    if key not in DEFAULTS:
        valid = ", ".join(sorted(DEFAULTS))
        raise ValueError(f"Unknown config key '{key}'. Valid keys: {valid}.")
    return key


def validate_value(key: str, raw_value: Any) -> Any:
    """Validate and normalize a configuration value for a given key."""
    validate_key(key)
    default_val = DEFAULTS[key]

    if isinstance(default_val, bool):
        if isinstance(raw_value, bool):
            return raw_value
        if isinstance(raw_value, str):
            lowered = raw_value.strip().lower()
            if lowered in BOOL_TRUE:
                return True
            if lowered in BOOL_FALSE:
                return False
        raise ValueError(
            f"Invalid boolean value '{raw_value}' for '{key}'. "
            "Use true/false, yes/no, or 1/0."
        )

    if not isinstance(raw_value, str):
        raise ValueError(f"Invalid value '{raw_value}' for '{key}': expected a string.")

    val = raw_value.strip()
    if key in ALLOWED_ENUMS:
        allowed = ALLOWED_ENUMS[key]
        if val not in allowed:
            raise ValueError(
                f"Invalid value '{val}' for '{key}'. Allowed values: {', '.join(allowed)}."
            )
        return val

    if not val:
        raise ValueError(f"Value for '{key}' cannot be empty.")
    return val


def resolve_config(
    global_path: Path | None = None,
    project_path: Path | None = None,
) -> dict[str, Any]:
    """Resolve effective config with precedence: project > global > defaults."""
    g_path, p_path = _resolve_paths(global_path, project_path)
    global_layer = load_layer(g_path)
    project_layer = load_layer(p_path)

    values: dict[str, Any] = {}
    sources: dict[str, str] = {}

    for key, default_val in DEFAULTS.items():
        if key in project_layer:
            values[key] = validate_value(key, project_layer[key])
            sources[key] = "project"
        elif key in global_layer:
            values[key] = validate_value(key, global_layer[key])
            sources[key] = "global"
        else:
            values[key] = default_val
            sources[key] = "default"

    return {
        "values": values,
        "sources": sources,
        "paths": {
            "global": str(g_path),
            "project": str(p_path),
        },
    }


def _save_layer(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _target_path(
    scope: str,
    global_path: Path | None = None,
    project_path: Path | None = None,
) -> Path:
    g_path, p_path = _resolve_paths(global_path, project_path)
    if scope == "global":
        return g_path
    if scope == "project":
        return p_path
    raise ValueError(f"Invalid scope '{scope}'. Use 'project' or 'global'.")


def set_config(
    key: str,
    raw_value: Any,
    scope: str = "project",
    global_path: Path | None = None,
    project_path: Path | None = None,
) -> dict[str, Any]:
    """Validate and save a single config override to the requested scope."""
    value = validate_value(key, raw_value)
    target = _target_path(scope, global_path, project_path)
    layer = load_layer(target)
    layer[key] = value
    _save_layer(target, layer)
    return resolve_config(global_path, project_path)


def reset_config(
    key: str | None = None,
    scope: str = "project",
    global_path: Path | None = None,
    project_path: Path | None = None,
) -> dict[str, Any]:
    """Remove a single key override or delete the entire scope config file."""
    target = _target_path(scope, global_path, project_path)
    if key is None:
        if target.exists():
            target.unlink()
    else:
        validate_key(key)
        layer = load_layer(target)
        if key in layer:
            del layer[key]
            if layer:
                _save_layer(target, layer)
            elif target.exists():
                target.unlink()
    return resolve_config(global_path, project_path)


def format_show(resolved: dict[str, Any]) -> str:
    """Format resolved configuration for human-readable CLI output."""
    lines = ["Lumi Configuration (precedence: chat > project > global > default):"]
    for key in DEFAULTS:
        val = resolved["values"][key]
        src = resolved["sources"][key]
        if isinstance(val, bool):
            val_str = "true" if val else "false"
        else:
            val_str = str(val)
        lines.append(f"  {key} = {val_str}  [{src}]")
    lines.append("")
    lines.append(f"Project file: {resolved['paths']['project']}")
    lines.append(f"Global file:  {resolved['paths']['global']}")
    return "\n".join(lines)


def _add_path_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--global-path", type=Path, default=None, help="Override global config path.")
    parser.add_argument("--project-path", type=Path, default=None, help="Override project config path.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage Lumi two-tier JSON configuration.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_show = sub.add_parser("show", help="Show effective configuration and sources.")
    p_show.add_argument("--json", action="store_true", help="Output resolved config as JSON.")
    _add_path_args(p_show)

    p_get = sub.add_parser("get", help="Print the effective value of a single key.")
    p_get.add_argument("key")
    _add_path_args(p_get)

    p_set = sub.add_parser("set", help="Set a configuration value in project or global scope.")
    p_set.add_argument("key")
    p_set.add_argument("value")
    p_set.add_argument("--scope", choices=("project", "global"), default="project")
    _add_path_args(p_set)

    p_reset = sub.add_parser("reset", help="Reset a single key or an entire scope config file.")
    p_reset.add_argument("key", nargs="?", default=None)
    p_reset.add_argument("--scope", choices=("project", "global"), default="project")
    _add_path_args(p_reset)

    args = parser.parse_args()
    try:
        if args.cmd == "show":
            resolved = resolve_config(args.global_path, args.project_path)
            if args.json:
                print(json.dumps(resolved, indent=2, ensure_ascii=False))
            else:
                print(format_show(resolved))
        elif args.cmd == "get":
            validate_key(args.key)
            resolved = resolve_config(args.global_path, args.project_path)
            val = resolved["values"][args.key]
            print("true" if val is True else ("false" if val is False else val))
        elif args.cmd == "set":
            resolved = set_config(args.key, args.value, args.scope, args.global_path, args.project_path)
            val = resolved["values"][args.key]
            val_str = "true" if val is True else ("false" if val is False else val)
            print(f"Updated {args.key} = {val_str} (scope: {args.scope}).")
        elif args.cmd == "reset":
            reset_config(args.key, args.scope, args.global_path, args.project_path)
            target = args.key if args.key is not None else "all keys"
            print(f"Reset {target} (scope: {args.scope}).")
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

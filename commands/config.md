# `/lumi-config` — Manage Lumi Preferences

View, update, or reset Lumi's two-tier JSON configuration for the current workspace or globally.

## Usage

- `/lumi-config` — Interactive view & guided update
- `/lumi-config show` — Display effective settings and where each value comes from
- `/lumi-config set <key> <value> [--project|--global]` — Save a preference (default: `--project`)
- `/lumi-config reset [key] [--project|--global]` — Remove a key override or clear a scope file

## Precedence

1. **Explicit instruction in the current chat** (highest priority)
2. **Project config** (`.lumi/config.json`)
3. **Global config** (`~/.config/lumi/config.json`, respecting `XDG_CONFIG_HOME`)
4. **Built-in defaults**

## Settings

| Key | Allowed Values | Default | Notes |
|---|---|---|---|
| `translation_target_lang` | Non-empty language code (e.g., `fa`, `en`, `ar`) | `fa` | Default target language for `/lumi-translate` |
| `explain_lang` | `auto` or language code | `auto` | Preferred language for explanations |
| `bilingual_terms` | `true` \| `false` | `true` | Keep original technical terms alongside translations |
| `ocr_mode` | `agent_vision` \| `ask` \| `internal` \| `external` | `agent_vision` | Uses host agent's native Vision engine by default; Lumi's internal OCR path is never used unless explicitly requested or set to `internal` |
| `export_mode` | `ask` \| `internal` \| `agent_choice` | `ask` | Controls whether formatted exports ask, use `scripts/export_document.py`, or let the agent pick a richer renderer |
| `default_export_format` | `md` \| `html` \| `pdf` \| `docx` | `md` | Default output format for study materials |
| `generation_report` | `substantial` \| `always` \| `never` | `substantial` | When to generate `generation-report.md` |
| `default_template` | `breeze` \| `folio` \| `spark` \| `chalk` \| `sketch` \| `margin` \| `ask` | `breeze` | Default visual template for HTML/PDF exports (see [templates/DESIGN.md](../templates/DESIGN.md)) |
| `default_palette` | `signature` \| `sky` \| `matcha` \| `latte` \| `berry` \| `coral` \| `ask` | `signature` | Default color palette (`signature` uses each template's own palette; `chalk` is locked to `graphite`) |

## Execution Steps

1. Run `python3 scripts/lumi_config.py show` (or `show --json`) to inspect effective values and their source (`default`, `global`, or `project`).
2. When called with no arguments, present the current configuration cleanly and ask which setting(s) the user wants to change and whether to save them for this project (`--scope project`) or globally (`--scope global`).
3. For `set`: run `python3 scripts/lumi_config.py set <key> <value> --scope <project|global>`.
4. For `reset`: run `python3 scripts/lumi_config.py reset [key] --scope <project|global>`.
5. Never claim a setting was changed unless the script exits `0` and confirms the update.

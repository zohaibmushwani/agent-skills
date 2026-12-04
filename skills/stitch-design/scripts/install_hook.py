#!/usr/bin/env python3
"""Add the Stitch reminder hook to ~/.claude/settings.json. Safe to run again."""
import json, shutil, time
from pathlib import Path

source = Path(__file__).resolve().parent.parent / "hooks" / "stitch-wait-reminder.py"
claude = Path.home() / ".claude"
hook = claude / "hooks" / source.name
settings = claude / "settings.json"

# Read settings first, so a broken file stops the install before anything changes.
config = json.loads(settings.read_text()) if settings.exists() else {}

hook.parent.mkdir(parents=True, exist_ok=True)
shutil.copy(source, hook)

entries = config.setdefault("hooks", {}).setdefault("PostToolUse", [])
if hook.name not in json.dumps(entries):
    if settings.exists():
        shutil.copy(settings, f"{settings}.bak-{int(time.time())}")
    entries.append({
        "matcher": "mcp__Claude_Browser__computer|mcp__Claude_Browser__browser_batch",
        "hooks": [{"type": "command", "command": f"python3 -I ~/.claude/hooks/{hook.name}", "timeout": 10}],
    })
    settings.write_text(json.dumps(config, indent=2) + "\n")

print("Hook installed. Open a new Claude Code session to use it.")

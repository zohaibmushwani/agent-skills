#!/usr/bin/env python3
"""PostToolUse hook: after a prompt is submitted in Google Stitch, remind Claude how to wait."""
import json
import sys


def pressed_return(step):
    return step.get("action") == "key" and "Return" in str(step.get("text", ""))


def main():
    data = json.load(sys.stdin)
    tool_input = data.get("tool_input") or {}
    if "stitch.google.com" not in json.dumps(data.get("tool_response")):
        return
    steps = [a.get("input") or {} for a in tool_input.get("actions", [])] or [tool_input]
    if not any(pressed_return(s) for s in steps):
        return
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": (
            "A prompt was submitted in Google Stitch. Use the stitch-design skill: wait for the "
            "completion signal with `await __stitch.wait()` (install it first if missing) instead of "
            "fixed waits, screenshot and review the result, then send the next prompt."
        ),
    }}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass

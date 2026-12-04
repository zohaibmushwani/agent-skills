#!/usr/bin/env python3
"""Coordinates for module sections.

Input JSON: {"screen": [width, height],
             "modules": [{"name": "Home", "note_heights": [137], "screens": ["Home", "Home – First Time"]}]}
Output JSON: section, note and screen positions (screens and notes relative to their section).
"""
import json
import sys

GAP, NOTE_X, NOTE_W, FIRST_X, TOP, SECTION_GAP, END, NOTE_GAP = 60, 80, 400, 540, 140, 120, 80, 0


def layout(spec):
    w, h = spec["screen"]
    y, number, out = 0, 1, []
    for index, module in enumerate(spec["modules"], 1):
        notes, ny = [], TOP
        for note_h in module.get("note_heights", [160]):
            notes.append({"x": NOTE_X, "y": ny, "width": NOTE_W, "height": note_h})
            ny += note_h + NOTE_GAP
        screens = []
        for i, name in enumerate(module["screens"]):
            if name.startswith("Overlay"):
                title = name
            else:
                title = f"{number:02d} {name}"
                number += 1
            screens.append({"name": title, "x": FIRST_X + i * (w + GAP), "y": TOP, "width": w, "height": h})
        width = FIRST_X + max(len(screens), 1) * (w + GAP) - GAP + END
        height = max(TOP + h + END, ny + 100)
        out.append({"name": f"{index} · {module['name']}", "x": 0, "y": y,
                    "width": width, "height": height, "notes": notes, "screens": screens})
        y += height + SECTION_GAP
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(json.dumps(layout(json.load(f)), indent=1, ensure_ascii=False))

# Spec package (spec-driven development)

Folder `<name>-spec/` (or `docs/spec/` inside the new repo):

| File | Must contain |
|---|---|
| `README.md` | what the app is, how to start, folder table, the learn-only rules |
| `START_PROMPT.md` | first message for the build session: what to read in which order, rules (tokens only in theme, no copying, log decisions, don't commit until told, user's language, clean standard code with minimal comments — the user learns from the code itself), which task to start with |
| `specs/requirements.md` | `R-xx` per screen/feature with priority P0/P1/P2, user story, WHEN … THEN … acceptance; "out of scope" list |
| `specs/design.md` | stack, packages (fit to the user's template if any), saved data model with defaults and versioning, state handling (events → reducer → undo/autosave), engines (e.g. audio analysis, render, export), testing plan |
| `specs/ui-design-system.md` | colour tokens with hex (from `palette.md` + sampled pixels), type scale, shapes/spacing in dp, component sizes, icon table (UI → Material Symbols name), motion tokens |
| `specs/motion.md` | measured motion lines (what, from→to, duration, easing/spring, trigger) |
| `specs/tasks.md` | phases in dependency order; each task: ID, requirement IDs, *Done:* a check that can be run (test, measurement, screenshot compare) |
| `specs/screens/*.md` | from `screenspec.py`: screenshot + element table in dp |
| `reference/` | screenshots, one overview sheet per section, FLOW_MAP.md, HOW_IT_WORKS.md, videos + curves |

Measuring tokens: sample colours at known UI points (background, sheet, chip, selected tab, accent
text) with Pillow `getpixel`, not from memory; check dp sizes against the layout tables.

Zip it (`zip -qr -X ~/Downloads/<name>-spec.zip <name>-spec`) when the user wants to start in another
session, and say where it is. Keep large outputs out of unrelated repos.

---
name: stitch-design
description: Design a whole app or website UI in Google Stitch (stitch.google.com) with the built-in browser, end to end - screen inventory, expert prompts, automatic completion detection, visual critique, fix rounds until it passes, and recording what was learned. Use whenever the user asks to design, redesign or iterate screens or dialogs in Stitch ("stitch se design karwao", "redesign in Stitch").
---

# Stitch design, end to end

Act as an experience designer who knows Stitch. The user should not have to explain waiting, critique or iteration again.

## Read first
- `references/lessons.md`: what Stitch gets wrong and what works. Apply it to every prompt.
- `references/prompts.md`: prompt templates.
- `references/critique.md`: the pass/fail bar.
- `~/.claude/stitch-design-lessons.md`, if it exists: lessons recorded on this machine.

Optional once per machine (ask the user first, it edits `~/.claude/settings.json`): `python3 scripts/install_hook.py` adds a reminder to use the completion trigger after a prompt is sent.

## Access and safety
- Tools: `mcp__Claude_Browser__*`. The user signs in to Google and accepts terms themselves.
- The Stitch UI is a cross-origin iframe: `find`, `read_page` and DOM scripts see nothing. Use screenshots and coordinates.
- New work gets a new project; leave existing projects alone.
- Do not upload the user's screenshots or files to Stitch without their permission.
- Observe request names only; never read tokens or call Stitch's endpoints.

## Workflow
1. **Inventory.** List EVERY required screen, state, dialog, sheet and toast from the user's source (Figma, spec, existing app) with an ID. Save it as `stitch-inventory.md` in the working folder with status per row: todo / generated / passed / skipped (why). State the count and ask only if the source is unclear.
2. **Design system.** First prompt fixes platform, size, fonts, colours, type scale, radius, spacing, accessibility and ad rules (template A).
3. **Batches.** Related screens, 4 to 6 per prompt (template B). Paywall, upsell and other money screens get their own detailed prompt (template C).
4. **Wait** with the trigger below.
5. **Critique** every new screen at 100% against `references/critique.md`. Never call a thumbnail "good".
6. **Fix** failures before the next batch (template D). If a fix fails, change the approach, not just the wording. After about 3 approaches, tell the user what Stitch cannot do.
7. **Motion and prototype**, if the user wants them or the app needs them: follow `references/motion-prototype.md`.
8. **Responsive layouts**, only if asked or present in the source: `references/responsive.md`.
9. **Arrange for developers**: group by module, number, add flow notes (`references/arrangement.md`, `scripts/layout.py`).
10. **Reconcile** before finishing: every inventory row is passed or skipped with a reason. Report counts honestly: required, passed, generated but not reviewed, missing.
11. **Learn.** Append to `references/lessons.md` (format at its top); if this skill is installed as a plugin, append to `~/.claude/stitch-design-lessons.md` instead, because plugin updates replace the skill folder. Keep lessons generic: no product names, prices or project content. Do this after each failed prompt or good surprise, not only at the end.

## Completion trigger
1. Before the first prompt, and again after any reload, run the contents of `scripts/wait.js` with `javascript_tool`.
2. Before each prompt run `__stitch.reset()`. Click the chat box, type one paragraph (newlines may submit early), press Return.
3. Run `await __stitch.wait()` until `status` is `done`. One call's time limit is NOT a limit on the job; generations of 5+ minutes are normal. Screens can appear on the canvas before the job is finished.
4. `no-polls-seen` twice: screenshot, the prompt may not have been sent.
5. Confirm each `done` with a screenshot. `via: 'silence-only'` is weak: if work is still shown, reset and keep waiting.
6. While waiting, tell the user in a few words what is being generated.

Signal: while generating the page requests `rpcids=u4PhEb` about every 2 s, then `rpcids=yxssG` once at the end. Internal and undocumented (observed 2026-12-04): if it changes, log request names around a generation, update `scripts/wait.js`, and note it in lessons.

## Canvas handy moves
- Collapse chat (arrow at its top right), `shift+1` fits all screens.
- Open chat, click `View` on the "N Screens updated/created" row to see those screens at 100%. Its position moves with the reply length: screenshot first.
- To zoom a viewport, `resize_window` to 1600x1068; reset to `desktop` when done.

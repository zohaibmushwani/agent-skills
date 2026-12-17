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
- `references/art-direction.md`: how to avoid a clean but generic result.
- `references/stitch-guide.md`: Stitch's own prompting advice, modes, variations, public examples.
- `~/.claude/stitch-design-lessons.md`, if it exists: lessons recorded on this machine.

Optional once per machine (ask the user first, it edits `~/.claude/settings.json`): `python3 scripts/install_hook.py` adds a reminder after a prompt is sent. It points at `scripts/wait.js` (see 'Sending a prompt') and fires only when a prompt is sent with Return.

## Access and safety
- Tools: `mcp__Claude_Browser__*`. The user signs in to Google and accepts terms themselves.
- The Stitch UI is a cross-origin iframe: `find`, `read_page` and DOM scripts see nothing. Use screenshots and coordinates. (`scripts/wait.js` still works: it only watches request names.)
- New work gets a new project; leave existing projects alone.
- Do not upload the user's screenshots or files to Stitch without their permission.
- Observe request names only; never read tokens or call Stitch's endpoints.

## Workflow
**Quick mode** (5 screens or fewer, and no motion, responsive layout or developer handoff asked): do steps 1, 2 with its gate, 4, 5, 6 and 11 to 13; use step 3 only for screens left after the first 3; skip 7 to 10 (motion in the prompts still applies).

1. **Inventory.** List EVERY required screen, state, dialog, sheet and toast from the user's source (Figma, spec, existing app) with an ID. Save it as `stitch-inventory.md` in the working folder with status per row: todo / generated / passed / skipped (why). State the count and ask only if the source is unclear.
   **Always in the inventory of a mobile app, not optional, even if the source or the reference app lacks them:** a splash screen, a first-run language picker (flags, Continue) plus a Language row in Settings, and intro/onboarding slides (usually 3, the last one leading into the app or its first permission screen). Wire them as one flow: Splash > Language > Intro 1-3 > first app screen. Leave one out only if the user says so, and record it as skipped with that reason. How to design them (splash before an ad, what each intro slide says, animation, claims): `references/onboarding.md`.
1a. **Inspiration (when you do not know the app type well).** Before art direction, search Google Play for the category (top 5 to 8 by installs and rating), open each listing's screenshots in the browser, and note per app: layout of the hub, colour base (light or dark), what is on the first screen, paywall style. Write a 6-line inspiration note in the working folder: what to borrow, what to avoid, and one way to be clearly better. Use it to plan the prompts. Look only; do not copy exact art, names or copy. Skip when the user supplies a reference app or Figma.
2. **Art direction and design system.** Choose one signature direction (`references/art-direction.md`). First prompt fixes it together with platform, size, fonts, colours, type scale, radius, spacing, accessibility and ad rules (template A) and asks for only 3 key screens: hub, core task, result.
   **Gate:** critique them as a demanding designer (not only the checklist), fix, then get the user's approval of the look before any batch. If the user asks for better without naming faults, do not ask which: say the faults yourself and redesign as NEW screens beside the old ones (template E).
3. **Batches.** After approval, name one anchor screen and write the locked preamble (template F); start every later prompt with it. Related screens, 4 to 6 per prompt (template B); use smaller batches if screens get skipped or drift. Paywall, upsell and other money screens get their own detailed prompt (template C). If the app benefits from animation, put the motion spec (`references/motion-prototype.md`, including content visible by default, no opacity 0 start states, and `prefers-reduced-motion`) in every batch prompt, quick mode included, and review it with that batch.
4. **Wait** with `scripts/wait.js` as in 'Sending a prompt' below; no manual waits.
5. **Critique** (hybrid review below first) every new screen at 100% against `references/critique.md` (see Canvas handy moves for a view large enough). Never call a thumbnail "good".
6. **Fix** failures before the next batch (template D). If a fix fails, change the approach, not just the wording. After about 3 approaches, tell the user what Stitch cannot do.
7. **Prototype and motion handoff** (per-screen motion is already added in the batches), if the user wants them or the app needs them: follow `references/motion-prototype.md`.
8. **Responsive layouts**, only if asked or present in the source: `references/responsive.md`.
9. **Standardize**: compare headers, tabs, icons and spacing side by side with the anchor; fix drift on the affected screens (template G).
10. **Arrange for developers**: group by module, number, add flow notes (`references/arrangement.md`, `scripts/layout.py`).
11. **Reconcile** before finishing: every inventory row is passed or skipped with a reason. Report counts honestly: required, passed, generated but not reviewed, missing.
    Before calling the design final or ready for developers, also check: every bottom-nav tab has the same header style and status bar; small pills and switches have a 48px tap area (transparent padding, drawn size unchanged); every destructive action has its own confirm whose copy is true for that action (for example, do not promise a restore that cannot happen).
12. **Close.** If the user stops or closes the project, stop prompting at once. Keep the Stitch project (never delete it unasked). Write in the working folder: project link, counts, approved direction, what comes next, lessons.
13. **Learn.** Every critique is training data, whoever it comes from: the user, a reviewing model or subagent, or your own review. When one arrives, record it in the same turn without being asked: what was wrong and what works goes in `references/lessons.md`; if it is a check that should have caught the fault before showing the work, also add it to `references/critique.md`. Skip one-off taste for a single product and claims you did not verify or disagree with. Append to `references/lessons.md` (format at its top); if this skill is installed as a plugin, append to `~/.claude/stitch-design-lessons.md` instead, because plugin updates replace the skill folder. Keep lessons generic: no product names, prices or project content. Do this after each failed prompt or good surprise, not only at the end.

## Sending a prompt and knowing it finished
Selection first, every time (a prompt without the right chip edits the wrong screen or creates a new one):
1. Collapse chat, click empty canvas to deselect, drag a tight marquee around ONE screen (shift/cmd-click do not multi-select), `shift+2`.
2. The size badge under the screen must read the requested size (for example `390 x 884`). Open chat, click the input, type.
3. Before sending, screenshot: exactly one chip, the right name. Then click the send arrow (it moves as the box grows; take it from a fresh screenshot). Return does not always send.
4. Typical coordinates in the 800x576 frame: open chat (33,69), collapse (265,67), input (150,497), send (253,534). Take them from a screenshot, not from memory.
Know it finished with `scripts/wait.js`, the primary method:
1. Once per page load (again after any navigation or reload), run the contents of `scripts/wait.js` with `javascript_tool`; it returns `ready`.
2. Right before clicking send: `window.__stitch.reset()`.
3. After sending: `JSON.stringify(await window.__stitch.wait(28000,20000))`. While `status` is `generating`, make the same call again (no reset in between).
4. On `done`, take one screenshot to confirm: reply in chat, no shimmer. Small single-screen edits finish in under a minute; do not resend.
5. Only on `no-polls-seen` after a send: screenshot (the prompt may not have been sent, or a short edit already finished), then fall back to MCP `list_screens` or a canvas check.

Never loop manual `computer` `wait` actions while the script works.
First prompt from the Stitch home page: sending it navigates to a new project URL. Inject after the project page has loaded, skip the reset, and call `wait` as in 3; the polls continue there.
After a send, check the row for a duplicate new screen. Confirm the change in the html (hybrid review), not only in the reply.

## Hybrid review: MCP for facts, browser for actions, pixels only when needed
Canvas squinting is the slowest step. Split the work:
1. **Drive in the browser chat** (prompts, marquee select, undo, delete, drag). MCP edits are unreliable (see lessons). Computer-use cannot click inside a browser, so it is not a driver here.
2. **Detect completion with `scripts/wait.js`** (see 'Sending a prompt'). MCP is the fallback after `no-polls-seen`: new screen ids in `list_screens`, or a changed screenshot/html file name for a selected screen, means it finished. Then confirm with one canvas screenshot.
3. **Audit with MCP, no canvas** (cheap, do it for every screen):
   - frame size and position: `get_project` `screenInstances` (width, height, x, y, hidden). `list_screens` heights (780x1768 = 390x884 at 2x) can be a stored-screenshot artifact; the canvas size badge agrees with `screenInstances`.
   - duplicates: two visible instances at the same x,y are a real stack; `hidden: true` ones are ghosts of deleted screens. Compare titles with `stitch-inventory.md`.
   - `download_file` on `htmlCode.name` and read the html: font sizes under 12, targets under 48, off-palette hex, `<script>`, fixed frame height with overflow hidden, copy and counts (dates, page numbers). The html is current; the MCP screenshot may be blank or stale.
4. **Look only where the audit cannot**: layout, art, balance. Canvas 100% for the few flagged screens. For real pixel detail use computer-use `app_screenshot` and `app_zoom` on a window that shows Stitch (view-only is enough); this magnifies, the browser `zoom` only crops. A final `shift+1` glance per batch catches missing dialogs or raw script text.
5. Record the audit result per screen in `stitch-inventory.md` as three columns: frame ok, html ok, eyes ok. 'Passed' needs all three; say which were not done.

Budget and limits:
- Cost per call in context: one screen's html about 5k tokens, `list_screens` about 15k and `get_project` about 12k for 48 screens. Do not poll them. Read html for flagged screens first (the ones you just edited, tall frames, dense toolbars and charts), the rest when asked.
- Two failed fix prompts on the same element: keep the original and say so. Do not try a third time.
- `update_project` can set x, y, label, hidden, groupId and groupName, but a hide test returned success with no change. Test one screen and re-read with `get_project` before relying on it. Arrange on the canvas (arrangement.md) until it is proven.
- Computer-use `app_zoom` for pixel detail is untested.

## Canvas handy moves
- Collapse chat (arrow at its top right), `shift+1` fits all screens.
- Review one screen: click its title, `shift+2`, screenshot; `Escape` before the next. Scroll left/right pans along a row. The `zoom` action only crops, it does not magnify.
- Open chat, click `View` on the "N Screens updated/created" row to see those screens at 100%. Its position moves with the reply length: screenshot first.
- Screenshots can be scaled down, so the canvas saying 100% does not mean you see 100%. For review, keep the pane at its `desktop` size, press `shift+0` (100% canvas zoom) and scroll up, down and sideways across each screen. Do not enlarge the viewport for this: a wide one (1600x1068) and a tall one (800x1200) both made phone screens smaller in the screenshot. Before calling a small icon or label wrong, check it at this zoom.

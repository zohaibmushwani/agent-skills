# Developer-friendly arrangement (final delivery)

Convention taken from a real handoff file. If the user's own file already has a convention, follow theirs.

## Rules
- One section per module, stacked vertically, named `N · Module` (Onboarding, Home, each feature, History, Settings, Ads/Returning/Exit).
- Inside a section: flow notes in a left column, then screens left to right in the order the user meets them.
- Number screens across the whole app: `NN Module – State` (`11 Search – Results`, `15 Search – Filters`).
- Overlays and system dialogs sit right after the screen that opens them, named `Overlay – …`.
- Notes say how you get from screen to screen with arrows, what triggers each state, and what needs permission. Add one ad placement note if the app has ads.
- Reusable dialogs, toasts and ad units go in their own section, grouped, named `Dialog/Group/Name`, `Toast/Name`, `Ad/Type`.
- One prototype flow per module, plus one full first-launch flow.
- Older portrait variant: no sections; one row per module, row pitch 1100, screen pitch 450, title 40 above each screen, module label at x=-380, note after the last screen.

## Geometry
Run `python3 scripts/layout.py modules.json` for coordinates. Screen gap 60, note column x=80 width 400, first screen x=540, top 140, section gap 120.

## Applying it
- Figma (best): after the user brings the designs into Figma, use the Figma write tools to create sections, move and rename frames, add notes and flows from the layout output. Work in a copy or a new page; ask before changing the user's file.
- Stitch canvas: screens CAN be arranged by dragging (tested 2026-12-04). No sections; use rows per module, screens left to right in flow order. See the method below.

## Arranging on the Stitch canvas
1. Write the target grid first (module row, order) from the inventory.
2. Collapse the chat. Press Escape, then `shift+1`, then screenshot. The view can shift after the first interaction, so always take coordinates from a fresh screenshot.
3. `left_click_drag` moved a screen only HALF the requested distance (seen with and without a resized viewport): to move by d, set the end point at start + 2d. Measure with one drag first, then undo it with `cmd+z`.
4. Press Escape before each drag; a selected screen's toolbar blocks the next press.
5. The end point must stay inside the window: move far in two hops.
6. Screenshot after every few drags. `cmd+z` once per wrong move; never undo more than the moves you made.
7. Cost warning (tested 2026-12-04, 40 screens): arranging in Stitch is slow and error-prone. `cmd+shift+f` (Format) puts EVERY screen in one row, even with a selection. Shift-click multi-select works and shows align/distribute buttons, but the view can shift on the first click, and a drag then pans or grabs the wrong screen. Prefer Figma for arrangement; arrange in Stitch only for a handful of screens.
8. Module labels: the canvas text tool exists but was not tested. A full multi-screen arrangement has not been run end to end yet.

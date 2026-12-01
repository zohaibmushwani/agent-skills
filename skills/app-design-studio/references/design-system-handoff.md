# Design system and handoff (after screens are approved)

Adapted from a production pipeline. Use when the user wants components, tokens, code, or a design-to-code check. Skip for concept-only requests.

## 1. Component inventory (from what is actually drawn)
1. Look at every approved screen image. For each repeated part (main button, second button, text button, icon button, input, search field, card, list row, chip, badge, tab bar, top bar, dialog, bottom sheet, empty state, toggle, checkbox, progress bar, avatar) note fill, text colour, border, corner size, lettering, shadow.
2. Add a component only when a listed screen needs it (a form needs an input, a destructive action needs a dialog). Do not invent parts no screen needs.
3. Merge duplicates: one "Main button" even if used on five screens. A different look is a different component ("Main button", "Second button"), not a variant.
4. Per component: short slug id, plain 2-4 word name (no CTA/FAB/atom jargon), purpose in one sentence, sample text (max 30 chars) taken from the screens, 0-3 variants, states, token roles used (fill, text, border, corner size, type style, elevation), screens it is used on.
5. States: always default first. Buttons, chips, list rows, icon buttons: default, pressed, disabled. Inputs: default, focused, error. Selectable chips and tabs add selected. Cards, badges, bars, dialogs, sheets, empty states, avatars: default only.
6. Keep it to 6-14 components. Prefer what is drawn over what you imagine.
7. Also record a type scale (4-7 styles measured for a 390 px wide screen: id, name, display or body, size, weight, line height, use) and 1-3 elevation levels (y offset, blur, opacity up to 0.4; "Flat" if none).

## 2. Colour roles from an approved image
Measure real pixel colours (sample with Pillow, or extract a palette) and assign one hex per role from what is drawn, not taste:
- background (page), surface (cards/rows/sheets, usually a slightly different shade than the page), surfaceMuted (inputs, inactive chips, placeholders; differs from surface), primary (main filled action), primaryText (on primary, readable), accent (as text/icon colour, dark enough on surface; if the image only uses a pale fill, give the darker shade drawn beside it), text, textMuted, border.
- Self-check: background, surface and primary are three different hexes; primaryText differs from primary and is readable on it; text is readable on background and surface; no two roles share a hex only because the measured list is short. Say in notes which role was inferred. Ignore photo and illustration colours unless the UI uses them.
- Run `scripts/contrast_check.py` on the result; fix pairs below 4.5:1 for text.

## 3. Component board (one image)
One landscape neutral sheet: plain flat light-grey background, no device frame, no screen around parts, no filler illustration. One row per component in the listed order: name at far left in small grey text, states side by side at real phone size with a tiny grey caption each (Default, Pressed, Disabled, Selected, Focused, Error). Match the approved screens exactly (colours, lettering, corners, borders, shadows, icon style, spacing). Pressed is slightly darker, Disabled faded, Selected in the main colour, Focused outlined in the main colour, Error has a red outline and short red helper text. Dialogs and sheets are drawn as their panel only, without the dim screen behind. Top and tab bars at phone width. Real readable text, no lorem ipsum, no real brands, people only as initials in circles. Review with the component-board rules in `qa-rubric.md`; fix with an edit naming only the missing state or wrong colour.

## 4. Design to code
- Build each screen from its approved image: same sections in the same order, same hierarchy, sizes, weights, spacing, radius, colours mapped to the nearest token or theme class, icons mapped to the nearest icon of the chosen set, same navigation. Images and photos become asset slots of the same size and position, described in their aria-labels.
- Text and counts: use strings readable in the image; if they contradict the written screen spec, the spec wins.
- Use theme tokens only (no raw hex), allowed imports only, a unique id on every element.

## 5. Fidelity check (design image vs built screenshot)
Compare the approved image with a screenshot of the built screen (it may scroll further and use placeholder images; ignore anti-aliasing and photo content). List the differences a designer would ask to fix, most important first: section order, missing or extra elements, colours, type size and weight, spacing, radius, icons, navigation. Score 1-5: 5 sign-off, 4 small polish, 3 same design with several visible differences, 2 same content but a different design, 1 unrelated.

## 6. Fidelity repair
Give the repairer the mockup, the difference list and the current file. Change only what the listed differences need; keep every other element and its behaviour. When a difference is a colour, use the closest theme token, and if none matches leave it and correct the theme elsewhere. Spacing, size, radius, weight, icon, order and missing elements are fair to fix. Never introduce cut-off text (let labels wrap or drop one font step), content hidden under fixed bars (add bottom padding equal to the bar height) or overlaps. Re-run the fidelity check afterwards.

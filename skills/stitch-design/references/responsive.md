# Responsive and landscape layouts

Do this only when the user asks (or their source has landscape or large-screen frames), after portrait passes.

## Plan
- Ask or read which targets: phone landscape (844x390), foldable/tablet (for example 840x900, 1280x800), desktop.
- Add one inventory row per screen per target. Name `<Screen> Landscape` / `<Screen> Tablet`.
- Keep existing screens untouched: always ask for a NEW screen.

## Do not just widen the portrait screen
A first landscape draft with three equal columns was rejected by the user as weak. Give it a hierarchy:
- Primary action is a hero (about 40% width) with a sharp full-bleed photo and its own button.
- Secondary actions stacked in a narrow middle column, each horizontal: text left, large crisp art right.
- Lists in a right panel: titles wrap to two lines, enough rows to fill, ad pinned at the bottom.
- Judge: is the main action obvious, any blank middle in a card, any "..." truncation, any faint art?

## Proven hub-screen prompt (passed after one fix round)
Redesign only <name>, keep it exactly <W>x<H> and keep the design system. Top bar 56dp: app name left, <switcher> centred, <chips> right. Below, 24dp side margins, 12dp gaps, 16dp bottom margin, three zones filling the full height. Zone 1, width 320dp: one hero <primary> card with a sharp bright full-bleed photo of <real action>, dark gradient only at the bottom, title 24sp bold, subtitle, white 48dp pill button. Zone 2, width 200dp: <two secondary> cards stacked, equal height, horizontal, large 3D or inline SVG illustration filling the right side, soft tint each, no blank areas. Zone 3, remaining width: white panel '<list title>' and 'See all', three rows with 40dp photo thumbnails, titles wrap to two lines with no ellipsis, small labelled ad pinned to the bottom, 24dp from any button or row. Nothing clipped, no scrolling, text at least 12sp.

## Generic prompt (one screen type at a time)
Create one new screen named '<Name> Landscape': same content and design system adapted for <device> in landscape, exactly <W>x<H> dp, not a stretched portrait layout. <say the regions: top bar, columns, what takes how much width>. Everything fits in <H> height without scrolling, nothing clipped. Text at least 12sp, targets at least 48dp, 24dp side margins for the camera cutout. Do not change any existing screen.

## Known failure and fix (2026-12-04)
The layout came out right but the frame stayed tall with an empty lower part. Fix prompt: "Make the screen itself exactly <W> wide by <H> high: set html and body to that size with overflow hidden and no min-height of 100vh. Let the content fill the full height. Change nothing else." One round fixed it. Put this sentence in the FIRST landscape prompt.

## Check
Frame proportion matches W:H; columns reflow instead of stretching; nothing scrolls or clips; keyboard states leave the field visible; camera screens keep controls on the side.

# Lessons (Claude appends here)

Format: `- YYYY-MM-DD | what was asked | what Stitch did | what worked`
Add only things seen. Correct or delete lines that stop being true. When a lesson repeats, fold it into prompts.md.

## Seen
- 2026-12-04 | first prompt with only layout and tokens | plain, wireframe-like screens | ask for imagery that fits the category (photos only for visual products), gradients and layered shadows from the first prompt; needed two enrichment rounds otherwise
- 2026-12-04 | "make it richer" for several screens | some screens still flat with empty areas | name each screen and say what fills the empty area
- 2026-12-04 | upgrade card inside a multi-screen prompt | flat strip, no button, no price | separate prompt for that one card with sizes, hex colours, copy and hierarchy
- 2026-12-04 | reuse a raster 3D object on a gradient card | boxed in a cream square | -
- 2026-12-04 | "remove the box, transparent cutout" | dim dark blob | "delete the raster image, draw inline SVG vector with gradient, no blend modes, no opacity" gave crisp art
- 2026-12-04 | "Change only X; keep every other element" | respected | use for all fix rounds
- 2026-12-04 | empty lower half on result and detail screens | - | name the extra content (for example related items, an extra info card, decorative rings); filled well
- 2026-12-04 | a chip row wider than the screen | clipped at the right edge | ask for two full rows, "no clipped element"
- 2026-12-04 | conversion dialog with exact order of elements and SVG art | passed first time | template C
- 2026-12-04 | 9 dialogs in one prompt | all generated, took 5+ minutes, reviewed only as thumbnails | keep batches at 6 or fewer
- 2026-12-04 | CSS motion plus links across 5 screens | claimed done; screens rendered white, splash advanced to a blank page | "visible by default, no opacity 0" plus one in-page prototype screen restored the screens
- 2026-12-04 | splash artwork | invented a brand word inside the picture | say "no text or logos inside illustrations" and zoom into art
- 2026-12-04 | tap inside Interact mode with the browser tool | click not dispatched (overlay) | prototype clicks need the user to verify
- 2026-12-04 | new 844x390 landscape screen | correct three-column layout, but frame stayed tall | set html/body to exact size, no 100vh; passed after one fix
- 2026-12-04 | move screens by drag | works; moves half the dragged distance | see arrangement.md
- 2026-12-04 | landscape hub screen as three equal columns | user said it did not look right | hero + stacked secondary + side panel, then one fix (wrap titles, third row, SVG art) passed
- 2026-12-04 | call a landscape draft "pass" because it fit the frame | too early | judge hierarchy and blank areas, not only size
- 2026-12-08 | detailed first prompt with tokens, art style and exact content, 3 screens | consistent screens plus a design system board in about 3 minutes | keep template A this detailed
- 2026-12-08 | calm token-only direction that passed the checklist | user found it generic | signature art direction first (art-direction.md)
- 2026-12-08 | NEW 'V2' screens, keep existing unchanged | respected, large quality jump | template E
- 2026-12-08 | AI feedback card with an example line | invented a user fact and a number | fill-in template with [placeholders]
- 2026-12-08 | three stat chips | wrapped 2 plus 1 | 'one row of three equal tiles'
- 2026-12-08 | form and setup screens without filler named | empty lower third on most | say in the first prompt what fills it (preview card, summary, benefits)
- 2026-12-08 | calendar and countdown on separate screens | dates disagreed | state today's date and the target date in the prompt
- 2026-12-08 | 'illustrated portraits' unspecified | generic person icons | name count, size and 'same style as the portrait on <screen>'
- 2026-12-08 | long prompt then Return | text stayed in the box | click the send arrow
- 2026-12-08 | layered landscape art described only in words | pale washed-out waves | name each layer's solid hex fill, inline SVG, no opacity; fixed in one round
- 2026-12-08 | future calendar days "empty" | filled with a tint | "no fill, 1.5dp outline" with hex
- 2026-12-08 | filler for the lower part named but not placed | gap remained | give its height and its gap to the element above
- 2026-12-08 | review from a scaled-down screenshot | a correct icon was read as a wrong one | check small icons in a larger view before asking for a fix
- 2026-12-08 | only a card radius given in the design system | chips and input fields came out square beside rounded keys and buttons | give a radius for chips, inputs and buttons too; fixed in one round
- 2026-12-08 | bar chart with a dashed target line and a value on each bar | line ran through the values, labels were small | legend outside the plot, line behind bars, 12sp labels; if neighbours touch, move the unit into the title

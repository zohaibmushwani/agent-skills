# Lessons (Claude appends here)

Format: `- YYYY-MM-DD | what was asked | what Stitch did | what worked`
Add only things seen. Correct or delete lines that stop being true. When a lesson repeats, fold it into prompts.md.

## Seen
- 2026-12-04 | first prompt with only layout and tokens | plain, wireframe-like screens | ask for photographic heroes, illustrations, gradients, layered shadows from the first prompt; needed two enrichment rounds otherwise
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

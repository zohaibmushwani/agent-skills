# QA rubric (use after every generated screen)

Adapted from a production critique pipeline. Judge only what the image shows, never the brief alone. Use `critique-template.md` for the written record and `rule-templates.md` for the repair line that goes into the next prompt.

## Step 1: read the image first
Write down (for yourself): screen title, whether a bottom navigation exists and which tab looks selected, every section header and the items under it, counts of repeated items, every button/field/toggle/visible string, every date, weekday, relative time and total, and each decorative illustration with its position. Then compare with the brief. Most real defects are mismatches found here.

## Step 2: mismatch checks (any one fails the screen)
1. **Title** is this screen's own title (meaning, not exact wording). The app name or another screen's title is wrong even if a correct heading appears lower.
2. **Selected tab**: count how many tabs look selected (fill, bold, filled icon, underline, dot). Exactly one, the expected one; none only where allowed.
3. **Bottom navigation** allowed or forbidden as the brief says.
4. **Headers vs content**: every item sits under the header it belongs to.
5. **Counts**: exact counts in the brief match what is drawn.
6. **Dates and totals** agree with today and with each other (weekday matches date, "in 2 days" is true).
7. **Template motif**: a hero, logo lock-up, illustration or module order copied from the reference into the same place without this screen needing it.
8. **Composition follows the job**: home, onboarding, empty and promo screens may show off. Lists, forms, readers, editors, search, settings, dashboards put working content first; a big slogan or illustration that pushes work down is a layout defect. Never fail a working screen for lacking a hero.
9. **Requirement items**: one verdict per item: yes / partial / no. Do not credit space left for it or something hidden behind a tap. A must item that is `no` or `partial` is a defect.

## Step 3: usability (true/false each)
key action obvious in 3 seconds; at most one visually primary action; nothing cropped; text readable (no tiny or pale text); matches brief; consistent with reference (null if none); navigation allowed; data consistent; no template motif.

Not a defect: invented placeholder values when strings, counts and consistency hold; a calm or simple screen; a coherent style choice (flat, gradient, shadow, white background, bold colour).

## Step 4: aesthetics (1-5 each)
hierarchy, rhythm, typography, colour, imagery, distinctiveness, consistency, delight. Give 5 only when there is nothing to criticise.

## Step 5: realism check (separate pass, no brief)
Ask: does this look like a clean screenshot of a shipped app from a strong product team, or a mockup/template/wireframe? Calibrate: a typical good AI mockup is 3-4; reserve 5 for work indistinguishable from featured apps. Find at least two real weaknesses before scoring.
- shippedApp (weigh most), typeSize (body about 14-16 pt, headings proportionate), density (suits the screen kind), polish (alignment, icons, hierarchy, focal point fits the job), clutter (calm, nothing competes).
- Tells to look for, only when inappropriate here: home hero repeated on a utility screen; slogan or illustration above working content; same logo lock-up on every screen; effects or tinted icon tiles as filler; too much explanatory text; repeated facts; decorative emoji; generic badges; identical stat cards; mixed icon styles; garbled small text (zoom in).
- Output: overall 1-5, up to 6 tells, up to 4 strengths, one-sentence verdict.

## Verdict
- **accept**: no usability false, average 4.0 or more, no must item `no`.
- **fix**: one or two local defects an edit can repair. Name only those changes; start with Add, or Remove for a broken prohibition. An edit cannot fix distinctiveness below 4.
- **reject**: two or more must items missing, task-obstructing or copied layout, three or more defects, generic template look, or distinctiveness below 3. Write 3-6 short generic "avoid" phrases for the next attempt.
- Always name `biggestProblem` (or "none") and tag defects with the standard tags from `rule-templates.md`.

## Special case: multi-screen direction sheet
Judge it as one planning sheet, not one screen: distinct job-led miniatures in one coherent system. Do not demand a single title, one primary action or exact coverage. Defects that cap the score and force `fix`: main colour drawn is another colour than stated, wrong logo mark, main screen not the largest, device frames drawn, garbled small text, same stock photo or person repeated.

## Component board critique
Find every listed component and its states; each state must be visibly different from default (pressed darker, disabled faded, focused outlined, error outlined, selected in main colour). Board is plain neutral, no device frames, nothing overlapping or cropped, same colours, lettering and corners as the reference screens.

## Credits
The realism tells and copy/chrome rules in this file and in `rule-templates.md` and `directions.md` were informed, in paraphrase, by two open skills for removing generic AI-made interface patterns:
- unslop by Damir Sokolovsky (@heydamir), CC BY 4.0: https://github.com/heydamir/unslop
- unslop-ui by Felipe Basurto, MIT: https://github.com/felipebasurto/unslop-ui

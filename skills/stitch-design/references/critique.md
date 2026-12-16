# Pass / fail bar

A screen passes only if all apply. Write the concrete fault for each failure.

**Identity** (judge the set, not one screen)
- It does not read as a generic card stack: one signature element, one dominant element per screen, strong type contrast.

**Job**
- The main action is obvious in 2 seconds and is the most prominent element.
- No two controls on one screen do the same job.
- Every state it claims is true (no "Listening" on a finished result, no live-camera controls on a still result).

**Layout**
- No large empty area, no flat unfinished look.
- Nothing clipped or cut off (chips, rows, buttons near edges or keyboard).
- Consistent spacing, radius and hierarchy with the rest of the set.
- Compare the frame height with the requested size. If the screen is taller, it must make sense as a scrolling screen; say that what the fold or a floating button covers was not checked.

**Visuals**
- Art is crisp and recognisable at 100%: no boxed image pasted on a coloured card, no dim blob.
- Rich but calm: imagery or illustration where it helps, not decoration everywhere.

**Charts** (when present)
- Every value and axis label is 12sp or larger, and neighbouring labels do not touch.
- No target line, grid line or legend crosses text; put the legend outside the plot.
- Bar and line heights agree with the numbers.

**Content**
- All requested elements present; copy, language, flags, prices and counts correct.
- No placeholder text or invented features and prices.
- Dates, countdowns and totals agree with today's date and across screens.
- AI suggestions never state facts about the user that the user did not give: use [placeholders].

**Accessibility** (Android)
- Text 12sp or larger, targets 48dp or larger, strong contrast (4.5:1 body text).
- A filled mid or dark brand-colour button has white label text; if white is under 4.5:1, darken the fill (for example #047857) instead of switching to dark text. Dark text only on clearly light fills (mint, pastel). Zoom into every primary button label.
- Stitch output is a picture here: say when sizes and contrast were judged by eye, not measured.

**Money and trust**
- Billed price, period, trial terms and "Cancel anytime" are readable next to the button; offer a clear close or "Maybe later".
- No fake countdowns or pressure. A countdown only for a real reset time.
- Ads labelled, 24dp or more from app controls, none on permission or camera screens.
- Rating dialogs do not filter by star count before sending users to the store.

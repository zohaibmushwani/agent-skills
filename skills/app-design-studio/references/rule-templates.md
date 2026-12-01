# Rule templates (repair lines keyed by defect tag)

When a critique tags a defect, add the matching line to the next prompt for that screen (an "Avoid / Rules:" line). Lines are generic on purpose: no app, screen, colour, font, layout or wording from a real brief. Write a new line here when a tag repeats and has none. Keep each line imperative, concrete and at most about 30 words.

| Tag | Line |
|---|---|
| wrong-text | Copy every quoted string letter for letter; titles, headers and labels use exactly the given words and nothing else. |
| inconsistent-nav | Highlight only the tab that belongs to this screen; every other tab looks unselected. |
| nav-not-allowed | When the brief says no bottom navigation, draw no tab bar or bottom bar of any kind. |
| inconsistent-data | Make every date, weekday, relative time, count and total agree with today's date and with each other before drawing them. |
| stale-date | Use dates near today's date as given, never dates from another year or season. |
| wrong-count | Draw exactly the number of items the brief states, no more and no fewer. |
| repeated-motif | Do not reuse a decoration from the reference image; add an illustration only where this screen's content needs one. |
| missing-core | Draw every part marked required before adding anything optional. |
| generic-tell | Avoid template defaults such as a row of identical stat tiles or a plain card grid; give the screen one layout idea that fits its job. |
| small-text | Keep all text at least 12 px at a 390 px wide screen, including captions, tab labels and badges. |
| cropped | Keep a clear margin on every side; no text, button or card touches or crosses the frame edge. |
| crowded | Give the main content room: fewer, larger elements with clear spacing rather than many small ones. |
| low-contrast | Use strong contrast for all text and icons against their background; no pale text on pale surfaces. |
| off-brief | Build the screen around its one stated job; leave out content that serves another screen. |
| faces | Show no photos or realistic drawings of people's faces. |
| missing:action | Draw every required action as a visible labelled control, not only implied. |
| missing:data | Show every required value or field with a visible label and an example value. |
| missing:content | Show every required content block as its own visible element, not merged into another. |
| missing:navigation | Draw every required way in or out (back, close, tab, link) where users expect it. |
| missing:state | When drawing a special state (empty, loading, error, offline), show its message and next action. |
| missing:rule | Follow every stated constraint of the screen even when the reference image does otherwise. |

`missing:<kind>` means a must requirement item of that kind was not found in the image.

## Prompt-wording rules worth keeping in every screen prompt
- Who reads the screen decides how much is written: a reader who reads little gets pictures, shapes, numbers and one or two word labels; a reader who works with detail gets the detail.
- A card, row or button is named once; no sentence under it explains it again; no line tells people how to use an ordinary control; a title is not followed by a paragraph saying what the screen is for. The purpose in the brief describes the screen to you and is not text to print.
- One thing leads the screen and has room; what does not serve the purpose is left out, not drawn smaller.
- One way back, the same on every screen. A wait is shown one way (bar or placeholders), never with a spinner as well.
- On working screens (list, form, settings, player) no large decorative picture or welcome headline above the work.
- The picture is one moment of one screen: never several screens, steps or states side by side. Other moments are separate screens.
- Edit instructions name only the change, where it goes relative to what exists, exact visible strings in quotes, and end with: every other text, label and decoration stays exactly as it is.

See Credits in `qa-rubric.md` (unslop, CC BY 4.0; unslop-ui, MIT).

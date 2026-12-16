# Splash, language, intro

Read before prompting these screens. Researched December 2026; recheck policy pages before relying on them.

## Order
Splash > Language > Intro 1-3 > first permission screen > first value (for example the scan result) > paywall.

## Splash
- Light and fast, about 2 seconds: logo, name, one-line tagline, slim loading bar. No photos, collages, rings or looping effects; they read as heavy and the user waits longer.
- One short entrance (about 600ms) and a bar that fills once.
- If an app open ad or interstitial follows, the splash is the loading screen under it: add a small "This action may contain ads" line.
- AdMob guidance: show app open ads only from a loading screen, never after main content is visible, and show the first one only after the user has used the app a few times (not on the very first launch). Note this in the developer handoff. https://support.google.com/admob/answer/9341964

## Language
- One screen, flag + native name rows, default selected, one Continue button. Add a Language row in Settings.

## Intro slides
- Their job is to sell the outcome, not to teach the UI. NN/g found deck-of-cards tutorials did not improve task success. https://www.nngroup.com/articles/mobile-tutorials/
- 3 slides, one idea each: 1) the outcome the user gets, 2) low effort and user stays in control, 3) the biggest objection answered (privacy, undo, safety).
- Headline up to 6 words, body 2 lines. Skip on all but the last. The last button names the next action ("Scan my photos"), not "Get started".
- Hero is the product's real content (for a photo app, real photos), full-bleed, about 60% of the height, same quality as the paywall. Clip-art icons read as cheap. Compact sheet below, no empty white area.
- Animate the story of each slide (clutter leaves, best shot is picked, delete then restore), 4-5s loop, plus staggered text entrance. A plain float is not enough.

## Claims and paywall
- No invented results ("free 5 GB"), fake scans or fake device warnings. Play's Deceptive Behavior and Mobile Unwanted Software policies cover misleading claims. https://support.google.com/googleplay/android-developer/answer/9888077
- Trial offers state length, price after the trial and renewal. https://support.google.com/googleplay/android-developer/answer/9900533
- Trial starts are concentrated on day 0, so a closable paywall right after the first visible value in the first session matters. https://www.revenuecat.com/state-of-subscription-apps

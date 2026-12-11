# Safety while studying someone else's app on the user's phone

## Before each input
- `g` (crawl.sh) checks the focused window: our package or its own pop-up → go; anything else → stop.
- Ads: full-screen ads (AdActivity, unity, applovin, ironsource …) and banner bands. Set `AD_Y` to the
  banner's y-band so `tn` refuses taps there. Never close or click an ad: tell the user and wait.
- Someone else may be using the phone (the user, or another Claude session testing its own build).
  Signs: the screen is not where your last action left it, focus is null, or captures show states you
  did not open. Stop all input, tell the user, continue only when they say so.
- Pin `ANDROID_SERIAL` when more than one device is attached (an unauthorized second phone breaks adb
  calls that don't name a device).

## Never trigger
Purchases, subscriptions, PRO/paywall buttons (open the paywall screen only if it shows by itself),
paid AI/credit features, ratings/reviews, account sign-in or sign-up, permission grants, delete /
discard / clear, share or export to other apps, wallpaper/settings changes outside the app,
uninstalling anything. Observe the screen that offers them; don't press them.

## Accidental changes
Swipes can hit sliders. Scroll only at the far-left edge (x≈12). If a value changed by accident, undo
it (the app's Undo, or set it back), and tell the user what changed and that it was restored.

## Data and legal
- Recordings stop and are deleted if the front app changes (videolab.py does this), so no other app's
  content is kept.
- Decompiled code, extracted assets and the APK stay in the scratchpad. The new app gets none of them:
  no code, shaders, images, sounds, fonts, names or logos. Ideas, layouts and measured numbers are fine.
- Screenshots in the spec package are reference material; note that they contain the other app's brand
  and ads, which must not appear in the new app.

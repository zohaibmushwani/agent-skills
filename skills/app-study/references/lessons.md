# Lessons from earlier studies

Crawling
- Taps get lost when the user is also touching the phone; captures then show wrong states. Stop.
- uiautomator: a ScrollView keeps off-screen children in the dump, so "did scrolling change the text"
  is always yes — compare pixels below the sheet top instead (same.py).
- Our own pop-up menus report focus "Window" with no package: check mFocusedApp (crawl.sh does).
- Tapping an open tab closes its panel; a panel that collapsed moves every control — always re-read
  positions from a fresh dump.
- Non-clickable text inside a card: tap the card bounds, not the text.

Motion
- Models see images, not video: turn video into frame sheets, flow maps and numbers.
- scrcpy warm-up and change-only frames (see motion.md). A recording that shows "nothing changed" often
  started after the animation.
- Synthetic test inputs (click tracks, generated videos with known easing) turn "looks right" into a
  number; use them to test the measuring tools too.

Building a visualizer / media app (from BeatViz)
- Precompute audio analysis once (FFT bands, onsets, kick/beat/bar/drop times), cache it versioned with
  atomic write (temp file + rename); per frame only look up "time since last hit". Preview and export
  then agree because both derive everything from the timestamp.
- Drive the preview from a steady frame clock, not the player position (some phones update position
  only every 250 ms: 60 ms jitter before, 0.4 ms after).
- No randomness or wall-clock time in rendering: hash-based particles so frame N is always the same.
- Count allocations per frame (`Debug.getThreadAllocCount`) instead of guessing; 0 per frame is doable.
- GPU offscreen on Android: HardwareRenderer→ImageReader and ImageWriter paths gave empty frames on a
  Pixel 6a; `Surface.lockHardwareCanvas()` on the encoder input surface works for export,
  HardwareBufferRenderer into its own HardwareBuffer for thumbnails.
- Export check: a 20 s 720p30 export in ~16 s, 601 frames, audio length equal; measure exported beat
  offset with `motion.py sync` — ~1–2 frames late is worth a "preview = export" test.
- Bundle fonts (with OFL licence shown in-app) instead of downloadable fonts, so export needs no network.

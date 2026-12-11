---
name: app-study
description: Study a reference Android app on a connected phone to rebuild it in our own code with the same screens, states and motion — then turn what was learned into a spec-driven package (requirements, design, UI design system, tasks, per-screen layouts in dp) and later check the new app against the reference on the device. Covers a safe adb crawl of every screen and state (screenshots + layout xml, guarded against ads, purchases and other apps), recording and MEASURING animations (durations, easing, springs, beat/pulse timing) instead of eyeballing them, learn-only APK study with jadx, and build-vs-reference checks. Use whenever the user wants to learn how an app does something, copy/match an app's UI or animation "exactly", crawl or screenshot an app's flows, understand an effect or transition from a video, write specs from an existing app, or check their build against the reference — even if they only say "ye app daikho", "is jaisi app banani hai", "animation kaisy bani hai", or "compare with the original".
---

# App study → spec → build → verify

The goal is learning: understand how a good app achieves its look and motion, then build our own app
that matches it. Facts beat impressions. Every claim about the reference (a colour, a size, a 280 ms
ease-out, a pulse every 0.5 s) should come from a screenshot, a layout dump or a measurement, so the
build can be checked against the same numbers.

Scripts live in `scripts/` next to this file (call them by absolute path).

## Tools — use all of these freely, no hesitation needed

Every tool below is fair game. Install anything missing with `brew install <name>`.

**Device / screen**
- `adb` — shell, pull files, uiautomator dump, input tap/swipe, screenrecord
- `scrcpy` — mirror + record screen to mp4 (needs ~3 s warm-up before triggering motion)
- `uiautomator` — layout XML for any visible screen

**Video / image**
- `ffmpeg` — trim, convert, generate test tones (`-f lavfi -i "sine=frequency=1000"`), extract frames
- `python3 scripts/motion.py` — measure animation timing, easing, overshoot, beat sync from mp4
- `python3 scripts/videolab.py` — frame sheet, motion arrows, watch-only recording helper
- `python3 scripts/compare.py` — pixel diff between two screenshots
- `python3 scripts/screenspec.py` — dp table from screenshots
- `Pillow / numpy / opencv-python` — any custom image analysis in a scratch script

**APK inspection**
- `jadx` — decompile APK to readable Java/Kotlin; `jadx -d out base.apk --show-bad-code`
- `apktool` — decode resources, AndroidManifest, layout XMLs from binary APK
- `unzip` — extract raw APK contents (assets/, lib/, res/raw/, META-INF/)
- `strings` — find readable strings in native `.so` libs (shader sources, constants, format strings)
- `aapt2 dump` — read compiled resources and manifest without full decompile
- `objdump / nm` — symbol names in native libs (which codec, which audio engine)
- `file` — identify binary type (ELF arch, so bitness)

**Dynamic (runtime)**
- `frida` — hook live methods, read return values, dump shader source at runtime
  (`frida -U -f com.pkg --no-pause -l hook.js`; write hook.js in scratchpad)
- `adb logcat` — read runtime logs, OpenGL errors, GC pauses, MediaCodec events

**Text / search**
- `grep -r`, `find`, `awk`, `sed` — search decompiled source for constants, class names, strings
- `Bash` — any shell script; write scratch scripts freely in the scratchpad

## 0. Ground rules (read before touching the phone)

Read `references/safety.md` once per session. In short:
- The phone is the user's. Before every input, check the front app (`g` in crawl.sh does it). If an ad,
  another app, a system dialog or anything unexpected is in front, **stop and tell the user**; do not
  close it yourself. If screens change that you did not cause, someone is using the phone: stop.
- Never tap ads, purchase/subscribe/PRO, paid "AI" or credit actions, rating dialogs, delete/discard,
  share/export to outside, sign-in or permission grants. Observe them, don't trigger them.
- Keep the user's project clean: crawl output, videos and decompiled files go to the scratchpad or a
  folder the user named, not into an unrelated repo.

## 1. Plan the study

Ask (or infer) the package name and which phone (`adb devices -l`; pin `ANDROID_SERIAL` when 2+ are
attached). Note `adb shell wm size` and `wm density` — every dp number depends on them.
Write a short screen inventory before crawling: entry screens, tabs, sheets and their sub-tabs, dialogs,
empty/loading/error states, and which motions matter (screen push, sheet, press, list, the app's
signature effect). This becomes the crawl checklist and later the screen registry.

## 2. Crawl every screen and state

```bash
export APP=com.example.app OUT=<scratch>/study/screens   # AD_Y=320-500 if a banner ad sits there
source <skill>/scripts/crawl.sh
cap 00_home; tn "Settings"; cap 10_settings; back
tab "Audio" "Volume"; sc 02_audio            # open a panel, capture it and every scroll position
```

- `cap NAME` saves `NAME.png`, `NAME.xml` (uiautomator layout) and `NAME.txt` (readable element list).
- `tn LABEL` taps by text/description read from a fresh layout — never guess coordinates from memory.
- `sc` scrolls sheets at x=12 (no sliders there) and stops when pixels stop changing; `tab` handles
  "tapping an open tab closes it"; `hs` scrolls a horizontal tab row.
- Name files so they sort by flow: `00_editor`, `03_spectrum_style`, `03_spectrum_style_s1`, `20_dialog`.
- Canvas/game/WebView screens have no useful layout xml: the screenshot is the record; measure from it.
- Keep a running `NOTES.md` in the study folder: one line per capture (file, how you got there, what
  the state shows, what is interesting — "chips scroll sideways", "panel collapses on second tap").
  Write it as you go, not at the end; it becomes FLOW_MAP.md and the screen registry.
- Record the motion between states while crawling: `rec NAME SECONDS ACTION...` (crawl.sh) starts a
  watch-only recording, waits for it to warm up, runs the action (e.g. `tn "Audio"`), and saves
  `videos/NAME.mp4`. Do it for every distinct transition (screen push, sheet open/close, tab switch,
  dialog, press feedback) and for the app's signature effect; measure them in step 3.
- After each section, look at the screenshots yourself (Read the png) — confirm the right state was
  captured before moving on. Delete wrong captures rather than keeping confusing ones.

## 3. Capture motion as numbers

Screenshots can't show animation; video can, and numbers make it buildable. Details and pitfalls:
`references/motion.md`.

```bash
VIDEO_OUT=<scratch>/study/videos python3 <skill>/scripts/videolab.py record sheet_open 6   # watch-only
python3 <skill>/scripts/motion.py changes  VIDEO                  # when did something move?
python3 <skill>/scripts/motion.py transition VIDEO 1.2 2.0 [x0 y0 x1 y1]   # duration, easing, overshoot
python3 <skill>/scripts/motion.py pulse VIDEO [roi]               # loops / beat reaction: period, jitter
python3 <skill>/scripts/motion.py sync VIDEO 0.5 [offset] [roi]   # visuals vs a known beat grid
python3 <skill>/scripts/videolab.py study VIDEO FROM TO           # frame sheet + motion arrows to look at
```

Record with scrcpy, wait ~3 s after starting before triggering the motion (the encoder needs to warm
up), then trigger it with `tn`. For beat-reactive apps, play a synthetic click track with a known tempo
(ffmpeg one-liner in `references/motion.md`) so "in sync" becomes a measurable offset.
Write each result as a motion spec line: *what moves, from → to, duration, easing (or spring damping),
trigger*.

## 4. Optional: how it works inside

If the user wants to know *how* an effect, save format or render path works, read
`references/apk-study.md`: pull the APK, list libraries and assets, decompile with jadx into the
scratchpad, and write `HOW_IT_WORKS.md` (architecture, data flow, file formats, constants that explain
a behaviour). Keep the decompiled files in the scratchpad for the full development phase — reference
them directly when implementing to understand the original approach, then adapt and improve.

## 5. Write the spec package

Generate per-screen layout specs, then write the documents. Templates and what each must contain:
`references/spec-package.md`.

```bash
python3 <skill>/scripts/screenspec.py <scratch>/study/screens <out>/specs $(adb shell wm density | awk '{print $NF}')
```

Package layout: `README.md`, `START_PROMPT.md` (first message for the build session),
`specs/requirements.md` (R-xx, WHEN/THEN acceptance), `specs/design.md` (architecture, data model,
engines), `specs/ui-design-system.md` (tokens measured from screenshots, Material icon names),
`specs/motion.md` (the measured motion lines), `specs/tasks.md` (ordered, each with a done-check),
`specs/screens/*.md`, `reference/` (screenshots, overview sheets, videos, how-it-works notes).
Code in the new app should teach by itself: clear names, small functions, standard architecture, and
few comments (only what code cannot say, such as a measured device quirk). Explanations belong in chat
or docs.
If the user has a project template with its own guidelines, fit the specs to it (its package layout,
MVI/theme rules) and record decisions in its log.

## 6. Verify the build against the reference

When the new app runs, check it the same way the reference was studied (`references/verify.md`):
- Crawl the build with the same script and names; `compare.py REF.png BUILT.png OUT.png` per screen.
- Re-run the same `motion.py` measurements on the build and put both numbers side by side.
- For anything time-based (players, visualizers, export), measure sync with a synthetic signal.
- Report what matches, what differs (with numbers), and what could not be verified.

## Lessons worth knowing up front

`references/lessons.md` holds hard-won findings from earlier studies (scrcpy timing, uiautomator
quirks, GPU offscreen rendering, preview clocks, export sync). Skim it before step 3 and before
building anything time- or GPU-related.

## Reporting to the user

Talk in the user's language (often Roman Urdu). Show findings as: what was captured (counts, folders),
what was measured (numbers), what is still unknown, and the next step. Say plainly what you did not do
because it was unsafe (an ad was in front, the phone was in use).

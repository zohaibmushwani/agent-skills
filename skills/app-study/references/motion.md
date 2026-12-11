# Measuring motion

## Recording
- `videolab.py record NAME SECONDS` uses scrcpy with no control (watch-only) and deletes the video if
  the front app changed.
- scrcpy needs 1.5–3 s before frames flow at full rate; trigger the motion ~3 s after starting.
- scrcpy only sends frames when the screen changes: frame times are uneven (100 ms apart when idle,
  ~11 ms on a 90 Hz phone while animating). Always use timestamps, never frame index × fps.
- To trigger during a recording: start scrcpy in the background (`scrcpy … & ; sleep 3; tn X; wait`).
- `adb shell screenrecord` also works (no scrcpy) but runs at a lower, variable rate.

## Which tool
| Question | Command |
|---|---|
| When did anything move? | `motion.py changes VIDEO [roi]` |
| How long / which easing / spring? | `motion.py transition VIDEO FROM TO [roi]` → curve.csv/png |
| Repeating rhythm (beat, loader)? | `motion.py pulse VIDEO [roi]` |
| Visual vs known beat grid | `motion.py sync VIDEO PERIOD [OFFSET] [roi]` |
| Look at it frame by frame | `videolab.py study VIDEO FROM TO` → frames.png, flow.png |

roi = x0 y0 x1 y1 in video pixels (usually the screen's pixels). Cut away anything else that moves.

## Reading `transition`
- "movement" = a patch was followed with template matching (slides, sheets, moves). Overshoot > 3 % →
  a spring. Half-way point early (<40 % of the time) → ease-out/decelerate; late → ease-in.
- "fade / colour" = no patch moved; progress is how far the pixels went from first to last frame.
- The reported total is the *visible* duration; the last ~1 % of an ease-out is invisible, so a 300 ms
  ease-out often reads ~270 ms. Round to the platform's usual values (150/200/250/300/350/400/500 ms).
- Scale/zoom animations confuse the patch tracker; use `videolab.py study` frames and measure sizes.
- Tested on synthetic videos: 300 ms ease-out cubic → "267 ms, ease-out"; spring 17 % overshoot → "20 %,
  spring"; 250 ms linear fade → "250 ms, linear".

## Beat / audio-reactive apps
Make a test track with a known tempo, e.g. 120 BPM kick + hat + bass, 20 s:
```bash
ffmpeg -f lavfi -i "aevalsrc='0.9*sin(2*PI*(55+60*exp(-mod(t,0.5)*30))*t)*exp(-mod(t,0.5)*12)+0.15*sin(2*PI*110*t)+0.2*random(0)*exp(-mod(t+0.25,0.5)*40)':s=44100:d=20" -ac 2 -b:a 192k test_120bpm.mp3
```
Push it to `/sdcard/Music/` (and scan it), pick it in the app (search the picker for its name; never
open the user's own files), play, record, then `pulse` (should say 0.500 s) and `sync … 0.5`.
Exported videos can be measured the same way (`adb pull` the mp4).

## Writing it down (specs/motion.md)
One line per motion: `Sheet open — panel slides up 0→100 %, 250 ms, ease-out (emphasized decelerate),
on tab tap; preview shrinks in the same 250 ms.` Add the curve.png next to it when the shape matters.

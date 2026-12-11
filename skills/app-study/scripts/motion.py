#!/usr/bin/env python3
"""Measure an animation from a screen recording, in numbers a developer can copy into code.

  motion.py pulse VIDEO [x0 y0 x1 y1]          repeating motion (beat, breathing, loader): period, BPM,
                                               jump times. Region in video pixels; default = whole frame.
  motion.py transition VIDEO FROM TO [x0 y0 x1 y1]
                                               one change (sheet opens, button press, screen push) between
                                               FROM and TO seconds: start, 10-90% duration, total duration,
                                               overshoot, easing guess, and curve.csv / curve.png
  motion.py changes VIDEO [x0 y0 x1 y1]       when did the picture change? Prints each burst of change
                                               (start-end). Run this first, then `transition` on a burst.
  motion.py sync VIDEO PERIOD [OFFSET] [x0 y0 x1 y1]
                                               how far visual jumps land from a known grid (e.g. a 0.5 s
                                               kick track starting at OFFSET): mean and spread in ms

Signal = mean brightness change plus optical-flow speed in the region, so it catches fades, scales and
moves. A recording made with screenrecord/scrcpy has uneven frame times: everything is resampled by the
real timestamps, never by frame index.
"""
import sys
from pathlib import Path
import cv2
import numpy as np


def read(video, roi=None, t0=0.0, t1=1e9):
    cap = cv2.VideoCapture(str(video)); out = []; prev = None
    while True:
        ok, f = cap.read()
        if not ok: break
        t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if t < t0: continue
        if t > t1: break
        if roi: f = f[roi[1]:roi[3], roi[0]:roi[2]]
        g = cv2.cvtColor(cv2.resize(f, (0, 0), fx=240 / f.shape[1], fy=240 / f.shape[1]), cv2.COLOR_BGR2GRAY)
        speed = 0.0
        if prev is not None:
            fl = cv2.calcOpticalFlowFarneback(prev, g, None, 0.5, 3, 15, 3, 5, 1.2, 0)
            speed = float(np.linalg.norm(fl, axis=2).mean())
        out.append((t, float(g.mean()), speed)); prev = g
    if len(out) < 5: sys.exit("too few frames in that range")
    a = np.array(out)
    return a[:, 0], a[:, 1], a[:, 2]


def resample(t, v, hz=200):
    tt = np.arange(t[0], t[-1], 1 / hz); return tt, np.interp(tt, t, v)


def jumps(tt, vv, pct=95, gap=0.12):
    d = np.diff(vv); thr = np.percentile(d, pct); pk = []
    for i in range(1, len(d) - 1):
        if d[i] > thr and d[i] >= d[i - 1] and d[i] >= d[i + 1] and (not pk or tt[i + 1] - pk[-1] > gap):
            pk.append(tt[i + 1])
    return np.array(pk)


def pulse(video, roi):
    t, b, s = read(video, roi)
    print(f"{len(t)} frames, {len(t) / (t[-1] - t[0]):.0f} fps recorded")
    tt, vv = resample(t, b, 100)
    hp = vv - np.convolve(vv, np.ones(30) / 30, 'same'); x = hp[50:-50] - hp[50:-50].mean()
    ac = np.correlate(x, x, 'full')[len(x) - 1:]; ac /= ac[0] + 1e-9
    lo, hi = 20, min(300, len(ac) - 1); k = lo + int(np.argmax(ac[lo:hi]))
    # prefer the shortest strong period, so a 0.5 s beat is not reported as 1.0 s
    for div in (4, 3, 2):
        if k // div >= lo and ac[k // div] > 0.6 * ac[k]: k //= div; break
    pk = jumps(tt, hp)
    print(f"period {k / 100:.3f} s ({60 / (k / 100):.1f} per minute), strength {ac[k]:.2f}")
    if len(pk) > 2: print("jumps at", np.round(pk, 2).tolist()); print(f"gaps mean {np.diff(pk).mean():.3f} s, sd {np.diff(pk).std() * 1000:.0f} ms")


def transition(video, t0, t1, roi):
    t, b, s = read(video, roi, t0, t1)
    # progress = how far the picture has travelled from the first frame toward the last one
    cap = cv2.VideoCapture(str(video)); frames = []
    while True:
        ok, f = cap.read()
        if not ok: break
        tm = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if t0 <= tm <= t1:
            if roi: f = f[roi[1]:roi[3], roi[0]:roi[2]]
            frames.append((tm, cv2.resize(f, (160, int(160 * f.shape[0] / f.shape[1]))).astype(np.float32)))
    tm = np.array([x[0] for x in frames])
    # Two progress signals. 1) movement: find the patch that changed (in the first or the last frame),
    # follow it through every frame with template matching, and project its travel on the total travel,
    # so a spring shows as progress > 1. 2) appearance (fades, colour): project each frame on
    # (last - first). Movement wins when a patch is followed with a good match and travels > 4 px.
    gray = [cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2GRAY) for _, f in frames]
    a, z = frames[0][1], frames[-1][1]; dirv = (z - a).ravel(); n2 = float(dirv @ dirv) + 1e-6
    prog = np.array([float((f.ravel() - a.ravel()) @ dirv) / n2 for _, f in frames]); kind = "fade / colour"
    mask = (cv2.absdiff(gray[0], gray[-1]) > 25).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(mask, np.ones((3, 3), np.uint8)))
    best = None
    for k in range(1, n):
        x, y, w, h, ar = st[k]
        if ar < 20 or w * h > 0.6 * mask.size: continue
        for src in (gray[0], gray[-1]):
            tpl = src[y:y + h, x:x + w]
            if tpl.std() < 3: continue
            pos, score = [], []
            for g in gray:
                r = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED); _, sc, _, loc = cv2.minMaxLoc(r)
                pos.append(loc); score.append(sc)
            pos = np.array(pos, float); travel = pos[-1] - pos[0]; d = np.linalg.norm(travel)
            if d > 4 and min(score[0], score[-1], np.median(score)) > 0.7 and (best is None or d > best[0]):
                best = (d, (pos - pos[0]) @ travel / (d * d))
    if best is not None:
        prog = best[1]; kind = "movement"
    total = np.abs(z - a).mean() + (best[0] if best else 0)
    moving = np.where(np.abs(np.diff(prog)) > 0.002)[0]
    if total < 1 or len(moving) == 0: sys.exit("nothing changed in that range/region")
    i0, i1 = moving[0], moving[-1] + 1
    start, end = tm[i0], tm[i1]
    p10 = tm[np.argmax(prog >= 0.1)]; p90 = tm[np.argmax(prog >= 0.9)]
    over = max(0.0, prog.max() - 1)
    # easing guess from where the 50% point falls inside the motion
    p50 = tm[np.argmax(prog >= 0.5)]; mid = (p50 - start) / max(end - start, 1e-6)
    ease = ("spring / overshoot" if over > 0.03 else "ease-out (decelerate)" if mid < 0.4
            else "ease-in (accelerate)" if mid > 0.6 else "ease-in-out / linear")
    print(f"{kind}: starts {start:.3f}s, settles {end:.3f}s -> total {1000 * (end - start):.0f} ms; 10-90% {1000 * (p90 - p10):.0f} ms")
    print(f"half-way at {100 * mid:.0f}% of the time; overshoot {100 * over:.1f}% -> {ease}")
    out = Path(video).with_name(f"curve_{t0:.2f}_{t1:.2f}")
    np.savetxt(f"{out}.csv", np.c_[tm - start, prog], delimiter=",", header="t_s,progress", fmt="%.4f", comments="")
    h, w = 240, 400; img = np.full((h, w, 3), 255, np.uint8); dur = max(tm[-1] - start, 1e-3)
    pts = [(int(20 + (x - start) / dur * (w - 40)), int(h - 20 - np.clip(p, -0.2, 1.3) * (h - 60))) for x, p in zip(tm, prog) if x >= start]
    cv2.polylines(img, [np.array(pts)], False, (200, 60, 120), 2)
    cv2.line(img, (20, h - 20 - (h - 60)), (w - 20, h - 20 - (h - 60)), (180, 180, 180), 1)
    cv2.imwrite(f"{out}.png", img); print(f"curve: {out}.csv / .png")


def changes(video, roi):
    cap = cv2.VideoCapture(str(video)); prev = None; bursts = []
    while True:
        ok, f = cap.read()
        if not ok: break
        t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        if roi: f = f[roi[1]:roi[3], roi[0]:roi[2]]
        g = cv2.cvtColor(cv2.resize(f, (180, int(180 * f.shape[0] / f.shape[1]))), cv2.COLOR_BGR2GRAY).astype(np.float32)
        if prev is not None and np.abs(g - prev[1]).mean() > 0.4:
            if bursts and prev[0] - bursts[-1][1] < 0.15: bursts[-1][1] = t
            else: bursts.append([prev[0], t])
        prev = (t, g)
    print(f"video length {prev[0]:.2f}s" if prev else "no frames")
    for a, b in bursts: print(f"change {a:.3f}s - {b:.3f}s ({1000 * (b - a):.0f} ms)")
    if not bursts: print("nothing changed (recording started after the animation, or region is wrong)")


def sync(video, period, offset, roi):
    t, b, s = read(video, roi); tt, vv = resample(t, b, 200)
    pk = jumps(tt, vv, 90, period * 0.4)
    off = [((p - offset + period / 2) % period - period / 2) * 1000 for p in pk]
    print(f"{len(pk)} jumps; distance from grid: mean {np.mean(off):+.0f} ms, median {np.median(off):+.0f} ms, sd {np.std(off):.0f} ms")
    print("(+ = picture late). One frame at 30 fps = 33 ms; anything inside about +-1 frame reads as in sync.")


if __name__ == "__main__":
    a = sys.argv[1:]
    try:
        if a[0] == "pulse": pulse(a[1], list(map(int, a[2:6])) or None)
        elif a[0] == "transition": transition(a[1], float(a[2]), float(a[3]), list(map(int, a[4:8])) or None)
        elif a[0] == "changes": changes(a[1], list(map(int, a[2:6])) or None)
        elif a[0] == "sync":
            rest = a[3:]; off = float(rest.pop(0)) if len(rest) in (1, 5) else 0.0
            sync(a[1], float(a[2]), off, list(map(int, rest[:4])) or None)
        else: raise IndexError
    except (IndexError, ValueError):
        sys.exit(__doc__)

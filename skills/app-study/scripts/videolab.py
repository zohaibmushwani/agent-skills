#!/usr/bin/env python3
"""Turn a phone animation into things that can be studied: frames, motion arrows, curl and numbers.

  videolab.py record NAME [SECONDS]   record the phone screen (watch only, no input is sent)
  videolab.py study VIDEO.mp4         write frames.png, flow.png and numbers.csv next to the video
  videolab.py study VIDEO.mp4 FROM TO study only that part (seconds), every frame up to 30 a second;
                                      use this for short animations such as a button or a screen change

Recordings go to $VIDEO_OUT/NAME/ (default ./videos). Needs scrcpy, ffmpeg, adb, numpy and opencv-python.
"""
import os, shutil, subprocess, sys
from pathlib import Path

import cv2
import numpy as np

OUT = Path(os.environ.get("VIDEO_OUT", Path.cwd() / "videos"))
ADB = shutil.which("adb") or os.path.expanduser("~/Library/Android/sdk/platform-tools/adb")


def front_app():
    text = subprocess.run([ADB, "shell", "dumpsys", "window"], capture_output=True, text=True).stdout
    for line in text.splitlines():
        if "mCurrentFocus" in line and "/" in line:
            return line.split()[-1].split("/")[0]
    return "?"


def record(name, seconds=6):
    folder = OUT / name
    folder.mkdir(parents=True, exist_ok=True)
    video = folder / "video.mp4"
    before = front_app()
    print(f"recording {seconds}s of {before}")
    subprocess.run(["scrcpy", "--no-window", "--no-control", "--no-audio",
                    f"--time-limit={seconds}", f"--record={video}"],
                   env={**os.environ, "ADB": ADB}, check=True, capture_output=True)
    after = front_app()
    if after != before:
        # The recording may hold another app's content, so it is not kept.
        video.unlink(missing_ok=True)
        sys.exit(f"the front app changed to {after}; recording deleted")
    print(video)
    study(video)


def label(image, text):
    cv2.putText(image, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(image, text, (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1, cv2.LINE_AA)
    return image


def grid(images, columns):
    while len(images) % columns:
        images.append(np.zeros_like(images[0]))
    rows = [np.hstack(images[i:i + columns]) for i in range(0, len(images), columns)]
    return np.vstack(rows)


def study(video, start=0.0, end=float("inf")):
    video = Path(video)
    capture = cv2.VideoCapture(str(video))
    step = 1 / 30 if end - start <= 4 else 0.1
    frames, times, wanted = [], [], start
    while True:
        ok, frame = capture.read()
        if not ok:
            break
        time = capture.get(cv2.CAP_PROP_POS_MSEC) / 1000.0
        if time > end:
            break
        if time >= wanted - 0.004:
            scale = 360 / frame.shape[1]
            frames.append(cv2.resize(frame, None, fx=scale, fy=scale))
            times.append(time)
            wanted += step
            while wanted <= time:
                wanted += step
    if len(frames) < 2:
        sys.exit("not enough frames: a still screen records almost nothing")

    picks = np.linspace(0, len(frames) - 1, min(12, len(frames))).astype(int)
    cv2.imwrite(str(video.with_name("frames.png")),
                grid([label(frames[i].copy(), f"{times[i]:.1f}s") for i in picks], 6))

    rows = ["time_s,mean_speed_px_s,fast_speed_px_s,mean_abs_curl,brightness"]
    pictures, flows = [], []
    for i in range(1, len(frames)):
        a = cv2.cvtColor(frames[i - 1], cv2.COLOR_BGR2GRAY)
        b = cv2.cvtColor(frames[i], cv2.COLOR_BGR2GRAY)
        flow = cv2.calcOpticalFlowFarneback(a, b, None, 0.5, 4, 25, 3, 7, 1.5, 0)
        dt = max(times[i] - times[i - 1], 1e-3)
        speed = np.linalg.norm(flow, axis=2) / dt
        curl = (np.gradient(flow[..., 1], axis=1) - np.gradient(flow[..., 0], axis=0)) / dt
        rows.append(f"{times[i]:.2f},{speed.mean():.1f},{np.percentile(speed, 95):.1f},"
                    f"{np.abs(curl).mean():.2f},{b.mean():.1f}")
        flows.append((flow, curl))

    for i in np.linspace(0, len(flows) - 1, min(6, len(flows))).astype(int):
        flow, curl = flows[i]
        base = frames[i + 1].copy()
        arrows = base.copy()
        for y in range(10, base.shape[0], 20):
            for x in range(10, base.shape[1], 20):
                dx, dy = flow[y, x]
                if dx * dx + dy * dy > 1.0:
                    cv2.arrowedLine(arrows, (x, y), (int(x + dx * 2), int(y + dy * 2)),
                                    (0, 255, 255), 1, cv2.LINE_AA, tipLength=0.3)
        # Red turns one way, blue the other (image coordinates, y downwards).
        smooth = cv2.GaussianBlur(curl, (0, 0), 3)
        limit = np.percentile(np.abs(smooth), 99) + 1e-6
        spin = np.clip(smooth / limit, -1, 1)
        colour = np.zeros_like(base)
        colour[..., 2] = (np.clip(spin, 0, 1) * 255).astype(np.uint8)
        colour[..., 0] = (np.clip(-spin, 0, 1) * 255).astype(np.uint8)
        pictures.append(np.hstack([label(arrows, f"motion {times[i + 1]:.1f}s"), label(colour, "curl")]))
    cv2.imwrite(str(video.with_name("flow.png")), grid(pictures, 3))
    video.with_name("numbers.csv").write_text("\n".join(rows) + "\n")
    print(f"{len(frames)} frames sampled; frames.png, flow.png, numbers.csv in {video.parent}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "record":
        record(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6)
    elif len(sys.argv) in (3, 5) and sys.argv[1] == "study":
        study(sys.argv[2], *map(float, sys.argv[3:]))
    else:
        sys.exit(__doc__)

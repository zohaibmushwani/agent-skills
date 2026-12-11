#!/usr/bin/env python3
"""compare.py REFERENCE.png BUILT.png OUT.png [TOP BOTTOM]

Put the reference app's screen and our build's screen side by side with a third panel that marks where
they differ, and print the share of differing pixels. TOP/BOTTOM (px) cut away status and nav bars
(default 130 and 140). Both are scaled to the reference width first, so different phones still compare.
"""
import sys
import numpy as np
from PIL import Image

a = Image.open(sys.argv[1]).convert('RGB'); b = Image.open(sys.argv[2]).convert('RGB')
top, bot = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (130, 140)
b = b.resize((a.width, round(b.height * a.width / b.width)))
h = min(a.height, b.height); a, b = a.crop((0, top, a.width, h - bot)), b.crop((0, top, a.width, h - bot))
d = np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16)).max(axis=2) > 40
heat = np.asarray(b).copy() // 3; heat[d] = (255, 40, 90)
Image.fromarray(np.hstack([np.asarray(a), np.asarray(b), heat]).astype(np.uint8)).save(sys.argv[3])
rows = d.mean(axis=1); band = np.where(rows > 0.05)[0]
print(f"differ: {100 * d.mean():.1f}% of pixels; rows with >5% difference: "
      + (f"y {band[0] + top}..{band[-1] + top} px" if len(band) else "none"))

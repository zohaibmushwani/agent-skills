#!/usr/bin/env python3
"""screenspec.py SCREENS_DIR SPEC_DIR [DENSITY_DPI]

For every NAME.png + NAME.xml (from crawl.sh `cap`) write SPEC_DIR/screens/NAME.md: the screenshot and a
table of each meaningful element (text, icon description, tappable, kind, x,y and w x h in dp, background
colour sampled next to it), plus SPEC_DIR/palette.md with the colours that cover the most screen area.
DENSITY_DPI: `adb shell wm density` (default 420). Long hex strings (ad ids) are blanked.
"""
import collections, glob, os, re, sys
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]; D = (int(sys.argv[3]) if len(sys.argv) > 3 else 420) / 160
os.makedirs(f"{dst}/screens", exist_ok=True)
hexc = lambda c: '#%02X%02X%02X' % c[:3]
area = collections.Counter(); names = []
for png in sorted(glob.glob(f"{src}/*.png")):
    n = os.path.basename(png)[:-4]; names.append(n); im = Image.open(png).convert('RGB')
    for k, c in im.resize((54, 120)).getcolors(54 * 120): area[tuple(v // 6 * 6 for v in c)] += k
    rows = []; xml = f"{src}/{n}.xml"
    if os.path.exists(xml):
        for node in re.findall(r'<node [^>]*>', open(xml).read()):
            a = dict(re.findall(r'([\w-]+)="([^"]*)"', node))
            t, d, clk = a.get('text', ''), a.get('content-desc', ''), a.get('clickable') == 'true'
            if not (t or d or clk): continue
            if re.fullmatch(r'[0-9a-f]{24,}', t): t = '(ad id — leave out)'
            l, tp, r, b = map(int, re.findall(r'-?\d+', a['bounds']))
            if r <= l or b <= tp: continue
            bg = im.getpixel((min(max(l + 3, 0), im.width - 1), min(max(tp + 3, 0), im.height - 1)))
            rows.append(f"| {t.replace('|', '/')} | {d.replace('|', '/')} | {'tap' if clk else ''} | "
                        f"{a.get('class', '').split('.')[-1]} | {l / D:.0f},{tp / D:.0f} | {(r - l) / D:.0f}×{(b - tp) / D:.0f} | {hexc(bg)} |")
    with open(f"{dst}/screens/{n}.md", "w") as f:
        f.write(f"# Screen `{n}`\n\n![{n}]({os.path.relpath(png, f'{dst}/screens')})\n\n"
                f"{im.width}×{im.height} px at {D * 160:.0f} dpi (1 dp = {D:.3f} px). x,y = top-left in dp.\n\n")
        if rows:
            f.write("| text | description | | kind | x,y dp | w×h dp | bg colour |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
        else:
            f.write("No layout xml (canvas/game screen or pop-up): measure from the screenshot.\n")
tot = sum(area.values())
with open(f"{dst}/palette.md", "w") as f:
    f.write("# Palette (share of all screenshot area)\n\n| colour | share |\n|---|---|\n")
    for c, k in area.most_common(16): f.write(f"| {hexc(c)} | {100 * k / tot:.1f}% |\n")
print(f"{len(names)} screens -> {dst}/screens, palette -> {dst}/palette.md")

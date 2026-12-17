"""Find the dots of a dotted ring around a glyph, in integers only, and number them for checking by eye.
Usage: python3 -I ringdots.py PDF x0 y0 x1 y1 OUT.png [thr] [inner_pct] [minsep]
Works on the native page image (684 x 1350, the WDL facsimile's own resolution); no resampling is used
for detection. A pixel is a dot centre when the sum of its 3 x 3 neighbourhood (grey 0-255, 9 pixels) is
below 9*thr and is the smallest such sum within a 5 x 5 window. Dots inside an ellipse covering inner_pct
percent of the box (the enclosed glyph) are dropped, and two dots closer than minsep px are merged.
Every quantity is an integer. The annotated crop is upscaled 10x by pixel repetition for viewing only."""
import sys
from PIL import Image, ImageDraw
a = sys.argv
pdf, x0, y0, x1, y1 = (int(v) for v in a[1:6]); out = a[6]
thr = int(a[7]) if len(a) > 7 else 150
inner = int(a[8]) if len(a) > 8 else 62
minsep = int(a[9]) if len(a) > 9 else 3
img = Image.open(f"/tmp/shell/native/p-{pdf-1:03d}.jpg").convert("L")
W, H = img.size
px = img.load()
def box(x, y):
    return sum(px[x+i, y+j] for i in (-1, 0, 1) for j in (-1, 0, 1))
S = {}
for y in range(max(1, y0-2), min(H-1, y1+2)):
    for x in range(max(1, x0-2), min(W-1, x1+2)):
        S[(x, y)] = box(x, y)
# ellipse centre and half axes, doubled so that everything stays integer
cx2, cy2 = x0 + x1, y0 + y1
ax2, ay2 = (x1 - x0) * inner // 100, (y1 - y0) * inner // 100
cand = []
for y in range(y0, y1):
    for x in range(x0, x1):
        v = S[(x, y)]
        if v >= 9 * thr: continue
        dx, dy = 2*x - cx2, 2*y - cy2
        if dx*dx*ay2*ay2 + dy*dy*ax2*ax2 < ax2*ax2*ay2*ay2: continue
        if all(v <= S.get((x+i, y+j), 10**9) for i in range(-2, 3) for j in range(-2, 3)):
            cand.append((v, x, y))
cand.sort()
picked = []
for v, x, y in cand:
    if all((x-p)**2 + (y-q)**2 >= minsep*minsep for _, p, q in picked):
        picked.append((v, x, y))
def quadrant_key(t):
    # order by angle around the box centre using integer quadrant and cross products (no trigonometry)
    _, x, y = t
    dx, dy = 2*x - cx2, 2*y - cy2
    q = 0 if (dy < 0 and dx >= 0) else 1 if (dx > 0 and dy >= 0) else 2 if (dy > 0 and dx <= 0) else 3
    return q, dx, dy
import functools
def cmp(s, t):
    qs, qt = quadrant_key(s)[0], quadrant_key(t)[0]
    if qs != qt: return qs - qt
    _, ax_, ay_ = quadrant_key(s); _, bx_, by_ = quadrant_key(t)
    cr = ax_*by_ - ay_*bx_
    return -1 if cr > 0 else (1 if cr < 0 else 0)
picked.sort(key=functools.cmp_to_key(cmp))
Z = 10
crop = Image.open(f"/tmp/shell/native/p-{pdf-1:03d}.jpg").convert("RGB").crop((x0, y0, x1, y1))
big = crop.resize(((x1-x0)*Z, (y1-y0)*Z), Image.NEAREST)
d = ImageDraw.Draw(big)
for i, (v, x, y) in enumerate(picked, 1):
    X, Y = (x - x0)*Z + Z//2, (y - y0)*Z + Z//2
    d.ellipse((X-7, Y-7, X+7, Y+7), outline=(255, 0, 255), width=2)
    d.text((X+8, Y-16), str(i), fill=(0, 0, 255))
big.save(out)
for i, (v, x, y) in enumerate(picked, 1):
    print(i, x, y, "box", v)
print("count", len(picked))

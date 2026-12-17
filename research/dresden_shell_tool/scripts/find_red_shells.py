"""Find red lens- or eye-shaped signs (the shell sign) on the native WDL page images, integers only.
Usage: python3 -I find_red_shells.py OUT.csv [pages...]
Red ink: R - G >= 40 and R - B >= 30. Connected red regions (4-neighbour) are kept as shell candidates when
their box is 22-75 px wide and 10-26 px tall with width >= 2 x height (a lens), and the region covers at least
30% and at most 85% of its box (a filled outline with pale strokes inside, not a bar or a ring).
Every candidate is then checked by eye on a crop; this script only proposes."""
import sys, csv
from PIL import Image
out = sys.argv[1]
pages = [int(p) for p in sys.argv[2:]] or list(range(1, 79))
rows = []
for pdf in pages:
    im = Image.open(f"/tmp/shell/native/p-{pdf-1:03d}.jpg").convert("RGB")
    W, H = im.size; px = im.load()
    red = [[False]*W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            red[y][x] = (r - g >= 40) and (r - b >= 30)
    seen = [[False]*W for _ in range(H)]
    for y in range(H):
        for x in range(W):
            if red[y][x] and not seen[y][x]:
                stack = [(x, y)]; seen[y][x] = True; pts = 0; xs0 = xs1 = x; ys0 = ys1 = y
                while stack:
                    cx, cy = stack.pop(); pts += 1
                    xs0 = min(xs0, cx); xs1 = max(xs1, cx); ys0 = min(ys0, cy); ys1 = max(ys1, cy)
                    for nx, ny in ((cx+1, cy), (cx-1, cy), (cx, cy+1), (cx, cy-1)):
                        if 0 <= nx < W and 0 <= ny < H and red[ny][nx] and not seen[ny][nx]:
                            seen[ny][nx] = True; stack.append((nx, ny))
                w, h = xs1 - xs0 + 1, ys1 - ys0 + 1
                if 22 <= w <= 75 and 10 <= h <= 26 and w >= 2*h and 30*w*h <= 100*pts <= 85*w*h:
                    rows.append([pdf, xs0, ys0, xs1, ys1, w, h, pts])
with open(out, "w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["pdf", "x0", "y0", "x1", "y1", "w", "h", "red_px"]); wr.writerows(rows)
from collections import Counter
c = Counter(r[0] for r in rows)
print(len(rows), sorted(c.items()))

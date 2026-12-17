"""Count the oval cartouches in the left columns of WDL PDF 25-28 (F25-F28) from a black-ink row profile.
Integers only. Usage: python3 -I carrier_columns.py <pages_dir>"""
import sys
from PIL import Image
pages = sys.argv[1]
COL = {25: (60, 125), 26: (75, 140), 27: (60, 125), 28: (55, 120)}
for n, (x0, x1) in COL.items():
    im = Image.open(f'{pages}/p-{n-1:03d}.jpg').convert('RGB'); px = im.load()
    prof = []
    for y in range(0, im.height):
        c = 0
        for x in range(x0, x1):
            r, g, b = px[x, y]
            if r < 110 and g < 110 and b < 110: c += 1
        prof.append(c)
    # an oval contributes two dark bands (top and bottom outline); count runs of 'inked' rows separated by gaps
    sm = [sum(prof[max(0, i-3):i+4]) for i in range(len(prof))]
    thr = 12
    runs = []; inrun = False
    for y, v in enumerate(sm):
        if v >= thr and not inrun: start = y; inrun = True
        elif v < thr and inrun:
            inrun = False
            if y - start >= 6: runs.append((start, y))
    # merge runs closer than 8 px
    merged = []
    for a, b in runs:
        if merged and a - merged[-1][1] < 8: merged[-1] = (merged[-1][0], b)
        else: merged.append((a, b))
    print(n, len(merged), [m for m in merged])

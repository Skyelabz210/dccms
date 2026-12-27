"""Picture records of the codex's own colours, from the WDL facsimile page images.
Integer arithmetic only (no float variables). Pixel classes are the colour task's rule set
(dresden_color_registers/scripts/classes.py, keyed to the flood page), copied here so this folder runs on its own.

Usage:  python3 -I colour_records.py <dir of extracted page images p-000.jpg ... p-077.jpg> <out dir>
        (extract with: pdfimages -j docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf <dir>/p)
Writes  <out>/colour_F25_F28_class_maps.png, <out>/colour_yellow_search_all_pages.png,
        <out>/colour_yellow_closest_pixels.png, and prints every count.
Page key (colour task): PDF 1-28 = F1-F28; PDF 29, 30, 31, 64 have no Foerstemann number; PDF 32-63 = F29-F60; PDF 65-78 = F61-F74.
"""
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
SMALL = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)

NAMES = ['red (maroon)', 'red ink (orange)', 'yellow', 'turquoise light', 'turquoise dark',
         'black, fill level', 'black, line level', 'gray mid', 'white / pale', 'other chromatic']
LUT = np.array([(150, 20, 30), (255, 140, 0), (255, 230, 0), (0, 220, 220), (0, 70, 200),
                (0, 0, 0), (110, 60, 160), (140, 140, 140), (255, 255, 255), (255, 0, 255)], dtype=np.uint8)
T = dict(S_chrom=64, black_split=68, black_top=100, gray_white_split=164, turq_split=120)


def channels(a):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    Y = (299 * R + 587 * G + 114 * B) // 1000
    mx = np.maximum(np.maximum(R, G), B)
    mn = np.minimum(np.minimum(R, G), B)
    return R, G, B, Y, mx - mn, mx, mn


def hue(a):
    R, G, B, Y, C, mx, mn = channels(a)
    Cs = np.where(C == 0, 1, C)
    h = np.where(mx == R, (60 * (G - B)) // Cs,
                 np.where(mx == G, 120 + (60 * (B - R)) // Cs, 240 + (60 * (R - G)) // Cs))
    return np.where(C == 0, -1, np.mod(h, 360))


def classify(a):
    R, G, B, Y, C, mx, mn = channels(a)
    S = C * 255 // np.maximum(mx, 1)
    h = hue(a)
    cls = np.full(Y.shape, 9, dtype=np.int64)
    neutral = S < T['S_chrom']
    chrom = ~neutral
    cls[chrom & ((h >= 345) | ((h >= 0) & (h < 12)))] = 0
    cls[chrom & (h >= 12) & (h < 35)] = 1
    cls[chrom & (h >= 35) & (h < 70)] = 2
    tur = chrom & (h >= 160) & (h < 230)
    cls[tur & (Y >= T['turq_split'])] = 3
    cls[tur & (Y < T['turq_split'])] = 4
    cls[neutral & (Y < T['black_split'])] = 5
    cls[neutral & (Y >= T['black_split']) & (Y < T['black_top'])] = 6
    cls[neutral & (Y >= T['black_top']) & (Y < T['gray_white_split'])] = 7
    cls[neutral & (Y >= T['gray_white_split'])] = 8
    return cls


def _valley_edge(prof, lo, hi, inward, leafmed):
    v = lo + int(np.argmin(prof[lo:hi]))
    thr = (int(prof[v]) + leafmed) // 2
    x, n = v, len(prof)
    while 0 <= x < n and int(prof[x]) < thr:
        x += inward
    return x


def leaf_rect(a):
    """Leaf rectangle between the shadow valleys that separate it from its neighbours and the frame (colour task's rule)."""
    R, G, B, Y, C, mx, mn = channels(a)
    H, W = Y.shape
    band = np.sort(Y[H * 2 // 10:H * 8 // 10], axis=0)
    colmed = band[band.shape[0] // 2]
    leafmed = int(np.sort(colmed[W // 4:W * 3 // 4])[(W * 3 // 4 - W // 4) // 2])
    x0 = _valley_edge(colmed, W * 2 // 100, W * 22 // 100, +1, leafmed)
    x1 = _valley_edge(colmed, W * 78 // 100, W * 98 // 100, -1, leafmed) + 1
    cb = np.sort(Y[:, x0 + (x1 - x0) // 4: x1 - (x1 - x0) // 4], axis=1)
    rowmed = cb[:, cb.shape[1] // 2]
    lm = int(np.sort(rowmed[H // 4:H * 3 // 4])[(H * 3 // 4 - H // 4) // 2])
    y0 = _valley_edge(rowmed, 0, H * 10 // 100, +1, lm)
    y1 = _valley_edge(rowmed, H * 90 // 100, H, -1, lm) + 1
    return x0, x1, y0, y1


def fpage(p):
    if p <= 28:
        return 'F%d' % p
    if p in (29, 30, 31, 64):
        return 'no F number'
    if p <= 63:
        return 'F%d' % (p - 3)
    return 'F%d' % (p - 4)


def load(p):
    a = np.asarray(Image.open(os.path.join(SRC, 'p-%03d.jpg' % (p - 1))).convert('RGB'), dtype=np.int64)
    x0, x1, y0, y1 = leaf_rect(a)
    return a[y0:y1, x0:x1]


def label(img, text, font=FONT, pad=4, fill=(255, 255, 255)):
    w = img.width
    bar = Image.new('RGB', (w, font.size * (text.count('\n') + 1) + 2 * pad + 4), fill)
    ImageDraw.Draw(bar).multiline_text((pad, pad), text, fill=(0, 0, 0), font=font)
    out = Image.new('RGB', (w, img.height + bar.height), fill)
    out.paste(img, (0, 0))
    out.paste(bar, (0, img.height))
    return out


def hstack(imgs, gap=10, fill=(255, 255, 255)):
    H = max(i.height for i in imgs)
    out = Image.new('RGB', (sum(i.width for i in imgs) + gap * (len(imgs) - 1), H), fill)
    x = 0
    for i in imgs:
        out.paste(i, (x, 0))
        x += i.width + gap
    return out


def vstack(imgs, gap=10, fill=(255, 255, 255)):
    W = max(i.width for i in imgs)
    out = Image.new('RGB', (W, sum(i.height for i in imgs) + gap * (len(imgs) - 1)), fill)
    y = 0
    for i in imgs:
        out.paste(i, (0, y))
        y += i.height + gap
    return out


def legend():
    cells = []
    for k, name in enumerate(NAMES):
        sw = Image.new('RGB', (26, 18), tuple(int(c) for c in LUT[k]))
        cell = Image.new('RGB', (190, 24), (255, 255, 255))
        cell.paste(sw, (2, 3))
        ImageDraw.Draw(cell).rectangle([2, 3, 27, 20], outline=(0, 0, 0))
        ImageDraw.Draw(cell).text((34, 3), name, fill=(0, 0, 0), font=SMALL)
        cells.append(cell)
    return vstack([hstack(cells[:5], 4), hstack(cells[5:], 4)], 2)


# ------------------------------------------------------------------ all pages: counts per class
counts = {}
for p in range(1, 79):
    cls = classify(load(p))
    tot = cls.size
    counts[p] = (tot, [int((cls == k).sum()) for k in range(10)])

print('Per page, pixels of each class inside the leaf rectangle, and per ten thousand of the leaf')
print('page  F       ' + '  '.join('%s' % n.split(' ')[0][:6] for n in NAMES))
for p in range(1, 79):
    tot, c = counts[p]
    print('PDF %2d %-12s' % (p, fpage(p)) + ' '.join('%7d(%4d)' % (c[k], c[k] * 10000 // tot) for k in range(10)))
tot_all = sum(counts[p][0] for p in counts)
yel_all = sum(counts[p][1][2] for p in counts)
print('all 78 leaves: %d pixels; yellow class %d pixels = %d per hundred thousand' % (tot_all, yel_all, yel_all * 100000 // tot_all))
by_y = sorted(counts, key=lambda p: -counts[p][1][2])
print('pages with the most yellow-class pixels:', [(p, fpage(p), counts[p][1][2], counts[p][1][2] * 10000 // counts[p][0]) for p in by_y[:6]])

# ------------------------------------------------------------------ figure 1: F25-F28, page beside its class map
tiles = []
for p in (25, 26, 27, 28):
    sub = load(p)
    cls = classify(sub)
    tot, c = counts[p]
    pair = hstack([Image.fromarray(sub.astype(np.uint8)), Image.fromarray(LUT[cls])], 4)
    pair = pair.resize((pair.width // 2, pair.height // 2), Image.NEAREST)
    top = sorted(range(10), key=lambda k: -c[k])[:4]
    txt = 'PDF %d = %s\n' % (p, fpage(p)) + '\n'.join('%s: %d per 10,000' % (NAMES[k], c[k] * 10000 // tot) for k in top) \
          + '\nyellow: %d pixels (%d per 10,000)' % (c[2], c[2] * 10000 // tot)
    tiles.append(label(pair, txt, SMALL))
head = Image.new('RGB', (10, 10), (255, 255, 255))
fig = vstack([label(Image.new('RGB', (1200, 1), (255, 255, 255)),
                    'F25-F28 (WDL facsimile): each page beside its colour-class map. Classes are the colour task\'s, keyed to the flood page.', FONT),
              hstack(tiles, 12), legend()], 8)
fig.save(os.path.join(OUT, 'colour_F25_F28_class_maps.png'))

# ------------------------------------------------------------------ figure 2: yellow-class pixels on every page
thumbs = []
for p in range(1, 79):
    sub = load(p)
    cls = classify(sub)
    R, G, B, Y, C, mx, mn = channels(sub)
    gray = np.stack([Y, Y, Y], -1)
    gray = 128 + (gray - 128) // 2      # faded page so the marks stand out
    yel = cls == 2
    # widen each yellow-class pixel to a 7 x 7 block so single pixels show at thumbnail size
    big = np.zeros_like(yel)
    ys, xs = np.nonzero(yel)
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            yy, xx = ys + dy, xs + dx
            ok = (yy >= 0) & (yy < yel.shape[0]) & (xx >= 0) & (xx < yel.shape[1])
            big[yy[ok], xx[ok]] = True
    gray[big] = (230, 0, 160)
    im = Image.fromarray(gray.astype(np.uint8)).resize((sub.shape[1] // 5, sub.shape[0] // 5), Image.NEAREST)
    tot, c = counts[p]
    thumbs.append(label(im, 'PDF %d %s\n%d px' % (p, fpage(p), c[2]), SMALL))
rows = [hstack(thumbs[i:i + 13], 4) for i in range(0, 78, 13)]
fig2 = vstack([label(Image.new('RGB', (1700, 1), (255, 255, 255)),
                     'Every leaf of the WDL facsimile, faded to gray. Magenta marks each pixel in the yellow class (hue 35-69, saturation >= 64 of 255),\n'
                     'widened to 7 x 7 so single pixels show. Under each leaf: how many yellow-class pixels it has. '
                     'All 78 leaves: %d of %d pixels.' % (yel_all, tot_all), FONT)] + rows, 6)
fig2.save(os.path.join(OUT, 'colour_yellow_search_all_pages.png'))

# ------------------------------------------------------------------ figure 3: what the closest-to-yellow pixels look like
p = by_y[0]
sub = load(p)
cls = classify(sub)
yel = cls == 2
ys, xs = np.nonzero(yel)
# densest 120 x 120 window of yellow-class pixels (integer box count on a 20-pixel grid)
best, by, bx = -1, 0, 0
for y0 in range(0, sub.shape[0] - 120, 20):
    for x0 in range(0, sub.shape[1] - 120, 20):
        n = int(yel[y0:y0 + 120, x0:x0 + 120].sum())
        if n > best:
            best, by, bx = n, y0, x0
crop = sub[by:by + 120, bx:bx + 120].astype(np.uint8)
mark = crop.copy()
mark[yel[by:by + 120, bx:bx + 120]] = (230, 0, 160)
sel = sub[yel]
meanrgb = tuple(int(v) for v in sel.sum(axis=0) // max(len(sel), 1))
sw = Image.new('RGB', (120, 120), meanrgb)
pure = Image.new('RGB', (120, 120), (255, 230, 0))
cells = [label(Image.fromarray(crop).resize((360, 360), Image.NEAREST), 'leaf crop, x %d-%d, y %d-%d' % (bx, bx + 120, by, by + 120), SMALL),
         label(Image.fromarray(mark).resize((360, 360), Image.NEAREST), 'same crop: yellow-class pixels\nin magenta (%d here)' % best, SMALL),
         label(sw.resize((180, 360), Image.NEAREST), 'mean colour of all %d\nyellow-class pixels\non this leaf: rgb %d %d %d' % ((len(sel),) + meanrgb), SMALL),
         label(pure.resize((180, 360), Image.NEAREST), 'for comparison:\nsaturated yellow\nrgb 255 230 0', SMALL)]
fig3 = vstack([label(Image.new('RGB', (1120, 1), (255, 255, 255)),
                     'PDF %d (%s), the leaf with the most yellow-class pixels: %d of %d. What those pixels look like at full facsimile size, enlarged 3x.' %
                     (p, fpage(p), counts[p][1][2], counts[p][0]), FONT), hstack(cells, 10)], 6)
fig3.save(os.path.join(OUT, 'colour_yellow_closest_pixels.png'))
print('figure 3: PDF %d, window x %d y %d, %d yellow-class pixels in the window; leaf mean yellow-class colour rgb %s' % (p, bx, by, best, meanrgb))
print('wrote', sorted(f for f in os.listdir(OUT) if f.startswith('colour_')))

# Per-leaf white: amount, place (centroid) and extent, codex-wide, on the 78 WDL images (684 x 1350, no resampling).
# Integer arithmetic only. Leaf mask and edge distance reuse the color-register task's helpers.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common import leaf_mask, edge_distance, channels, hue, load_rgb
from common_lanes import fkey, OUT, pm
import numpy as np
from scipy import ndimage as ndi

rows = []
for p in range(1, 79):
    a = load_rgb('/tmp/wdl/p-%03d.jpg' % (p - 1))
    (x0, x1, y0, y1), m = leaf_mask(a)
    sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub)
    S = np.where(mx == 0, 0, C * 255 // np.where(mx == 0, 1, mx))
    d = edge_distance(m)
    Wl = x1 - x0; Hl = y1 - y0
    band = max(1, Wl * 6 // 100)
    interior = m & (d > band)
    N = int(interior.sum())
    low = interior & (S < 48)
    hist = np.bincount(Y[low].ravel(), minlength=256)
    ground = int(np.argmax(hist[120:]) + 120)
    bright = low & (Y >= ground + 24)
    white = interior & (S < 48) & (Y >= 200)
    h = hue(sub)
    red = (S >= 64) & ((h >= 340) | ((h >= 0) & (h <= 29))) & (Y < 190) & m
    near_red = ndi.binary_dilation(red, structure=np.ones((5, 5), dtype=bool))
    white_red = white & near_red & ~red
    yy, xx = np.nonzero(bright)
    nb = int(yy.shape[0])
    rec = {'pdf_page': p, 'f_key': fkey(p), 'leaf_w': Wl, 'leaf_h': Hl, 'interior_px': N, 'ground_Y': ground,
           'bright_pm': pm(nb, N), 'white_pm': pm(int(white.sum()), N), 'white_touching_red_pm': pm(int(white_red.sum()), N),
           'red_pm': pm(int((red & interior).sum()), N)}
    if nb:
        xs = np.sort(xx); ys = np.sort(yy)
        rec.update({'bright_cx_pm': int(xx.sum()) * 1000 // (nb * Wl), 'bright_cy_pm': int(yy.sum()) * 1000 // (nb * Hl),
                    'bright_x10_pm': int(xs[nb // 10]) * 1000 // Wl, 'bright_x90_pm': int(xs[nb * 9 // 10]) * 1000 // Wl,
                    'bright_y10_pm': int(ys[nb // 10]) * 1000 // Hl, 'bright_y90_pm': int(ys[nb * 9 // 10]) * 1000 // Hl})
        # where the white touching red sits
    yr, xr = np.nonzero(white_red); nr = int(yr.shape[0])
    if nr:
        rec.update({'wred_cx_pm': int(xr.sum()) * 1000 // (nr * Wl), 'wred_cy_pm': int(yr.sum()) * 1000 // (nr * Hl)})
    rows.append(rec)
    print(p, rec['f_key'], 'ground', ground, 'bright', rec['bright_pm'], 'white', rec['white_pm'], 'w~red', rec['white_touching_red_pm'],
          'c', rec.get('bright_cx_pm'), rec.get('bright_cy_pm'))
keys = []
for r in rows:
    for k in r:
        if k not in keys: keys.append(k)
w = csv.DictWriter(open(OUT + 'white_per_leaf.csv', 'w', newline=''), fieldnames=keys)
w.writeheader(); w.writerows(rows)

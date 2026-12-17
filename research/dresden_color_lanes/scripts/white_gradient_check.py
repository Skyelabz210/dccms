# Why does the white's horizontal centroid zigzag from leaf to leaf? Measure the ground's own left-right
# brightness gradient per leaf, and recompute the white against a LOCAL ground (per tenth of the width).
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common import leaf_mask, edge_distance, channels, load_rgb
from common_lanes import *
import numpy as np
res = []
for p in range(1, 79):
    a = load_rgb('/tmp/wdl/p-%03d.jpg' % (p - 1))
    (x0, x1, y0, y1), m = leaf_mask(a)
    sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub)
    S = np.where(mx == 0, 0, C * 255 // np.where(mx == 0, 1, mx))
    d = edge_distance(m); Wl = x1 - x0; Hl = y1 - y0
    interior = m & (d > max(1, Wl * 6 // 100))
    low = interior & (S < 48)
    gl = []
    local = np.zeros_like(low)
    for t in range(10):
        xa, xb = Wl * t // 10, Wl * (t + 1) // 10
        sl = low[:, xa:xb]
        yv = Y[:, xa:xb][sl]
        if yv.size == 0: gl.append(None); continue
        hist = np.bincount(yv.ravel(), minlength=256)
        g = int(np.argmax(hist[120:]) + 120); gl.append(g)
        local[:, xa:xb] = sl & (Y[:, xa:xb] >= g + 24)
    yy, xx = np.nonzero(local); n = int(yy.shape[0])
    left = [g for g in gl[1:5] if g is not None]; right = [g for g in gl[5:9] if g is not None]
    rec = {'pdf_page': p, 'f_key': fkey(p), 'ground_by_tenth': gl,
           'ground_right_minus_left_x4': (sum(right) * 4 // max(1, len(right))) - (sum(left) * 4 // max(1, len(left))),
           'bright_local_pm': n * 1000 // max(1, int(interior.sum())),
           'bright_local_cx_pm': (int(xx.sum()) * 1000 // (n * Wl)) if n else None,
           'bright_local_cy_pm': (int(yy.sum()) * 1000 // (n * Hl)) if n else None}
    res.append(rec)
json.dump(res, open(OUT + 'data/white_gradient.json', 'w'), indent=1)
w = csv.writer(open(OUT + 'white_ground_gradient.csv', 'w', newline=''))
w.writerow(['pdf_page', 'f_key', 'ground_right_minus_left_x4', 'bright_local_pm', 'bright_local_cx_pm', 'bright_local_cy_pm', 'ground_by_tenth'])
for r in res:
    w.writerow([r['pdf_page'], r['f_key'], r['ground_right_minus_left_x4'], r['bright_local_pm'], r['bright_local_cx_pm'], r['bright_local_cy_pm'], ' '.join(str(g) for g in r['ground_by_tenth'])])
# parity of the gradient sign
sg = [(r['pdf_page'], r['ground_right_minus_left_x4']) for r in res]
print('page: right-minus-left ground x4 ->', sg)
par = {0: [0, 0], 1: [0, 0]}
for p, gd in sg:
    if gd > 0: par[p % 2][0] += 1
    elif gd < 0: par[p % 2][1] += 1
print('even PDF pages: right brighter %d, left brighter %d; odd: right %d, left %d' % (par[0][0], par[0][1], par[1][0], par[1][1]))

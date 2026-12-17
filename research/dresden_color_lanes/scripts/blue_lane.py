# B1: turquoise dots, counted on every leaf at facsimile resolution, calibrated on the flood page's left water
# column (57 dots on the photo). Clusters of dots are tested against the dot/bar values of the same register.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common import leaf_mask, channels, hue, load_rgb
from common_lanes import *
import numpy as np
from scipy import ndimage as ndi

def dots_on(p, lo=10, hi=218):
    a = load_rgb('/tmp/wdl/p-%03d.jpg' % (p - 1))
    (x0, x1, y0, y1), m = leaf_mask(a)
    sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
    tur = m & (S >= 64) & (h >= 160) & (h < 230)
    dark = tur & (Y < 120)
    lab, n = ndi.label(dark)
    out = []
    if n == 0: return out, (x0, y0), sub.shape
    objs = ndi.find_objects(lab)
    sizes = np.bincount(lab.ravel())
    for i, sl in enumerate(objs):
        sz = int(sizes[i + 1])
        hh = sl[0].stop - sl[0].start; ww = sl[1].stop - sl[1].start
        if not (lo <= sz <= hi): continue
        if max(hh, ww) > 2 * min(hh, ww) + 2: continue           # roundish
        if sz * 3 < hh * ww: continue                            # filled, not a ring of stroke
        cy = (sl[0].start + sl[0].stop) // 2 + y0; cx = (sl[1].start + sl[1].stop) // 2 + x0
        out.append((cx, cy, sz))
    return out, (x0, y0), sub.shape

# calibration: flood page (PDF 78), left water column; photo bbox (leaf-crop coords) -> full photo -> WDL
d78, (lx0, ly0), shp = dots_on(78)
# photo leaf rect for IMG_2187 is needed to place the bbox; read it from streams_photo.json if present
sp = json.load(open('/mnt/project-files/dresden_color_registers/data/streams_photo.json'))
col = [c for c in sp['IMG_2187_columns'] if c['x_pm'] == 170][0]['bbox']
# photo leaf rect for IMG_2187 (recomputed the same way the color task did)
from common import UP, PHOTOS
ph = load_rgb(UP + PHOTOS['IMG_2187'][0]); (px0, px1, py0, py1), _ = leaf_mask(ph)
H, W = 1350, 684; PH, PW = ph.shape[0], ph.shape[1]
bx0 = (col[0] + px0) * W // PW; bx1 = (col[2] + px0) * W // PW + 1
by0 = (col[1] + py0) * H // PH; by1 = (col[3] + py0) * H // PH + 1
inside = [d for d in d78 if bx0 <= d[0] < bx1 and by0 <= d[1] < by1]
print('calibration: flood page left column, WDL box', (bx0, by0, bx1, by1), 'dots', len(inside), '(photo count 57)')

regs = {}
for r in csv.DictReader(open(TESTS + 'registers.csv')):
    regs.setdefault(int(r['pdf_page']), []).append((r['register'], int(r['y_top']) * 1350 // 3500, int(r['y_bottom']) * 1350 // 3500))
G = load_groups()
vals = {}
for g in G:
    if g['value'] != '':
        vals.setdefault((g['pdf_page'], g['register']), set()).add(g['value'])

def cluster(ds, link=14):
    ds = sorted(ds); n = len(ds); parent = list(range(n))
    def f(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(n):
        for j in range(i + 1, n):
            dx = ds[j][0] - ds[i][0]
            if dx > link: break
            if abs(ds[j][1] - ds[i][1]) <= link and dx * dx + (ds[j][1] - ds[i][1]) ** 2 <= link * link:
                parent[f(i)] = f(j)
    cl = {}
    for i in range(n): cl.setdefault(f(i), []).append(ds[i])
    return list(cl.values())

rows = []; clusters = []
for p in range(1, 79):
    ds, _, _ = dots_on(p)
    rows.append({'pdf_page': p, 'f_key': fkey(p), 'turquoise_dots': len(ds)})
    for c in cluster(ds):
        cy = sum(d[1] for d in c) // len(c); cx = sum(d[0] for d in c) // len(c)
        reg = None
        for name, yt, yb in regs.get(p, []):
            if yt <= cy <= yb: reg = name
        clusters.append({'pdf_page': p, 'f_key': fkey(p), 'register': reg, 'dots': len(c), 'cx_wdl': cx, 'cy_wdl': cy})
w = csv.DictWriter(open(OUT + 'turquoise_dots_per_leaf.csv', 'w', newline=''), fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
w = csv.DictWriter(open(OUT + 'turquoise_dot_clusters.csv', 'w', newline=''), fieldnames=list(clusters[0].keys())); w.writeheader(); w.writerows(clusters)
print('dots per leaf (nonzero):', [(r['pdf_page'], r['turquoise_dots']) for r in rows if r['turquoise_dots']])
big = [c for c in clusters if c['dots'] >= 2]
print('clusters of 2 or more dots:', len(big), [(c['pdf_page'], c['register'], c['dots']) for c in big])

# B1: does a cluster's count equal a value written in its own register? baseline: any other register's value set
allsets = [(k, v) for k, v in vals.items()]
hit = 0; expect_num = 0; tested = 0
for c in big:
    if c['register'] is None: continue
    own = vals.get((c['pdf_page'], c['register']), set())
    tested += 1
    if c['dots'] in own: hit += 1
    others = [v for k, v in allsets if k != (c['pdf_page'], c['register'])]
    expect_num += sum(1 for v in others if c['dots'] in v) * 1000 // len(others)
print('B1: clusters tested', tested, 'own-register matches', hit, 'expected from other registers x1000', expect_num)
json.dump({'calibration_left_column_dots_wdl': len(inside), 'calibration_photo': 57,
           'B1': {'clusters_tested': tested, 'own_register_matches': hit, 'expected_matches_x1000': expect_num}},
          open(OUT + 'data/blue_lane.json', 'w'), indent=1)

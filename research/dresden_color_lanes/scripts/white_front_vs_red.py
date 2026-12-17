# Control for the vertical "moving front": does the white touching red move on its own, or does it follow
# where the red sits on the leaf? Red centroid per leaf, and the white's offset from it.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common import leaf_mask, edge_distance, channels, hue, load_rgb
from common_lanes import *
import numpy as np
wl = {int(r['pdf_page']): r for r in csv.DictReader(open(OUT + 'white_per_leaf.csv'))}
redc = {}
for p in range(1, 79):
    a = load_rgb('/tmp/wdl/p-%03d.jpg' % (p - 1))
    (x0, x1, y0, y1), m = leaf_mask(a)
    sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub)
    S = np.where(mx == 0, 0, C * 255 // np.where(mx == 0, 1, mx))
    h = hue(sub)
    red = (S >= 64) & ((h >= 340) | ((h >= 0) & (h <= 29))) & (Y < 190) & m
    yy, xx = np.nonzero(red); n = int(yy.shape[0])
    redc[p] = (int(yy.sum()) * 1000 // (n * (y1 - y0))) if n else None
def persistence(v):
    st = [v[i + 1] - v[i] for i in range(len(v) - 1) if v[i] is not None and v[i + 1] is not None]
    return sum(1 for a, b in zip(st, st[1:]) if a * b > 0), len(st) - 1
rng = Rng(5)
out = {}
for name, f in (('red_cy_pm', lambda p: redc[p]),
                ('wred_cy_pm', lambda p: int(wl[p]['wred_cy_pm']) if wl[p]['wred_cy_pm'] else None),
                ('wred_minus_red_cy_pm', lambda p: (int(wl[p]['wred_cy_pm']) - redc[p]) if (wl[p]['wred_cy_pm'] and redc[p] is not None) else None)):
    for oname, segs in (('pdf_order', [list(range(1, 79))]), ('mounted_strips', [STRIPS[k] for k in ('P1', 'P2', 'P3', 'P4')])):
        vs = [[f(p) for p in s] for s in segs]
        same = pairs = 0
        for v in vs:
            a, b = persistence(v); same += a; pairs += b
        ge = 0
        for t in range(10000):
            s2 = 0
            for v in vs:
                w = v[:]; rng.shuffle(w); s2 += persistence(w)[0]
            if s2 >= same: ge += 1
        out[name + '|' + oname] = {'same_direction_pairs': same, 'pairs': pairs, 'shuffles_at_or_above': ge, 'shuffles': 10000}
        print(name, oname, out[name + '|' + oname])
out['red_cy_by_page'] = redc
json.dump(out, open(OUT + 'data/white_front_vs_red.json', 'w'), indent=1)

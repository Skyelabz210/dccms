# Turquoise dots at photo resolution (his photos, 2534 x 5000) on the pages that carry turquoise: F74, F71, F72.
# Size-threshold sweep to find where the count is stable, then dots per turquoise region.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common import leaf_mask, channels, hue, load_rgb, UP, PHOTOS
from common_lanes import *
import numpy as np
from scipy import ndimage as ndi
out = {}
for name in ('IMG_2187', 'IMG_2190', 'IMG_2189'):
    a = load_rgb(UP + PHOTOS[name][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
    tur = m & (S >= 64) & (h >= 160) & (h < 230)
    dark = tur & (Y < 120)
    lab, n = ndi.label(dark)
    sizes = np.bincount(lab.ravel())
    objs = ndi.find_objects(lab)
    comps = []
    for i, sl in enumerate(objs):
        sz = int(sizes[i + 1]); hh = sl[0].stop - sl[0].start; ww = sl[1].stop - sl[1].start
        if sz < 40: continue
        round_ = max(hh, ww) <= 2 * min(hh, ww) + 4 and sz * 3 >= hh * ww
        comps.append({'sz': sz, 'round': round_, 'cx': (sl[1].start + sl[1].stop) // 2, 'cy': (sl[0].start + sl[0].stop) // 2})
    # regions: light+dark turquoise closed into connected areas at least 2% of leaf height
    reg, nr = ndi.label(ndi.binary_closing(tur, iterations=3))
    robj = ndi.find_objects(reg)
    regions = []
    Hh, Ww = m.shape
    for i, sl in enumerate(robj):
        hgt = sl[0].stop - sl[0].start
        if hgt * 1000 < Hh * 20: continue
        regions.append((i + 1, sl))
    sweep = {}
    for lo in (100, 150, 200, 250, 300, 400):
        sweep[lo] = sum(1 for c in comps if c['round'] and lo <= c['sz'] <= 3000)
    per_region = []
    for rid, sl in regions:
        k = [c for c in comps if c['round'] and 150 <= c['sz'] <= 3000 and reg[c['cy'], c['cx']] == rid]
        k2 = [c for c in comps if c['round'] and 250 <= c['sz'] <= 3000 and reg[c['cy'], c['cx']] == rid]
        if not k: continue
        per_region.append({'x_pm': (sl[1].start + sl[1].stop) // 2 * 1000 // Ww, 'y0_pm': sl[0].start * 1000 // Hh, 'y1_pm': sl[0].stop * 1000 // Hh,
                           'dots_150_3000': len(k), 'dots_250_3000': len(k2)})
    out[name] = {'pdf_page': PHOTOS[name][1], 'sweep_round_dots_whole_leaf': sweep, 'regions_with_dots': per_region,
                 'size_hist_round_50px_bins': {}}
    hb = {}
    for c in comps:
        if c['round'] and c['sz'] <= 3000:
            b = c['sz'] // 50 * 50; hb[b] = hb.get(b, 0) + 1
    out[name]['size_hist_round_50px_bins'] = dict(sorted(hb.items()))
    print(name, 'PDF', PHOTOS[name][1], 'sweep', sweep)
    print('   size histogram (round dark-turquoise components, 50 px bins):', dict(sorted(hb.items())))
    for r in per_region: print('   region', r)
json.dump(out, open(OUT + 'data/blue_dots_photo.json', 'w'), indent=1)

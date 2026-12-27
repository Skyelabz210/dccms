# C5: turquoise streams. Photo resolution for the three pages he sent (PDF 75, 76, 78); WDL for the codex-wide list.
import sys, json, math
sys.path.insert(0, 'scripts')
from common import *
def turq_mask(sub):
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
    return (S >= 64) & (h >= 160) & (h < 230), Y
def streams(sub, m, scale_join, min_h_pm, max_w_pm):
    tm, Y = turq_mask(sub); tm &= m
    H, W = m.shape
    # join dots vertically: dilate with a vertical structuring element
    st = np.zeros((2 * scale_join + 1, 3), dtype=bool); st[:, 1] = True
    j = ndi.binary_dilation(tm, structure=st)
    lab, n = ndi.label(j)
    out = []
    for i, sl in enumerate(ndi.find_objects(lab)):
        hgt = sl[0].stop - sl[0].start; wid = sl[1].stop - sl[1].start
        if hgt * 1000 < H * min_h_pm or wid * 1000 > W * max_w_pm or hgt < 3 * wid:
            continue
        comp = (lab[sl] == i + 1) & tm[sl]
        npx = int(comp.sum())
        if npx == 0: continue
        # dots: connected turquoise blobs inside the stream
        dl, nd = ndi.label(comp)
        cents = sorted(int(c[0]) for c in ndi.center_of_mass(comp.astype(np.int64), dl, range(1, nd + 1))) if nd else []
        # integer centroid rows (center_of_mass returns floats -> recompute exactly)
        cents = []
        for k, s2 in enumerate(ndi.find_objects(dl)):
            ys, xs = np.nonzero(dl[s2] == k + 1)
            a = len(ys)
            if a < 2: continue
            cents.append(int(ys.sum()) // a + s2[0].start)
        cents.sort()
        gaps = [cents[k + 1] - cents[k] for k in range(len(cents) - 1)]
        gaps_s = sorted(gaps)
        med_gap = gaps_s[len(gaps_s) // 2] if gaps_s else 0
        widths = [int(r.sum()) for r in comp if int(r.sum()) > 0]
        widths.sort()
        pix = sub[sl][comp]
        out.append({'x_pm': (sl[1].start + sl[1].stop) // 2 * 1000 // W, 'y0_pm': sl[0].start * 1000 // H, 'y1_pm': sl[0].stop * 1000 // H,
                    'height_pm': hgt * 1000 // H, 'width_pm': wid * 1000 // W, 'dots': len(cents), 'median_dot_gap_px': med_gap,
                    'median_dot_gap_pm_of_leaf_h': med_gap * 1000 // H, 'median_row_width_px': widths[len(widths) // 2] if widths else 0,
                    'mean_rgb': [int(v) for v in pix.sum(axis=0) // max(len(pix), 1)], 'turq_px': npx,
                    'bbox': [int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)]})
    return out
res = {'photo': {}, 'wdl': {}}
for name in ['IMG_2190', 'IMG_2189', 'IMG_2187']:
    a = load_rgb(UP + PHOTOS[name][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    s = streams(sub, m, 22, 40, 120)
    res['photo'][name] = s
    print(name, 'PDF', PHOTOS[name][1], 'streams', len(s))
    for t in s: print('   ', t)
summ = json.load(open('page_summary.json'))
for p in range(1, 79):
    a = load_rgb(wdl_path(p)); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    s = streams(sub, m, 6, 40, 120)
    if s:
        res['wdl'][p] = s
        print('WDL PDF', p, 'streams', len(s), [(t['x_pm'], t['y0_pm'], t['y1_pm'], t['width_pm'], t['dots'], t['median_dot_gap_pm_of_leaf_h'], t['mean_rgb']) for t in s])
json.dump(res, open('streams.json', 'w'), indent=1)

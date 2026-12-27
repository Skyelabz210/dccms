import sys, json
sys.path.insert(0, 'scripts')
from common import *
def tmask(sub, smin):
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
    return (S >= smin) & (h >= 170) & (h < 240) & (Y < 150)
def vstreams(sub, m, join, smin, min_h_pm, max_w_pm, min_px):
    t = tmask(sub, smin) & m
    t = ndi.binary_opening(t, iterations=1)
    H, W = m.shape
    st = np.zeros((2 * join + 1, 3), dtype=bool); st[:, 1] = True
    j = ndi.binary_dilation(t, structure=st)
    lab, n = ndi.label(j)
    out = []
    for i, sl in enumerate(ndi.find_objects(lab)):
        hgt = sl[0].stop - sl[0].start; wid = sl[1].stop - sl[1].start
        comp = (lab[sl] == i + 1) & t[sl]
        npx = int(comp.sum())
        if hgt * 1000 < H * min_h_pm or wid * 1000 > W * max_w_pm or hgt < 4 * wid or npx < min_px:
            continue
        rows = comp.any(axis=1)
        # runs of filled rows (segments) and gaps
        segs = []; gaps = []; y = 0
        while y < len(rows):
            if rows[y]:
                s = y
                while y < len(rows) and rows[y]: y += 1
                segs.append(y - s)
            else:
                s = y
                while y < len(rows) and not rows[y]: y += 1
                if segs and y < len(rows): gaps.append(y - s)
        widths = sorted(int(r.sum()) for r in comp if int(r.sum()) > 0)
        pix = sub[sl][comp]
        ss = sorted(segs); gs = sorted(gaps)
        out.append({'x_pm': (sl[1].start + sl[1].stop) // 2 * 1000 // W, 'y0_pm': sl[0].start * 1000 // H, 'y1_pm': sl[0].stop * 1000 // H,
                    'height_pm': hgt * 1000 // H, 'segments': len(segs), 'median_segment_px': ss[len(ss) // 2] if ss else 0,
                    'median_gap_px': gs[len(gs) // 2] if gs else 0, 'median_width_px': widths[len(widths) // 2] if widths else 0,
                    'width_pm_of_leaf_w': (widths[len(widths) // 2] if widths else 0) * 1000 // W,
                    'mean_rgb': [int(v) for v in pix.sum(axis=0) // max(len(pix), 1)], 'px': npx,
                    'bbox': [int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)]})
    return out
res = {}
for name in ['IMG_2190', 'IMG_2189']:
    a = load_rgb(UP + PHOTOS[name][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    s = vstreams(sub, m, 40, 40, 40, 60, 300)
    res[name] = {'rect': [x0, x1, y0, y1], 'streams': s}
    print(name, 'PDF', PHOTOS[name][1], 'leaf', x1 - x0, 'x', y1 - y0, 'streams', len(s))
    for t in s: print('   ', {k: t[k] for k in t if k != 'bbox'})
# flood page: the water columns. Measure the light-turquoise columns and the dark dots inside them.
a = load_rgb(UP + PHOTOS['IMG_2187'][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
tur = m & (S >= 64) & (h >= 160) & (h < 230)
light = tur & (Y >= 120); dark = tur & (Y < 120)
Hh, Ww = m.shape
lab, n = ndi.label(ndi.binary_closing(tur, iterations=3))
cols = []
for i, sl in enumerate(ndi.find_objects(lab)):
    hgt = sl[0].stop - sl[0].start; wid = sl[1].stop - sl[1].start
    if hgt * 1000 < Hh * 150: continue
    comp = lab[sl] == i + 1
    dk = comp & dark[sl]
    dl, nd = ndi.label(dk)
    sizes = ndi.sum(np.ones_like(dl), dl, index=np.arange(1, nd + 1)).astype(np.int64) if nd else np.zeros(0, dtype=np.int64)
    dots = int(((sizes >= 150) & (sizes <= 3000)).sum()) if nd else 0
    widths = sorted(int(r.sum()) for r in comp if int(r.sum()) > 0)
    cols.append({'x_pm': (sl[1].start + sl[1].stop) // 2 * 1000 // Ww, 'y0_pm': sl[0].start * 1000 // Hh, 'y1_pm': sl[0].stop * 1000 // Hh,
                 'median_width_px': widths[len(widths) // 2], 'width_pm_of_leaf_w': widths[len(widths) // 2] * 1000 // Ww,
                 'dark_dots_150_3000px': dots, 'light_rgb': [int(v) for v in sub[sl][comp & light[sl]].sum(axis=0) // max(int((comp & light[sl]).sum()), 1)],
                 'dark_rgb': [int(v) for v in sub[sl][dk].sum(axis=0) // max(int(dk.sum()), 1)], 'bbox': [int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)]})
res['IMG_2187_columns'] = cols
print('flood page turquoise columns >= 15% of leaf height:')
for c in cols: print('   ', {k: c[k] for k in c if k != 'bbox'})
json.dump(res, open('streams_photo.json', 'w'), indent=1)

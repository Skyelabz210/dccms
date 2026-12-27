import sys, json
sys.path.insert(0, 'scripts')
from classes import *
out = {}
# 1. flood page class distribution by fifths (photo)
a = load_rgb(UP + PHOTOS['IMG_2187'][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
cls = classify(sub); H, W = m.shape
xs = np.arange(W)[None, :] * 5 // W + np.zeros((H, 1), dtype=np.int64)
ys = np.arange(H)[:, None] * 5 // H + np.zeros((1, W), dtype=np.int64)
fl = {}
for k in [0, 1, 3, 4, 5, 6, 8]:
    mk = m & (cls == k); n = int(mk.sum())
    fl[NAMES[k]] = {'by_fifth_of_width_pct': [int((mk & (xs == i)).sum()) * 100 // max(n, 1) for i in range(5)],
                    'by_fifth_of_height_pct': [int((mk & (ys == i)).sum()) * 100 // max(n, 1) for i in range(5)],
                    'centroid_pm': [int(np.nonzero(mk)[1].sum()) // max(n, 1) * 1000 // W, int(np.nonzero(mk)[0].sum()) // max(n, 1) * 1000 // H]}
    print('flood', NAMES[k], fl[NAMES[k]])
out['flood_fifths'] = fl
# 2. black levels at stroke cores on photo pages
def cores(name):
    a = load_rgb(UP + PHOTOS[name][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    dist = edge_distance(m); band = (x1 - x0) * 6 // 100
    mk = m & (S < 64) & (Y < 100)
    dt = ndi.distance_transform_cdt(np.pad(mk, 1), metric='chessboard')[1:-1, 1:-1]
    ridge = mk & (dt == ndi.maximum_filter(dt, size=3)) & (dist > band)
    res = {}
    for lo, hi, nm in [(3, 5, '6-9px'), (5, 8, '10-15px'), (8, 400, '16px+')]:
        sel = ridge & (dt >= lo) & (dt < hi); v = np.sort(Y[sel]); n = len(v)
        res[nm] = {'n': n, 'Y_q10_q50_q90': [int(v[n * q // 10]) for q in (1, 5, 9)] if n else []}
    sel = ridge & (dt >= 3)
    res['medial_Y_hist_4unit_from_32'] = [int(v) for v in np.bincount(Y[sel] // 4, minlength=25)[8:25]]
    return res
out['black_cores'] = {}
for name in ['IMG_2187', 'IMG_2190', 'IMG_2189', 'IMG_2199', 'IMG_2200']:
    out['black_cores'][name] = cores(name)
    print('cores', name, 'PDF', PHOTOS[name][1], out['black_cores'][name])
# 3. thick black borders (WDL): black-family pixels in strokes >= 5 px wide within components spanning >= 10% of leaf width or height
tb = []
for p in range(1, 79):
    a = load_rgb(wdl_path(p)); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    dist = edge_distance(m); H, W = m.shape
    mk = m & (S < 64) & (Y < 100) & (dist > W * 3 // 100)
    dt = ndi.distance_transform_cdt(np.pad(mk, 1), metric='chessboard')[1:-1, 1:-1]
    thick = mk & ndi.binary_dilation(dt >= 3, iterations=2)
    lab, n = ndi.label(thick)
    big = 0; boxes = []
    for i, sl in enumerate(ndi.find_objects(lab)):
        hh = sl[0].stop - sl[0].start; ww = sl[1].stop - sl[1].start
        if hh * 10 >= H or ww * 10 >= W:
            c = int((lab[sl] == i + 1).sum()); big += c; boxes.append([int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop), c])
    boxes.sort(key=lambda b: -b[4])
    tb.append({'pdf_page': p, 'thick_black_long_pm': big * 1000 // int(m.sum()), 'components': len(boxes), 'boxes': boxes[:4]})
tb.sort(key=lambda r: -r['thick_black_long_pm'])
out['thick_black'] = tb
print('thick black long-form top:', [(r['pdf_page'], r['thick_black_long_pm'], r['components']) for r in tb[:15]])
# 4. PDF 64 photo profiles
a = load_rgb(UP + PHOTOS['IMG_2201'][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
R, G, B, Y, C, mx, mn = channels(sub); H, W = m.shape
red = np.clip(R - (G + B) // 2, 0, 255)
dist = edge_distance(m); inner = m & (dist > W * 6 // 100)
prof = {}
for nm, v in [('red_residue', red), ('luminance', Y)]:
    rows10 = []
    for i in range(10):
        sel = inner & ((np.arange(H)[:, None] * 10 // H) == i)
        rows10.append(int(v[sel].sum()) // max(int(sel.sum()), 1))
    cols5 = []
    for i in range(5):
        sel = inner & ((np.arange(W)[None, :] * 5 // W) == i)
        cols5.append(int(v[sel].sum()) // max(int(sel.sum()), 1))
    prof[nm] = {'by_tenth_top_to_bottom': rows10, 'by_fifth_left_to_right': cols5}
bright = inner & (C * 255 // np.maximum(mx, 1) < 48) & (Y >= 214)
prof['bright_white_pm_by_tenth'] = [int((bright & ((np.arange(H)[:, None] * 10 // H) == i)).sum()) * 1000 // max(int((inner & ((np.arange(H)[:, None] * 10 // H) == i)).sum()), 1) for i in range(10)]
dark = inner & (Y < 90)
prof['dark_particles_pm_by_tenth'] = [int((dark & ((np.arange(H)[:, None] * 10 // H) == i)).sum()) * 10000 // max(int((inner & ((np.arange(H)[:, None] * 10 // H) == i)).sum()), 1) for i in range(10)]
out['pdf64'] = prof
print('PDF 64 profiles', prof)
# fixed-parameter enhancement of red residue on PDF 64 (stretch red residue 0..40 -> 0..255)
enh = np.clip(red * 255 // 40, 0, 255).astype(np.uint8)
Image.fromarray(enh).resize((W // 4, H // 4)).save('views/p64_red_residue.png')
json.dump(out, open('extra.json', 'w'), indent=1)

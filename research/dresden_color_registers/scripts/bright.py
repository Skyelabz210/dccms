# Bright-white zones: neutral pixels brighter than the page's own ground level G by >= 24 (integer).
# G = mode of neutral luminance (4-unit bins, smoothed) on the leaf. Zones = 15x15 windows >= 50% bright.
import sys, json, csv
sys.path.insert(0, 'scripts')
from common import *
summ = json.load(open('page_summary.json'))
out = {}
rows = []
for p in range(1, 79):
    a = load_rgb(wdl_path(p))
    x0, x1, y0, y1 = summ[str(p)]['rect']
    (_, m) = leaf_mask(a)[0], leaf_mask(a)[1]
    sub = a[y0:y1, x0:x1]
    H, W = m.shape; N = int(m.sum())
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    neu = m & (S < 64)
    yh = np.convolve(np.bincount(Y[neu] // 4, minlength=64), np.ones(3, dtype=np.int64), mode='same')
    Gl = int(np.argmax(yh[25:])) * 4 + 100 + 2   # ground mode searched above Y=100
    bright = m & (S < 48) & (Y >= Gl + 24)
    win = 15
    cnt = ndi.convolve(bright.astype(np.int64), np.ones((win, win), dtype=np.int64), mode='constant', cval=0)
    zone = m & (cnt * 2 >= win * win)
    zone = ndi.binary_dilation(zone, iterations=7) & bright | zone
    dist = edge_distance(m)
    b6 = W * 6 // 100
    nb = int(bright.sum()); nz = int(zone.sum())
    lab, n = ndi.label(zone)
    comps = []
    gy = ndi.sobel(Y, axis=0); gx = ndi.sobel(Y, axis=1)
    for i, sl in enumerate(ndi.find_objects(lab)):
        if sl is None: continue
        zm = lab[sl] == (i + 1)
        area = int(zm.sum())
        if area < 150: continue
        ys, xs = np.nonzero(zm); ys = ys + sl[0].start; xs = xs + sl[1].start
        cy = int(ys.sum()) // area; cx = int(xs.sum()) // area
        mu20 = int(((xs - cx) ** 2).sum()) // area; mu02 = int(((ys - cy) ** 2).sum()) // area; mu11 = int(((xs - cx) * (ys - cy)).sum()) // area
        if mu02 > 2 * mu20: shape = 'vertical'
        elif mu20 > 2 * mu02: shape = 'horizontal'
        elif abs(mu11) * 2 > max(mu20, mu02): shape = 'oblique ' + ('down-right' if mu11 > 0 else 'down-left')
        else: shape = 'compact'
        sxx = int((gx[ys, xs] ** 2).sum()); syy = int((gy[ys, xs] ** 2).sum())
        streak = 'vertical streaks' if sxx > 2 * syy else ('horizontal streaks' if syy > 2 * sxx else 'no dominant streak')
        t3 = (sl[0].stop - sl[0].start) // 3
        top = ys < sl[0].start + t3; bot = ys >= sl[0].stop - t3
        # bright-pixel density in top vs bottom third of the zone's bounding box (per-mille)
        bb = bright[sl]
        hh = bb.shape[0]; t = hh // 3
        dtop = int(bb[:t].sum()) * 1000 // max(bb[:t].size, 1); dbot = int(bb[hh - t:].sum()) * 1000 // max(bb[hh - t:].size, 1)
        trend = 'denser toward bottom' if dbot - dtop >= 100 else ('denser toward top' if dtop - dbot >= 100 else 'even')
        e6 = int((dist[ys, xs] <= b6).sum()) * 100 // area
        comps.append({'area': area, 'area_pm': area * 1000 // N, 'cx_pm': cx * 1000 // W, 'cy_pm': cy * 1000 // H,
                      'bbox': [int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)], 'edge6_pct': e6,
                      'touches_edge': bool(int((dist[ys, xs] <= 3).sum()) > 0), 'shape': shape, 'texture': streak,
                      'bright_density_top_bottom_pm': [dtop, dbot], 'trend': trend, 'meanY': int(Y[ys, xs].sum()) // area})
    comps.sort(key=lambda c: -c['area'])
    out[p] = {'ground_Y': Gl, 'zones': comps}
    inter = sum(c['area'] for c in comps if c['edge6_pct'] < 50)
    row = {'pdf_page': p, 'ground_Y': Gl, 'bright_pm': nb * 1000 // N, 'bright_edge6_pct': int((bright & (dist <= b6)).sum()) * 100 // max(nb, 1),
           'bright_zone_pm': nz * 1000 // N, 'bright_zone_edge6_pct': int((zone & (dist <= b6)).sum()) * 100 // max(nz, 1),
           'bright_zones': len(comps), 'bright_zone_interior_pm': inter * 1000 // N,
           'bright_zone_largest_pm': comps[0]['area_pm'] if comps else 0,
           'horizontal_zones': sum(1 for c in comps if c['shape'] == 'horizontal'), 'vertical_zones': sum(1 for c in comps if c['shape'] == 'vertical'),
           'oblique_zones': sum(1 for c in comps if c['shape'].startswith('oblique')), 'compact_zones': sum(1 for c in comps if c['shape'] == 'compact'),
           'zones_denser_bottom': sum(1 for c in comps if c['trend'] == 'denser toward bottom'), 'zones_denser_top': sum(1 for c in comps if c['trend'] == 'denser toward top')}
    rows.append(row)
    np.save('cls/bright_%02d.npy' % p, zone)
    print(row, flush=True)
json.dump(out, open('bright_zones.json', 'w'))
with open('bright_per_page.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow(r) for r in rows]

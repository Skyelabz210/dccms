# Main per-page pass over all 78 WDL pages. Integer only (A1).
import sys, json, math, csv
sys.path.insert(0, 'scripts')
from classes import *
key = json.load(open('flood_key.json'))['wdl78']
KEYN = ['maroon', 'orange_core', 'turq_light', 'turq_dark', 'black_deep', 'black_second', 'gray_mid', 'white_pale']
LABEL = {'maroon': 'maroon', 'orange_core': 'orange', 'turq_light': 'turquoise_light', 'turq_dark': 'turquoise_dark',
         'black_deep': 'black_fill', 'black_second': 'black_line', 'gray_mid': 'gray_mid', 'white_pale': 'white_pale'}
CENT = np.array([key[k]['rgb'] for k in KEYN], dtype=np.int64)
R2 = np.array([key[k]['r2_p90'] for k in KEYN], dtype=np.int64)
def fpage(p):
    if p <= 28: return 'F%d' % p
    if p in (29, 30, 31, 64): return 'unnumbered'
    if p <= 63: return 'F%d' % (p - 3)
    return 'F%d' % (p - 4)
def key_assign(sub):
    flat = sub.reshape(-1, 3)
    best = np.full(flat.shape[0], -1, dtype=np.int64)
    bestd = np.full(flat.shape[0], 1 << 40, dtype=np.int64)
    for k in range(len(KEYN)):
        d = ((flat - CENT[k][None, :]) ** 2).sum(axis=1)
        ok = (d <= R2[k]) & (d < bestd)
        best[ok] = k; bestd[ok] = np.minimum(bestd[ok], d[ok])
    return best.reshape(sub.shape[:2]), bestd.reshape(sub.shape[:2])
def red_rules(sub, m):
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
    red = m & (S >= 64) & (Y < 150) & ((h >= 345) | (h < 25))
    H, W = Y.shape
    c0, c1 = W // 10, W - W // 10
    frac = red[:, c0:c1].sum(axis=1) * 100 // (c1 - c0)
    fr = np.convolve(frac, np.ones(3, dtype=np.int64), mode='same') // 3
    rows = fr >= 45
    runs = []; y = 0
    while y < H:
        if rows[y]:
            s = y
            while y < H and rows[y]: y += 1
            runs.append((s, y))
        y += 1
    # keep rules not within the top/bottom 4% (frame) and merge runs closer than 1% of height
    out = []
    for s, e in runs:
        cy = (s + e) // 2
        if cy < H * 4 // 100 or cy > H * 96 // 100: continue
        if out and cy - out[-1] < H // 100: continue
        out.append(cy)
    return out
def thickness_split(mk):
    dt = ndi.distance_transform_cdt(np.pad(mk, 1), metric='chessboard')[1:-1, 1:-1]
    thick = mk & ndi.binary_dilation(dt >= 3, iterations=2)
    med = mk & ndi.binary_dilation(dt >= 2, iterations=1) & ~thick
    return thick, med
def pale_zones(sub, m, dist, W, H):
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    pigment = m & ((S >= 64) | (Y < 100))
    win = 15
    cnt = ndi.convolve(pigment.astype(np.int64), np.ones((win, win), dtype=np.int64), mode='constant', cval=1)
    zone = m & ~pigment & (cnt * 100 <= win * win * 2)
    lab, n = ndi.label(zone)
    comps = []
    if n:
        objs = ndi.find_objects(lab)
        gy = ndi.sobel(Y, axis=0); gx = ndi.sobel(Y, axis=1)
        for i, sl in enumerate(objs):
            if sl is None: continue
            zm = lab[sl] == (i + 1)
            area = int(zm.sum())
            if area < 400: continue
            ys, xs = np.nonzero(zm)
            ys = ys + sl[0].start; xs = xs + sl[1].start
            cy = int(ys.sum()) // area; cx = int(xs.sum()) // area
            mu20 = int(((xs - cx) ** 2).sum()) // area
            mu02 = int(((ys - cy) ** 2).sum()) // area
            mu11 = int(((xs - cx) * (ys - cy)).sum()) // area
            if mu02 > 2 * mu20: elong = 'vertical'
            elif mu20 > 2 * mu02: elong = 'horizontal'
            else: elong = 'compact'
            if elong == 'compact' and abs(mu11) * 2 > max(mu20, mu02): elong = 'oblique ' + ('down-right' if mu11 > 0 else 'down-left')
            Yz = Y[ys, xs]
            meanY = int(Yz.sum()) // area
            sxx = int((gx[ys, xs] ** 2).sum()); syy = int((gy[ys, xs] ** 2).sum())
            if sxx > 2 * syy: streak = 'vertical streaks'
            elif syy > 2 * sxx: streak = 'horizontal streaks'
            else: streak = 'no dominant streak'
            y0z, y1z = sl[0].start, sl[0].stop
            t3 = (y1z - y0z) // 3
            top = ys < y0z + t3; bot = ys >= y1z - t3
            yt = int(Yz[top].sum()) // max(int(top.sum()), 1); yb = int(Yz[bot].sum()) // max(int(bot.sum()), 1)
            if yb - yt >= 6: trend = 'brighter toward bottom'
            elif yt - yb >= 6: trend = 'brighter toward top'
            else: trend = 'even'
            dz = dist[ys, xs]
            band6 = W * 6 // 100
            comps.append({'area': area, 'area_per_mille': area * 1000 // int(m.sum()), 'cx_pm': cx * 1000 // W, 'cy_pm': cy * 1000 // H,
                          'bbox': [int(sl[1].start), int(sl[0].start), int(sl[1].stop), int(sl[0].stop)],
                          'edge6_share_pct': int((dz <= band6).sum()) * 100 // area, 'touches_edge': bool(int((dz <= 3).sum()) > 0),
                          'meanY': meanY, 'kind': 'white' if meanY >= 164 else 'gray', 'shape': elong, 'texture': streak,
                          'top_third_Y': yt, 'bottom_third_Y': yb, 'trend': trend})
    return zone, comps
rows = []
allzones = {}
summary = {}
for p in range(1, 79):
    a = load_rgb(wdl_path(p))
    (x0, x1, y0, y1), m = leaf_mask(a)
    sub = a[y0:y1, x0:x1]
    H, W = m.shape
    N = int(m.sum())
    dist = edge_distance(m)
    b3, b6, b10 = W * 3 // 100, W * 6 // 100, W * 10 // 100
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
    ka, kd = key_assign(sub)
    ka[~m] = -2
    rules = red_rules(sub, m)
    bounds = [0] + rules + [H]
    regs = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1) if bounds[i + 1] - bounds[i] >= H * 8 // 100]
    row = {'pdf_page': p, 'forstemann': fpage(p), 'leaf_px': N, 'leaf_w': W, 'leaf_h': H, 'red_rules': len(rules), 'registers': len(regs)}
    pinfo = {}
    rowidx = np.arange(H)[:, None] + np.zeros((1, W), dtype=np.int64)
    for k, kn in enumerate(KEYN):
        mk = ka == k
        n = int(mk.sum())
        L = LABEL[kn]
        row[L + '_pm'] = n * 1000 // N
        row[L + '_edge6_pct'] = int((mk & (dist <= b6)).sum()) * 100 // max(n, 1)
        thick, med = thickness_split(mk)
        row[L + '_thick_pct'] = int(thick.sum()) * 100 // max(n, 1)
        row[L + '_line_pct'] = (n - int(thick.sum()) - int(med.sum())) * 100 // max(n, 1)
        # register in which the class is most concentrated (share of class pixels)
        rc = [int((mk & (rowidx >= s) & (rowidx < e)).sum()) for s, e in regs]
        row[L + '_by_register'] = '/'.join(str(v * 100 // max(n, 1)) for v in rc)
        row[L + '_mean_rgb'] = ' '.join(str(int(v)) for v in (sub[mk].sum(axis=0) // max(n, 1)))
        # densest 31x31 window centre for crops
        if n:
            dens = ndi.convolve(mk.astype(np.int64), np.ones((31, 31), dtype=np.int64), mode='constant')
            j = int(np.argmax(dens)); pinfo[L] = [j % W, j // W, int(dens.reshape(-1)[j])]
    # off-key pigment pixels: chromatic or dark but outside every key radius
    off = m & (ka == -1)
    offp = off & ((S >= 64) | (Y < 100))
    row['offkey_pigment_pm'] = int(offp.sum()) * 1000 // N
    fam = {'red_family': (h >= 345) | (h < 25), 'ochre_family': (h >= 25) & (h < 70), 'turquoise_family': (h >= 160) & (h < 230)}
    for fn, fm in fam.items():
        sel = offp & (S >= 64) & fm
        row['offkey_' + fn + '_pm'] = int(sel.sum()) * 1000 // N
        row['offkey_' + fn + '_mean_rgb'] = ' '.join(str(int(v)) for v in (sub[sel].sum(axis=0) // max(int(sel.sum()), 1)))
    row['offkey_dark_neutral_pm'] = int((offp & (S < 64)).sum()) * 1000 // N
    # pigment pixels (chromatic or dark) matched to a non-neutral key class
    pig = m & ((S >= 64) | (Y < 100))
    matched = pig & (ka >= 0) & (ka <= 5)
    row['pigment_pm'] = int(pig.sum()) * 1000 // N
    row['pigment_matched_to_flood_key_pct'] = int(matched.sum()) * 100 // max(int(pig.sum()), 1)
    # pale measures
    white = m & (S < 64) & (Y >= 164)
    gray = m & (S < 64) & (Y >= 100) & (Y < 164)
    for nm, mk in [('white', white), ('gray', gray)]:
        n = int(mk.sum())
        row[nm + '_pm'] = n * 1000 // N
        for bn, bw in [('edge3', b3), ('edge6', b6), ('edge10', b10)]:
            row[nm + '_' + bn + '_pct'] = int((mk & (dist <= bw)).sum()) * 100 // max(n, 1)
    row['edge6_area_pct'] = int((m & (dist <= b6)).sum()) * 100 // N
    zone, comps = pale_zones(sub, m, dist, W, H)
    zn = int(zone.sum())
    row['pale_zone_pm'] = zn * 1000 // N
    row['pale_zone_edge6_pct'] = int((zone & (dist <= b6)).sum()) * 100 // max(zn, 1)
    row['pale_zone_count'] = len(comps)
    row['pale_zone_interior_white_pm'] = sum(c['area'] for c in comps if c['kind'] == 'white' and c['edge6_share_pct'] < 50) * 1000 // N
    row['pale_zone_interior_gray_pm'] = sum(c['area'] for c in comps if c['kind'] == 'gray' and c['edge6_share_pct'] < 50) * 1000 // N
    row['pale_zone_edge_white_pm'] = sum(c['area'] for c in comps if c['kind'] == 'white' and c['edge6_share_pct'] >= 50) * 1000 // N
    row['pale_zone_edge_gray_pm'] = sum(c['area'] for c in comps if c['kind'] == 'gray' and c['edge6_share_pct'] >= 50) * 1000 // N
    rows.append(row)
    allzones[p] = comps
    summary[p] = {'rect': [x0, x1, y0, y1], 'rules': rules, 'regs': regs, 'densest': pinfo}
    np.save('cls/ka_%02d.npy' % p, ka.astype(np.int8))
    np.save('cls/zone_%02d.npy' % p, zone)
    print(p, row['forstemann'], 'regs', len(regs), 'pig matched %', row['pigment_matched_to_flood_key_pct'], 'pale zones', len(comps), 'pale pm', row['pale_zone_pm'], 'edge6%', row['pale_zone_edge6_pct'], flush=True)
keys = list(rows[0].keys())
for r in rows:
    for k in r:
        if k not in keys: keys.append(k)
with open('per_page.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); [w.writerow(r) for r in rows]
json.dump(allzones, open('pale_zones.json', 'w'))
json.dump(summary, open('page_summary.json', 'w'))

# C6: codex-wide palette. Pool leaf pixels from all 78 WDL pages (every 3rd pixel), find hue x Y peaks
# among chromatic pixels and Y peaks among neutral pixels. Integer only.
import sys, json
sys.path.insert(0, 'scripts')
from common import *
H2 = np.zeros((72, 32), dtype=np.int64)
YN = np.zeros(64, dtype=np.int64)
SH = np.zeros(16, dtype=np.int64)
tot = 0; nchrom = 0; nneu = 0
rects = {}
for p in range(1, 79):
    a = load_rgb(wdl_path(p))
    r, m = leaf_mask(a)
    rects[p] = [int(v) for v in r]
    sub = a[r[2]:r[3], r[0]:r[1]]
    R, G, B, Y, C, mx, mn = channels(sub)
    S = C * 255 // np.maximum(mx, 1)
    h = hue(sub)
    sel = m.copy(); sel[:, 1::3] = False; sel[:, 2::3] = False
    tot += int(sel.sum())
    SH += np.bincount(S[sel] // 16, minlength=16)
    ch = sel & (S >= 64)
    nchrom += int(ch.sum())
    np.add.at(H2, (h[ch] // 5, Y[ch] // 8), 1)
    ne = sel & (S < 64)
    nneu += int(ne.sum())
    YN += np.bincount(Y[ne] // 4, minlength=64)
json.dump(rects, open('leaf_rects.json', 'w'))
print('pooled pixels', tot, 'chromatic', nchrom, 'neutral', nneu)
print('S histogram /16:', [int(v) for v in SH])
Hp = np.concatenate([H2[-2:], H2, H2[:2]], axis=0)
Hs = ndi.convolve(Hp, np.ones((3, 3), dtype=np.int64), mode='constant')[2:-2]
mxf = ndi.maximum_filter(np.concatenate([Hs[-1:], Hs, Hs[:1]], axis=0), size=3, mode='constant')[1:-1]
for thr in [50, 100, 500]:
    pk = np.argwhere((Hs == mxf) & (Hs * 100000 >= nchrom * 9 * thr // 10))
    vals = np.array([int(Hs[tuple(p)]) for p in pk], dtype=np.int64)
    pk = pk[np.argsort(-vals, kind='stable')]
    print('chromatic hue x Y peaks with density >= %d/10000 of chromatic px: %d' % (thr, len(pk)))
    for p in pk:
        print('    hue %3d-%3d  Y %3d-%3d  density %d' % (p[0] * 5, p[0] * 5 + 4, p[1] * 8, p[1] * 8 + 7, int(Hs[tuple(p)])))
ys = np.convolve(YN, np.ones(3, dtype=np.int64), mode='same')
pk = [i for i in range(1, 63) if ys[i] >= ys[i - 1] and ys[i] > ys[i + 1]]
print('neutral Y peaks (4-unit bins, all local maxima):', [(i * 4, int(ys[i])) for i in pk])
print('neutral Y hist:', [int(v) for v in YN])
# hue marginal for chromatic
hm = H2.sum(axis=1)
print('chromatic hue marginal (5-deg bins):', [int(v) for v in hm])
json.dump({'H2': H2.tolist(), 'YN': YN.tolist()}, open('c6_hist.json', 'w'))

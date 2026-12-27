# C6 per page: find peaks per page in (a) neutral luminance and (b) chromatic hue, then for each hue peak its
# luminance peaks. Aggregate peak positions across pages: a class the pixels support = a peak position that
# recurs across pages. Integer only.
import sys, json
sys.path.insert(0, 'scripts')
from common import *
rects = json.load(open('leaf_rects.json'))
def smooth1(v, w):
    return np.convolve(v, np.ones(w, dtype=np.int64), mode='same')
def local_max(v, min_val):
    n = len(v)
    out = []
    for i in range(n):
        l = v[i - 1] if i > 0 else -1
        r = v[i + 1] if i < n - 1 else -1
        if v[i] >= l and v[i] > r and v[i] >= min_val:
            out.append(i)
    return out
def circ_local_max(v, min_val):
    n = len(v)
    return [i for i in range(n) if v[i] >= v[(i - 1) % n] and v[i] > v[(i + 1) % n] and v[i] >= min_val]
res = {}
for p in range(1, 79):
    a = load_rgb(wdl_path(p))
    r, m = leaf_mask(a)
    sub = a[r[2]:r[3], r[0]:r[1]]
    R, G, B, Y, C, mx, mn = channels(sub)
    S = C * 255 // np.maximum(mx, 1)
    h = hue(sub)
    ne = m & (S < 64)
    yn = smooth1(np.bincount(Y[ne] // 4, minlength=64), 3)
    npk = [i * 4 + 2 for i in local_max(yn, int(ne.sum()) * 3 * 2 // 1000)]
    ch = m & (S >= 64)
    nch = int(ch.sum())
    hh = np.bincount(h[ch] // 5, minlength=72)
    hs = np.array([int(hh[(i - 1) % 72] + hh[i] + hh[(i + 1) % 72]) for i in range(72)], dtype=np.int64)
    hpk = circ_local_max(hs, nch * 3 * 10 // 1000)
    chpk = []
    for hp in hpk:
        hsel = ch & (((h // 5) - hp) % 72 <= 2) | (ch & (((hp - (h // 5)) % 72) <= 2))
        yl = smooth1(np.bincount(Y[hsel] // 8, minlength=32), 3)
        for yp in local_max(yl, int(hsel.sum()) * 3 * 5 // 100):
            chpk.append([hp * 5 + 2, yp * 8 + 4, int(yl[yp])])
    res[p] = {'neutral_Y_peaks': npk, 'chrom_peaks': chpk, 'n_leaf': int(m.sum()), 'n_chrom': nch}
    print(p, 'neutral Y peaks', npk, '| chromatic (hue, Y) peaks', [(c[0], c[1]) for c in chpk])
json.dump(res, open('c6_perpage.json', 'w'))

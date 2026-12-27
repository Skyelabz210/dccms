# Ghost-mark test, integer only. Dark ink D (neutral, Y<100); faint marks F (neutral, 110<=Y<=165, not within 3 px of D).
# (a) same-page: correlation of F with D shifted by (dx,dy) -> does a faint copy sit at a fixed offset from the ink?
# (b) facing page: correlation of F on page A with the left-right mirror of D on page B.
import sys, json
sys.path.insert(0, 'scripts')
from common import *
def masks(name):
    a = load_rgb(UP + PHOTOS[name][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    dist = edge_distance(m); inner = m & (dist > (x1 - x0) * 6 // 100)
    D = inner & (S < 64) & (Y < 100)
    near = ndi.binary_dilation(D, iterations=3)
    F = inner & (S < 64) & (Y >= 110) & (Y <= 165) & ~near
    return D, F, inner
def block(mk, k):
    H, W = mk.shape; H2, W2 = H // k, W // k
    return mk[:H2 * k, :W2 * k].reshape(H2, k, W2, k).sum(axis=(1, 3)).astype(np.int64)
def corr(Fb, Db, rng):
    H, W = Fb.shape; Db = Db[:H, :W] if Db.shape[0] >= H and Db.shape[1] >= W else np.pad(Db, ((0, max(0, H - Db.shape[0])), (0, max(0, W - Db.shape[1]))))[:H, :W]
    out = {}
    for dy in range(-rng, rng + 1):
        for dx in range(-rng, rng + 1):
            ys0, ys1 = max(0, dy), min(H, H + dy); xs0, xs1 = max(0, dx), min(W, W + dx)
            a = Fb[ys0:ys1, xs0:xs1]; b = Db[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
            out[(dx, dy)] = int((a * b).sum())
    return out
def summarize(c, exclude0=False):
    items = sorted(c.items(), key=lambda kv: -kv[1])
    vals = sorted(c.values()); med = vals[len(vals) // 2]
    top = [(k, v) for k, v in items if not (exclude0 and abs(k[0]) <= 1 and abs(k[1]) <= 1)][:5]
    return {'top_offsets_(dx,dy)_score': [[list(k), v] for k, v in top], 'median_score': med, 'peak_per_mille_of_median': top[0][1] * 1000 // max(med, 1)}
res = {}
M = {n: masks(n) for n in ['IMG_2190', 'IMG_2189', 'IMG_2199', 'IMG_2200']}
for n, (D, F, inner) in M.items():
    Db, Fb = block(D, 4), block(F, 4)
    c = corr(Fb, Db, 25)
    res['same_page_' + n] = summarize(c, exclude0=True)
    print('same page', n, 'PDF', PHOTOS[n][1], res['same_page_' + n], flush=True)
for A, B in [('IMG_2190', 'IMG_2189'), ('IMG_2189', 'IMG_2190'), ('IMG_2200', 'IMG_2199'), ('IMG_2199', 'IMG_2200')]:
    Fa = block(M[A][1], 16); Dm = block(M[B][0][:, ::-1], 16); Dn = block(M[B][0], 16)
    cm = corr(Fa, Dm, 40); cn = corr(Fa, Dn, 40)
    res['mirror_%s_faint_vs_%s_ink' % (A, B)] = summarize(cm)
    res['unmirrored_%s_faint_vs_%s_ink' % (A, B)] = summarize(cn)
    print('faint on', A, 'vs mirrored ink of', B, res['mirror_%s_faint_vs_%s_ink' % (A, B)], '| unmirrored control', res['unmirrored_%s_faint_vs_%s_ink' % (A, B)]['peak_per_mille_of_median'], flush=True)
json.dump(res, open('echo.json', 'w'), indent=1)

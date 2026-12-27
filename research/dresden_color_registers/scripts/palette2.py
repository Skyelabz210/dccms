# Integer opponent space: L = Y (0..255), A = R - G (-255..255), Bq = (R+G)//2 - B (-255..255).
# Histogram at 6-unit bins, integer 3x3x3 box smoothing, local maxima, saddle merge.
import sys
sys.path.insert(0, 'scripts')
from common import *
BIN = 6
OFF = 258
def opp(pix):
    R, G, B = pix[:, 0], pix[:, 1], pix[:, 2]
    L = (299 * R + 587 * G + 114 * B) // 1000
    A = R - G
    Bq = (R + G) // 2 - B
    return np.stack([L, A, Bq], axis=1)
NBL = 256 // BIN + 1
NBA = (2 * OFF) // BIN + 1
def binidx(o):
    return np.stack([o[:, 0] // BIN, (o[:, 1] + OFF) // BIN, (o[:, 2] + OFF) // BIN], axis=1)
def hist(o):
    q = binidx(o)
    idx = (q[:, 0] * NBA + q[:, 1]) * NBA + q[:, 2]
    return np.bincount(idx, minlength=NBL * NBA * NBA).astype(np.int64).reshape(NBL, NBA, NBA)
def smooth(h, s=3):
    return ndi.convolve(h, np.ones((s, s, s), dtype=np.int64), mode='constant', cval=0)
def peaks(hs, min_mass):
    mxf = ndi.maximum_filter(hs, size=3, mode='constant', cval=0)
    pk = np.argwhere((hs == mxf) & (hs >= min_mass))
    vals = np.array([int(hs[tuple(p)]) for p in pk], dtype=np.int64)
    pk = pk[np.argsort(-vals, kind='stable')]
    keep = []
    for p in pk:
        if all(int(np.abs(p - q).max()) > 1 for q in keep):
            keep.append(p)
    return keep
def valley_depth_pct(hs, p, q):
    lo = min(int(hs[tuple(p)]), int(hs[tuple(q)]))
    steps = 48
    mn = lo
    for t in range(1, steps):
        r = tuple((p * (steps - t) + q * t) // steps)
        mn = min(mn, int(hs[r]))
    return (mn * 100) // max(lo, 1)
def merge(hs, pk, valley_pct):
    classes = []
    for p in pk:
        best = None
        for ci, c in enumerate(classes):
            if valley_depth_pct(hs, c[0], p) >= valley_pct:
                best = ci; break
        if best is None:
            classes.append([p])
        else:
            classes[best].append(p)
    return classes
def centre_opp(p):
    return [int(p[0]) * BIN + BIN // 2, int(p[1]) * BIN - OFF + BIN // 2, int(p[2]) * BIN - OFF + BIN // 2]
def opp_to_rgb(c):
    # invert L,A,Bq to approximate RGB (integer): solve R-G=A, (R+G)/2-B=Bq, 299R+587G+114B=1000L
    L, A, Bq = c
    # G = (1000L - 299A - 114*((R+G)//2 - Bq)...) solve exactly with integers via rationals:
    # R = G + A; B = (2G + A)/2 - Bq -> 1000L = 299(G+A) + 587G + 114((2G+A)/2 - Bq)
    # = 1000G + 299A + 57A - 114Bq  -> G = (1000L - 356A + 114Bq)/1000
    G = (1000 * L - 356 * A + 114 * Bq) // 1000
    R = G + A
    B = (2 * G + A) // 2 - Bq
    return [max(0, min(255, R)), max(0, min(255, G)), max(0, min(255, B))]

def residual_peaks(o, radius, min_pct_per_100k, max_iter=40):
    """Peel peaks: take the densest smoothed bin, record it, remove all pixels within `radius`
    (integer Euclidean in L,A,Bq), repeat until the densest remaining bin holds fewer than
    min_pct_per_100k/100000 of the original pixels. Returns list of (centre_opp, removed_count)."""
    N = o.shape[0]
    alive = np.ones(N, dtype=bool)
    out = []
    r2 = radius * radius
    for _ in range(max_iter):
        sub = o[alive]
        if sub.shape[0] == 0:
            break
        hs = smooth(hist(sub))
        p = np.unravel_index(int(np.argmax(hs)), hs.shape)
        if int(hs[p]) * 100000 < N * min_pct_per_100k * 27:
            break
        c = np.array(centre_opp(p), dtype=np.int64)
        d2 = ((o - c[None, :]) ** 2).sum(axis=1)
        take = alive & (d2 <= r2)
        # refine centre to the integer mean of the taken pixels
        cnt = int(take.sum())
        if cnt == 0:
            break
        c2 = o[take].sum(axis=0) // cnt
        out.append(([int(v) for v in c2], cnt))
        alive &= ~take
    return out, int(alive.sum())

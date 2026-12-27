# C1 / C6: integer density-peak palette. Histogram RGB at 8-unit bins, smooth with an integer 5x5x5 box,
# find local maxima, then merge peaks whose connecting line has no valley deeper than VALLEY_PCT of the lower peak.
import sys, json
sys.path.insert(0, 'scripts')
from common import *

BIN = 8
NB = 256 // BIN

def hist3(pix):
    q = pix // BIN
    idx = (q[:, 0] * NB + q[:, 1]) * NB + q[:, 2]
    h = np.bincount(idx, minlength=NB ** 3).astype(np.int64).reshape(NB, NB, NB)
    return h

def smooth(h):
    k = np.ones((5, 5, 5), dtype=np.int64)
    return ndi.convolve(h, k, mode='constant', cval=0)

def peaks(hs, min_mass):
    mxf = ndi.maximum_filter(hs, size=3, mode='constant', cval=0)
    pk = np.argwhere((hs == mxf) & (hs >= min_mass))
    vals = [int(hs[tuple(p)]) for p in pk]
    order = np.argsort(-np.array(vals, dtype=np.int64), kind='stable')
    pk = pk[order]
    # suppress plateau duplicates: keep first of any group within 2 bins
    keep = []
    for p in pk:
        if all(int(np.abs(p - q).max()) > 2 for q in keep):
            keep.append(p)
    return keep

def valley_ok(hs, p, q, valley_pct):
    # True if the line p->q dips below valley_pct% of min(peak p, peak q)
    lo = min(int(hs[tuple(p)]), int(hs[tuple(q)]))
    steps = 32
    mn = None
    for t in range(1, steps):
        r = tuple((p * (steps - t) + q * t) // steps)
        v = int(hs[r])
        mn = v if mn is None else min(mn, v)
    return mn * 100 < lo * valley_pct

def merge(hs, pk, valley_pct):
    # greedy: process peaks from highest; a peak joins an existing class if no valley separates it
    classes = []
    for p in pk:
        joined = False
        for c in classes:
            if not valley_ok(hs, c[0], p, valley_pct):
                c.append(p); joined = True; break
        if not joined:
            classes.append([p])
    return classes

def centre(p):
    return [int(v) * BIN + BIN // 2 for v in p]

def assign(pix, cents):
    C = np.array(cents, dtype=np.int64)
    d = ((pix[:, None, :] - C[None, :, :]) ** 2).sum(axis=2)
    return np.argmin(d, axis=1), np.min(d, axis=1)

def class_means(pix, lab, n):
    out = []
    for k in range(n):
        s = pix[lab == k]
        cnt = int(s.shape[0])
        if cnt == 0:
            out.append(([0, 0, 0], 0)); continue
        out.append(([int(v) for v in (s.sum(axis=0) // cnt)], cnt))
    return out

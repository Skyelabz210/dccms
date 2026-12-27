import sys
sys.path.insert(0, 'scripts')
from classes import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
sub = a[y0:y1, x0:x1]
R, G, B, Y, C, mx, mn = channels(sub)
S = C * 255 // np.maximum(mx, 1)
H, W = Y.shape
dist = edge_distance(m)
band = (x1 - x0) * 6 // 100
# black family: neutral (S<64) and Y<100
mk = m & (S < 64) & (Y < 100)
dt = ndi.distance_transform_cdt(np.pad(mk, 1), metric='chessboard')[1:-1, 1:-1]
mxf = ndi.maximum_filter(dt, size=3)
ridge = mk & (dt == mxf) & (dist > band)   # medial pixels (local maxima of the distance)
rows = np.arange(H)[:, None] * 10 // H + np.zeros((1, W), dtype=np.int64)
def q(v):
    v = np.sort(v); n = len(v)
    return [int(v[n * k // 10]) for k in (1, 5, 9)] if n else []
for lo, hi, name in [(3, 5, 'strokes 6-9 px wide'), (5, 8, 'strokes 10-15 px wide'), (8, 200, 'fills >=16 px')]:
    for r0, r1, rname in [(0, 2, 'upper text band (top 2/10)'), (2, 10, 'painted field (lower 8/10)')]:
        sel = ridge & (dt >= lo) & (dt < hi) & (rows >= r0) & (rows < r1)
        n = int(sel.sum())
        print('%-22s %-28s medial px %7d  Y q10/q50/q90 %s  mean RGB %s' % (name, rname, n, q(Y[sel]), [int(v) for v in sub[sel].sum(axis=0) // max(n, 1)]))
# histogram of medial Y for all strokes >= 6 px, painted field
sel = ridge & (dt >= 3) & (rows >= 2)
print('painted-field medial Y hist (4-unit bins from 32):', [int(v) for v in np.bincount(Y[sel] // 4, minlength=25)[8:25]])
sel = ridge & (dt >= 3) & (rows < 2)
print('text-band medial Y hist (4-unit bins from 32):   ', [int(v) for v in np.bincount(Y[sel] // 4, minlength=25)[8:25]])

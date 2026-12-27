import sys
sys.path.insert(0, 'scripts')
from classes import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
sub = a[y0:y1, x0:x1]
cls = classify(sub)
cls[~m] = -1
dist = edge_distance(m)
Wl = x1 - x0
band = Wl * 6 // 100
R, G, B, Y, C, mx, mn = channels(sub)
for k in [5, 6, 4, 7]:
    mk = cls == k
    n = int(mk.sum())
    dt = ndi.distance_transform_cdt(np.pad(mk, 1), metric='chessboard')[1:-1, 1:-1]
    # thickness classes at photo scale: core >= 8 px from class boundary => region at least ~16 px thick
    core = dt >= 8
    thick = mk & ndi.binary_dilation(core, iterations=7)
    mid = dt >= 3
    medium = mk & ndi.binary_dilation(mid, iterations=2) & ~thick
    edge = mk & (dist <= band)
    sel = mk
    print('%-13s n=%8d | in shapes >=16px thick %3d%% | 6-15px %3d%% | thinner lines %3d%% | in 6%% edge band %3d%% | mean RGB %s | Y q10/q50/q90 %s' % (
        NAMES[k], n, int(thick.sum()) * 100 // max(n, 1), int(medium.sum()) * 100 // max(n, 1),
        (n - int(thick.sum()) - int(medium.sum())) * 100 // max(n, 1), int(edge.sum()) * 100 // max(n, 1),
        [int(v) for v in sub[sel].sum(axis=0) // max(n, 1)], [int(np.sort(Y[sel])[q * n // 10]) for q in (1, 5, 9)]))
# black sub-levels inside large black fills (God L body): Y histogram of deep+second pixels that lie in thick shapes
mk = (cls == 5) | (cls == 6)
dt = ndi.distance_transform_cdt(np.pad(mk, 1), metric='chessboard')[1:-1, 1:-1]
core = mk & (dt >= 8)
print('black-family pixels >=8 px inside a black region:', int(core.sum()), ' Y hist (4-unit bins 32..115):', [int(v) for v in np.bincount(Y[core] // 4, minlength=30)[8:29]])
lines = mk & (dt <= 2) & (dist > band)
print('black-family pixels in thin strokes (<=2 px from edge), interior only:', int(lines.sum()), ' Y hist:', [int(v) for v in np.bincount(Y[lines] // 4, minlength=30)[8:29]])
# where are black_second pixels: inside the painted maroon field vs the upper text band vs edge
ys = np.argwhere(cls == 6)[:, 0]
H = sub.shape[0]
print('black_second vertical distribution by tenths of leaf height:', [int(v) for v in np.bincount(ys * 10 // H, minlength=10)])
ys = np.argwhere(cls == 5)[:, 0]
print('black_deep   vertical distribution by tenths of leaf height:', [int(v) for v in np.bincount(ys * 10 // H, minlength=10)])
np.save('flood_cls.npy', cls.astype(np.int8))

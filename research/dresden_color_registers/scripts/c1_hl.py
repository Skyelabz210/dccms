import sys
sys.path.insert(0, 'scripts')
from common import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
sub = a[y0:y1, x0:x1]
R, G, B, Y, C, mx, mn = channels(sub)
S = C * 255 // np.maximum(mx, 1)
h = hue(sub)
N = int(m.sum())
print('saturation S=C*255//max histogram (bins of 16):', [int(v) for v in np.bincount(S[m] // 16, minlength=16)])
for smin in [64, 80, 100]:
    sel = m & (S >= smin)
    # 2D hist hue (5-deg bins, 72) x Y (8-unit bins, 32)
    H2 = np.zeros((72, 32), dtype=np.int64)
    np.add.at(H2, (h[sel] // 5, Y[sel] // 8), 1)
    # circular in hue: pad
    Hp = np.concatenate([H2[-2:], H2, H2[:2]], axis=0)
    Hs = ndi.convolve(Hp, np.ones((3, 3), dtype=np.int64), mode='constant')[2:-2]
    mxf = ndi.maximum_filter(np.concatenate([Hs[-1:], Hs, Hs[:1]], axis=0), size=3, mode='constant')[1:-1]
    pk = np.argwhere((Hs == mxf) & (Hs * 100000 >= int(sel.sum()) * 9 * 50))
    vals = np.array([int(Hs[tuple(p)]) for p in pk], dtype=np.int64)
    pk = pk[np.argsort(-vals, kind='stable')]
    print('S>=%d chromatic px %d (per-mille %d); hue x Y peaks (>=0.5%% of chromatic):' % (smin, int(sel.sum()), int(sel.sum()) * 1000 // N))
    for p in pk:
        print('    hue %3d-%3d  Y %3d-%3d  density %d' % (p[0] * 5, p[0] * 5 + 4, p[1] * 8, p[1] * 8 + 7, int(Hs[tuple(p)])))
for smax in [64, 80]:
    sel = m & (S < smax)
    yl = np.bincount(Y[sel] // 4, minlength=64)
    ys = np.convolve(yl, np.ones(3, dtype=np.int64), mode='same')
    pk = [i for i in range(1, 63) if ys[i] >= ys[i - 1] and ys[i] > ys[i + 1] and ys[i] * 1000 >= int(sel.sum()) * 3 * 5]
    print('neutral S<%d px %d; Y peaks (4-unit bins):' % (smax, int(sel.sum())), [(i * 4, int(ys[i])) for i in pk])
    print('   Y hist:', [int(v) for v in yl])

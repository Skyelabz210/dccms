import sys
sys.path.insert(0, 'scripts')
from common import *
from palette2 import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
pix = a[y0:y1, x0:x1][m]
o = opp(pix)
h = hist(o); hs = smooth(h)
N = pix.shape[0]
pk = peaks(hs, N * 5 // 100000)
print('raw peaks', len(pk))
for p in pk[:60]:
    c = centre_opp(p)
    print('  L,A,Bq', c, 'rgb~', opp_to_rgb(c), 'dens', int(hs[tuple(p)]))
for vp in [20, 40, 60, 80]:
    cl = merge(hs, pk, vp)
    print('merge when connecting line stays >= %d%% of lower peak -> %d classes' % (vp, len(cl)))

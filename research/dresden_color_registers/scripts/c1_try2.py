import sys
sys.path.insert(0, 'scripts')
from common import *
from palette2 import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
pix = a[y0:y1, x0:x1][m][::3]
o = opp(pix)
N = o.shape[0]
for rad in [20, 28]:
    res, left = residual_peaks(o, rad, 20)
    print('radius', rad, '->', len(res), 'peeled classes; unassigned', left, 'of', N)
    for c, n in res:
        print('   L,A,Bq', c, 'rgb~', opp_to_rgb(c), 'pixels', n, 'per-mille', n * 1000 // N)

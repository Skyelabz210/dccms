import sys
sys.path.insert(0, 'scripts')
from common import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
sub = a[y0:y1, x0:x1]
R, G, B, Y, C, mx, mn = channels(sub)
h = hue(sub)
N = int(m.sum())
for cmin in [30, 50]:
    sel = m & (C >= cmin)
    hh = np.bincount(h[sel], minlength=360)
    # 10-degree bins
    b10 = [int(hh[i:i + 10].sum()) for i in range(0, 360, 10)]
    print('chroma>=%d pixels %d (per-mille of leaf %d)' % (cmin, int(sel.sum()), int(sel.sum()) * 1000 // N))
    print('  hue 10-deg bins:', b10)
# luminance histogram of chromatic pixels by hue family
fam = {'red/maroon 340-14': (h >= 340) | ((h >= 0) & (h < 15)), 'orange 15-34': (h >= 15) & (h < 35), 'yellow 35-69': (h >= 35) & (h < 70), 'green 70-159': (h >= 70) & (h < 160), 'turquoise 160-209': (h >= 160) & (h < 210), 'blue 210-259': (h >= 210) & (h < 260), 'violet 260-339': (h >= 260) & (h < 340)}
for k, f in fam.items():
    sel = m & (C >= 30) & f
    n = int(sel.sum())
    yl = np.bincount(Y[sel] // 16, minlength=16) if n else np.zeros(16, dtype=np.int64)
    print('%-20s n=%8d  Y/16 histogram %s' % (k, n, [int(v) for v in yl]))
# dark neutral pixels
for ymax in [90]:
    sel = m & (Y < ymax) & (C < 30)
    n = int(sel.sum())
    print('dark neutral Y<%d C<30: %d px (per-mille %d)' % (ymax, n, n * 1000 // N))
    print('   Y histogram (4-unit bins from 0):', [int(v) for v in np.bincount(Y[sel] // 4, minlength=24)[:24]])
    A = R - G; Bq = (R + G) // 2 - B
    print('   A=R-G histogram (bins of 3 from -15):', [int(v) for v in np.bincount(np.clip(A[sel] + 15, 0, 44) // 3, minlength=15)])
    print('   Bq=(R+G)/2-B histogram (bins of 3 from -15):', [int(v) for v in np.bincount(np.clip(Bq[sel] + 15, 0, 44) // 3, minlength=15)])

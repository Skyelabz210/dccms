import sys, json
sys.path.insert(0, 'scripts')
from common import *
from palette import *
a = load_rgb(UP + PHOTOS['IMG_2187'][0])
(x0, x1, y0, y1), m = leaf_mask(a)
sub = a[y0:y1, x0:x1]
pix = sub[m]
print('leaf pixels', pix.shape[0])
# calibration check against WDL p78 (photo scale 3704 per 1000)
w = load_rgb(wdl_path(78)); (wx0, wx1, wy0, wy1), wm = leaf_mask(w)
small = np.asarray(Image.fromarray(sub.astype(np.uint8)).resize((wx1 - wx0, wy1 - wy0), Image.BOX), dtype=np.int64)
ws = w[wy0:wy1, wx0:wx1]
both = wm & np.ones_like(wm)
diff = (small - ws)[both]
print('photo minus WDL, per channel sum//n:', [int(v) for v in diff.sum(axis=0) // diff.shape[0]], 'abs:', [int(v) for v in np.abs(diff).sum(axis=0) // diff.shape[0]])
h = hist3(pix)
hs = smooth(h)
N = pix.shape[0]
for frac_per_100k in [10, 50, 100, 500]:
    pk = peaks(hs, N * frac_per_100k // 100000)
    for vp in [25, 50, 75]:
        cl = merge(hs, pk, vp)
        print('peak mass >= %d/100000 of pixels: %d raw peaks; valley<%d%% merge -> %d classes' % (frac_per_100k, len(pk), vp, len(cl)))
pk = peaks(hs, N * 10 // 100000)
print('raw peaks (bin centres RGB, smoothed count):')
for p in pk:
    print('  ', centre(p), int(hs[tuple(p)]))

# Flood key: integer centroids and tolerance radii for each flood-page class, measured on WDL p78
# (same resolution as every other page) and on the photo IMG_2187 (high resolution, reference only).
import sys, json
sys.path.insert(0, 'scripts')
from classes import *
def key_from(a):
    (x0, x1, y0, y1), m = leaf_mask(a)
    sub = a[y0:y1, x0:x1]
    cls = classify(sub)
    out = {}
    N = int(m.sum())
    for k in range(9):
        sel = m & (cls == k)
        pix = sub[sel]
        n = int(pix.shape[0])
        if n == 0:
            continue
        c = pix.sum(axis=0) // n
        d2 = ((pix - c[None, :]) ** 2).sum(axis=1)
        d2s = np.sort(d2)
        out[NAMES[k]] = {'rgb': [int(v) for v in c], 'n': n, 'per_mille': n * 1000 // N,
                         'r2_p50': int(d2s[n // 2]), 'r2_p90': int(d2s[n * 9 // 10])}
    return out
kw = key_from(load_rgb(wdl_path(78)))
kp = key_from(load_rgb(UP + PHOTOS['IMG_2187'][0]))
json.dump({'wdl78': kw, 'photo': kp}, open('flood_key.json', 'w'), indent=1)
for name in NAMES[:9]:
    if name in kw:
        print('%-13s WDL p78 rgb %-16s n %7d pm %3d r90 %3d | photo rgb %-16s pm %3d r90 %3d' % (name, kw[name]['rgb'], kw[name]['n'], kw[name]['per_mille'], __import__("math").isqrt(kw[name]["r2_p90"]), kp[name]['rgb'], kp[name]["per_mille"], __import__("math").isqrt(kp[name]["r2_p90"])))

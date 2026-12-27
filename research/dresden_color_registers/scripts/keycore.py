import sys, json, math
sys.path.insert(0, 'scripts')
from classes import *
key = json.load(open('flood_key.json'))
# orange and yellow cores: saturated pixels only (S>=100), measured on WDL p78
a = load_rgb(wdl_path(78)); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1); h = hue(sub)
for name, lo, hi in [('orange', 12, 35), ('yellow', 35, 70)]:
    sel = m & (S >= 100) & (h >= lo) & (h < hi)
    pix = sub[sel]; n = int(pix.shape[0])
    c = pix.sum(axis=0) // max(n, 1); d2 = np.sort(((pix - c[None, :]) ** 2).sum(axis=1))
    key['wdl78'][name + '_core'] = {'rgb': [int(v) for v in c], 'n': n, 'per_mille': n * 1000 // int(m.sum()), 'r2_p50': int(d2[n // 2]) if n else 0, 'r2_p90': int(d2[n * 9 // 10]) if n else 0}
    print(name, 'core', key['wdl78'][name + '_core'], 'r90', math.isqrt(key['wdl78'][name + '_core']['r2_p90']))
json.dump(key, open('flood_key.json', 'w'), indent=1)

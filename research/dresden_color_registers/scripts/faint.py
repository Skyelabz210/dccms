import sys, json, csv
sys.path.insert(0, 'scripts')
from common import *
summ = json.load(open('page_summary.json'))
bz = json.load(open('bright_zones.json'))
rows = []
for p in range(1, 79):
    a = load_rgb(wdl_path(p)); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    H, W = m.shape; dist = edge_distance(m); inner = m & (dist > W * 6 // 100)
    D = inner & (S < 64) & (Y < 100)
    F = inner & (S < 64) & (Y >= 110) & (Y <= 165) & ~ndi.binary_dilation(D, iterations=1)
    n = int(inner.sum()); nf = int(F.sum()); nd = int(D.sum())
    fifth = np.arange(H)[:, None] * 5 // H
    byf = [int((F & (fifth == i)).sum()) * 1000 // max(int((inner & (fifth == i)).sum()), 1) for i in range(5)]
    z = bz[str(p)]['zones'][:3]
    rows.append({'pdf_page': p, 'faint_marks_pm': nf * 1000 // n, 'ink_dark_pm': nd * 1000 // n, 'faint_per_ink_pct': nf * 100 // max(nd, 1),
                 'faint_pm_by_fifth_top_to_bottom': '/'.join(map(str, byf)),
                 'largest_bright_zones': '; '.join('%dpm at x%d y%d %s %s' % (c['area_pm'], c['cx_pm'], c['cy_pm'], c['shape'], c['trend']) for c in z)})
with open('faint_per_page.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); [w.writerow(r) for r in rows]
for p in [75, 76, 2, 4, 24, 28, 37, 41]:
    print(rows[p - 1])
ranked = sorted(rows, key=lambda r: -r['faint_per_ink_pct'])
print('top faint-per-ink pages:', [(r['pdf_page'], r['faint_per_ink_pct']) for r in ranked[:15]])
vals = sorted(r['faint_per_ink_pct'] for r in rows); print('median faint-per-ink', vals[len(vals) // 2])

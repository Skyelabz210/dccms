# K1: do the black numerals split into two levels (fill black, line black), and does that split follow a lane
# (chain steps vs table entries) or only the mark's width (bars vs dots)? Integer pixel arithmetic only.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common_lanes import *
import numpy as np
from PIL import Image

FILL = np.array([55, 54, 56], dtype=np.int64); R2F = 440      # flood key, WDL p78, 90% radius squared
LINE = np.array([88, 84, 83], dtype=np.int64); R2L = 678
G = load_groups()
by = by_register(G)

# which black groups are the step d of a red-black-red triple in a numeral row, and do they close mod 13
role = {}
for key, gs in sorted(by.items()):
    for row in rows_of(gs):
        for a, d, b in zip(row, row[1:], row[2:]):
            if a['ink'] == 'red' and d['ink'] == 'black' and b['ink'] == 'red' and '' not in (a['value'], d['value'], b['value']):
                ok = (a['value'] + d['value'] - b['value']) % 13 == 0
                role[(d['pdf_page'], d['group_id'])] = 'step_closes' if ok else 'step_open'

imgs = {}
def page(p):
    if p not in imgs:
        imgs[p] = np.asarray(Image.open('/tmp/wdl/p-%03d.jpg' % (p - 1)).convert('RGB'), dtype=np.int64)
    return imgs[p]

rows = []
for g in G:
    if g['ink'] != 'black' or g['value'] == '':
        continue
    a = page(g['pdf_page'])
    H, W, _ = a.shape
    cx = g['x'] * W // 1774; cy = g['y'] * H // 3500
    hw = 22  # native px, about 57 px in the 1774 frame
    sub = a[max(0, cy - hw):cy + hw + 1, max(0, cx - hw):cx + hw + 1].reshape(-1, 3)
    R, Gc, B = sub[:, 0], sub[:, 1], sub[:, 2]
    Y = (299 * R + 587 * Gc + 114 * B) // 1000
    C = np.max(sub, axis=1) - np.min(sub, axis=1)
    dark = (Y < 110) & (C <= 24)
    px = sub[dark]
    n = int(px.shape[0])
    if n == 0:
        rows.append(dict(g, n_dark=0)); continue
    dF = ((px - FILL) ** 2).sum(axis=1); dL = ((px - LINE) ** 2).sum(axis=1)
    inF = (dF <= R2F) & (dF <= dL); inL = (dL <= R2L) & (dL < dF)
    ys = np.sort(Y[dark])
    rows.append(dict(g, n_dark=n, n_fill=int(inF.sum()), n_line=int(inL.sum()),
                     y_q10=int(ys[n // 10]), y_q50=int(ys[n // 2]),
                     fill_share_pm=pm(int(inF.sum()), int(inF.sum()) + int(inL.sum()))))

def mtype(r):
    if r['bars'] == 0: return 'dots_only'
    if r['dots'] == 0: return 'bars_only'
    return 'dots_and_bars'

def lane(r):
    k = role.get((r['pdf_page'], r['group_id']))
    if k: return k
    return 'table' if r['pos'] == 'table' else 'other_' + r['pos']

out = []
for r in rows:
    if r.get('n_dark', 0) < 20:
        continue
    out.append({'pdf_page': r['pdf_page'], 'f_key': fkey(r['pdf_page']), 'group_id': r['group_id'], 'value': r['value'],
                'dots': r['dots'], 'bars': r['bars'], 'mark_type': mtype(r), 'pos': r['pos'], 'lane_role': lane(r),
                'n_dark_px': r['n_dark'], 'n_fill_black': r['n_fill'], 'n_line_black': r['n_line'],
                'fill_share_pm': r['fill_share_pm'], 'y_q10': r['y_q10'], 'y_q50': r['y_q50']})
w = csv.DictWriter(open(OUT + 'black_groups_levels.csv', 'w', newline=''), fieldnames=list(out[0].keys()))
w.writeheader(); w.writerows(out)
print('black valued groups measured', len(out), 'of', sum(1 for g in G if g['ink'] == 'black' and g['value'] != ''))

# Two levels? histogram of per-group dark core (10th percentile Y), by mark type
for mt in ('dots_only', 'dots_and_bars', 'bars_only'):
    sel = [o for o in out if o['mark_type'] == mt]
    hist = {}
    for o in sel:
        b = o['y_q10'] // 6 * 6
        hist[b] = hist.get(b, 0) + 1
    print(mt, len(sel), 'groups; core Y (10th pct) histogram, 6-unit bins:', dict(sorted(hist.items())))
    fs = sorted(o['fill_share_pm'] for o in sel)
    print('   fill-black share per group (pm): q25 %d median %d q75 %d' % (fs[len(fs) // 4], fs[len(fs) // 2], fs[3 * len(fs) // 4]))

# K1 lane test: chain steps vs table blacks within each mark type; label-shuffle baseline on the median gap
def median(v):
    s = sorted(v); return s[len(s) // 2] if s else None
res = {}
rng = Rng(16122026)
for mt in ('dots_only', 'dots_and_bars', 'bars_only'):
    A = [o['y_q10'] for o in out if o['mark_type'] == mt and o['lane_role'].startswith('step')]
    B = [o['y_q10'] for o in out if o['mark_type'] == mt and o['lane_role'] == 'table']
    FA = [o['fill_share_pm'] for o in out if o['mark_type'] == mt and o['lane_role'].startswith('step')]
    FB = [o['fill_share_pm'] for o in out if o['mark_type'] == mt and o['lane_role'] == 'table']
    if len(A) < 5 or len(B) < 5:
        print(mt, 'too few', len(A), len(B)); continue
    obs = abs(sum(A) * len(B) - sum(B) * len(A))  # |mean difference| scaled by len(A)*len(B), integer
    pool = A + B; ge = 0; N = 5000
    for k in range(N):
        rng.shuffle(pool)
        a, b = pool[:len(A)], pool[len(A):]
        if abs(sum(a) * len(b) - sum(b) * len(a)) >= obs: ge += 1
    res[mt] = {'steps': len(A), 'table': len(B), 'step_median_coreY': median(A), 'table_median_coreY': median(B),
               'step_mean_coreY_x10': sum(A) * 10 // len(A), 'table_mean_coreY_x10': sum(B) * 10 // len(B),
               'step_median_fill_pm': median(FA), 'table_median_fill_pm': median(FB),
               'shuffles_with_gap_at_least_observed': ge, 'shuffles': N}
    print(mt, res[mt])
# Steps that close vs steps that stay open
for mt in ('dots_only', 'dots_and_bars', 'bars_only'):
    A = [o['y_q10'] for o in out if o['mark_type'] == mt and o['lane_role'] == 'step_closes']
    B = [o['y_q10'] for o in out if o['mark_type'] == mt and o['lane_role'] == 'step_open']
    print(mt, 'closing steps', len(A), 'median', median(A), '| open steps', len(B), 'median', median(B))
json.dump(res, open(OUT + 'data/black_lane.json', 'w'), indent=1)

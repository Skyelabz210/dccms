import csv, pickle
import numpy as np
SPR = '/tmp/claude-0/s/781055622031/scratchpad'
R = '/home/user/dccms/research/dresden_cram_visual_decode'
ROWS, COLS = 24, 12
d = pickle.load(open(SPR + '/work/t2/explore_a.pkl', 'rb'))
mk = np.load(SPR + '/work/t2/explore_a_masks.npz')
led = {}
with open(R + '/prior_session/white_field_ledger.csv') as fh:
    for row in csv.DictReader(fh):
        led[int(row['pdf_page'])] = row

def cands(pdf):
    wm = d[pdf]['warm']
    w = mk[f'w{pdf}'].astype(np.int64); cls = mk[f'c{pdf}']
    h, wd = cls.shape
    out = {}
    # cell-grid based
    out['grid_mean_int'] = (int(wm[:, :6].mean()), int(wm[:, 6:].mean()))
    out['grid_sum_//cells'] = (int(wm[:, :6].sum()) // 72, int(wm[:, 6:].sum()) // 72)
    out['grid_round'] = (int(round(wm[:, :6].mean())), int(round(wm[:, 6:].mean())))
    # pixel based: left half of ROI vs right half, paint ground (cls>=2)
    half = wd // 2
    for name, ok_fn in (('px_cls>=2', lambda c: c >= 2),):
        okL = ok_fn(cls[:, :half]); okR = ok_fn(cls[:, half:])
        out['px_half_floor'] = (int(w[:, :half][okL].sum()) // max(1, int(okL.sum())), int(w[:, half:][okR].sum()) // max(1, int(okR.sum())))
    # by column groups of the 12 grid columns, pixel based
    xs_mid = wd * 6 // COLS
    okL = cls[:, :xs_mid] >= 2; okR = cls[:, xs_mid:] >= 2
    out['px_gridmid_floor'] = (int(w[:, :xs_mid][okL].sum()) // max(1, int(okL.sum())), int(w[:, xs_mid:][okR].sum()) // max(1, int(okR.sum())))
    # mean of the cells (ignoring cells with 0 warm)
    L = wm[:, :6]; Rr = wm[:, 6:]
    out['grid_nonzero_mean'] = (int(L[L != 0].mean()) if (L != 0).any() else 0, int(Rr[Rr != 0].mean()) if (Rr != 0).any() else 0)
    # median
    out['grid_median'] = (int(np.median(L)), int(np.median(Rr)))
    # first 3 / last 3 columns (outer quarters)?
    out['grid_outer3'] = (int(wm[:, :3].mean()), int(wm[:, 9:].mean()))
    return out

cnt = {}
miss = {}
for pdf in range(1, 79):
    exp = (int(led[pdf]['warmth_left']), int(led[pdf]['warmth_right']))
    for k, v in cands(pdf).items():
        ok = (v == exp)
        cnt[k] = cnt.get(k, 0) + ok
        if not ok:
            miss.setdefault(k, []).append((pdf, v, exp))
for k, v in cnt.items():
    print(k, v, '/ 78')
for k, v in miss.items():
    print(k, 'first misses', v[:4])

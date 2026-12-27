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

def rowprof_cands(pdf):
    g = d[pdf]['grid']; white = mk[f'm{pdf}']
    h, wd = white.shape
    out = {}
    # (1) mean of the grid cells (integer sum // 12), digit = //100, cap 9
    out['gridmean_floor_cap9'] = ''.join(str(min(9, (int(g[r].sum()) // COLS) // 100)) for r in range(ROWS))
    out['gridsum_//1200_cap9'] = ''.join(str(min(9, int(g[r].sum()) // (COLS * 100))) for r in range(ROWS))
    out['gridmean_round_cap9'] = ''.join(str(min(9, int(round(g[r].mean() / 100)))) for r in range(ROWS))
    out['gridmean_(+50)//100_cap9'] = ''.join(str(min(9, (int(g[r].sum()) // COLS + 50) // 100)) for r in range(ROWS))
    # (2) band-based: white count in the band over band size
    s = []
    for r in range(ROWS):
        ys, ye = h * r // ROWS, h * (r + 1) // ROWS
        band = white[ys:ye]
        s.append(int(np.count_nonzero(band)) * 1000 // band.size)
    out['band_floor_cap9'] = ''.join(str(min(9, v // 100)) for v in s)
    out['band_round_cap9'] = ''.join(str(min(9, (v + 50) // 100)) for v in s)
    out['band_x10_//1000'] = ''.join(str(min(9, int(np.count_nonzero(white[h * r // ROWS: h * (r + 1) // ROWS])) * 10 // white[h * r // ROWS: h * (r + 1) // ROWS].size)) for r in range(ROWS))
    # gridmean via max cell?
    out['gridmax'] = ''.join(str(min(9, int(g[r].max()) // 100)) for r in range(ROWS))
    return out

def colprof_cands(pdf):
    g = d[pdf]['grid']; white = mk[f'm{pdf}']
    h, wd = white.shape
    out = {}
    out['gridmean_floor_cap9'] = ''.join(str(min(9, (int(g[:, c].sum()) // ROWS) // 100)) for c in range(COLS))
    out['gridsum_//2400_cap9'] = ''.join(str(min(9, int(g[:, c].sum()) // (ROWS * 100))) for c in range(COLS))
    out['gridmean_round_cap9'] = ''.join(str(min(9, int(round(g[:, c].mean() / 100)))) for c in range(COLS))
    out['gridmean_(+50)//100_cap9'] = ''.join(str(min(9, (int(g[:, c].sum()) // ROWS + 50) // 100)) for c in range(COLS))
    s = []
    for c in range(COLS):
        xs, xe = wd * c // COLS, wd * (c + 1) // COLS
        band = white[:, xs:xe]
        s.append(int(np.count_nonzero(band)) * 1000 // band.size)
    out['band_floor_cap9'] = ''.join(str(min(9, v // 100)) for v in s)
    out['band_round_cap9'] = ''.join(str(min(9, (v + 50) // 100)) for v in s)
    out['gridmax'] = ''.join(str(min(9, int(g[:, c].max()) // 100)) for c in range(COLS))
    return out

rcnt = {}; ccnt = {}
for pdf in range(1, 79):
    rc = rowprof_cands(pdf); cc = colprof_cands(pdf)
    for k, v in rc.items():
        rcnt[k] = rcnt.get(k, 0) + (v == led[pdf]['row_profile'])
    for k, v in cc.items():
        ccnt[k] = ccnt.get(k, 0) + (v == led[pdf]['col_profile'])
print('row_profile candidates (pages matching of 78):'); [print('  ', k, v) for k, v in rcnt.items()]
print('col_profile candidates (pages matching of 78):'); [print('  ', k, v) for k, v in ccnt.items()]

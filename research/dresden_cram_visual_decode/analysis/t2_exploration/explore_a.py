import sys, csv, json
import numpy as np
from PIL import Image
SPR = '/tmp/claude-0/s/781055622031/scratchpad'
R = '/home/user/dccms/research/dresden_cram_visual_decode'
ROWS, COLS = 24, 12
X0, X1, Y0, Y1 = 12, 88, 6, 94
CLASSES = ('ink', 'blue', 'red', 'white', 'grey', 'beige')

def classify(rgb):
    R_, G, B = (rgb[..., i].astype(np.int16) for i in range(3))
    mx = np.maximum(np.maximum(R_, G), B); mn = np.minimum(np.minimum(R_, G), B)
    w = R_ - B
    cls = np.full(R_.shape, 5, dtype=np.int8)
    cls[(mx - mn <= 22) & (mx >= 80) & (mn < 200)] = 4
    cls[(mn >= 200) & (mx - mn <= 30)] = 3
    cls[(w >= 45) & (R_ - G >= 20)] = 2
    cls[(B - R_ >= 10)] = 1
    cls[mx < 80] = 0
    return cls, w, (R_ + G + B) // 3

def page_metrics(path):
    rgb = np.asarray(Image.open(path).convert('RGB'))
    H, W = rgb.shape[:2]
    x0, x1, y0, y1 = W * X0 // 100, W * X1 // 100, H * Y0 // 100, H * Y1 // 100
    cls, w, br = classify(rgb[y0:y1, x0:x1])
    h, wd = cls.shape
    n = h * wd
    share = {c: int(np.count_nonzero(cls == i)) * 1000 // n for i, c in enumerate(CLASSES)}
    white = cls == 3
    grid = np.zeros((ROWS, COLS), dtype=np.int32)
    warm = np.zeros((ROWS, COLS), dtype=np.int32)
    for r in range(ROWS):
        for c in range(COLS):
            ys, ye, xs, xe = h * r // ROWS, h * (r + 1) // ROWS, wd * c // COLS, wd * (c + 1) // COLS
            cell = white[ys:ye, xs:xe]
            grid[r, c] = int(np.count_nonzero(cell)) * 1000 // cell.size
            ok = cls[ys:ye, xs:xe] >= 2
            warm[r, c] = int(w[ys:ye, xs:xe][ok].sum()) // max(1, int(np.count_nonzero(ok)))
    cnt = int(np.count_nonzero(white))
    yy, xx = np.nonzero(white)
    cx = int(xx.sum()) * 1000 // (cnt * wd) if cnt else -1
    cy = int(yy.sum()) * 1000 // (cnt * h) if cnt else -1
    return dict(share=share, grid=grid, warm=warm, cx=cx, cy=cy, size=(W, H), mask=white, cls=cls, w=w)

led = {}
with open(R + '/prior_session/white_field_ledger.csv') as fh:
    for row in csv.DictReader(fh):
        led[int(row['pdf_page'])] = row

res = {}
bad_num = 0
for pdf in range(1, 79):
    m = page_metrics(f'{SPR}/shared/wdl_raw/wdl_pdf{pdf:02d}.jpg')
    res[pdf] = m
    L = led[pdf]
    got = [m['share'][c] for c in CLASSES] + [m['cx'], m['cy']]
    exp = [int(L['ink_per_mille']), int(L['blue_per_mille']), int(L['red_per_mille']), int(L['white_per_mille']), int(L['grey_per_mille']), int(L['beige_per_mille']), int(L['white_cx']), int(L['white_cy'])]
    if got != exp:
        bad_num += 1
        print('NUM MISMATCH', pdf, got, exp)
print('numeric rows mismatching', bad_num)

import pickle
pickle.dump({k: dict(grid=v['grid'], warm=v['warm'], share=v['share'], cx=v['cx'], cy=v['cy'], size=v['size']) for k, v in res.items()}, open('/tmp/claude-0/s/781055622031/scratchpad/work/t2/explore_a.pkl', 'wb'))
# keep masks for profile experiments
np.savez_compressed('/tmp/claude-0/s/781055622031/scratchpad/work/t2/explore_a_masks.npz', **{f'm{k}': v['mask'] for k, v in res.items()}, **{f'w{k}': v['w'].astype(np.int16) for k, v in res.items()}, **{f'c{k}': v['cls'] for k, v in res.items()})
print('done')

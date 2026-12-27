# Is the white inside the pictures the same tone as the page's own white ground outside the pictures? Integer only.
import sys, json
sys.path.insert(0, 'scripts')
from classes import *
exec(open('scripts/panels2.py').read().split('summ = json.load')[0].split('from PIL import ImageDraw')[1])
summ = json.load(open('page_summary.json')); bp = {}
for line in open('bright_per_page.csv').read().split('\n')[1:]:
    if line: f = line.split(','); bp[int(f[0])] = int(f[1])
res = {}
for p in range(49, 54):
    a = load_rgb(wdl_path(p)); x0, x1, y0, y1 = summ[str(p)]['rect']; sub = a[y0:y1, x0:x1]; hh, ww = sub.shape[:2]
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    w = (S < 48) & (Y >= 200); g = bp[p]
    mask = np.ones((hh, ww), bool); b = ww * 6 // 100; mask[:b] = mask[-b:] = False; mask[:, :b] = mask[:, -b:] = False
    for (bx0, by0, bx1, by1) in ROI[p]: mask[by0:by1, bx0:bx1] = False
    def tone(m):
        n = int(m.sum())
        if n == 0: return None
        yv = np.sort(Y[m]); return dict(n=n, mean_rgb=[int(v) for v in sub[m].sum(axis=0) // n], Y_median=int(yv[n // 2]), Y_q90=int(yv[n * 9 // 10]),
                    bright_share_pm=int((Y[m] >= g + 24).sum()) * 1000 // n)
    res['F%d outside' % (p - 3)] = tone(w & mask)
    print('F%d ground Y %d | outside pictures %s' % (p - 3, g, res['F%d outside' % (p - 3)]))
    for j, (bx0, by0, bx1, by1) in enumerate(ROI[p]):
        m = np.zeros((hh, ww), bool); m[by0:by1, bx0:bx1] = True
        t = tone(w & m); res['F%d %s' % (p - 3, ['top', 'middle', 'bottom'][j])] = t
        print('     %-6s %s' % (['top', 'middle', 'bottom'][j], t))
json.dump(res, open('white_tone.json', 'w'), indent=1)

# Per-panel color families for the 15 framed pictures on F46-F50 (PDF 49-53), integer only.
import sys, json
sys.path.insert(0, 'scripts')
from classes import *
exec(open('scripts/panels2.py').read().split('summ = json.load')[0].split('from PIL import ImageDraw')[1])  # ROI dict
summ = json.load(open('page_summary.json'))
res = {}
for p in range(49, 54):
    a = load_rgb(wdl_path(p)); x0, x1, y0, y1 = summ[str(p)]['rect']; sub = a[y0:y1, x0:x1]
    for j, (bx0, by0, bx1, by1) in enumerate(ROI[p]):
        ps = sub[by0:by1, bx0:bx1]; N = ps.shape[0] * ps.shape[1]
        R, G, B, Y, C, mx, mn = channels(ps); S = C * 255 // np.maximum(mx, 1); h = hue(ps)
        red = (S >= 64) & ((h >= 340) | (h < 30)) & (Y < 190)
        bg = (S >= 40) & (h >= 160) & (h < 240)
        wht = (S < 48) & (Y >= 200)
        pale = (S < 64) & (Y >= 170) & ~wht
        dark = Y < 100
        # ground: look only at a 12 px ring just inside the frame (background sits along the frame in these pictures)
        ring = np.zeros(ps.shape[:2], bool); ring[:12] = ring[-12:] = True; ring[:, :12] = ring[:, -12:] = True
        rN = int(ring.sum())
        r = {k: int((m).sum()) * 1000 // N for k, m in [('red', red), ('blue_green', bg), ('white', wht), ('pale', pale), ('dark', dark)]}
        rr = {k: int((m & ring).sum()) * 1000 // rN for k, m in [('red', red), ('blue_green', bg), ('white', wht), ('pale', pale), ('dark', dark)]}
        res['F%d_%s' % (p - 3, ['top', 'middle', 'bottom'][j])] = {'all': r, 'ring': rr}
        print('F%d %-6s all red %3d bg %3d white %3d pale %3d dark %3d | ring red %3d bg %3d white %3d pale %3d' % (p - 3, ['top', 'middle', 'bottom'][j], r['red'], r['blue_green'], r['white'], r['pale'], r['dark'], rr['red'], rr['blue_green'], rr['white'], rr['pale']))
json.dump(res, open('panels_families.json', 'w'), indent=1)

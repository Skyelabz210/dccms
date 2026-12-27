# White on the framed pictures of F46-F50 (PDF 49-53), in page order. Integer only.
import sys, json
sys.path.insert(0, 'scripts')
from classes import *
from PIL import ImageDraw
exec(open('scripts/panels2.py').read().split('summ = json.load')[0].split('from PIL import ImageDraw')[1])  # ROI dict
summ = json.load(open('page_summary.json'))
GROUND = {49: ['white', 'red', 'red'], 50: ['red', 'white', 'blue'], 51: ['blue', 'white', 'red'],
          52: ['white', 'red', 'blue'], 53: ['blue', 'white', 'white']}   # ground of each picture, read by eye and checked with panels3.py
def white_stats(ps):
    R, G, B, Y, C, mx, mn = channels(ps); S = C * 255 // np.maximum(mx, 1); h = hue(ps)
    wht = (S < 48) & (Y >= 200); N = wht.size; hh, ww = wht.shape
    thirds = [int(wht[t * hh // 3:(t + 1) * hh // 3].sum()) * 1000 // (ww * (hh // 3)) for t in range(3)]
    lr = [int(wht[:, t * ww // 3:(t + 1) * ww // 3].sum()) * 1000 // (hh * (ww // 3)) for t in range(3)]
    ys, xs = np.nonzero(wht); n = len(ys)
    cen = [int(xs.sum()) * 1000 // max(n, 1) // ww, int(ys.sum()) * 1000 // max(n, 1) // hh] if n else [0, 0]
    lab, k = ndi.label(wht); shp = {'horizontal': 0, 'vertical': 0, 'oblique': 0, 'compact': 0}; big = 0; ncomp = 0
    for q, sl in enumerate(ndi.find_objects(lab)):
        zm = lab[sl] == q + 1; ar = int(zm.sum())
        if ar < 12: continue
        ncomp += 1; big = max(big, ar)
        yy, xx = np.nonzero(zm); cy = int(yy.sum()) // ar; cx = int(xx.sum()) // ar
        m20 = int(((xx - cx) ** 2).sum()) // ar; m02 = int(((yy - cy) ** 2).sum()) // ar; m11 = int(((xx - cx) * (yy - cy)).sum()) // ar
        k2 = 'horizontal' if m20 > 3 * m02 else ('vertical' if m02 > 3 * m20 else ('oblique' if abs(m11) * 2 > max(m20, m02) else 'compact'))
        shp[k2] += ar
    # streak direction: integer Sobel on the white mask; count edge pixels whose gradient is mostly vertical (= horizontal streak edge) or mostly horizontal
    m = wht.astype(np.int64)
    gx = ndi.sobel(m, axis=1); gy = ndi.sobel(m, axis=0)
    e = (np.abs(gx) + np.abs(gy)) > 0
    hor_edges = int((e & (np.abs(gy) > 2 * np.abs(gx))).sum()); ver_edges = int((e & (np.abs(gx) > 2 * np.abs(gy))).sum())
    red = (S >= 64) & ((h >= 340) | (h < 30)) & (Y < 190); blu = (S >= 40) & (h >= 160) & (h < 240)
    near_red = ndi.binary_dilation(red, iterations=3); near_blu = ndi.binary_dilation(blu, iterations=3)
    return dict(white_pm=n * 1000 // N, thirds_top_mid_bottom=thirds, thirds_left_mid_right=lr, centroid_pm_x_y=cen,
                components=ncomp, largest_component_px=big, white_px_by_shape=shp,
                streak_edges_horizontal=hor_edges, streak_edges_vertical=ver_edges,
                white_touching_red_pm=int((wht & near_red).sum()) * 1000 // N, white_touching_blue_pm=int((wht & near_blu).sum()) * 1000 // N), wht
out = {'pictures': {}, 'page_outside_pictures': {}}
red_steps = []; top_steps = []
for p in range(49, 54):
    a = load_rgb(wdl_path(p)); x0, x1, y0, y1 = summ[str(p)]['rect']; sub = a[y0:y1, x0:x1]
    hh, ww = sub.shape[:2]
    # page area outside the three pictures and outside a 6 percent edge band
    mask = np.ones((hh, ww), bool); b = ww * 6 // 100; mask[:b] = mask[-b:] = False; mask[:, :b] = mask[:, -b:] = False
    for (bx0, by0, bx1, by1) in ROI[p]: mask[by0:by1, bx0:bx1] = False
    R, G, B, Y, C, mx, mn = channels(sub); S = C * 255 // np.maximum(mx, 1)
    w = (S < 48) & (Y >= 200)
    out['page_outside_pictures']['F%d' % (p - 3)] = {'white_pm': int((w & mask).sum()) * 1000 // int(mask.sum()),
        'white_pm_top_half': int((w & mask)[:hh // 2].sum()) * 1000 // int(mask[:hh // 2].sum()),
        'white_pm_bottom_half': int((w & mask)[hh // 2:].sum()) * 1000 // int(mask[hh // 2:].sum())}
    for j, (bx0, by0, bx1, by1) in enumerate(ROI[p]):
        ps = sub[by0:by1, bx0:bx1]; st, wm = white_stats(ps)
        name = 'F%d %s' % (p - 3, ['top', 'middle', 'bottom'][j]); st['ground'] = GROUND[p][j]
        out['pictures'][name] = st
        if GROUND[p][j] == 'red': red_steps.append((name, ps, wm, st))
        if j == 0: top_steps.append((name, ps, wm, st))
        print('%-10s %-5s white %3d  thirds T/M/B %s  L/M/R %s  centroid %s  comps %3d largest %5d  shape %s  streak edges H %d V %d  on red %d on blue %d' % (
            name, GROUND[p][j], st['white_pm'], st['thirds_top_mid_bottom'], st['thirds_left_mid_right'], st['centroid_pm_x_y'], st['components'],
            st['largest_component_px'], st['white_px_by_shape'], st['streak_edges_horizontal'], st['streak_edges_vertical'], st['white_touching_red_pm'], st['white_touching_blue_pm']))
for k, v in out['page_outside_pictures'].items(): print(k, 'outside pictures', v)
def sheet(steps, fn, title):
    Hs = 260; cols = []
    for name, ps, wm, st in steps:
        im = Image.fromarray(ps.astype(np.uint8)); ov = ps.copy(); ov[wm] = [255, 0, 255]
        im2 = Image.fromarray(ov.astype(np.uint8))
        sc = Hs * 1000 // ps.shape[0]; W = ps.shape[1] * sc // 1000
        cols.append((name, im.resize((W, Hs)), im2.resize((W, Hs)), st))
    Wt = sum(c[1].size[0] for c in cols) + 12 * len(cols) + 10
    s = Image.new('RGB', (Wt, 2 * Hs + 70), (255, 255, 255)); d = ImageDraw.Draw(s); x = 5
    d.text((5, 3), title, fill=(0, 0, 0))
    for name, a1, a2, st in cols:
        s.paste(a1, (x, 18)); s.paste(a2, (x, 22 + Hs))
        d.text((x, 26 + 2 * Hs), '%s (%s)' % (name, st['ground']), fill=(0, 0, 0))
        d.text((x, 40 + 2 * Hs), ('white %d pm, touching red ground %d' % (st['white_pm'], st['white_touching_red_pm'])) if st['ground'] == 'red' else (('white %d pm, touching blue ground %d' % (st['white_pm'], st['white_touching_blue_pm'])) if st['ground'] == 'blue' else 'white %d pm (white ground)' % st['white_pm']), fill=(0, 0, 0))
        x += a1.size[0] + 12
    s.save(fn)
O = '/mnt/project-files/dresden_color_registers/crops/'
sheet(red_steps, O + 'C7_white_trace_red_pictures_F46_to_F49.png', 'Red-ground pictures in page order. Lower row: white (S<48, Y>=200) painted magenta.')
sheet(top_steps, O + 'C7_white_trace_top_pictures_F46_to_F50.png', 'Top picture of each page in page order. Lower row: white painted magenta.')
json.dump(out, open('white_trace.json', 'w'), indent=1)

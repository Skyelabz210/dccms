# Fixed ROIs (leaf coordinates of the WDL page, set by eye on a 50 px grid) for the three framed pictures on F46-F50.
import sys, json
sys.path.insert(0, 'scripts')
from classes import *
from PIL import ImageDraw
ROI = {49: [[290, 180, 495, 495], [285, 660, 535, 895], [280, 1035, 535, 1215]],
       50: [[300, 185, 535, 505], [285, 660, 535, 935], [275, 1055, 540, 1235]],
       51: [[280, 200, 525, 505], [265, 655, 525, 995], [265, 1055, 525, 1235]],
       52: [[268, 208, 515, 515], [258, 675, 515, 945], [258, 1060, 515, 1235]],
       53: [[295, 220, 565, 555], [285, 695, 565, 955], [275, 1055, 565, 1235]]}
GROUND_EYE = {49: ['white', 'red', 'red'], 50: ['red', 'white', 'blue'], 51: ['blue', 'white', 'red'], 52: ['white', 'red', 'blue'], 53: ['blue', 'white', 'white']}
summ = json.load(open('page_summary.json'))
key = json.load(open('flood_key.json'))['wdl78']
KEYN = ['maroon', 'orange_core', 'turq_light', 'turq_dark', 'black_deep', 'black_second', 'gray_mid', 'white_pale']
LBL = ['maroon', 'orange', 'turq_light', 'turq_dark', 'black_fill', 'black_line', 'gray_mid', 'white_pale']
CENT = np.array([key[k]['rgb'] for k in KEYN], dtype=np.int64); R2 = np.array([key[k]['r2_p90'] for k in KEYN], dtype=np.int64)
def key_assign(sub):
    flat = sub.reshape(-1, 3); best = np.full(flat.shape[0], -1, dtype=np.int64); bd = np.full(flat.shape[0], 1 << 40, dtype=np.int64)
    for k in range(len(KEYN)):
        d = ((flat - CENT[k][None, :]) ** 2).sum(axis=1); ok = (d <= R2[k]) & (d < bd); best[ok] = k; bd[ok] = d[ok]
    return best.reshape(sub.shape[:2])
out = {}
sheet = Image.new('RGB', (5 * 300, 3 * 230 + 20), (255, 255, 255)); ds = ImageDraw.Draw(sheet)
ov = Image.new('RGB', (5 * 290, 650), (255, 255, 255))
for i, p in enumerate(range(49, 54)):
    a = load_rgb(wdl_path(p)); x0, x1, y0, y1 = summ[str(p)]['rect']; sub = a[y0:y1, x0:x1]
    ka = key_assign(sub)
    img = Image.fromarray(sub.astype(np.uint8)); d = ImageDraw.Draw(img)
    out[p] = []
    for j, (bx0, by0, bx1, by1) in enumerate(ROI[p]):
        d.rectangle([bx0, by0, bx1, by1], outline=(0, 255, 0), width=3)
        ps = sub[by0:by1, bx0:bx1]; pk = ka[by0:by1, bx0:bx1]; N = ps.shape[0] * ps.shape[1]
        R, G, B, Y, C, mx, mn = channels(ps); S = C * 255 // np.maximum(mx, 1); h = hue(ps)
        shares = {LBL[k]: int((pk == k).sum()) * 1000 // N for k in range(8)}
        shares['off_key'] = int((pk == -1).sum()) * 1000 // N
        sat = S >= 64; nsat = int(sat.sum())
        red = int((sat & ((h >= 340) | (h < 30))).sum()); tq = int((sat & (h >= 160) & (h < 240)).sum())
        # ground: the chromatic family that holds most of the panel, else white
        ground = {'white': 'white', 'red': 'red', 'blue': 'blue-green'}[GROUND_EYE[p][j]]  # read by eye, checked in panels3.py
        wht = (S < 48) & (Y >= 200); nw = int(wht.sum())
        hh, ww = ps.shape[:2]
        thirds = [int(wht[t * hh // 3:(t + 1) * hh // 3].sum()) * 1000 // (ww * (hh // 3)) for t in range(3)]
        lr = [int(wht[:, t * ww // 3:(t + 1) * ww // 3].sum()) * 1000 // (hh * (ww // 3)) for t in range(3)]
        lab, n = ndi.label(wht); shp = {'horizontal': 0, 'vertical': 0, 'oblique': 0, 'compact': 0}
        for q, sl in enumerate(ndi.find_objects(lab)):
            zm = lab[sl] == q + 1; ar = int(zm.sum())
            if ar < 12: continue
            ys, xs = np.nonzero(zm); cy = int(ys.sum()) // ar; cx = int(xs.sum()) // ar
            m20 = int(((xs - cx) ** 2).sum()) // ar; m02 = int(((ys - cy) ** 2).sum()) // ar; m11 = int(((xs - cx) * (ys - cy)).sum()) // ar
            k2 = 'horizontal' if m20 > 3 * m02 else ('vertical' if m02 > 3 * m20 else ('oblique' if abs(m11) * 2 > max(m20, m02) else 'compact'))
            shp[k2] += ar
        # white sitting on the colored ground: white pixels with ground-colored pixels within 2 px on two opposite sides
        gmask = sat & (((h >= 340) | (h < 30)) if ground == 'red' else ((h >= 160) & (h < 240)))
        if ground != 'white':
            near = ndi.binary_dilation(gmask, iterations=3)
            on_ground = int((wht & near).sum())
        else:
            on_ground = 0
        rec = {'panel': ['top', 'middle', 'bottom'][j], 'roi_leaf_px': [bx0, by0, bx1, by1], 'ground': ground,
               'red_family_pm': red * 1000 // N, 'blue_green_pm': tq * 1000 // N, 'key_shares_pm': shares,
               'white_pm': nw * 1000 // N, 'white_touching_colored_ground_pm': on_ground * 1000 // N,
               'white_pm_by_third_top_mid_bottom': thirds, 'white_pm_by_third_left_mid_right': lr, 'white_px_by_shape': shp,
               'mean_rgb_red_ground': [int(v) for v in ps[sat & ((h >= 340) | (h < 30))].sum(axis=0) // max(red, 1)],
               'mean_rgb_blue_ground': [int(v) for v in ps[sat & (h >= 160) & (h < 240)].sum(axis=0) // max(tq, 1)]}
        out[p].append(rec)
        crop = Image.fromarray(ps.astype(np.uint8)).resize((ps.shape[1] * 200 // ps.shape[0], 200))
        sheet.paste(crop.crop((0, 0, min(crop.size[0], 290), 200)), (i * 300, 20 + j * 230))
        ds.text((i * 300 + 2, 20 + j * 230 + 202), 'F%d %s: %s ground, white %d pm' % (p - 3, rec['panel'], ground, rec['white_pm']), fill=(0, 0, 0))
        print('F%d' % (p - 3), rec['panel'], ground, 'red', rec['red_family_pm'], 'bg', rec['blue_green_pm'], 'white', rec['white_pm'], 'on ground', rec['white_touching_colored_ground_pm'], 'thirds', thirds, 'LR', lr, shp)
        print('      key', shares, 'red rgb', rec['mean_rgb_red_ground'], 'blue rgb', rec['mean_rgb_blue_ground'])
    ds.text((i * 300 + 2, 3), 'PDF %d = F%d' % (p, p - 3), fill=(0, 0, 0))
    im2 = img.resize((img.size[0] // 2, img.size[1] // 2)); ov.paste(im2, (i * 290, 0))
OUT = '/mnt/project-files/dresden_color_registers/crops/'
sheet.save(OUT + 'C7_F46_F50_pictures_by_register.png'); ov.save('views/venus_roi_check.png')
json.dump(out, open('panels_manual.json', 'w'), indent=1)

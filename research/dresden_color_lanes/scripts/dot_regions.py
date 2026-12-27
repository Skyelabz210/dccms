# Turquoise regions that hold dot-like marks, cut out for a by-eye count. Facsimile pages (684 x 1350), and his
# photos (2534 x 5000) where he photographed the page. Crops are enlarged by whole-pixel repetition only.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common import leaf_mask, channels, hue, load_rgb, UP, PHOTOS
from common_lanes import fkey, OUT
import numpy as np
from scipy import ndimage as ndi
from PIL import Image, ImageDraw
photo_of = {v[1]: v[0] for v in PHOTOS.values()}
regs = {}
for r in csv.DictReader(open('/mnt/project-files/dresden_tests_A_I/registers.csv')):
    regs.setdefault(int(r['pdf_page']), []).append((r['register'], int(r['y_top']), int(r['y_bottom'])))
out = []
for p in range(1, 79):
    a = load_rgb('/tmp/wdl/p-%03d.jpg' % (p - 1))
    (x0, x1, y0, y1), m = leaf_mask(a)
    full_m = np.zeros(a.shape[:2], dtype=bool); full_m[y0:y1, x0:x1] = m
    R, G, B, Y, C, mx, mn = channels(a); S = C * 255 // np.maximum(mx, 1); h = hue(a)
    tur = full_m & (S >= 64) & (h >= 160) & (h < 230)
    dark = tur & (Y < 120)
    lab, n = ndi.label(dark); sizes = np.bincount(lab.ravel())
    cand = np.zeros_like(dark)
    for i, sl in enumerate(ndi.find_objects(lab)):
        sz = int(sizes[i + 1]); hh = sl[0].stop - sl[0].start; ww = sl[1].stop - sl[1].start
        if 6 <= sz <= 200 and max(hh, ww) <= 2 * min(hh, ww) + 2 and sz * 3 >= hh * ww:
            cand[(sl[0].start + sl[0].stop) // 2, (sl[1].start + sl[1].stop) // 2] = True
    reg_lab, nr = ndi.label(ndi.binary_closing(tur, iterations=2) | ndi.binary_dilation(cand, iterations=4))
    k = 0
    for i, sl in enumerate(ndi.find_objects(reg_lab)):
        inside = cand[sl] & (reg_lab[sl] == i + 1)
        nc = int(inside.sum()); area = int((reg_lab[sl] == i + 1).sum())
        if nc < 2: continue
        k += 1
        ya, yb, xa, xb = max(0, sl[0].start - 6), min(a.shape[0], sl[0].stop + 6), max(0, sl[1].start - 6), min(a.shape[1], sl[1].stop + 6)
        cy3500 = (ya + yb) // 2 * 3500 // a.shape[0]
        reg = None
        for name, yt, ybt in regs.get(p, []):
            if yt <= cy3500 <= ybt: reg = name
        rid = 'p%02d_r%02d' % (p, k)
        src = 'facsimile'
        if p in photo_of:
            ph = Image.open(UP + photo_of[p]).convert('RGB')
            PW, PH = ph.size
            box = (xa * PW // a.shape[1], ya * PH // a.shape[0], xb * PW // a.shape[1], yb * PH // a.shape[0])
            crop = ph.crop(box); src = 'photo'
            f = max(1, 900 // max(1, max(crop.size)))
        else:
            crop = Image.fromarray(a[ya:yb, xa:xb].astype('uint8'))
            f = max(2, min(8, 900 // max(1, max(crop.size))))
        crop = crop.resize((crop.size[0] * f, crop.size[1] * f), Image.NEAREST)
        crop.save(OUT + 'crops/dots/%s.png' % rid)
        out.append({'region_id': rid, 'pdf_page': p, 'f_key': fkey(p), 'register': reg, 'source': src,
                    'box_facsimile_x0_y0_x1_y1': '%d %d %d %d' % (xa, ya, xb, yb), 'enlarge': f,
                    'auto_dot_candidates': nc, 'region_area_px': area})
w = csv.DictWriter(open(OUT + 'turquoise_dot_regions.csv', 'w', newline=''), fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(len(out), 'regions on', len(set(o['pdf_page'] for o in out)), 'pages')
print(sorted((o['pdf_page'], o['auto_dot_candidates']) for o in out))

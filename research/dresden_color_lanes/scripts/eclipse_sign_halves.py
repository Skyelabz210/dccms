# Step 1 of the eclipse-picture work (17 Dec): in each of the seven pictures of the eclipse table drawn as a band over a frame
# with a heavy black side, measure the frame's black on each side of its vertical midline, and the lightness of the light side.
# Integer arithmetic only. Pixels are read from the unaltered crops in crops/eclipse_pictures/ (native WDL pixels).
# Frame boxes are in crop coordinates, set by eye on the crops; they leave out the band above and the tails below.
import sys, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_registers/scripts')
from common import load_rgb, channels
import numpy as np
from scipy import ndimage as ndi
OUT = '/mnt/project-files/dresden_color_lanes/'
ground = {int(r['pdf_page']): int(r['ground_Y']) for r in csv.DictReader(open(OUT + 'white_per_leaf.csv'))}
FRAMES = [  # crop name, pdf, f, frame box in crop pixels (x0, y0, x1, y1), what the crop shows (by eye)
 ('PDF55_F52_lower_left', 55, 52, (30, 65, 195, 250), 'thick black looped band down the right side of the frame; left side light, outlined; disk in the middle with crossed limbs; tails below'),
 ('PDF57_F54_lower_right', 57, 54, (18, 62, 195, 275), 'left side filled solid black with a light inner loop and a diagonal staff; right side light, outlined, with dots; disk in the middle'),
 ('PDF58_F55_upper_left', 58, 55, (20, 80, 152, 282), 'black band in a loop around the frame; light inside with a figure; light dotted panel over the upper right'),
 ('PDF59_F56_upper_left', 59, 56, (15, 85, 205, 275), 'left side filled black with three light dots, black blocks at the upper and lower left; right side light; figures inside; heads at the corners; round sign above'),
 ('PDF59_F56_lower_left', 59, 56, (25, 55, 175, 170), 'right side filled solid black with one light ring; left side light; disk in the middle with two crossed staffs'),
 ('PDF60_F57_upper_right', 60, 57, (12, 60, 195, 250), 'right side filled solid black with a light inner loop; left side light, outlined; face disk in the middle on a stem; black tail below'),
 ('PDF60_F57_lower_mid', 60, 57, (12, 62, 152, 168), 'right side filled solid black; left side light, outlined; disk in the middle'),
]
rows = []
for name, pdf, f, (x0, y0, x1, y1), shows in FRAMES:
    a = load_rgb(OUT + 'crops/eclipse_pictures/%s.png' % name)[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(a)
    S = np.where(mx == 0, 0, C * 255 // np.where(mx == 0, 1, mx))
    black = (Y <= 100) & (S < 64)
    heavy = ndi.binary_opening(black, structure=np.ones((5, 5), dtype=bool))
    H, W = Y.shape
    mid = W // 2
    bl = int(black[:, :mid].sum()); br = int(black[:, mid:].sum())
    hl = int(heavy[:, :mid].sum()); hr = int(heavy[:, mid:].sum())
    ht = hl + hr
    side = 'left' if hl > hr else 'right'
    # the light side: the half with less heavy black; its non-black pixels
    half = (slice(None), slice(mid, None)) if side == 'left' else (slice(None), slice(0, mid))
    Yl = Y[half]; Sl = S[half]; lightpx = Yl[(Yl > 100)]
    med = int(np.sort(lightpx)[lightpx.shape[0] // 2])
    g = ground[pdf]
    painted = int(((Yl >= g + 24) & (Sl < 48)).sum())
    n = int(Yl.shape[0] * Yl.shape[1])
    rows.append({'crop': 'crops/eclipse_pictures/%s.png' % name, 'pdf_page': pdf, 'f_page': f,
                 'frame_box_in_crop': '%d %d %d %d' % (x0, y0, x1, y1), 'what_the_crop_shows': shows,
                 'scholarly_label': 'eclipse sign (sky band over a dark and light panel) [epigraphic, not read here]',
                 'black_px_left': bl, 'black_px_right': br, 'heavy_black_px_left': hl, 'heavy_black_px_right': hr,
                 'heavy_black_side': side, 'heavy_on_that_side_pm': max(hl, hr) * 1000 // ht if ht else 0,
                 'light_side_median_Y': med, 'page_ground_Y': g, 'painted_white_threshold_Y': g + 24,
                 'light_side_px': n, 'light_side_px_at_or_above_threshold': painted,
                 'light_side_painted_white_pm': painted * 1000 // n})
    print(name, 'black L/R', bl, br, 'heavy L/R', hl, hr, side, rows[-1]['heavy_on_that_side_pm'], 'light median Y', med, 'ground', g, 'painted-white px', painted, 'of', n)
w = csv.DictWriter(open(OUT + 'eclipse_sign_halves.csv', 'w', newline=''), fieldnames=list(rows[0]))
w.writeheader(); w.writerows(rows)

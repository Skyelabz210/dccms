import sys, json
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
from PIL import Image, ImageDraw
import slub_cache as SC
reg = json.load(open('/home/user/dccms/research/dresden_cram_visual_decode/analysis/edge_loss/flagged_edge_regions.json'))
reg = sorted(reg, key=lambda r: (-r['missing_area_per_mille']))
sel = reg[int(sys.argv[2]):int(sys.argv[3])]
tiles = []
TW, TH = 480, 320
for r in sel:
    pdf, e = r['pdf'], r['edge']
    a = SC.load4(pdf)
    lab = np.array(Image.open('%s/masks/p%02d_edge_mask.png' % (SC.SP, pdf)))
    k = 2 + 'LRTB'.index(e)
    m = (lab == k).astype(np.uint8)
    # largest connected missing component centre; for the crop use the component with the largest area, window TWxTH around its centroid-of-bbox
    n, cc, st, cen = cv2.connectedComponentsWithStats(m, connectivity=8)
    if n <= 1: continue
    j = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    x, y, w, h, _ = st[j]
    cx, cy = x + w // 2, y + h // 2
    x0 = int(min(max(cx - TW // 2, 0), a.shape[1] - TW)); y0 = int(min(max(cy - TH // 2, 0), a.shape[0] - TH))
    crop = a[y0:y0 + TH, x0:x0 + TW].copy()
    mm = m[y0:y0 + TH, x0:x0 + TW]
    cnts, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    crop = cv2.resize(crop, None, fx=1, fy=1)
    cv2.drawContours(crop, cnts, -1, (255, 0, 255), 1)
    im = Image.fromarray(crop); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 150, 12], fill=(0, 0, 0)); d.text((3, 1), 'p%d %s %s auto:%s' % (pdf, r['label'], e, r['strokes_cut']), fill=(255, 255, 0))
    tiles.append(np.array(im))
ncol = 4
nrow = (len(tiles) + ncol - 1) // ncol
sheet = np.full((nrow * (TH + 3), ncol * (TW + 3), 3), 60, np.uint8)
for i, t in enumerate(tiles):
    r_, c_ = divmod(i, ncol)
    sheet[r_ * (TH + 3):r_ * (TH + 3) + TH, c_ * (TW + 3):c_ * (TW + 3) + TW] = t
Image.fromarray(sheet).save(sys.argv[1], quality=90); print(sheet.shape)

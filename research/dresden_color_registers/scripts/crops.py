import sys, json
sys.path.insert(0, 'scripts')
from classes import *
from PIL import ImageDraw
OUT = '/mnt/project-files/dresden_color_registers/crops/'
summ = json.load(open('page_summary.json'))
key = json.load(open('flood_key.json'))
def lab(img, text):
    d = ImageDraw.Draw(img); d.rectangle([0, 0, img.size[0], 14], fill=(255, 255, 255)); d.text((3, 1), text, fill=(0, 0, 0)); return img
def wdl_sub(p):
    a = load_rgb(wdl_path(p)); x0, x1, y0, y1 = summ[str(p)]['rect']; return a[y0:y1, x0:x1]
# 1. flood palette swatches (photo)
a = load_rgb(UP + PHOTOS['IMG_2187'][0]); (x0, x1, y0, y1), m = leaf_mask(a); sub = a[y0:y1, x0:x1]
cls = classify(sub)
names = [('maroon', 0), ('orange', 1), ('turq_light', 3), ('turq_dark', 4), ('black_deep', 5), ('black_second', 6), ('gray_mid', 7), ('white_pale', 8)]
show = {'maroon': 'maroon', 'orange': 'orange', 'turq_light': 'turquoise light', 'turq_dark': 'turquoise dark', 'black_deep': 'black, fill level', 'black_second': 'black, line level', 'gray_mid': 'gray mid', 'white_pale': 'white / pale'}
sheet = Image.new('RGB', (8 * 260, 420), (255, 255, 255))
for i, (nm, k) in enumerate(names):
    rgb = key['photo'][nm]['rgb']
    sw = Image.new('RGB', (250, 120), tuple(rgb)); lab(sw, '%s  rgb %d %d %d' % (show[nm], rgb[0], rgb[1], rgb[2]))
    mk = (cls == k) & m
    dens = ndi.convolve(mk[::4, ::4].astype(np.int64), np.ones((32, 32), dtype=np.int64), mode='constant')
    j = int(np.argmax(dens)); cy, cx = (j // dens.shape[1]) * 4, (j % dens.shape[1]) * 4
    cy = min(max(cy, 140), sub.shape[0] - 140); cx = min(max(cx, 140), sub.shape[1] - 140)
    crop = Image.fromarray(sub[cy - 140:cy + 140, cx - 140:cx + 140].astype(np.uint8)).resize((250, 250))
    lab(crop, 'photo x%d y%d' % (cx + x0, cy + y0))
    sheet.paste(sw, (i * 260, 0)); sheet.paste(crop, (i * 260, 130))
    d = ImageDraw.Draw(sheet); d.text((i * 260 + 3, 385), 'share of leaf: %d per mille' % key['photo'][nm]['per_mille'], fill=(0, 0, 0))
sheet.save(OUT + 'C1_flood_palette_swatches.png')
# class map pair
cm = false_color(cls, m)
pair = Image.new('RGB', (sub.shape[1] // 4 * 2 + 10, sub.shape[0] // 4), (255, 255, 255))
pair.paste(Image.fromarray(sub.astype(np.uint8)).resize((sub.shape[1] // 4, sub.shape[0] // 4)), (0, 0))
pair.paste(Image.fromarray(cm).resize((sub.shape[1] // 4, sub.shape[0] // 4), Image.NEAREST), (sub.shape[1] // 4 + 10, 0))
pair.save(OUT + 'C1_flood_class_map.png')
# black levels crop: God L body (fill) and text band strokes (line)
Image.fromarray(sub[3500:4500, 700:1800].astype(np.uint8)).resize((550, 500)).save(OUT + 'C1_black_fill_level_godL.png')
Image.fromarray(sub[250:900, 0:1500].astype(np.uint8)).resize((750, 325)).save(OUT + 'C1_black_line_level_text_band.png')
# 2. recurrence sheets (WDL, densest window per page)
import csv
rows = {int(r['pdf_page']): r for r in csv.DictReader(open('per_page.csv'))}
KEYN = ['maroon', 'orange', 'turquoise_light', 'turquoise_dark', 'black_fill', 'black_line']
for c in KEYN:
    ps = sorted([p for p in rows if p != 78], key=lambda p: -int(rows[p][c + '_pm']))[:6]
    sh = Image.new('RGB', (6 * 210, 230), (255, 255, 255))
    for i, p in enumerate(ps):
        s = wdl_sub(p); cx, cy, _ = summ[str(p)]['densest'].get(c, [s.shape[1] // 2, s.shape[0] // 2, 0])
        cx = min(max(cx, 50), s.shape[1] - 50); cy = min(max(cy, 50), s.shape[0] - 50)
        im = Image.fromarray(s[cy - 50:cy + 50, cx - 50:cx + 50].astype(np.uint8)).resize((200, 200), Image.NEAREST)
        sh.paste(im, (i * 210, 25)); ImageDraw.Draw(sh).text((i * 210 + 2, 3), 'PDF %d %s: %s pm' % (p, rows[p]['forstemann'], rows[p][c + '_pm']), fill=(0, 0, 0))
    sh.save(OUT + 'C2_recurrence_%s.png' % c)
# 3. bright-white zones with 1880 panel placeholder
bz = json.load(open('bright_zones.json'))
for p in [24, 37, 39, 40, 3, 28, 66, 64, 78, 2]:
    s = wdl_sub(p); z = np.load('cls/bright_%02d.npy' % p)
    img = s.astype(np.uint8).copy(); e = z & ~ndi.binary_erosion(z, iterations=2); img[e] = (255, 0, 0)
    W2, H2 = img.shape[1], img.shape[0]
    panel = Image.new('RGB', (W2 * 2 + 20, H2 + 20), (255, 255, 255))
    panel.paste(Image.fromarray(s.astype(np.uint8)), (0, 20)); panel.paste(Image.fromarray(img), (W2 + 20, 20))
    d = ImageDraw.Draw(panel); d.text((3, 3), 'PDF %d %s as photographed' % (p, rows[p]['forstemann']), fill=(0, 0, 0)); d.text((W2 + 23, 3), 'bright-white zones outlined (red)', fill=(0, 0, 0))
    panel.save(OUT + 'C3_bright_zones_PDF%02d.png' % p)
# 4. thick black long forms
ex = json.load(open('extra.json'))
for r in ex['thick_black'][:6]:
    p = r['pdf_page']; s = wdl_sub(p).astype(np.uint8).copy(); im = Image.fromarray(s); d = ImageDraw.Draw(im)
    for b in r['boxes']: d.rectangle([b[0], b[1], b[2], b[3]], outline=(255, 0, 0), width=2)
    im.save(OUT + 'C2_thick_black_forms_PDF%02d.png' % p)
# 5. streams
a2 = load_rgb(UP + PHOTOS['IMG_2190'][0])
st = json.load(open('streams_photo.json'))
x0b, x1b, y0b, y1b = st['IMG_2190']['rect']
sh = Image.new('RGB', (4 * 260 + 2 * 260, 560), (255, 255, 255))
for i, t in enumerate(st['IMG_2190']['streams']):
    bx = t['bbox']; cx = (bx[0] + bx[2]) // 2 + x0b; cy = (bx[1] + bx[3]) // 2 + y0b
    hh = max((bx[3] - bx[1]) // 2 + 40, 150)
    cr = Image.fromarray(a2[cy - hh:cy + hh, cx - hh // 2:cx + hh // 2].astype(np.uint8)).resize((250, 500))
    sh.paste(cr, (i * 260, 40)); ImageDraw.Draw(sh).text((i * 260 + 2, 3), 'PDF 75 stream %d rgb %s' % (i + 1, t['mean_rgb']), fill=(0, 0, 0))
for i, t in enumerate(st['IMG_2187_columns']):
    bx = t['bbox']; cr = Image.fromarray(sub[bx[1]:bx[1] + 900, bx[0]:bx[2]].astype(np.uint8)).resize((250, 500))
    sh.paste(cr, ((4 + i) * 260, 40)); ImageDraw.Draw(sh).text(((4 + i) * 260 + 2, 3), 'PDF 78 column x%dpm light %s' % (t['x_pm'], t['light_rgb']), fill=(0, 0, 0)); ImageDraw.Draw(sh).text(((4 + i) * 260 + 2, 18), 'dots %s' % t['dark_rgb'], fill=(0, 0, 0))
sh.save(OUT + 'C5_turquoise_streams_PDF75_vs_PDF78.png')
# 6. PDF 64 red residue
Image.open('views/p64_red_residue.png').save(OUT + 'C3_PDF64_red_residue_stretch_0to40.png')
print('ok')

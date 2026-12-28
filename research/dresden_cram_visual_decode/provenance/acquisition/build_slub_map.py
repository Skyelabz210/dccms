import sys, glob, os, json, hashlib
import numpy as np
from PIL import Image
import cv2
Image.MAX_IMAGE_PIXELS = None
sp = sys.argv[1]
slub = sorted(glob.glob(f'{sp}/src/slub/slub_*.jpg'))
wdl = sorted(glob.glob(f'{sp}/shared/wdl_raw/wdl_pdf*.jpg'))
assert len(slub) == 78 and len(wdl) == 78, (len(slub), len(wdl))
def thumb_wdl(p, size=(171, 338)):
    return np.asarray(Image.open(p).convert('RGB').resize(size, Image.BILINEAR)).astype(np.int32)
def thumb_slub(p, size=(171, 338)):
    im = Image.open(p); full = im.size
    im.draft('RGB', (full[0]//8, full[1]//8))
    return full, np.asarray(im.convert('RGB').resize(size, Image.BILINEAR)).astype(np.int32)
W = [thumb_wdl(p) for p in wdl]
res = {}
sizes = set()
for p in slub:
    full, t = thumb_slub(p)
    sizes.add(full)
    d = [float(np.abs(t - w).mean()) for w in W]
    order = np.argsort(d)
    best, second = int(order[0]), int(order[1])
    sheet = int(os.path.basename(p).split('_')[1].split('.')[0])
    res[sheet] = dict(wdl_pdf=best + 1, mad=round(d[best], 3), second_pdf=second + 1, second_mad=round(d[second], 3), size=list(full))
pdfs = [v['wdl_pdf'] for v in res.values()]
print('SLUB image sizes seen:', sorted(sizes))
print('bijection sheet->pdf:', sorted(pdfs) == list(range(1, 79)))
off = [(s, v['wdl_pdf']) for s, v in res.items() if s != v['wdl_pdf']]
print('sheets whose pdf page != sheet index:', off if off else 'none (sheet n == WDL pdf page n for all 78)')
print('worst best-match MAD:', max(v['mad'] for v in res.values()), ' smallest margin to 2nd best:', min(round(v['second_mad'] - v['mad'], 3) for v in res.values()))
# geometric check: downscale SLUB to the WDL size and phase-correlate (luminance), a few pages
shifts = {}
for sheet in (1, 12, 24, 47, 50, 53, 60, 75, 78):
    pdfp = res[sheet]['wdl_pdf']
    s_im = Image.open(f'{sp}/src/slub/slub_{sheet:08d}.jpg'); full = s_im.size
    a = np.asarray(s_im.convert('L').resize((684, 1350), Image.LANCZOS)).astype(np.float32)
    b = np.asarray(Image.open(f'{sp}/shared/wdl_raw/wdl_pdf{pdfp:02d}.jpg').convert('L')).astype(np.float32)
    win = cv2.createHanningWindow((684, 1350), cv2.CV_32F)
    (dx, dy), resp = cv2.phaseCorrelate(b, a, win)
    shifts[sheet] = (round(dx, 3), round(dy, 3), round(resp, 3))
print('phase correlation WDL vs SLUB-downscaled (dx, dy in WDL px, response):')
for k, v in shifts.items(): print('  sheet', k, v)
fx = np.mean([v['size'][0] for v in res.values()]) / 684
fy = np.mean([v['size'][1] for v in res.values()]) / 1350
print('mean scale SLUB/WDL: x', round(fx, 4), ' y', round(fy, 4))
json.dump(res, open(f'{sp}/shared/slub_map.json', 'w'), indent=1)
with open(f'{sp}/shared/slub_sha256.txt', 'w') as f:
    for p in slub:
        f.write(hashlib.sha256(open(p, 'rb').read()).hexdigest() + '  ' + os.path.basename(p) + '\n')
print('wrote slub_map.json and slub_sha256.txt')

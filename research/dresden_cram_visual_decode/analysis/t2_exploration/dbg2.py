import sys, time
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
from PIL import Image, ImageDraw
import edge_lib as E

def overlay(pdf, scale=2, prior=None):
    t0 = time.time()
    r = E.analyse(pdf, keep=True, prior=prior)
    a, miss, quad = r['a'], r['miss'], r['quad']
    img = a.copy()
    img[miss] = (0.45 * img[miss] + 0.55 * np.array([255, 0, 0])).astype(np.uint8)
    cv2.polylines(img, [np.round(quad).astype(np.int32)], True, (255, 255, 0), 1)
    H, W = img.shape[:2]
    for (y, x) in r['bandsL']:
        cv2.circle(img, (int(x), int(y)), 2, (0, 255, 0), -1)
    for (y, x) in r['bandsR']:
        cv2.circle(img, (int(x), int(y)), 2, (0, 255, 0), -1)
    im = Image.fromarray(img).resize((W // scale, H // scale), Image.BILINEAR)
    d = ImageDraw.Draw(im); d.text((6, 4), 'p%d L:%s R:%s' % (pdf, r['basis']['L'][0], r['basis']['R'][0]), fill=(255, 255, 0))
    Er = r['E']
    print(pdf, 'quad W %d H %d leaf %d |' % (r['Wq'], r['Hq'], r['leaf_per_mille']),
          ' | '.join('%s %s miss %d notch %d run %d' % (e, Er[e]['flag'], Er[e]['missing_per_mille'], Er[e]['notch'], Er[e]['run']) for e in E.EDGES),
          'bands', r['n_bands'], 'nancols', r['nan_cols'], '%.1fs' % (time.time() - t0), flush=True)
    return im

if __name__ == '__main__':
    pages = [int(x) for x in sys.argv[2].split(',')]
    ncol = int(sys.argv[3]) if len(sys.argv) > 3 else len(pages)
    ims = [overlay(p) for p in pages]
    w, h = ims[0].size
    nrow = (len(ims) + ncol - 1) // ncol
    sheet = Image.new('RGB', (ncol * (w + 4), nrow * (h + 4)), (90, 0, 90))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % ncol) * (w + 4), (i // ncol) * (h + 4)))
    sheet.save(sys.argv[1], quality=88); print(sheet.size)

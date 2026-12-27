import sys, time, pickle
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
from PIL import Image, ImageDraw
import edge_lib as E
PR = pickle.load(open('/tmp/claude-0/s/781055622031/scratchpad/work/t2/res_all2.pkl', 'rb'))
prior = PR['prior']; RES = PR['res']
def overlay(pdf, scale=2):
    r = E.analyse(pdf, keep=True, prior=prior)
    a, miss, quad = r['a'], r['miss'], r['quad']
    img = a.copy()
    img[miss] = (0.45 * img[miss] + 0.55 * np.array([255, 0, 0])).astype(np.uint8)
    cv2.polylines(img, [np.round(quad).astype(np.int32)], True, (255, 255, 0), 1)
    H, W = img.shape[:2]
    im = Image.fromarray(img).resize((W // scale, H // scale), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    Er = r['E']
    d.text((6, 4), 'p%d  ' % pdf + ' '.join('%s:%s' % (e, Er[e]['flag']) for e in E.EDGES), fill=(255, 255, 0))
    return im
if __name__ == '__main__':
    pages = [int(x) for x in sys.argv[2].split(',')]
    ncol = int(sys.argv[3]) if len(sys.argv) > 3 else len(pages)
    scale = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    ims = [overlay(p, scale) for p in pages]
    w, h = ims[0].size
    nrow = (len(ims) + ncol - 1) // ncol
    sheet = Image.new('RGB', (ncol * (w + 4), nrow * (h + 4)), (90, 0, 90))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % ncol) * (w + 4), (i // ncol) * (h + 4)))
    sheet.save(sys.argv[1], quality=88); print(sheet.size)

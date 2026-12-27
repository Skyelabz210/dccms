import sys, time
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
from PIL import Image
import edge_lib as E
SP = '/tmp/claude-0/s/781055622031/scratchpad/work/t2'

def overlay(pdf, scale=2):
    t0 = time.time()
    r = E.analyse(pdf, keep=True)
    a, P, F, M = r['a'], r['P'], r['F'], r['M']
    H, W = P['H'], P['W']
    img = a.copy()
    # tint missing region inside rectangle (red) and outside the rect leaf (blue-ish)
    c, s = F['c'], F['s']
    rect = np.array([E.from_uv(u, v, c, s) for (u, v) in ((F['uL'], F['vT']), (F['uR'], F['vT']), (F['uR'], F['vB']), (F['uL'], F['vB']))], np.float32)
    rm = np.zeros((H, W), np.uint8); cv2.fillPoly(rm, [np.round(rect).astype(np.int32)], 1)
    miss = (rm == 1) & (~M)
    img[miss] = (0.5 * img[miss] + 0.5 * np.array([255, 0, 0])).astype(np.uint8)
    # profiles
    for y in range(H):
        for xx, col in ((F['xL'][y], (0, 255, 0)), (F['xR'][y], (0, 255, 0))):
            if not np.isnan(xx): img[y, int(xx)] = col
    for x in range(W):
        for yy in (F['yT'][x], F['yB'][x]):
            if not np.isnan(yy): img[int(yy), x] = (0, 255, 255)
    cv2.polylines(img, [np.round(rect).astype(np.int32)], True, (255, 255, 0), 1)
    im = Image.fromarray(img).resize((W // scale, H // scale), Image.BILINEAR)
    print(pdf, 'rect', r['Wr'], r['Hr'], 'phi_deg %.2f' % np.degrees(r['phi']), 'leaf/rect %d' % r['leaf_per_mille'],
          ' '.join('%s: miss %d notch %d run %d' % (e, r['E'][e]['missing_per_mille'], r['E'][e]['notch'], r['E'][e]['run']) for e in E.EDGES),
          'novalley L %.2f R %.2f' % (P['novalley_L'].mean(), P['novalley_R'].mean()), '%.1fs' % (time.time() - t0))
    return im

if __name__ == '__main__':
    pages = [int(x) for x in sys.argv[2].split(',')]
    ims = [overlay(p) for p in pages]
    w, h = ims[0].size
    ncol = int(sys.argv[3]) if len(sys.argv) > 3 else len(ims)
    nrow = (len(ims) + ncol - 1) // ncol
    sheet = Image.new('RGB', (ncol * (w + 4), nrow * (h + 4)), (90, 0, 90))
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % ncol) * (w + 4), (i // ncol) * (h + 4)))
    sheet.save(sys.argv[1], quality=88); print(sheet.size)

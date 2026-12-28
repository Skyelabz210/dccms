import sys
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
sys.path.insert(0, '/tmp/claude-0/s/781055622031/scratchpad/work/t2')
import numpy as np, cv2
from PIL import Image
import edge_lib as E
def render(pdf, x0, y0, x1, y1, zoom=3):
    r = E.analyse(pdf, keep=True)
    a, P, F, M = r['a'], r['P'], r['F'], r['M']
    img = a.copy()
    H, W = P['H'], P['W']
    c, s = F['c'], F['s']
    rect = np.array([E.from_uv(u, v, c, s) for (u, v) in ((F['uL'], F['vT']), (F['uR'], F['vT']), (F['uR'], F['vB']), (F['uL'], F['vB']))], np.float32)
    crop = img[y0:y1, x0:x1]
    im = cv2.resize(crop, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST)
    # draw boundaries on the zoomed image
    for y in range(y0, y1):
        for arr, col in ((F['xL'], (0, 255, 0)), (F['xR'], (0, 255, 0))):
            xx = arr[y]
            if not np.isnan(xx) and x0 <= xx < x1:
                cv2.circle(im, (int((xx - x0 + 0.5) * zoom), int((y - y0 + 0.5) * zoom)), 1, col, -1)
        for arr, col in ((P['sl'], (255, 0, 255)), (P['sr'], (255, 0, 255))):
            xx = arr[y]
            if x0 <= xx < x1:
                cv2.circle(im, (int((xx - x0 + 0.5) * zoom), int((y - y0 + 0.5) * zoom)), 1, col, -1)
    for x in range(x0, x1):
        for arr in (F['yT'], F['yB']):
            yy = arr[x]
            if not np.isnan(yy) and y0 <= yy < y1:
                cv2.circle(im, (int((x - x0 + 0.5) * zoom), int((yy - y0 + 0.5) * zoom)), 1, (0, 255, 255), -1)
    pts = ((rect - np.array([x0, y0])) * zoom).astype(np.int32)
    cv2.polylines(im, [pts], True, (255, 255, 0), 1)
    return im
if __name__ == '__main__':
    pdf = int(sys.argv[2]); x0, y0, x1, y1 = [int(v) for v in sys.argv[3:7]]; z = int(sys.argv[7]) if len(sys.argv) > 7 else 3
    im = render(pdf, x0, y0, x1, y1, z)
    Image.fromarray(im).save(sys.argv[1], quality=92); print(im.shape)

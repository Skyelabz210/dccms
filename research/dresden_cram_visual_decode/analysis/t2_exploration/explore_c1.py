import sys, numpy as np, cv2
from scipy import ndimage as ndi
SP = '/tmp/claude-0/s/781055622031/scratchpad/work/t2'

def seg(pdf, T=75, open_k=5):
    a = np.load(f'{SP}/cache4/p{pdf:02d}.npy')
    g = a.astype(np.float32).mean(axis=2)
    gs = cv2.GaussianBlur(g, (0, 0), 1.5)
    F = (gs >= T).astype(np.uint8)
    if open_k:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (open_k, open_k))
        F = cv2.morphologyEx(F, cv2.MORPH_OPEN, k)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(F, connectivity=4)
    # choose the component that contains the most pixels in the central window
    H, W = F.shape
    cw = lab[H // 4: 3 * H // 4, W // 3: 2 * W // 3]
    cnt = np.bincount(cw.ravel(), minlength=n)
    cnt[0] = 0
    best = int(cnt.argmax())
    M = (lab == best)
    M = ndi.binary_fill_holes(M)
    return a, g, M, F

if __name__ == '__main__':
    for pdf in [int(x) for x in sys.argv[1].split(',')]:
        a, g, M, F = seg(pdf)
        ys, xs = np.nonzero(M)
        cnts, _ = cv2.findContours(M.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        c = max(cnts, key=cv2.contourArea)
        hull = cv2.convexHull(c)
        (cx, cy), (w, h), ang = cv2.minAreaRect(hull)
        print(pdf, 'area', int(M.sum()), 'bbox x', xs.min(), xs.max(), 'y', ys.min(), ys.max(), 'minrect', round(cx), round(cy), round(w), round(h), round(ang, 1))

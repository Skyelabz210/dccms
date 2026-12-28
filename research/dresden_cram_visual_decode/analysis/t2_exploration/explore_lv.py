import sys
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
import edge_lib as E, slub_cache as SC
def lv_profiles(a, lvmin=120, bridge=11):
    sm = E.smooth_rgb(a)
    R, G, B = sm[..., 0], sm[..., 1], sm[..., 2]
    g = (R + G + B) / 3.0
    Mo = ((g < 90) & ((R - B) < 40)).astype(np.uint8)
    H, W = Mo.shape
    kc = cv2.getStructuringElement(cv2.MORPH_RECT, (1, bridge))
    Mc = cv2.morphologyEx(Mo, cv2.MORPH_CLOSE, kc)
    ko = cv2.getStructuringElement(cv2.MORPH_RECT, (1, lvmin))
    LV = cv2.morphologyEx(Mc, cv2.MORPH_OPEN, ko)
    return Mo, LV
if __name__ == '__main__':
    for pdf in (10, 13, 18, 1, 48, 23, 7):
        a = SC.load4(pdf)
        Mo, LV = lv_profiles(a)
        H, W = Mo.shape
        xl = np.full(H, np.nan); xr = np.full(H, np.nan)
        for y in range(H):
            idx = np.nonzero(LV[y, 20:200])[0]
            if len(idx): xl[y] = 20 + idx[-1] + 1
            idx = np.nonzero(LV[y, 768:948])[0]
            if len(idx): xr[y] = 768 + idx[0] - 1
        obsL = np.mean(~np.isnan(xl[100:1800])); obsR = np.mean(~np.isnan(xr[100:1800]))
        print(pdf, 'LV observed rows L %.2f R %.2f' % (obsL, obsR), 'xL pct', np.nanpercentile(xl, [5, 50, 95]).round(), 'xR pct', np.nanpercentile(xr, [5, 50, 95]).round())

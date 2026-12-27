import sys, math
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
import edge_lib as E, slub_cache as SC

BH = 64
def band_valley(dark, x0, x1, bh=BH, thr=0.5):
    H = dark.shape[0]
    res = []
    for y0 in range(0, H - bh + 1, bh):
        Db = dark[y0:y0 + bh, x0:x1].mean(axis=0)
        # smooth over 3 columns
        Ds = np.convolve(Db, np.ones(3) / 3, mode='same')
        k = int(Ds.argmax())
        res.append((y0 + bh // 2, x0 + k, float(Ds[k])))
    return res

if __name__ == '__main__':
    print('pdf | L: valid bands/total, median x, MAD | R: valid, median x, MAD')
    for pdf in range(1, 79):
        a = SC.load4(pdf)
        sm = E.smooth_rgb(a)
        R, G, B = sm[..., 0], sm[..., 1], sm[..., 2]
        g = (R + G + B) / 3.0
        dark = ((g < 80) & ((R - B) < 35)).astype(np.float32)
        out = [pdf]
        for (x0, x1) in ((20, 170), (798, 948)):
            r = band_valley(dark, x0, x1)
            # only bands within the page rows (skip the first and last 2 bands)
            r = r[2:-2]
            val = [t for t in r if t[2] >= 0.5]
            xs_ = np.array([t[1] for t in val], float)
            if len(xs_):
                med = np.median(xs_); mad = np.median(np.abs(xs_ - med))
            else:
                med = mad = float('nan')
            out += [len(val), len(r), med, mad]
        print('%3d | L %2d/%2d  x %5.0f  mad %4.1f | R %2d/%2d  x %5.0f  mad %4.1f' % tuple(out), flush=True)

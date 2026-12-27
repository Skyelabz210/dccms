import sys, math
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
import edge_lib as E, slub_cache as SC

def tb_lines(P):
    H, W = P['H'], P['W']
    xs = np.arange(W, dtype=np.float64)
    yT, yB = E.medfilt1(P['yT'], 7), E.medfilt1(P['yB'], 7)
    sel = (xs > 0.15 * W) & (xs < 0.85 * W)
    yT = np.where(sel, yT, np.nan); yB = np.where(sel, yB, np.nan)
    fT = E.ransac_line(xs, yT, prefer='min', seed=3)
    fB = E.ransac_line(xs, yB, prefer='max', seed=4)
    return fT, fB

rows = []
for pdf in range(1, 79):
    a = SC.load4(pdf)
    P = E.profiles(a)
    fT, fB = tb_lines(P)
    if fT is None or fB is None:
        print("page", pdf, "RANSAC None", fT is None, fB is None, "nT", int((~np.isnan(P["yT"])).sum()), "nB", int((~np.isnan(P["yB"])).sum()), flush=True)
        continue
    sT, sB = fT[1], fB[1]
    s = 0.5 * (sT + sB)         # y = b + s x  -> tilt angle atan(s) ; rotate image by -angle... 
    ang = math.degrees(math.atan(s))
    H, W = P['H'], P['W']
    # rotate image so that the horizontal edges become horizontal: rotate about the centre by angle (cv2 positive = counter-clockwise)
    Mrot = cv2.getRotationMatrix2D((W / 2, H / 2), ang, 1.0)
    sm = E.smooth_rgb(a)
    rot = cv2.warpAffine(sm, Mrot, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    R, G, B = rot[..., 0], rot[..., 1], rot[..., 2]
    g = (R + G + B) / 3.0
    dark = ((g < 75) & ((R - B) < 35)).astype(np.float32)
    # rows of the page in rotated frame: use the T/B line offsets at the centre
    yT0 = fT[0] + sT * (W / 2); yB0 = fB[0] + sB * (W / 2)
    r0, r1 = int(yT0 + 0.12 * (yB0 - yT0)), int(yT0 + 0.88 * (yB0 - yT0))
    D = dark[r0:r1].mean(axis=0)
    out = [pdf, round(ang, 2), int(yT0), int(yB0), round(abs(sT - sB) * 1000, 1)]
    # left: scanning from x=170 outward (decreasing x): first column with D >= 0.4
    for side, (x0, x1) in (('L', (20, 170)), ('R', (798, 948))):
        seg = D[x0:x1]
        if side == 'L':
            idx = [x for x in range(x1 - 1, x0 - 1, -1) if D[x] >= 0.4]
            xs_ = idx[0] if idx else -1
        else:
            idx = [x for x in range(x0, x1) if D[x] >= 0.4]
            xs_ = idx[0] if idx else -1
        out += [xs_, int(100 * seg.max()), x0 + int(seg.argmax())]
    rows.append(out)
    print('%3d tilt %6.2f  yT %4d yB %4d |sT-sB|*1e3 %4.1f | L first>=.4 at %4d  Dmax %3d%% at %4d | R first>=.4 at %4d  Dmax %3d%% at %4d' % tuple(out), flush=True)

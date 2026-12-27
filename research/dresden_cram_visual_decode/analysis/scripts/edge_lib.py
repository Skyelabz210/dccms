"""Leaf silhouette, quadrilateral fit and edge-loss measures for the SLUB photographs (part C1).  T2 measurement code.

All work is done on the 1/4-scale area-averaged image (968 x 1912, slub_cache.load4); coordinates are reported in SLUB px
(x_slub = 4 x + 1.5, y_slub = 4 y + 1.5 for a coarse pixel centre).  Floats are used inside; every reported figure is an
integer or a per-mille integer.

WHAT THE PHOTOGRAPH SHOWS (seen by eye on all 78 pages, see edge_loss.md): tan card mat all round the frame, a thin black mount
strip between mat and leaf at top and bottom, the leaf itself, and on the left and right the neighbouring leaves of the folded
strip.  The top and bottom of the leaf are true silhouette edges against the black mount / mat.  The left and right edges are
folds: where the fold is open a dark valley (black mount showing) separates the leaf from its neighbour, where it is closed the
leaf continues into the neighbour and there is no silhouette to measure.

RULE (fixed thresholds, written down before the full run)
 smoothing        Gaussian sigma 1.5 on each of R, G, B (1/4-scale pixels); g = mean of smoothed R, G, B
 mount-like       g < 115 and -6 <= (R - B) < 40  (black mount, its tan-brown shadow band, deep fold shadow; blue pigment, B > R, is
                  excluded; black ink is mount-like too but is only met inside the leaf)
 leaf-like        not mount-like
 mat-like         g >= 150 and (R - B) >= 28   (the tan card; met only from the image border inwards, top and bottom)
 sustained        K = 8 consecutive coarse pixels (32 SLUB px)
 top / bottom     per column from the image border inwards: skip the mat (3 consecutive non-mat-like pixels end it), the leaf
                  edge is the first position from which K consecutive pixels are leaf-like.  Profile median filter width 7.
 left / right     rows between the median top and bottom edge are cut into bands of 64 rows; in a band the mount-like fraction
                  of each column in the window x 20..125 (left) / 798..948 (right) is smoothed over 3 columns; the band has a
                  valley when some columns reach 0.5; of the groups of such columns that are at least 4 columns wide the one whose
                  page-side end is nearest to the prior valley position (76 left, 879.5 right) gives the band's edge (that end).  An edge line is the Hough line (|slope| <= 0.02, tolerance 5 px) through the
                  band edges, needs >= 6 bands; fewer -> basis 'closed' (the fold is closed: no silhouette, flag 'na').
 edge lines       top and bottom: two lines with one common slope (|slope| <= 0.02, tolerance 6 px), the slope that maximises the sum of
                  the two inlier fractions; each line is the most populated window of the profile, ties go to the outermost.
 quadrilateral    intersection of the four edge lines (a closed left / right edge uses the median valley position of the pages
                  that have one, basis 'prior': the corner x values are then only +-10 px good (1/4 scale))
 leaf mask        column spans of the top / bottom profiles AND (for open edges) row spans between the left / right leaf edges
 missing area     pixels of the quadrilateral that are not leaf mask; each pixel belongs to the edge nearest to it in units of
                  the page dimension
 displacement     top / bottom: leaf edge minus edge line per column; left / right: in rows where the leaf is present at 40 px
                  from the line, the mount-like run from the line (minus 8 px) inwards, i.e. how far the leaf edge lies inside
                  the line; median filtered (width 9)
 notch            largest displacement, per mille of the page width (L, R) or height (T, B)
 displaced run    longest contiguous stretch with displacement > 15 per mille of the page dimension, per mille of the edge length
 EDGE_LOSS        yes when displaced run >= 80 per mille AND notch >= 15 per mille; 'no' when below; 'na' when the edge is closed
"""
import math

import cv2
import numpy as np

import slub_cache as SC

K = 8
T_MOUNT = 115
RB_MOUNT = 40
RB_MOUNT_LO = -6          # blue pigment (B > R) is not mount
T_MAT, RB_MAT = 150, 28
BH = 64                  # band height for the left / right valley search
VALLEY_FRAC = 0.5
VALLEY_MIN_W = 4
WIN_L = (20, 125)
WIN_R = (798, 948)
TOL_TB = 6
TOL_LR = 5
SLOPE_MAX = 0.02
MIN_BANDS = 6
FLAG_RUN = 80            # per mille of the edge length
FLAG_DEPTH = 15          # per mille of the page dimension
DISP = 15                # per mille of the page dimension: the displacement that counts as displaced
EDGES = ('L', 'R', 'T', 'B')
PRIOR_X = {'L': 76.0, 'R': 879.5}      # median valley position of the 67 pages that have one in a first pass (1/4-scale px)
INSET = 8                # start of the inward scan at a left / right line, px outside the line


# ------------------------------------------------------------------ low level helpers
def smooth_rgb(a):
    f = a.astype(np.float32)
    return np.stack([cv2.GaussianBlur(f[..., i], (0, 0), 1.5) for i in range(3)], axis=-1)


def sustained(mask, k, axis):
    """True where the k pixels starting here (along +axis) are all True."""
    m = mask.astype(np.float32)
    if axis == 1:
        c = cv2.boxFilter(m, -1, (k, 1), anchor=(0, 0), normalize=True, borderType=cv2.BORDER_CONSTANT)
    else:
        c = cv2.boxFilter(m, -1, (1, k), anchor=(0, 0), normalize=True, borderType=cv2.BORDER_CONSTANT)
    return c > 0.999


def medfilt1(v, w):
    """median filter that ignores NaN"""
    out = np.full(len(v), np.nan)
    h = w // 2
    for i in range(len(v)):
        s = v[max(0, i - h):i + h + 1]
        s = s[~np.isnan(s)]
        if len(s):
            out[i] = np.median(s)
    return out


def hough_line(t, v, tol, prefer, slope_max=SLOPE_MAX, nsl=41):
    """v = a + s t with |s| <= slope_max, exhaustive over a slope grid; most inliers (|res| <= tol), ties -> outermost
    (prefer 'min': smaller a, 'max': larger a).  returns (a, s, inlier mask over the input) or None"""
    ok = ~np.isnan(v)
    tt, vv = t[ok].astype(np.float64), v[ok].astype(np.float64)
    n = len(tt)
    if n < 5:
        return None
    t0 = float(tt.mean())
    best = None
    for s in np.linspace(-slope_max, slope_max, nsl):
        b = vv - s * (tt - t0)
        bs = np.sort(b)
        lo = np.searchsorted(bs, bs - tol, side='left')
        hi = np.searchsorted(bs, bs + tol, side='right')
        cnt = hi - lo
        m = cnt.max()
        cand = np.nonzero(cnt == m)[0]
        # outermost among the best: smallest / largest centre of the cluster
        cen = np.array([0.5 * (bs[lo[i]] + bs[hi[i] - 1]) for i in cand])
        j = int(np.argmin(cen) if prefer == 'min' else np.argmax(cen))
        key = (int(m), -cen[j] if prefer == 'min' else cen[j])
        if best is None or key > best[0]:
            best = (key, s, cen[j])
    _, s, c = best
    res = vv - (c + s * (tt - t0))
    inl = np.abs(res) <= tol
    if inl.sum() >= 5:
        A = np.stack([np.ones(int(inl.sum())), tt[inl] - t0], axis=1)
        c, s = np.linalg.lstsq(A, vv[inl], rcond=None)[0]
        inl = np.abs(vv - (c + s * (tt - t0))) <= tol
    a = c - s * t0
    full = np.zeros(len(v), bool)
    full[np.nonzero(ok)[0]] = inl
    return a, s, full


# ------------------------------------------------------------------ pixel classes
def prep(a):
    sm = smooth_rgb(a)
    R, G, B = sm[..., 0], sm[..., 1], sm[..., 2]
    g = (R + G + B) / 3.0
    mount = (g < T_MOUNT) & ((R - B) < RB_MOUNT) & ((R - B) >= RB_MOUNT_LO)
    leaf = ~mount
    mat = (g >= T_MAT) & ((R - B) >= RB_MAT)
    H, W = g.shape
    okR = sustained(leaf, K, 1)          # leaf-like for K pixels starting here, going right
    okL = np.zeros_like(okR)             # leaf-like for K pixels ending here, going left
    okL[:, K - 1:] = okR[:, :W - K + 1]
    okD = sustained(leaf, K, 0)          # K pixels starting here, going down
    okU = np.zeros_like(okD)
    okU[K - 1:, :] = okD[:H - K + 1, :]
    return dict(g=g, mount=mount, mat=mat, okR=okR, okL=okL, okD=okD, okU=okU, H=H, W=W)


def tb_profiles(Q):
    H, W = Q['H'], Q['W']
    mat, okD, okU = Q['mat'], Q['okD'], Q['okU']
    yT = np.full(W, np.nan)
    yB = np.full(W, np.nan)
    ymax = int(0.14 * H)
    for x in range(W):
        col = mat[:, x]
        nm = ~col[:ymax + 3]
        run = nm[:-2] & nm[1:-1] & nm[2:]
        hit = np.nonzero(run)[0]
        if len(hit):
            ym = int(hit[0])
            h2 = np.nonzero(okD[ym:H // 2, x])[0]
            if len(h2):
                yT[x] = ym + h2[0]
        col = mat[::-1, x]
        nm = ~col[:ymax + 3]
        run = nm[:-2] & nm[1:-1] & nm[2:]
        hit = np.nonzero(run)[0]
        if len(hit):
            lo = H - 1 - int(hit[0])
            h2 = np.nonzero(okU[H // 2:lo + 1, x])[0]
            if len(h2):
                yB[x] = H // 2 + h2[-1]
    return medfilt1(yT, 7), medfilt1(yB, 7)


def lr_bands(Q, side, y_lo, y_hi):
    """band edges (y_centre, x_edge) of the dark fold valley; x_edge is the last leaf pixel on the page side"""
    mount = Q['mount']
    x0, x1 = WIN_L if side == 'L' else WIN_R
    out = []
    y = int(math.ceil(y_lo))
    while y + BH <= y_hi:
        Db = mount[y:y + BH, x0:x1].mean(axis=0)
        Ds = np.convolve(np.pad(Db, 1, mode='edge'), np.ones(3) / 3, mode='valid')
        hit = Ds >= VALLEY_FRAC
        groups = []
        i = 0
        while i < len(hit):
            if hit[i]:
                j = i
                while j + 1 < len(hit) and hit[j + 1]:
                    j += 1
                if j - i + 1 >= VALLEY_MIN_W:
                    groups.append((i, j))
                i = j + 1
            else:
                i += 1
        if groups:
            # the group whose page-side end lies closest to the prior valley position (ties: page-most); this keeps a painted dark
            # frame line inside the page (pdf 78) from being taken for the fold valley
            def end(gr):
                return x0 + (gr[1] + 1 if side == 'L' else gr[0] - 1)
            pr = PRIOR_X[side]
            i, j = min(groups, key=lambda gr: (abs(end(gr) - pr), -end(gr) if side == 'L' else end(gr)))
            xe = end((i, j))
            out.append((y + BH / 2.0, float(xe)))
        y += BH
    return out


def _best_cluster(b, tol, prefer):
    """most-populated window of width 2 tol among the values b; ties -> outermost; returns (count, centre)"""
    bs = np.sort(b)
    lo = np.searchsorted(bs, bs - tol, side='left')
    hi = np.searchsorted(bs, bs + tol, side='right')
    cnt = hi - lo
    m = int(cnt.max())
    cand = np.nonzero(cnt == m)[0]
    cen = np.array([0.5 * (bs[lo[i]] + bs[hi[i] - 1]) for i in cand])
    j = int(np.argmin(cen) if prefer == 'min' else np.argmax(cen))
    return m, float(cen[j])


def joint_tb(xs, vT, vB, tol=TOL_TB, slope_max=SLOPE_MAX, nsl=41):
    """top and bottom lines with one common slope: the slope that maximises (inlier fraction top + inlier fraction bottom);
    ties -> the smaller |slope|.  returns ((a, s, inl), (a, s, inl)) in the form y = a + s x"""
    okT, okB = ~np.isnan(vT), ~np.isnan(vB)
    if okT.sum() < 5 or okB.sum() < 5:
        return None, None
    x0 = float(xs[okT | okB].mean())
    best = None
    for s in sorted(np.linspace(-slope_max, slope_max, nsl), key=abs):
        mT, cT = _best_cluster(vT[okT] - s * (xs[okT] - x0), tol, 'min')
        mB, cB = _best_cluster(vB[okB] - s * (xs[okB] - x0), tol, 'max')
        sc = mT / okT.sum() + mB / okB.sum()
        if best is None or sc > best[0] + 1e-9:
            best = (sc, s, cT, cB)
    _, s, cT, cB = best
    out = []
    for v, ok, c in ((vT, okT, cT), (vB, okB, cB)):
        inl = np.abs(v[ok] - (c + s * (xs[ok] - x0))) <= tol
        cc = c
        if inl.sum() >= 5:                      # refine the offset only (the slope is common)
            cc = float(np.median(v[ok][inl] - s * (xs[ok][inl] - x0)))
            inl = np.abs(v[ok] - (cc + s * (xs[ok] - x0))) <= tol
        full = np.zeros(len(v), bool)
        full[np.nonzero(ok)[0]] = inl
        out.append((cc - s * x0, s, full))
    return out[0], out[1]


def line_through(pts, tol, prefer):
    if len(pts) < MIN_BANDS:
        return None
    t = np.array([p[0] for p in pts])
    v = np.array([p[1] for p in pts])
    f = hough_line(t, v, tol, prefer)
    if f is None or int(f[2].sum()) < MIN_BANDS - 1:
        return None
    return f


def intersect(lv, lh):
    """vertical line x = a + s y, horizontal line y = b + r x  ->  point"""
    a, s = lv
    b, r = lh
    # x = a + s (b + r x) -> x (1 - s r) = a + s b
    x = (a + s * b) / (1 - s * r)
    return x, b + r * x


def analyse(pdf, keep=False, prior=None):
    a = SC.load4(pdf)
    Q = prep(a)
    H, W = Q['H'], Q['W']
    yT_raw, yB_raw = tb_profiles(Q)
    medT, medB = np.nanmedian(yT_raw), np.nanmedian(yB_raw)
    bandsL = lr_bands(Q, 'L', medT + 30, medB - 30)
    bandsR = lr_bands(Q, 'R', medT + 30, medB - 30)
    fL = line_through(bandsL, TOL_LR, 'min')
    fR = line_through(bandsR, TOL_LR, 'max')
    basis = {'L': 'valley' if fL else 'closed', 'R': 'valley' if fR else 'closed'}
    pr = prior or dict(L=(68.0, 0.0), R=(881.0, 0.0))
    lineL = (fL[0], fL[1]) if fL else pr['L']
    lineR = (fR[0], fR[1]) if fR else pr['R']
    # top / bottom lines on the columns between the left and right lines (inset 25 px)
    ym = 0.5 * (medT + medB)
    xl_mid = lineL[0] + lineL[1] * ym
    xr_mid = lineR[0] + lineR[1] * ym
    xs = np.arange(W, dtype=np.float64)
    colsel = (xs >= xl_mid + 25) & (xs <= xr_mid - 25)
    fT, fB = joint_tb(xs, np.where(colsel, yT_raw, np.nan), np.where(colsel, yB_raw, np.nan))
    if fT is None or fB is None:
        raise RuntimeError('no top/bottom line on page %d' % pdf)
    lineT, lineB = (fT[0], fT[1]), (fB[0], fB[1])
    TL = intersect(lineL, lineT)
    TR = intersect(lineR, lineT)
    BR = intersect(lineR, lineB)
    BL = intersect(lineL, lineB)
    quad = np.array([TL, TR, BR, BL], np.float64)
    qmask = np.zeros((H, W), np.uint8)
    cv2.fillPoly(qmask, [np.round(quad).astype(np.int32)], 1)
    qmask = qmask.astype(bool)
    qarea = int(qmask.sum())
    # ---- leaf mask: column spans (top / bottom profiles) and, for open edges, row spans
    yT_f, yB_f = yT_raw.copy(), yB_raw.copy()
    nan_cols = int(np.count_nonzero(np.isnan(yT_f[colsel]) | np.isnan(yB_f[colsel])))
    yy = np.arange(H, dtype=np.float64)[:, None]
    with np.errstate(invalid='ignore'):
        mc = (yy >= yT_f[None, :]) & (yy <= yB_f[None, :])
    mc |= np.isnan(yT_f)[None, :] & np.isnan(yB_f)[None, :]       # no information: do not call it missing
    # row edges at the left / right
    rows = np.arange(H)
    xedge = {}
    for side, ln in (('L', lineL), ('R', lineR)):
        xl = ln[0] + ln[1] * rows
        xedge[side] = np.full(H, np.nan)
        if basis[side] != 'valley':
            continue
        for y in range(H):
            if side == 'L':
                s0 = int(round(xl[y])) - INSET
                s0 = max(s0, 0)
                hit = np.nonzero(Q['okR'][y, s0:s0 + 200])[0]
                if len(hit):
                    xedge[side][y] = s0 + hit[0]
            else:
                s0 = int(round(xl[y])) + INSET
                s0 = min(s0, W - 1)
                lo = max(0, s0 - 200)
                hit = np.nonzero(Q['okL'][y, lo:s0 + 1])[0]
                if len(hit):
                    xedge[side][y] = lo + hit[-1]
    xs_ = np.arange(W)[None, :]
    mr = np.ones((H, W), bool)
    if basis['L'] == 'valley':
        with np.errstate(invalid='ignore'):
            mr &= (xs_ >= xedge['L'][:, None]) | np.isnan(xedge['L'])[:, None]
    if basis['R'] == 'valley':
        with np.errstate(invalid='ignore'):
            mr &= (xs_ <= xedge['R'][:, None]) | np.isnan(xedge['R'])[:, None]
    leafm = mc & mr
    miss = qmask & ~leafm
    # ---- partition of the missing area to the nearest edge in units of the page dimension
    jj, ii = np.mgrid[0:H, 0:W]
    def dist(line, vertical):
        p, s = line
        if vertical:       # x = p + s y
            return np.abs(ii - (p + s * jj)) / math.sqrt(1 + s * s)
        return np.abs(jj - (p + s * ii)) / math.sqrt(1 + s * s)
    Wq = 0.5 * (math.hypot(*(np.array(TR) - np.array(TL))) + math.hypot(*(np.array(BR) - np.array(BL))))
    Hq = 0.5 * (math.hypot(*(np.array(BL) - np.array(TL))) + math.hypot(*(np.array(BR) - np.array(TR))))
    dn = np.stack([dist(lineL, True) / Wq, dist(lineR, True) / Wq, dist(lineT, False) / Hq, dist(lineB, False) / Hq])
    owner = dn.argmin(axis=0)
    E = {}
    dims = {'L': Wq, 'R': Wq, 'T': Hq, 'B': Hq}
    # ---- displacement profiles
    prof = {}
    # top / bottom: leaf edge minus line, per column inside the quadrilateral span
    for e, ln, yraw in (('T', lineT, yT_raw), ('B', lineB, yB_raw)):
        x0 = int(math.ceil(max(TL[0], BL[0]))) if e == 'T' else int(math.ceil(max(TL[0], BL[0])))
        x1 = int(math.floor(min(TR[0], BR[0])))
        xx = np.arange(x0, x1 + 1)
        d = (yraw[xx] - (ln[0] + ln[1] * xx)) if e == 'T' else ((ln[0] + ln[1] * xx) - yraw[xx])
        prof[e] = np.where(np.isnan(d), 0.0, np.maximum(d, 0.0))
        prof[e + '_nan'] = int(np.isnan(d).sum())
    # left / right: mount-like run inward from the line, in rows where the leaf is present 40 px inside the line
    for e, ln, side in (('L', lineL, 'L'), ('R', lineR, 'R')):
        y0 = int(math.ceil(max(TL[1], TR[1]))) if True else 0
        y1 = int(math.floor(min(BL[1], BR[1])))
        ys_ = np.arange(y0, y1 + 1)
        d = np.zeros(len(ys_))
        if basis[e] == 'valley':
            for k, y in enumerate(ys_):
                xl = ln[0] + ln[1] * y
                xin = int(round(xl + (40 if e == 'L' else -40)))
                xin = min(max(xin, 0), W - 1)
                if not (yT_raw[xin] <= y <= yB_raw[xin]):         # leaf not present 40 px inside -> row belongs to T / B
                    d[k] = np.nan
                    continue
                if np.isnan(xedge[e][y]):
                    d[k] = 0.0
                else:
                    d[k] = max(0.0, (xedge[e][y] - xl) if e == 'L' else (xl - xedge[e][y]))
        else:
            d[:] = np.nan
        prof[e] = d
    for e in EDGES:
        p = prof[e]
        pf = medfilt1(p, 9)
        n = len(pf)
        dim = dims[e]
        if basis.get(e, 'valley') == 'closed' and e in ('L', 'R'):
            E[e] = dict(basis='closed', notch=0, run=0, run_px=0, edge_len=n, notch_px=0, flag='na', valley_bands=len(bandsL if e == 'L' else bandsR))
        else:
            over = np.nan_to_num(pf, nan=0.0) > DISP * dim / 1000.0
            best = cur = 0
            for v in over:
                cur = cur + 1 if v else 0
                best = max(best, cur)
            notch_px = float(np.nanmax(pf)) if np.isfinite(pf).any() else 0.0
            notch = int(round(1000 * notch_px / dim))
            run = int(round(1000 * best / n)) if n else 0
            flag = 'yes' if (run >= FLAG_RUN and notch >= FLAG_DEPTH) else 'no'
            E[e] = dict(basis='valley' if e in ('L', 'R') else 'silhouette', notch=notch, run=run, run_px=best, edge_len=n, notch_px=notch_px, flag=flag,
                        valley_bands=len(bandsL if e == 'L' else bandsR) if e in ('L', 'R') else -1)
    for k, e in enumerate(EDGES):
        m = int(np.count_nonzero(miss & (owner == k)))
        E[e]['missing'] = m
        E[e]['missing_per_mille'] = m * 1000 // qarea
    corners = [(int(round(4 * x + 1.5)), int(round(4 * y + 1.5))) for (x, y) in (TL, TR, BR, BL)]
    res = dict(pdf=pdf, corners=corners, E=E, basis=basis, qarea=qarea, nan_cols=nan_cols, Wq=Wq, Hq=Hq,
               leaf_per_mille=1000 - int(np.count_nonzero(miss)) * 1000 // qarea,
               lines=dict(L=lineL, R=lineR, T=lineT, B=lineB), n_bands=(len(bandsL), len(bandsR)))
    if keep:
        res.update(a=a, Q=Q, leafm=leafm, miss=miss, qmask=qmask, owner=owner, quad=quad, prof=prof, yT=yT_raw, yB=yB_raw,
                   xedge=xedge, bandsL=bandsL, bandsR=bandsR)
    return res

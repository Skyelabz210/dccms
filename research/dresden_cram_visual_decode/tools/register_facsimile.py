#!/usr/bin/env python3
"""register_facsimile.py - register the Forstemann plates (F1..F74) to the SLUB photographs (tool 2).

MEASUREMENT TOOLING, outside the owner's integer-only CRAM path: floats are fine in here and every number
this tool writes is a MEASURED BASELINE (rms residuals, overlaps, inlier counts), labelled as such.

CANONICAL FRAME = SLUB pixels (3874 x 7649).  For each plate the tool estimates the transform plate -> SLUB and
writes, under the registered-plate directory (default <scratch>/shared/fors_registered/):
    fors_FNN_slub.jpg   the plate warped into the full SLUB frame (white outside the plate)
    reg_FNN.json        method, matrix, mesh, inliers, rms residual (SLUB px), ink-overlap scores, status, notes
and R/tools/registration_table.csv (one row per page).

METHOD (documented; every constant is recorded in each reg_FNN.json under "params")
  1. Features: SIFT (OpenCV) on the plain grey image: plate at native size, photograph downscaled by 2.5
     (area filter); ratio test 0.8 on brute-force L2 matches.  (Local-contrast-normalised grey was tried:
     it gave fewer inliers on all 74 pages, so the plain grey is used.)
  2. Global affine plate -> SLUB by CONSTRAINED RANSAC (own vectorised implementation, MSAC cost, 20000 minimal
     3-point samples, inlier threshold 15 SLUB px) followed by least-squares refits.  Models are accepted only if
     physically plausible for this photographic set-up: scale 2.0-2.5 SLUB px per plate px on both axes,
     axis ratio 0.95-1.10, |rotation| <= 4 deg, |shear| <= 3 deg, plate centre within the central part of the frame.
     If no plausible model has >= 8 inliers the median geometry of the set is used (method = prior_geometry).
  3. Mesh (piecewise) refinement, only when the affine has >= 50 inliers: dense optical flow (OpenCV DIS) between
     black-hat ink-strength maps of the photograph and of the warped plate at half SLUB scale; the flow is weighted
     by local ink, Gaussian-smoothed (sigma 48 SLUB px first pass, 24 SLUB px later passes), clamped (24 / 12 SLUB px)
     and stored as a backward displacement grid (128 SLUB px spacing); up to 3 passes.  Every pass is ACCEPTED only
     if it improves the rms residual (or the inlier count) of the SIFT matches, which no flow step has seen: a
     held-out check on features, not on ink.  The first pass must lower the rms by >= 5 percent without losing more
     than 2 percent of the inliers; later passes by >= 1 percent (or add >= 3 percent inliers at <= 3 percent rms
     cost).  If the first pass fails the pure affine stays.  NOTE: the ink overlap of step 5 is NOT independent
     of this mesh stage (both look at ink), so the record also carries the overlap of the affine alone
     ("after_affine_only").  ECC affine refinement was tested on 4 pages: shifts <= 3 px (11 px on one page) and
     no overlap change beyond 0.02, so it is not part of the chain.
  4. Residual statistics: "inliers" = putative SIFT matches whose residual under the FINAL mapping is <= 20 SLUB px;
     "rms_residual_slub_px" = rms of those residuals.
  5. Independent measure (INK OVERLAP, not used by any fitting step): dark ink is extracted from both images at the
     SLUB scale by one fixed-threshold local-contrast rule: ink = (black-hat of the grey image with a 91 x 91 square
     kernel >= 60 grey levels, i.e. at least 60 levels darker than the local paper) and (grey <= 140); connected
     pieces < 300 px are dropped; the mask is thinned to 1-px centrelines (skimage skeletonize) and dilated by 3 px
     (7 px ribbons).  The rule was fixed from a 4-page exploration (F3, F12, F24, F50) before the full run.  Restricted to the page interior =
     the plate rectangle inset by 8 percent (x) and 4 percent (y) on each side, mapped by the transform under test.
     overlap = IoU of the two ribbon masks.  BEFORE = plate stretched to the full frame (no registration); AFTER =
     final registration; CONTROL = the same pipeline run on the plate of page F against the photograph of the next
     plate page F+1 (F-1 for F74).  The plain (un-thinned) blob IoU is reported as well ("fill_iou_*"): it does not
     separate wrong pages of similar layout, which is why the gate uses the thin version.
  6. Status: OK = inliers >= 50 and rms <= 15 SLUB px and overlap(after) >= 3 x overlap(control);
     WEAK = a plausible registration that fails one of those (inliers >= 20, rms <= 30, overlap(after) > overlap(before));
     MANUAL_NEEDED = otherwise.  A CONTROL "reaches OK" when it passes the feature part (inliers >= 50 and rms <= 15).
  7. Manual fallback: --manual --pages P --landmark SX SY PX PY (3 or more times) solves the affine by least squares.

Run with the isolated interpreter:
  /tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I register_facsimile.py --all --workers 4
  /tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I register_facsimile.py --pages 24 50
Pixel convention: pixel (i, j) has its centre at coordinate (i, j) (OpenCV); see facsimile_geometry.py.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')
import argparse  # noqa: E402
import csv  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np  # noqa: E402
import cv2  # noqa: E402
from PIL import Image  # noqa: E402

import facsimile_geometry as G  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
cv2.setNumThreads(1)

TOOL = 'register_facsimile.py v1'
W, H = G.FRAME_W, G.FRAME_H
CACHE_DIR = os.path.join(G.SCRATCH, 'work', 'regcache')
CSV_PATH = os.path.join(G.TOOLS_DIR, 'registration_table.csv')

PARAMS = {
    'sift': {'photo_downscale': 2.5, 'plate_downscale': 1.0, 'nfeatures': 8000, 'contrast_threshold': 0.01, 'ratio': 0.8},
    'ransac': {'iters': 20000, 'inlier_thr_slub_px': 15.0, 'lsq_rounds': 5, 'min_model_inliers': 8,
               'plausible': {'scale': [2.0, 2.5], 'axis_ratio': [0.95, 1.10], 'rot_deg': 4.0, 'shear_deg': 3.0,
                             'centre_x': [1500.0, 2300.0], 'centre_y': [3400.0, 4300.0]},
               'prior': {'sx': 2.239, 'sy': 2.278, 'cx': 1903.0, 'cy': 3821.0}},
    'inlier_tau_slub_px': 20.0,
    'mesh': {'work_downscale': 2.0, 'grid_step_slub_px': 128, 'weight_sigma_work_px': 6.0, 'blackhat_slub_px': 90,
             'min_affine_inliers': 50,
             'passes': [{'sigma_work_px': 24.0, 'clamp_work_px': 12.0}, {'sigma_work_px': 12.0, 'clamp_work_px': 6.0},
                        {'sigma_work_px': 12.0, 'clamp_work_px': 6.0}],
             'accept_first': {'rms_ratio_max': 0.95, 'inlier_ratio_min': 0.98},
             'accept_next': {'rms_ratio_max': 0.99, 'inlier_ratio_min': 0.995,
                             'or_inlier_ratio_min': 1.03, 'or_rms_ratio_max': 1.03}},
    'ink': {'blackhat_slub_px': 91, 'threshold': 60, 'grey_cap': 140, 'min_piece_px': 300, 'dilate_px': 3,
            'inset': [0.08, 0.04, 0.92, 0.96]},
    'status': {'ok_inliers': 50, 'ok_rms_slub_px': 15.0, 'ok_overlap_ratio': 3.0,
               'weak_inliers': 20, 'weak_rms_slub_px': 30.0},
}
FEAT_VERSION = 'v1'
# Named ink rules.  T60 is the PRIMARY rule (fixed from a 4-page exploration before the full run); T40 and T80 are
# sensitivity variants (--score-only --ink-rule T40) that never overwrite the registration records.
INK_RULES = {
    'T60': {'threshold': 60, 'grey_cap': 140, 'min_piece_px': 300},
    'T40': {'threshold': 40, 'grey_cap': 170, 'min_piece_px': 200},
    'T80': {'threshold': 80, 'grey_cap': 170, 'min_piece_px': 400},
}
PRIMARY_INK_RULE = 'T60'
INK_VERSION = ''


def set_ink_rule(name):
    global INK_VERSION
    PARAMS['ink'].update(INK_RULES[name])
    INK_VERSION = 'v2_' + hashlib.md5(json.dumps(PARAMS['ink'], sort_keys=True).encode()).hexdigest()[:8]
    return INK_VERSION


set_ink_rule(PRIMARY_INK_RULE)


# ====================================================================== image helpers

def read_rgb(path):
    with Image.open(path) as im:
        return np.asarray(im.convert('RGB')).copy()


def to_grey(rgb):
    return cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)


def f_to_pdf():
    key = G.load_page_key()
    return {int(r['f_number']): pdf for pdf, r in key.items() if r.get('f_number')}


def control_f(f_number):
    """The wrong-page control partner: F+1 (F-1 for the last plate F74)."""
    return f_number + 1 if f_number < 74 else f_number - 1


def _atomic_save_npz(path, **arrays):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = '%s.tmp%d.npz' % (path[:-4], os.getpid())
    np.savez(tmp, **arrays)
    os.replace(tmp, path)


def _atomic_save_png(path, arr):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = '%s.tmp%d.png' % (path[:-4], os.getpid())
    cv2.imwrite(tmp, arr)
    os.replace(tmp, path)


# ====================================================================== features

def compute_sift(grey, downscale):
    """SIFT keypoints/descriptors; coordinates returned in the pixel-centre frame of `grey` itself."""
    p = PARAMS['sift']
    if downscale != 1.0:
        w, h = int(round(grey.shape[1] / downscale)), int(round(grey.shape[0] / downscale))
        small = cv2.resize(grey, (w, h), interpolation=cv2.INTER_AREA)
        dx, dy = grey.shape[1] / float(w), grey.shape[0] / float(h)
    else:
        small, dx, dy = grey, 1.0, 1.0
    sift = cv2.SIFT_create(nfeatures=p['nfeatures'], contrastThreshold=p['contrast_threshold'])
    kps, desc = sift.detectAndCompute(small, None)
    pts = np.float64([k.pt for k in kps]).reshape(-1, 2)
    pts[:, 0] = (pts[:, 0] + 0.5) * dx - 0.5
    pts[:, 1] = (pts[:, 1] + 0.5) * dy - 0.5
    return pts.astype(np.float32), desc


def cached_features(kind, key, loader):
    path = os.path.join(CACHE_DIR, 'feat_%s_%s_%s.npz' % (FEAT_VERSION, kind, key))
    if os.path.exists(path):
        try:
            z = np.load(path)
            return z['pts'], z['desc']
        except Exception:
            pass
    grey = loader()
    pts, desc = compute_sift(grey, PARAMS['sift']['photo_downscale'] if kind == 'photo' else PARAMS['sift']['plate_downscale'])
    _atomic_save_npz(path, pts=pts, desc=desc)
    return pts, desc


def match_features(desc_plate, desc_photo):
    bf = cv2.BFMatcher(cv2.NORM_L2)
    m = bf.knnMatch(desc_plate, desc_photo, k=2)
    r = PARAMS['sift']['ratio']
    pairs = [(x[0].queryIdx, x[0].trainIdx) for x in m if len(x) == 2 and x[0].distance < r * x[1].distance]
    if not pairs:
        return np.zeros(0, int), np.zeros(0, int)
    a = np.array(pairs)
    return a[:, 0], a[:, 1]


# ====================================================================== affine geometry / RANSAC

def affine_params(M):
    M = np.asarray(M, dtype=np.float64)
    L = M[..., :, :2]
    sx = np.hypot(L[..., 0, 0], L[..., 1, 0])
    sy = np.hypot(L[..., 0, 1], L[..., 1, 1])
    rot = np.degrees(np.arctan2(L[..., 1, 0], L[..., 0, 0]))
    dot = L[..., 0, 0] * L[..., 0, 1] + L[..., 1, 0] * L[..., 1, 1]
    cosang = np.clip(dot / np.maximum(sx * sy, 1e-12), -1, 1)
    shear = 90.0 - np.degrees(np.arccos(cosang))
    det = L[..., 0, 0] * L[..., 1, 1] - L[..., 0, 1] * L[..., 1, 0]
    return sx, sy, rot, shear, det


def plausible_batch(M, plate_size):
    c = PARAMS['ransac']['plausible']
    M = np.asarray(M, dtype=np.float64)
    pw, ph = plate_size
    sx, sy, rot, shear, det = affine_params(M)
    cx = M[..., 0, 0] * (pw - 1) / 2.0 + M[..., 0, 1] * (ph - 1) / 2.0 + M[..., 0, 2]
    cy = M[..., 1, 0] * (pw - 1) / 2.0 + M[..., 1, 1] * (ph - 1) / 2.0 + M[..., 1, 2]
    lo, hi = c['scale']
    ar0, ar1 = c['axis_ratio']
    return ((det > 0) & (sx >= lo) & (sx <= hi) & (sy >= lo) & (sy <= hi) & (sy / np.maximum(sx, 1e-12) >= ar0)
            & (sy / np.maximum(sx, 1e-12) <= ar1) & (np.abs(rot) <= c['rot_deg']) & (np.abs(shear) <= c['shear_deg'])
            & (cx >= c['centre_x'][0]) & (cx <= c['centre_x'][1]) & (cy >= c['centre_y'][0]) & (cy <= c['centre_y'][1]))


def prior_matrix(plate_size):
    pr = PARAMS['ransac']['prior']
    pw, ph = plate_size
    return np.array([[pr['sx'], 0.0, pr['cx'] - pr['sx'] * (pw - 1) / 2.0],
                     [0.0, pr['sy'], pr['cy'] - pr['sy'] * (ph - 1) / 2.0]])


def fit_affine(pa, pb):
    A = np.hstack([np.asarray(pa, np.float64), np.ones((len(pa), 1))])
    X, *_ = np.linalg.lstsq(A, np.asarray(pb, np.float64), rcond=None)
    return X.T


def fit_affine_from_landmarks(slub_pts, plate_pts):
    """Least-squares affine plate -> SLUB from >= 3 landmark pairs (exact for 3)."""
    s = np.asarray(slub_pts, np.float64).reshape(-1, 2)
    p = np.asarray(plate_pts, np.float64).reshape(-1, 2)
    if len(s) < 3 or len(s) != len(p):
        raise G.GeometryError('need at least 3 landmark pairs (SLUB px and plate px)')
    A = np.hstack([p, np.ones((len(p), 1))])
    if np.linalg.matrix_rank(A) < 3:
        raise G.GeometryError('landmarks are collinear: cannot solve an affine')
    M = fit_affine(p, s)
    resid = np.hypot(*(p @ M[:, :2].T + M[:, 2] - s).T)
    return M, resid


def constrained_ransac(pa, pb, plate_size, rng):
    """pa (n,2) plate px, pb (n,2) SLUB px.  Returns (M or None, info)."""
    rp = PARAMS['ransac']
    thr = rp['inlier_thr_slub_px']
    n = len(pa)
    info = {'putative': int(n)}
    if n < 6:
        info['reason'] = 'too few putative matches'
        return None, info
    pa = np.asarray(pa, np.float64)
    pb = np.asarray(pb, np.float64)
    idx = rng.integers(0, n, size=(rp['iters'], 3))
    ok = (idx[:, 0] != idx[:, 1]) & (idx[:, 0] != idx[:, 2]) & (idx[:, 1] != idx[:, 2])
    idx = idx[ok]
    P = pa[idx]
    Q = pb[idx]
    G3 = np.concatenate([P, np.ones((len(idx), 3, 1))], axis=2)
    good = np.abs(np.linalg.det(G3)) > 4000.0          # twice the triangle area: reject near-collinear samples
    G3, Q = G3[good], Q[good]
    if len(G3) == 0:
        info['reason'] = 'no usable samples'
        return None, info
    sol = np.linalg.solve(G3, Q)
    M = np.transpose(sol, (0, 2, 1))
    M = M[plausible_batch(M, plate_size)]
    info['plausible_samples'] = int(len(M))
    if len(M) == 0:
        info['reason'] = 'no plausible model among the samples'
        return None, info
    thr2 = thr * thr
    costs = np.empty(len(M))
    chunk = 300
    for s in range(0, len(M), chunk):
        Mc = M[s:s + chunk]
        pred = np.einsum('cij,nj->cni', Mc[:, :, :2], pa) + Mc[:, None, :, 2]
        r2 = ((pred - pb[None]) ** 2).sum(axis=2)
        costs[s:s + chunk] = np.minimum(r2, thr2).sum(axis=1)
    best = M[int(np.argmin(costs))]
    cur = best
    for _ in range(rp['lsq_rounds']):
        r = np.hypot(*(pa @ cur[:, :2].T + cur[:, 2] - pb).T)
        inl = r <= thr
        if inl.sum() < 4:
            break
        cand = fit_affine(pa[inl], pb[inl])
        if not plausible_batch(cand[None], plate_size)[0]:
            break
        if np.allclose(cand, cur, atol=1e-9):
            cur = cand
            break
        cur = cand
    r = np.hypot(*(pa @ cur[:, :2].T + cur[:, 2] - pb).T)
    info['ransac_inliers'] = int((r <= thr).sum())
    return cur, info


def match_stats(reg, pa, pb):
    """Residuals (SLUB px) of putative matches under a registration record {matrix, mesh}."""
    tau = PARAMS['inlier_tau_slub_px']
    if len(pa) == 0:
        return {'inliers': 0, 'rms': None, 'median': None, 'residuals': np.zeros(0)}
    mapped = G.plate_to_slub(reg, pa)
    r = np.hypot(*(mapped - np.asarray(pb, np.float64)).T)
    sel = r <= tau
    n = int(sel.sum())
    return {'inliers': n, 'rms': float(np.sqrt((r[sel] ** 2).mean())) if n else None,
            'median': float(np.median(r[sel])) if n else None, 'residuals': r}


# ====================================================================== mesh refinement

def ink_strength(grey, k):
    bh = cv2.morphologyEx(grey, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (k, k)))
    m = np.clip(bh.astype(np.float32) * (255.0 / 90.0), 0, 255)
    return cv2.GaussianBlur(m, (0, 0), 1.5).astype(np.uint8)


def slub_to_work(dx, dy):
    return np.array([[1.0 / dx, 0.0, 0.5 / dx - 0.5], [0.0, 1.0 / dy, 0.5 / dy - 0.5]])


def grid_geometry():
    mp = PARAMS['mesh']
    step = int(mp['grid_step_slub_px'])
    nx = int(math.ceil((W - 1) / float(step))) + 1
    ny = int(math.ceil((H - 1) / float(step))) + 1
    return step, nx, ny


def mesh_from_flow(g, M):
    """g: SLUB-px flow on the grid, photo(S) ~ warped_plate(S + g(S)).  Returns the backward-grid mesh record
    (displacement in PLATE px added to the inverse-affine prediction)."""
    step, nx, ny = grid_geometry()
    D = g @ G.invert_affine(M)[:, :2].T
    return {'kind': 'backward_grid_v1', 'x0': 0.0, 'y0': 0.0, 'step': float(step), 'nx': nx, 'ny': ny,
            'dx': np.round(D[..., 0], 4).tolist(), 'dy': np.round(D[..., 1], 4).tolist()}


def warp_work(plate_grey, reg, Ww, Hw, dx, dy):
    """The plate (grey) in the half-scale working frame under reg (affine and optional mesh)."""
    M = np.asarray(reg['matrix'], np.float64)
    if not reg.get('mesh'):
        return cv2.warpAffine(plate_grey, G.compose_affine(slub_to_work(dx, dy), M), (Ww, Hw), flags=cv2.INTER_CUBIC,
                              borderMode=cv2.BORDER_CONSTANT, borderValue=255)
    wx, wy = np.meshgrid(np.arange(Ww, dtype=np.float64), np.arange(Hw, dtype=np.float64))
    S = np.stack([((wx + 0.5) * dx - 0.5).ravel(), ((wy + 0.5) * dy - 0.5).ravel()], axis=1)
    p = G.apply_affine(G.invert_affine(M), S) + G.mesh_displacement(reg['mesh'], S)
    return cv2.remap(plate_grey, p[:, 0].reshape(Hw, Ww).astype(np.float32), p[:, 1].reshape(Hw, Ww).astype(np.float32),
                     cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=255)


def flow_pass(pm, plate_w, sigma, clamp, dx, dy):
    """One DIS flow pass between ink-strength maps; returns the smoothed, clamped flow on the SLUB grid (SLUB px)."""
    mp = PARAMS['mesh']
    qm = ink_strength(plate_w, int(round(mp['blackhat_slub_px'] / mp['work_downscale'])) | 1)
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    dis.setFinestScale(1)
    dis.setPatchSize(12)
    dis.setPatchStride(4)
    dis.setVariationalRefinementIterations(5)
    flow = dis.calc(pm, qm, None)                      # photo(s) ~ warped_plate(s + flow(s))
    wgt = cv2.GaussianBlur(np.maximum(pm, qm).astype(np.float32) / 255.0, (0, 0), mp['weight_sigma_work_px'])
    num = cv2.GaussianBlur(flow * wgt[..., None], (0, 0), sigma)
    den = cv2.GaussianBlur(wgt, (0, 0), sigma)[..., None] + 1e-3
    fs = num / den
    mag = np.hypot(fs[..., 0], fs[..., 1])[..., None]
    fs = np.where(mag > clamp, fs * (clamp / np.maximum(mag, 1e-6)), fs).astype(np.float32)
    step, nx, ny = grid_geometry()
    wxs = ((np.arange(nx) * float(step) + 0.5) / dx - 0.5).astype(np.float32)
    wys = ((np.arange(ny) * float(step) + 0.5) / dy - 0.5).astype(np.float32)
    mapx, mapy = np.meshgrid(wxs, wys)
    gx = cv2.remap(fs[..., 0], mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    gy = cv2.remap(fs[..., 1], mapx, mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return np.stack([gx * dx, gy * dy], axis=-1).astype(np.float64)


def estimate_mesh(plate_grey, photo_grey, M, pa, pb, st_aff, force=False):
    """Multi-pass DIS mesh with a held-out check against the SIFT matches (pa plate px, pb SLUB px).
    Returns (mesh or None, st_mesh or None, info).  Each pass is accepted only if the SIFT residuals improve."""
    mp = PARAMS['mesh']
    Ww, Hw = int(round(W / mp['work_downscale'])), int(round(H / mp['work_downscale']))
    dx, dy = W / float(Ww), H / float(Hw)
    photo_w = cv2.resize(photo_grey, (Ww, Hw), interpolation=cv2.INTER_AREA)
    pm = ink_strength(photo_w, int(round(mp['blackhat_slub_px'] / mp['work_downscale'])) | 1)
    step, nx, ny = grid_geometry()
    g_tot = np.zeros((ny, nx, 2))
    reg = {'matrix': np.asarray(M).tolist(), 'mesh': None}
    best_mesh, best_st = None, st_aff
    log = []
    for k, ps in enumerate(mp['passes']):
        plate_w = warp_work(plate_grey, reg, Ww, Hw, dx, dy)
        g = flow_pass(pm, plate_w, ps['sigma_work_px'], ps['clamp_work_px'], dx, dy)
        cand_g = g_tot + g
        cand_mesh = mesh_from_flow(cand_g, M)
        cand_reg = {'matrix': np.asarray(M).tolist(), 'mesh': cand_mesh}
        st = match_stats(cand_reg, pa, pb)
        prev = best_st
        if force:
            ok = True                                     # diagnostic only: no held-out check (control pairs have no matches)
        elif prev['rms'] is None or st['rms'] is None:
            ok = False
        else:
            rr, ir = st['rms'] / prev['rms'], st['inliers'] / float(max(1, prev['inliers']))
            if k == 0:
                a = mp['accept_first']
                ok = rr <= a['rms_ratio_max'] and ir >= a['inlier_ratio_min']
            else:
                a = mp['accept_next']
                ok = (rr <= a['rms_ratio_max'] and ir >= a['inlier_ratio_min']) or (ir >= a['or_inlier_ratio_min'] and rr <= a['or_rms_ratio_max'])
        log.append({'pass': k + 1, 'sigma_work_px': ps['sigma_work_px'], 'inliers': st['inliers'], 'rms': st['rms'],
                    'flow_max_slub_px': float(np.hypot(g[..., 0], g[..., 1]).max()), 'accepted': bool(ok)})
        if not ok:
            break
        g_tot, best_mesh, best_st = cand_g, cand_mesh, st
        reg = cand_reg
    info = {'passes': log, 'accepted_passes': int(sum(1 for r in log if r['accepted'])),
            'affine_inliers': st_aff['inliers'], 'affine_rms': st_aff['rms'],
            'mesh_inliers': best_st['inliers'] if best_mesh else None, 'mesh_rms': best_st['rms'] if best_mesh else None,
            'flow_total_max_slub_px': float(np.hypot(g_tot[..., 0], g_tot[..., 1]).max())}
    return best_mesh, (best_st if best_mesh else None), info


# ====================================================================== warping

def warp_plate(plate_rgb, reg):
    """Warp the plate into the SLUB frame (white outside), honouring the optional mesh."""
    M = np.asarray(reg['matrix'], np.float64)
    if not reg.get('mesh'):
        return cv2.warpAffine(plate_rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT,
                              borderValue=(255, 255, 255))
    out = np.empty((H, W, 3), np.uint8)
    Minv = G.invert_affine(M)
    xs = np.arange(W, dtype=np.float64)
    strip = 256
    for y0 in range(0, H, strip):
        y1 = min(H, y0 + strip)
        gx, gy = np.meshgrid(xs, np.arange(y0, y1, dtype=np.float64))
        pts = np.stack([gx.ravel(), gy.ravel()], axis=1)
        p = G.apply_affine(Minv, pts) + G.mesh_displacement(reg['mesh'], pts)
        mx = p[:, 0].reshape(gx.shape).astype(np.float32)
        my = p[:, 1].reshape(gx.shape).astype(np.float32)
        out[y0:y1] = cv2.remap(plate_rgb, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255))
    return out


def inset_polygon(reg, plate_size, n=120):
    pw, ph = plate_size
    a, b, c, d = PARAMS['ink']['inset']
    x0, y0, x1, y1 = a * (pw - 1), b * (ph - 1), c * (pw - 1), d * (ph - 1)
    t = np.linspace(0, 1, n)
    edge = np.concatenate([
        np.stack([x0 + (x1 - x0) * t, np.full(n, y0)], 1), np.stack([np.full(n, x1), y0 + (y1 - y0) * t], 1),
        np.stack([x1 - (x1 - x0) * t, np.full(n, y1)], 1), np.stack([np.full(n, x0), y1 - (y1 - y0) * t], 1)])
    return G.plate_to_slub(reg, edge)


def polygon_mask(poly):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.round(poly).astype(np.int32)], 1)
    return m.astype(bool)


# ====================================================================== ink overlap (independent measure)

def ink_mask(grey):
    p = PARAMS['ink']
    k = p['blackhat_slub_px']
    bh = cv2.morphologyEx(grey, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (k, k)))
    m = ((bh >= p['threshold']) & (grey <= p['grey_cap'])).astype(np.uint8)
    _n, labels, stats, _cent = cv2.connectedComponentsWithStats(m, connectivity=8)
    keep = stats[:, cv2.CC_STAT_AREA] >= p['min_piece_px']
    keep[0] = False
    return keep[labels]


def thin(mask):
    from skimage.morphology import skeletonize
    return skeletonize(mask)


def ribbons(skel):
    d = PARAMS['ink']['dilate_px']
    return cv2.dilate(skel.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * d + 1, 2 * d + 1))).astype(bool)


def photo_ink_cached(pdf, grey_loader):
    """(fill mask bool, skeleton bool) of the photograph, cached on disk (full frame)."""
    pf = os.path.join(CACHE_DIR, 'ink_%s_fill_p%02d.png' % (INK_VERSION, pdf))
    ps = os.path.join(CACHE_DIR, 'ink_%s_skel_p%02d.png' % (INK_VERSION, pdf))
    if os.path.exists(pf) and os.path.exists(ps):
        a = cv2.imread(pf, cv2.IMREAD_GRAYSCALE)
        b = cv2.imread(ps, cv2.IMREAD_GRAYSCALE)
        if a is not None and b is not None and a.shape == (H, W) and b.shape == (H, W):
            return a > 0, b > 0
    grey = grey_loader()
    fill = ink_mask(grey)
    skel = thin(fill)
    _atomic_save_png(pf, fill.astype(np.uint8) * 255)
    _atomic_save_png(ps, skel.astype(np.uint8) * 255)
    return fill, skel


def overlap_scores(photo_fill, photo_skel, plate_grey_slub, interior):
    """Thin-ink IoU (primary) and blob IoU (supplementary) between the photograph and a plate in the SLUB frame."""
    ys, xs = np.nonzero(interior.any(axis=1))[0], np.nonzero(interior.any(axis=0))[0]
    if len(ys) == 0 or len(xs) == 0:
        return {'iou': 0.0, 'fill_iou': 0.0, 'interior_px': 0}
    y0, y1, x0, x1 = max(0, ys.min() - 8), min(H, ys.max() + 9), max(0, xs.min() - 8), min(W, xs.max() + 9)
    inter = interior[y0:y1, x0:x1]
    pfill = photo_fill[y0:y1, x0:x1]
    fill = ink_mask(np.ascontiguousarray(plate_grey_slub[y0:y1, x0:x1]))
    skel = thin(fill)
    d = PARAMS['ink']['dilate_px']
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * d + 1, 2 * d + 1))
    ra = cv2.dilate(photo_skel[y0:y1, x0:x1].astype(np.uint8), ker).astype(bool) & inter
    rb = cv2.dilate(skel.astype(np.uint8), ker).astype(bool) & inter
    fa = cv2.dilate(pfill.astype(np.uint8), ker).astype(bool) & inter
    fb = cv2.dilate(fill.astype(np.uint8), ker).astype(bool) & inter
    iou = float((ra & rb).sum()) / max(1, int((ra | rb).sum()))
    fiou = float((fa & fb).sum()) / max(1, int((fa | fb).sum()))
    return {'iou': iou, 'fill_iou': fiou, 'interior_px': int(inter.sum()),
            'photo_ribbon_density': float(ra[inter].mean()) if inter.any() else 0.0,
            'plate_ribbon_density': float(rb[inter].mean()) if inter.any() else 0.0}


# ====================================================================== status

def decide_status(inliers, rms, iou_after, iou_before, iou_control):
    s = PARAMS['status']
    ratio = None
    if iou_control is not None:
        ratio = (iou_after / iou_control) if iou_control > 0 else float('inf')
    feat_ok = inliers >= s['ok_inliers'] and rms is not None and rms <= s['ok_rms_slub_px']
    overlap_ok = ratio is not None and ratio >= s['ok_overlap_ratio']
    notes = []
    if feat_ok and overlap_ok:
        return 'OK', ratio, notes
    if inliers < s['ok_inliers']:
        notes.append('inliers %d < %d' % (inliers, s['ok_inliers']))
    if rms is None or rms > s['ok_rms_slub_px']:
        notes.append('rms %s > %.0f SLUB px' % ('n/a' if rms is None else '%.1f' % rms, s['ok_rms_slub_px']))
    if not overlap_ok:
        notes.append('overlap ratio after/control %s < %.1f' % ('n/a' if ratio is None else '%.2f' % ratio, s['ok_overlap_ratio']))
    weak = (inliers >= s['weak_inliers'] and rms is not None and rms <= s['weak_rms_slub_px']
            and iou_before is not None and iou_after > iou_before)
    return ('WEAK' if weak else 'MANUAL_NEEDED'), ratio, notes


# ====================================================================== pages

class Page(object):
    """Lazy per-process loader of one page's images."""

    def __init__(self, pdf):
        self.rec = G.get_page(pdf)
        self.pdf = int(self.rec['pdf'])
        self.f = self.rec.get('f_number')
        self._plate = None
        self._photo_grey = None

    def plate_rgb(self):
        if self._plate is None:
            self._plate = read_rgb(self.rec['fors_path'])
        return self._plate

    def plate_size(self):
        r = self.plate_rgb()
        return (r.shape[1], r.shape[0])

    def plate_grey(self):
        return to_grey(self.plate_rgb())

    def photo_grey(self):
        if self._photo_grey is None:
            self._photo_grey = to_grey(read_rgb(self.rec['slub_path']))
        return self._photo_grey


# ====================================================================== stage A: feature caches

def cache_job(args):
    kind, ident = args
    pg = Page(ident)
    if kind == 'photo':
        cached_features('photo', 'p%02d' % pg.pdf, pg.photo_grey)
    else:
        cached_features('plate', 'F%02d' % pg.f, pg.plate_grey)
    return (kind, ident)


# ====================================================================== stage B: geometry

def register_geometry(plate_pg, photo_pg, use_mesh=True):
    """Estimate the plate -> SLUB geometry of plate_pg's plate against photo_pg's photograph (features, constrained
    RANSAC, optional validated mesh).  No overlap measure here (stage D).  Returns a plain dict."""
    t0 = time.time()
    plate_size = plate_pg.plate_size()
    f = plate_pg.f
    pts_plate, d_plate = cached_features('plate', 'F%02d' % f, plate_pg.plate_grey)
    pts_photo, d_photo = cached_features('photo', 'p%02d' % photo_pg.pdf, photo_pg.photo_grey)
    ia, ib = match_features(d_plate, d_photo)
    pa = pts_plate[ia].astype(np.float64)
    pb = pts_photo[ib].astype(np.float64)
    rng = np.random.default_rng(1000 + 7 * f + photo_pg.pdf)
    M, rinfo = constrained_ransac(pa, pb, plate_size, rng)
    method = 'sift_ransac_affine'
    notes = []
    if M is None or rinfo.get('ransac_inliers', 0) < PARAMS['ransac']['min_model_inliers']:
        notes.append('no plausible consistent feature model (%s): median set geometry used'
                     % (rinfo.get('reason') or 'ransac inliers %s' % rinfo.get('ransac_inliers')))
        M = prior_matrix(plate_size)
        method = 'prior_geometry'
    reg = {'matrix': M.tolist(), 'mesh': None}
    st_aff = match_stats(reg, pa, pb)
    mesh_info = None
    mesh_used = False
    mp = PARAMS['mesh']
    if use_mesh and method == 'sift_ransac_affine' and st_aff['inliers'] >= mp['min_affine_inliers']:
        mesh, st_m, mesh_info = estimate_mesh(plate_pg.plate_grey(), photo_pg.photo_grey(), M, pa, pb, st_aff)
        if mesh is not None:
            reg, mesh_used = {'matrix': M.tolist(), 'mesh': mesh}, True
            method = 'sift_ransac_affine+dis_mesh'
        else:
            notes.append('mesh candidate rejected by the held-out SIFT residual check')
    st = match_stats(reg, pa, pb)
    sx, sy, rot, shear, _ = affine_params(np.asarray(reg['matrix']))
    return {'f': f, 'plate_pdf': plate_pg.pdf, 'photo_pdf': photo_pg.pdf, 'method': method, 'matrix': reg['matrix'],
            'mesh': reg['mesh'], 'mesh_used': mesh_used, 'mesh_info': mesh_info, 'putative_matches': int(len(pa)),
            'ransac': rinfo, 'inliers': st['inliers'], 'rms': st['rms'], 'median_residual': st['median'],
            'affine_only': {'inliers': st_aff['inliers'], 'rms_residual_slub_px': st_aff['rms']},
            'geometry': {'scale_x': float(sx), 'scale_y': float(sy), 'rot_deg': float(rot), 'shear_deg': float(shear)},
            'notes': notes, 'seconds': round(time.time() - t0, 1)}


def save_registered_image(rgb, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp%d.jpg' % os.getpid()
    Image.fromarray(rgb).save(tmp, format='JPEG', quality=90, subsampling=0)
    os.replace(tmp, path)


def geometry_job(args):
    pdf, out_dir, use_mesh, run_control = args
    t0 = time.time()
    pg = Page(pdf)
    f = pg.f
    paths = G.reg_paths(f, out_dir)
    true_res = register_geometry(pg, pg, use_mesh=use_mesh)
    save_registered_image(warp_plate(pg.plate_rgb(), true_res), paths['image'])
    ctrl = None
    if run_control:
        cf = control_f(f)
        cres = register_geometry(pg, Page(f_to_pdf()[cf]), use_mesh=use_mesh)
        s = PARAMS['status']
        ctrl = {'photo_f': cf, 'photo_pdf': cres['photo_pdf'], 'method': cres['method'], 'matrix': cres['matrix'],
                'mesh': cres['mesh'], 'mesh_used': cres['mesh_used'], 'inliers': cres['inliers'],
                'rms_residual_slub_px': cres['rms'], 'putative_matches': cres['putative_matches'],
                'ransac_inliers': cres['ransac'].get('ransac_inliers'),
                'reaches_OK_feature_gate': bool(cres['inliers'] >= s['ok_inliers'] and cres['rms'] is not None
                                                and cres['rms'] <= s['ok_rms_slub_px']),
                'ink_overlap_after': None, 'fill_iou_after': None}
    rec = {
        'schema': 'fors_reg_v1', 'tool': TOOL, 'page_pdf': pg.pdf, 'F': f, 'label': pg.rec.get('label'),
        'frame_slub': [W, H], 'plate_path': pg.rec['fors_path'], 'plate_size': list(pg.plate_size()),
        'plate_sha256': G.sha256_file(pg.rec['fors_path']), 'slub_path': pg.rec['slub_path'],
        'slub_sha256': G.sha256_file(pg.rec['slub_path']), 'registered_path': paths['image'],
        'registered_sha256': G.sha256_file(paths['image']),
        'method': true_res['method'], 'matrix': true_res['matrix'],
        'matrix_meaning': 'plate pixel centre (x,y) -> SLUB pixel centre; with a mesh: plate(S) = inv(matrix)(S) + D(S), see facsimile_geometry.py',
        'mesh': true_res['mesh'], 'mesh_used': true_res['mesh_used'], 'inliers': true_res['inliers'],
        'rms_residual_slub_px': true_res['rms'], 'median_residual_slub_px': true_res['median_residual'],
        'putative_matches': true_res['putative_matches'], 'affine_only': true_res['affine_only'],
        'mesh_info': true_res['mesh_info'], 'ransac': true_res['ransac'], 'geometry': true_res['geometry'],
        'ink_overlap': None, 'control': ctrl, 'status': 'PENDING_SCORE', 'status_notes': list(true_res['notes']),
        'notes': 'measured baseline (float measurement tooling); status rule in params.status', 'params': PARAMS,
        'seconds_geometry': round(time.time() - t0, 1),
    }
    write_json(paths['json'], rec)
    return {'F': f, 'pdf': pg.pdf, 'method': rec['method'], 'inliers': rec['inliers'], 'rms': rec['rms_residual_slub_px'],
            'control_inliers': None if ctrl is None else ctrl['inliers'], 'seconds': rec['seconds_geometry']}


def write_json(path, rec):
    tmp = path + '.tmp%d' % os.getpid()
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
        fh.write('\n')
    os.replace(tmp, path)


# ====================================================================== stage C/D: independent overlap + status

def ink_job(pdf):
    pg = Page(pdf)
    photo_ink_cached(pg.pdf, pg.photo_grey)
    return pdf


def naive_matrix(plate_size):
    pw, ph = plate_size
    return np.array([[W / float(pw), 0.0, 0.5 * W / pw - 0.5], [0.0, H / float(ph), 0.5 * H / ph - 0.5]])


def score_job(args):
    pdf, out_dir, rule = args
    set_ink_rule(rule)
    primary = (rule == PRIMARY_INK_RULE)
    t0 = time.time()
    pg = Page(pdf)
    paths = G.reg_paths(pg.f, out_dir)
    with open(paths['json'], 'r', encoding='utf-8') as fh:
        rec = json.load(fh)
    plate_size = pg.plate_size()
    reg = {'matrix': rec['matrix'], 'mesh': rec['mesh']}
    photo_fill, photo_skel = photo_ink_cached(pg.pdf, pg.photo_grey)
    # AFTER: the registered image as delivered (the JPEG on disk)
    after = overlap_scores(photo_fill, photo_skel, to_grey(read_rgb(paths['image'])), polygon_mask(inset_polygon(reg, plate_size)))
    # AFFINE ONLY (when a mesh was used): the same measure without the ink-driven mesh stage
    after_aff = None
    if rec['mesh_used']:
        reg_a = {'matrix': rec['matrix'], 'mesh': None}
        wa = to_grey(warp_plate(pg.plate_rgb(), reg_a))
        after_aff = overlap_scores(photo_fill, photo_skel, wa, polygon_mask(inset_polygon(reg_a, plate_size)))
        del wa
    # BEFORE: plate stretched to the full frame, no registration
    M0 = naive_matrix(plate_size)
    reg0 = {'matrix': M0.tolist(), 'mesh': None}
    w0 = cv2.warpAffine(pg.plate_grey(), M0, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=255)
    before = overlap_scores(photo_fill, photo_skel, w0, polygon_mask(inset_polygon(reg0, plate_size)))
    del w0
    ctrl = rec.get('control')
    ctrl_sc = None
    if ctrl:
        cpg = Page(ctrl['photo_pdf'])
        cfill, cskel = photo_ink_cached(cpg.pdf, cpg.photo_grey)
        creg = {'matrix': ctrl['matrix'], 'mesh': ctrl['mesh']}
        cw = to_grey(warp_plate(pg.plate_rgb(), creg))
        ctrl_sc = overlap_scores(cfill, cskel, cw, polygon_mask(inset_polygon(creg, plate_size)))
        ctrl['ink_overlap_after'] = ctrl_sc['iou']
        ctrl['fill_iou_after'] = ctrl_sc['fill_iou']
    ic = ctrl_sc['iou'] if ctrl_sc else None
    status, ratio, why = decide_status(rec['inliers'], rec['rms_residual_slub_px'], after['iou'], before['iou'], ic)
    rec['ink_overlap'] = {
        'rule': 'thin-ink ribbons (params.ink): black-hat 91 px >= 60, grey <= 140, pieces >= 300 px, skeleton, dilate 3 px; IoU inside the page interior',
        'before': before['iou'], 'after': after['iou'], 'control_after': ic,
        'ratio_after_over_control': (None if ratio is None else (ratio if math.isfinite(ratio) else 'inf')),
        'after_affine_only': (after_aff['iou'] if after_aff else after['iou']),
        'ratio_affine_only_over_control': (None if not ic else (after_aff['iou'] if after_aff else after['iou']) / ic),
        'fill_iou_before': before['fill_iou'], 'fill_iou_after': after['fill_iou'],
        'fill_iou_control_after': ctrl_sc['fill_iou'] if ctrl_sc else None, 'interior_px': after['interior_px'],
        'photo_ribbon_density': after.get('photo_ribbon_density'), 'plate_ribbon_density': after.get('plate_ribbon_density')}
    rec['status'] = status
    rec['status_notes'] = list(why) + [n for n in rec['status_notes'] if n not in why]
    rec['seconds_score'] = round(time.time() - t0, 1)
    if primary:
        write_json(paths['json'], rec)
    aff_iou = after_aff['iou'] if after_aff else after['iou']
    return {'F': rec['F'], 'pdf': pdf, 'rule': rule, 'status': status, 'inliers': rec['inliers'], 'rms': rec['rms_residual_slub_px'],
            'iou_after': after['iou'], 'iou_before': before['iou'], 'iou_control': ic, 'ratio': ratio,
            'iou_affine_only': aff_iou, 'ratio_affine_only': (aff_iou / ic if ic else None),
            'fill_iou_after': after['fill_iou'], 'fill_iou_control': ctrl_sc['fill_iou'] if ctrl_sc else None,
            'control_inliers': ctrl['inliers'] if ctrl else None, 'method': rec['method'], 'seconds': rec['seconds_score']}


def diag_job(args):
    """Diagnostic: give the wrong-page control the same ink-driven mesh stage the true page got (forced, no check)
    and measure its overlap, so the 3x criterion can be judged against an equally optimised control."""
    pdf, out_dir = args
    set_ink_rule(PRIMARY_INK_RULE)
    pg = Page(pdf)
    with open(G.reg_paths(pg.f, out_dir)['json'], 'r', encoding='utf-8') as fh:
        rec = json.load(fh)
    ctrl = rec['control']
    cpg = Page(ctrl['photo_pdf'])
    M = np.asarray(ctrl['matrix'])
    mesh, _st, info = estimate_mesh(pg.plate_grey(), cpg.photo_grey(), M, np.zeros((0, 2)), np.zeros((0, 2)),
                                    {'inliers': 0, 'rms': None}, force=True)
    creg = {'matrix': ctrl['matrix'], 'mesh': mesh}
    cfill, cskel = photo_ink_cached(cpg.pdf, cpg.photo_grey)
    sc = overlap_scores(cfill, cskel, to_grey(warp_plate(pg.plate_rgb(), creg)), polygon_mask(inset_polygon(creg, pg.plate_size())))
    oo = rec['ink_overlap']
    return {'F': rec['F'], 'pdf': pdf, 'iou_true_after': oo['after'], 'iou_true_affine_only': oo['after_affine_only'],
            'iou_control': oo['control_after'], 'iou_control_forced_mesh': sc['iou'],
            'ratio_true_over_forced_control': (oo['after'] / sc['iou'] if sc['iou'] else None),
            'forced_flow_max_slub_px': info['flow_total_max_slub_px']}


# ====================================================================== table and summary

CSV_FIELDS = ['pdf', 'F', 'status', 'method', 'inliers', 'putative', 'rms_slub_px', 'affine_rms_slub_px', 'mesh',
              'iou_before', 'iou_after', 'iou_control', 'ratio_after_control', 'iou_affine_only', 'ratio_affine_only_control',
              'fill_iou_before', 'fill_iou_after', 'fill_iou_control',
              'control_inliers', 'control_reaches_OK_feature_gate', 'scale_x', 'scale_y', 'rot_deg', 'shear_deg',
              'notes']


def _fmt(v, nd=2):
    if v is None:
        return ''
    if isinstance(v, str):
        return v
    if isinstance(v, float) and not math.isfinite(v):
        return 'inf'
    return ('%.' + str(nd) + 'f') % v


def row_from_record(r):
    io = r.get('ink_overlap') or {}
    c = r.get('control') or {}
    g = r['geometry']
    return {'pdf': r['page_pdf'], 'F': r['F'], 'status': r['status'], 'method': r['method'], 'inliers': r['inliers'],
            'putative': r['putative_matches'], 'rms_slub_px': _fmt(r['rms_residual_slub_px']),
            'affine_rms_slub_px': _fmt(r['affine_only']['rms_residual_slub_px']), 'mesh': int(bool(r['mesh_used'])),
            'iou_before': _fmt(io.get('before'), 4), 'iou_after': _fmt(io.get('after'), 4),
            'iou_control': _fmt(io.get('control_after'), 4), 'ratio_after_control': _fmt(io.get('ratio_after_over_control'), 2),
            'iou_affine_only': _fmt(io.get('after_affine_only'), 4),
            'ratio_affine_only_control': _fmt(io.get('ratio_affine_only_over_control'), 2),
            'fill_iou_before': _fmt(io.get('fill_iou_before'), 4),
            'fill_iou_after': _fmt(io.get('fill_iou_after'), 4), 'fill_iou_control': _fmt(io.get('fill_iou_control_after'), 4),
            'control_inliers': c.get('inliers', ''), 'control_reaches_OK_feature_gate': c.get('reaches_OK_feature_gate', ''),
            'scale_x': _fmt(g['scale_x'], 4), 'scale_y': _fmt(g['scale_y'], 4), 'rot_deg': _fmt(g['rot_deg'], 3),
            'shear_deg': _fmt(g['shear_deg'], 3), 'notes': '; '.join(r.get('status_notes') or [])}


def write_csv(records, path=CSV_PATH):
    rows = [row_from_record(r) for r in sorted(records, key=lambda r: r['page_pdf'])]
    with open(path, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=CSV_FIELDS, lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow(row)
    return path


def load_records(out_dir):
    recs = []
    for pdf in G.plate_pages():
        f = G.get_page(pdf)['f_number']
        p = G.reg_paths(f, out_dir)['json']
        if os.path.exists(p):
            with open(p, 'r', encoding='utf-8') as fh:
                recs.append(json.load(fh))
    return recs


def _q(a):
    a = np.asarray(a, float)
    if not len(a):
        return None
    return {'min': float(a.min()), 'p10': float(np.percentile(a, 10)), 'median': float(np.median(a)),
            'p90': float(np.percentile(a, 90)), 'max': float(a.max())}


def summarize(records):
    import collections
    st = collections.Counter(r['status'] for r in records)
    n = len(records)
    out = {'pages': n, 'status_counts': dict(st), 'ok_fraction': (st.get('OK', 0) / float(n)) if n else None}
    scored = [r for r in records if r.get('ink_overlap')]
    out['iou_after'] = _q([r['ink_overlap']['after'] for r in scored])
    out['iou_before'] = _q([r['ink_overlap']['before'] for r in scored])
    out['iou_control'] = _q([r['ink_overlap']['control_after'] for r in scored if r['ink_overlap']['control_after'] is not None])
    ratios = [r['ink_overlap']['ratio_after_over_control'] for r in scored if isinstance(r['ink_overlap']['ratio_after_over_control'], (int, float))]
    out['ratio_after_over_control'] = _q(ratios)
    out['pages_ratio_ge_3'] = int(sum(1 for x in ratios if x >= 3.0))
    out['fill_iou_after'] = _q([r['ink_overlap']['fill_iou_after'] for r in scored])
    out['fill_iou_control'] = _q([r['ink_overlap']['fill_iou_control_after'] for r in scored if r['ink_overlap']['fill_iou_control_after'] is not None])
    ctl = [r['control'] for r in records if r.get('control')]
    out['control_reaches_OK_feature_gate'] = int(sum(1 for c in ctl if c['reaches_OK_feature_gate']))
    out['control_pages'] = len(ctl)
    out['control_inliers'] = _q([c['inliers'] for c in ctl])
    out['true_inliers'] = _q([r['inliers'] for r in records])
    out['rms'] = _q([r['rms_residual_slub_px'] for r in records if r['rms_residual_slub_px'] is not None])
    out['affine_only_rms'] = _q([r['affine_only']['rms_residual_slub_px'] for r in records if r['affine_only']['rms_residual_slub_px'] is not None])
    out['mesh_pages'] = int(sum(1 for r in records if r['mesh_used']))
    return out


# ====================================================================== manual landmarks

def manual_register(pdf, landmarks, out_dir):
    """landmarks: list of (SX, SY, PX, PY).  Solves a least-squares affine and writes outputs (no mesh)."""
    pg = Page(pdf)
    if not pg.f:
        raise G.GeometryError('page %d is a pale leaf: no plate to register' % pdf)
    lm = np.asarray(landmarks, np.float64).reshape(-1, 4)
    M, resid = fit_affine_from_landmarks(lm[:, :2], lm[:, 2:])
    plate_size = pg.plate_size()
    reg = {'matrix': M.tolist(), 'mesh': None}
    paths = G.reg_paths(pg.f, out_dir)
    os.makedirs(out_dir, exist_ok=True)
    save_registered_image(warp_plate(pg.plate_rgb(), reg), paths['image'])
    photo_fill, photo_skel = photo_ink_cached(pg.pdf, pg.photo_grey)
    sc = overlap_scores(photo_fill, photo_skel, to_grey(read_rgb(paths['image'])), polygon_mask(inset_polygon(reg, plate_size)))
    old = None
    if os.path.exists(paths['json']):
        with open(paths['json'], 'r', encoding='utf-8') as fh:
            old = json.load(fh)
    oo = (old or {}).get('ink_overlap') or {}
    ctrl_iou = oo.get('control_after')
    before = oo.get('before')
    rms = float(np.sqrt((resid ** 2).mean()))
    ratio = None if not ctrl_iou else sc['iou'] / ctrl_iou
    ok = rms <= PARAMS['status']['ok_rms_slub_px'] and ratio is not None and ratio >= PARAMS['status']['ok_overlap_ratio']
    rec = {'schema': 'fors_reg_v1', 'tool': TOOL, 'page_pdf': pg.pdf, 'F': pg.f, 'label': pg.rec.get('label'),
           'method': 'manual_landmarks', 'matrix': M.tolist(), 'mesh': None, 'mesh_used': False,
           'matrix_meaning': 'plate pixel centre (x,y) -> SLUB pixel centre',
           'inliers': int(len(lm)), 'rms_residual_slub_px': rms, 'putative_matches': int(len(lm)),
           'landmarks_slub_plate': lm.tolist(), 'landmark_residuals_slub_px': resid.tolist(),
           'ink_overlap': {'before': before, 'after': sc['iou'], 'control_after': ctrl_iou, 'ratio_after_over_control': ratio,
                           'fill_iou_after': sc['fill_iou'], 'fill_iou_before': oo.get('fill_iou_before'),
                           'fill_iou_control_after': oo.get('fill_iou_control_after'), 'interior_px': sc['interior_px']},
           'geometry': dict(zip(['scale_x', 'scale_y', 'rot_deg', 'shear_deg'], [float(v) for v in affine_params(M)[:4]])),
           'affine_only': {'inliers': int(len(lm)), 'rms_residual_slub_px': rms}, 'control': (old or {}).get('control'),
           'status': 'OK' if ok else 'WEAK',
           'status_notes': ['manual landmarks: the SIFT inlier criterion is replaced by the landmark count'],
           'registered_path': paths['image'], 'registered_sha256': G.sha256_file(paths['image']),
           'plate_path': pg.rec['fors_path'], 'plate_sha256': G.sha256_file(pg.rec['fors_path']),
           'slub_path': pg.rec['slub_path'], 'slub_sha256': G.sha256_file(pg.rec['slub_path']),
           'notes': 'manual registration', 'params': PARAMS}
    write_json(paths['json'], rec)
    return rec


# ====================================================================== CLI

def build_parser():
    ap = argparse.ArgumentParser(prog='register_facsimile.py', description='Register Forstemann plates to SLUB photographs.',
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument('--pages', nargs='+', type=int, help='pdf page numbers to register (plate pages only)')
    ap.add_argument('--all', action='store_true', help='all 74 plate pages')
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--out-dir', default=G.REG_DIR, help='registered plates / reg json directory')
    ap.add_argument('--csv', default=CSV_PATH)
    ap.add_argument('--no-mesh', action='store_true', help='pure global affine')
    ap.add_argument('--no-control', action='store_true', help='skip the wrong-page control (status then cannot be OK)')
    ap.add_argument('--score-only', action='store_true', help='re-run only the overlap scoring + status on existing registrations')
    ap.add_argument('--ink-rule', default=PRIMARY_INK_RULE, choices=sorted(INK_RULES),
                    help='ink rule for the overlap measure; with --score-only and a non-primary rule the result goes to '
                         'sensitivity_<rule>.json and the registration records are NOT touched')
    ap.add_argument('--diag-control-mesh', action='store_true',
                    help='diagnostic: give the wrong-page control the same ink-driven mesh stage (forced) and write diag_control_mesh.json')
    ap.add_argument('--manual', action='store_true', help='manual landmark registration of the single page in --pages')
    ap.add_argument('--landmark', nargs=4, type=float, action='append', metavar=('SX', 'SY', 'PX', 'PY'),
                    help='landmark pair: SLUB px then plate px (give >= 3 with --manual)')
    ap.add_argument('--summary', action='store_true', help='only (re)build the CSV and print the summary from existing reg json files')
    return ap


def main(argv=None):
    args = build_parser().parse_args(argv)
    os.makedirs(args.out_dir, exist_ok=True)
    os.makedirs(CACHE_DIR, exist_ok=True)
    try:
        if args.manual:
            if not args.pages or len(args.pages) != 1 or not args.landmark or len(args.landmark) < 3:
                raise G.GeometryError('--manual needs exactly one page in --pages and >= 3 --landmark SX SY PX PY')
            rec = manual_register(args.pages[0], args.landmark, args.out_dir)
            print('manual registration written: F%d status %s rms %.2f' % (rec['F'], rec['status'], rec['rms_residual_slub_px']))
            return 0
        if args.summary:
            recs = load_records(args.out_dir)
            write_csv(recs, args.csv)
            print(json.dumps(summarize(recs), indent=1, sort_keys=True))
            return 0
        pages = G.plate_pages() if args.all else (args.pages or [])
        if not pages:
            raise G.GeometryError('give --pages P [P ...] or --all')
        for p in pages:
            if not G.get_page(p).get('f_number'):
                raise G.GeometryError('page %d is an unnumbered pale leaf: it has no plate to register' % p)
    except G.GeometryError as exc:
        sys.stderr.write('error: %s\n' % exc)
        return 2
    from multiprocessing import Pool
    t0 = time.time()
    f2p = f_to_pdf()
    if args.diag_control_mesh:
        with Pool(args.workers) as pool:
            rows = sorted(pool.imap_unordered(diag_job, [(p, args.out_dir) for p in pages]), key=lambda r: r['pdf'])
        for r in rows:
            print('F%-2d true %.3f (affine only %.3f)  control %.3f  control+forced mesh %.3f  ratio true/forced-control %s' % (
                r['F'], r['iou_true_after'], r['iou_true_affine_only'], r['iou_control'], r['iou_control_forced_mesh'],
                _fmt(r['ratio_true_over_forced_control'], 2)))
        write_json(os.path.join(args.out_dir, 'diag_control_mesh.json'), {'rows': rows, 'rule': PRIMARY_INK_RULE})
        return 0
    with Pool(args.workers) as pool:
        if not args.score_only:
            need = set(pages)
            if not args.no_control:
                need |= set(f2p[control_f(G.get_page(p)['f_number'])] for p in pages)
            jobs_a = [('photo', p) for p in sorted(need)] + [('plate', p) for p in pages]
            for _ in pool.imap_unordered(cache_job, jobs_a):
                pass
            print('feature caches ready (%.0f s)' % (time.time() - t0), flush=True)
            for r in pool.imap_unordered(geometry_job, [(p, args.out_dir, not args.no_mesh, not args.no_control) for p in pages]):
                print('geometry F%-2d pdf%-2d %-28s inl %5d rms %5.2f control_inl %s [%.0fs]' % (
                    r['F'], r['pdf'], r['method'], r['inliers'], r['rms'] or -1, r['control_inliers'], r['seconds']), flush=True)
        need = set(pages)
        if not args.no_control:
            need |= set(f2p[control_f(G.get_page(p)['f_number'])] for p in pages)
        for _ in pool.imap_unordered(ink_job, sorted(need)):
            pass
        print('photograph ink caches ready (%.0f s)' % (time.time() - t0), flush=True)
        score_rows = []
        for r in pool.imap_unordered(score_job, [(p, args.out_dir, args.ink_rule) for p in pages]):
            score_rows.append(r)
            print('F%-2d pdf%-2d %-13s inl %5d rms %5.2f iou %.3f (before %.3f ctrl %s ratio %s) ctrl_inl %s %s [%.0fs]' % (
                r['F'], r['pdf'], r['status'], r['inliers'], r['rms'] or -1, r['iou_after'], r['iou_before'],
                _fmt(r['iou_control'], 3), _fmt(r['ratio'], 2), r['control_inliers'], r['method'], r['seconds']), flush=True)
    if args.ink_rule != PRIMARY_INK_RULE:
        score_rows.sort(key=lambda r: r['pdf'])
        ratios = [r['ratio'] for r in score_rows if r['ratio'] is not None]
        aff = [r['ratio_affine_only'] for r in score_rows if r['ratio_affine_only'] is not None]
        summ = {'rule': args.ink_rule, 'params': {k: PARAMS['ink'][k] for k in ('threshold', 'grey_cap', 'min_piece_px')},
                'pages': len(score_rows), 'ratio_ge_3': int(sum(1 for x in ratios if x >= 3.0)),
                'affine_only_ratio_ge_3': int(sum(1 for x in aff if x >= 3.0)),
                'iou_after': _q([r['iou_after'] for r in score_rows]), 'iou_control': _q([r['iou_control'] for r in score_rows if r['iou_control'] is not None]),
                'ratio': _q([x for x in ratios if math.isfinite(x)])}
        write_json(os.path.join(args.out_dir, 'sensitivity_%s.json' % args.ink_rule), {'summary': summ, 'rows': score_rows})
        print(json.dumps(summ, indent=1, sort_keys=True))
        return 0
    recs = load_records(args.out_dir)
    write_csv(recs, args.csv)
    print(json.dumps(summarize(recs), indent=1, sort_keys=True))
    print('done in %.0f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    sys.exit(main())

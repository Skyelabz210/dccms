#!/usr/bin/env python3
"""facsimile_geometry.py - shared constants, page key and registration geometry.

Numpy-only (no OpenCV), so crop.py stays light.  Used by crop.py (tool 1) and
register_facsimile.py (tool 2).

CANONICAL FRAME = SLUB pixel coordinates, x 0..3873, y 0..7648.

Pixel convention
  Image-pixel (i, j) (column i, row j) has its CENTRE at coordinate (i, j)
  (the OpenCV convention).  A box [x0, y0, x1, y1] of integer pixel edges
  (PIL crop semantics, x1 / y1 exclusive) covers the continuous centre-coordinate
  range [x0 - 0.5, x1 - 0.5].

Registration record (reg_FNN.json, written by register_facsimile.py)
  "matrix"  2x3, maps PLATE pixel centre (x, y) to SLUB pixel centre (X, Y):
              X = a*x + b*y + tx ;  Y = c*x + d*y + ty ;  matrix = [[a, b, tx], [c, d, ty]]
  "mesh"    optional local correction, BACKWARD direction (SLUB -> plate), in plate px:
              plate_xy(S) = inv(matrix)(S) + D(S)
            D is bilinearly interpolated from a regular grid laid over the SLUB frame:
              {"kind": "backward_grid_v1", "x0": gx0, "y0": gy0, "step": s,
               "nx": nx, "ny": ny, "dx": [[ny][nx]], "dy": [[ny][nx]]}
            grid node (i, j) sits at SLUB (gx0 + i*s, gy0 + j*s); D is clamped outside.
  When "mesh" is null the registration is the pure global affine.
"""
import hashlib
import json
import math
import os
from fractions import Fraction

import numpy as np

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
R_DIR = os.path.dirname(TOOLS_DIR)
PAGE_KEY_PATH = os.path.join(R_DIR, 'page_key.json')
SCRATCH = '/tmp/claude-0/s/781055622031/scratchpad'
SHARED = SCRATCH + '/shared'
REG_DIR = SHARED + '/fors_registered'
CROP_DIR = SCRATCH + '/work/crops'

FRAME_W, FRAME_H = 3874, 7649          # SLUB pixel size of every page photograph
WDL_W, WDL_H = 684, 1350               # WDL pixel size of every page image
# exact SLUB-per-WDL factors; equal to 5.6637 and 5.6659 to the precision of the brief
FX = Fraction(FRAME_W, WDL_W)
FY = Fraction(FRAME_H, WDL_H)

PALE_PAGES = (29, 30, 31, 64)          # unnumbered pale leaves: no Forstemann plate


class GeometryError(ValueError):
    """A clear, user-facing failure (bad page, missing registration, ...)."""


def sha256_file(path, chunk=1 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        while True:
            b = fh.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


_PAGE_KEY_CACHE = {}


def load_page_key(path=None):
    path = path or PAGE_KEY_PATH
    if path not in _PAGE_KEY_CACHE:
        try:
            with open(path, 'r', encoding='utf-8') as fh:
                data = json.load(fh)
        except OSError as exc:
            raise GeometryError('cannot read page key %s: %s' % (path, exc))
        _PAGE_KEY_CACHE[path] = {int(p['pdf']): p for p in data['pages']}
    return _PAGE_KEY_CACHE[path]


def get_page(page, path=None):
    """Return the page-key record for a pdf page number, or raise a clear error."""
    try:
        if isinstance(page, bool):
            raise ValueError
        if isinstance(page, str):
            s = page.strip()
            if not s.lstrip('+').isdigit():
                raise ValueError
            n = int(s)
        else:
            n = int(page)
            if n != page:
                raise ValueError
    except (TypeError, ValueError):
        raise GeometryError('bad page %r: --page must be an integer pdf page number 1..78' % (page,))
    key = load_page_key(path)
    if n not in key:
        raise GeometryError('bad page %d: the codex has pdf pages 1..78 only' % n)
    return key[n]


def plate_pages():
    """All pdf pages that have a Forstemann plate (F1..F74), in order."""
    return [pdf for pdf, rec in sorted(load_page_key().items()) if rec.get('f_number')]


def reg_paths(f_number, reg_dir=None):
    d = reg_dir or REG_DIR
    return {
        'json': os.path.join(d, 'reg_F%02d.json' % f_number),
        'image': os.path.join(d, 'fors_F%02d_slub.jpg' % f_number),
    }


def load_registration(f_number, reg_dir=None):
    p = reg_paths(f_number, reg_dir)['json']
    if not os.path.exists(p):
        raise GeometryError('no registration for F%d (%s missing): the registered plates (--src fors with a ROI, fors_reg, pair) '
                            'are written by register_facsimile.py; R/tools/READY_T1.json marks the run complete' % (f_number, p))
    with open(p, 'r', encoding='utf-8') as fh:
        reg = json.load(fh)
    reg['_json_path'] = p
    return reg


# ------------------------------------------------------------------ affine helpers

def as_matrix(m):
    m = np.asarray(m, dtype=np.float64)
    if m.shape != (2, 3):
        raise GeometryError('matrix must be 2x3, got shape %s' % (m.shape,))
    return m


def invert_affine(m):
    m = as_matrix(m)
    lin = m[:, :2]
    det = lin[0, 0] * lin[1, 1] - lin[0, 1] * lin[1, 0]
    if abs(det) < 1e-12:
        raise GeometryError('singular affine matrix')
    inv_lin = np.linalg.inv(lin)
    t = -inv_lin @ m[:, 2]
    return np.hstack([inv_lin, t[:, None]])


def apply_affine(m, pts):
    m = as_matrix(m)
    pts = np.asarray(pts, dtype=np.float64).reshape(-1, 2)
    return pts @ m[:, :2].T + m[:, 2]


def compose_affine(a, b):
    """Return the affine equal to applying b first and then a."""
    a = as_matrix(a)
    b = as_matrix(b)
    la, lb = a[:, :2], b[:, :2]
    return np.hstack([la @ lb, (la @ b[:, 2] + a[:, 2])[:, None]])


# ------------------------------------------------------------------ mesh

def _mesh_arrays(mesh):
    if mesh.get('kind') != 'backward_grid_v1':
        raise GeometryError('unknown mesh kind %r' % (mesh.get('kind'),))
    return (np.asarray(mesh['dx'], dtype=np.float64), np.asarray(mesh['dy'], dtype=np.float64))


def mesh_displacement(mesh, pts):
    """Bilinear backward displacement D(S) (plate px) at SLUB points (n,2)."""
    dx, dy = _mesh_arrays(mesh)
    pts = np.asarray(pts, dtype=np.float64).reshape(-1, 2)
    gx = (pts[:, 0] - mesh['x0']) / mesh['step']
    gy = (pts[:, 1] - mesh['y0']) / mesh['step']
    gx = np.clip(gx, 0, mesh['nx'] - 1)
    gy = np.clip(gy, 0, mesh['ny'] - 1)
    i0 = np.minimum(np.floor(gx).astype(int), mesh['nx'] - 2)
    j0 = np.minimum(np.floor(gy).astype(int), mesh['ny'] - 2)
    fx = gx - i0
    fy = gy - j0

    def bil(a):
        return ((1 - fx) * (1 - fy) * a[j0, i0] + fx * (1 - fy) * a[j0, i0 + 1]
                + (1 - fx) * fy * a[j0 + 1, i0] + fx * fy * a[j0 + 1, i0 + 1])

    return np.stack([bil(dx), bil(dy)], axis=1)


# ------------------------------------------------------------------ mappings

def slub_to_plate(reg, pts):
    """Map SLUB pixel-centre coordinates (n,2) to plate pixel-centre coordinates."""
    pts = np.asarray(pts, dtype=np.float64).reshape(-1, 2)
    out = apply_affine(invert_affine(reg['matrix']), pts)
    if reg.get('mesh'):
        out = out + mesh_displacement(reg['mesh'], pts)
    return out


def plate_to_slub(reg, pts, iters=12):
    """Map plate pixel-centre coordinates to SLUB pixel-centre coordinates."""
    pts = np.asarray(pts, dtype=np.float64).reshape(-1, 2)
    m = as_matrix(reg['matrix'])
    s = apply_affine(m, pts)
    if not reg.get('mesh'):
        return s
    lin = m[:, :2]
    for _ in range(iters):
        back = slub_to_plate(reg, s)
        s = s + (pts - back) @ lin.T          # Newton step with the affine Jacobian
    return s


def slub_box_to_plate_box(reg, box, plate_size, samples=41):
    """Smallest plate-pixel box [x0, y0, x1, y1] (edges, exclusive end) covering the
    preimage of the SLUB box under the registration, clamped to the plate.
    Returns (box, unclamped_float_bbox)."""
    x0, y0, x1, y1 = box
    xs = np.linspace(x0 - 0.5, x1 - 0.5, samples)
    ys = np.linspace(y0 - 0.5, y1 - 0.5, samples)
    pts = np.concatenate([
        np.stack([xs, np.full_like(xs, y0 - 0.5)], 1), np.stack([xs, np.full_like(xs, y1 - 0.5)], 1),
        np.stack([np.full_like(ys, x0 - 0.5), ys], 1), np.stack([np.full_like(ys, x1 - 0.5), ys], 1)])
    p = slub_to_plate(reg, pts)
    lo = p.min(axis=0) + 0.5
    hi = p.max(axis=0) + 0.5
    pw, ph = plate_size
    bx0 = max(0, int(math.floor(lo[0])))
    by0 = max(0, int(math.floor(lo[1])))
    bx1 = min(pw, int(math.ceil(hi[0])))
    by1 = min(ph, int(math.ceil(hi[1])))
    return [bx0, by0, bx1, by1], [float(lo[0]), float(lo[1]), float(hi[0]), float(hi[1])]


# ------------------------------------------------------------------ WDL <-> SLUB boxes

def _round_half_up(fr):
    return int(math.floor(Fraction(fr) + Fraction(1, 2)))


def wdl_box_to_slub(box):
    x0, y0, x1, y1 = box
    return [_round_half_up(x0 * FX), _round_half_up(y0 * FY), _round_half_up(x1 * FX), _round_half_up(y1 * FY)]


def slub_box_to_wdl(box):
    x0, y0, x1, y1 = box
    return [_round_half_up(Fraction(x0) / FX), _round_half_up(Fraction(y0) / FY),
            _round_half_up(Fraction(x1) / FX), _round_half_up(Fraction(y1) / FY)]

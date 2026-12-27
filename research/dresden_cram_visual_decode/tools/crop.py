#!/usr/bin/env python3
"""crop.py - traceable image crops for the Dresden Codex visual decode (tool 1).

Every image an agent looks at must be traceable.  EVIDENCE crops carry no
enhancement: the pixels inside are the source pixels, resampled only by the stated
rational scale.  Each output PNG has a sidecar JSON saying exactly which source
file (sha256), which source pixels, which scale and which resampling filter.

Run with the isolated interpreter when it reads image files:
    /tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I crop.py --page 24 --src slub \
        --roi 900 1200 2100 2400 --ticks
Prints two lines: the image path, then the sidecar path.

CANONICAL FRAME = SLUB pixel coordinates (x 0..3873, y 0..7648).
  --roi X0 Y0 X1 Y1      SLUB px, box edges, X1/Y1 exclusive (PIL crop semantics)
  --wdl-roi X0 Y0 X1 Y1  WDL px (684 x 1350), converted by the exact factors 3874/684, 7649/1350
  --frac X0 Y0 X1 Y1     per mille of the page (0..1000)
  default                the whole page
  --scale NUM DEN        rational scale; default = the largest integer-ratio shrink 1/k that makes
                         the longest side <= 1400 px (never enlarges unless --scale says so)
  resampling             1/1 -> none; shrink -> LANCZOS (or --resample area); enlarge -> BICUBIC
  --src slub|wdl|fors|fors_reg|pair
        slub      the SLUB photograph
        wdl       the WDL image (same photograph, 684 x 1350)
        fors      the raw Forstemann plate; a SLUB ROI is converted through the registration of
                  tool 2 to the smallest plate box that covers it (no ROI = the whole plate)
        fors_reg  the plate warped into the SLUB frame (white outside), cut at the same ROI
        pair      photograph | 6 px white | fors_reg, identical ROI and scale
  --ticks                white outer margin (48 px) with tick marks and numeric labels on the left and
                         top edges (SLUB px; plate px for --src fors); interior pixels stay identical
  --tilesheet RxC        navigation overview with a labelled tile grid.  This ALTERS pixels: its sidecar
                         says transform = tile_grid_v1 and overlay = true.  Never evidence.
Default output: <work>/crops/<src>_p<pdf>_<x0>_<y0>_<x1>_<y1>_<num>-<den>[_ticks].png
"""
import argparse
import json
import math
import os
import re
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import facsimile_geometry as G  # noqa: E402

TOOL = 'crop.py v1'
MAX_SIDE = 1400
MARGIN_PX = 48
SEPARATOR_PX = 6
SRC_CHOICES = ('slub', 'wdl', 'fors', 'fors_reg', 'pair')
RESAMPLE_CHOICES = ('auto', 'lanczos', 'area', 'bicubic')


CropError = G.GeometryError   # every clear, user-facing failure (bad page, bad ROI, missing registration, ...)


try:
    _RES = Image.Resampling
except AttributeError:  # pragma: no cover - very old Pillow
    _RES = Image
_FILTERS = {'lanczos': _RES.LANCZOS, 'area': _RES.BOX, 'bicubic': _RES.BICUBIC}


class CropResult(object):
    def __init__(self, image, image_path, sidecar_path, sidecar, tiles=None, panels=None):
        self.image = image
        self.image_path = image_path
        self.sidecar_path = sidecar_path
        self.sidecar = sidecar
        self.tiles = tiles
        self.panels = panels


# ---------------------------------------------------------------- small helpers

def _half_up(x):
    return int(math.floor(Fraction(x) + Fraction(1, 2)))


def default_scale(w, h, limit=MAX_SIDE):
    """(num, den): the largest integer-ratio shrink 1/k that brings the longest side to <= limit.
    Never enlarges: a source already <= limit gives 1/1."""
    longest = max(int(w), int(h))
    k = max(1, -(-longest // limit))
    return 1, k


def out_size(w, h, num, den):
    return (max(1, (w * num * 2 + den) // (2 * den)), max(1, (h * num * 2 + den) // (2 * den)))


def pick_resample(num, den, requested):
    if num == den:
        return 'none'
    if requested and requested != 'auto':
        if requested not in _FILTERS:
            raise CropError('unknown resample %r (choose %s)' % (requested, ', '.join(RESAMPLE_CHOICES)))
        return requested
    return 'lanczos' if num < den else 'bicubic'


def _check_box(vals, name):
    try:
        box = [int(v) if float(v) == int(v) else None for v in vals]
    except (TypeError, ValueError):
        raise CropError('%s needs four numbers X0 Y0 X1 Y1' % name)
    if len(box) != 4 or any(v is None for v in box):
        raise CropError('%s needs four integers X0 Y0 X1 Y1' % name)
    return box


def _open_rgb(path):
    if not os.path.exists(path):
        raise CropError('source image missing: %s' % path)
    im = Image.open(path)
    im.load()
    return im.convert('RGB')


def _image_size(path):
    if not os.path.exists(path):
        raise CropError('source image missing: %s' % path)
    with Image.open(path) as im:
        return im.size


def _font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # pragma: no cover - old Pillow
        return ImageFont.load_default()


# ---------------------------------------------------------------- ROI resolution

def resolve_roi(roi=None, wdl_roi=None, frac=None):
    """Returns dict(kind, slub (clamped), requested (unclamped SLUB box or None), wdl (given WDL box or None))."""
    if sum(x is not None for x in (roi, wdl_roi, frac)) > 1:
        raise CropError('give at most one of --roi, --wdl-roi, --frac')
    wdl_given = None
    if roi is not None:
        kind, box = 'roi', _check_box(roi, '--roi')
    elif wdl_roi is not None:
        kind = 'wdl_roi'
        wdl_given = _check_box(wdl_roi, '--wdl-roi')
        if wdl_given[0] >= wdl_given[2] or wdl_given[1] >= wdl_given[3]:
            raise CropError('--wdl-roi must have X0 < X1 and Y0 < Y1, got %s' % wdl_given)
        wdl_given = [max(0, wdl_given[0]), max(0, wdl_given[1]), min(G.WDL_W, wdl_given[2]), min(G.WDL_H, wdl_given[3])]
        if wdl_given[0] >= wdl_given[2] or wdl_given[1] >= wdl_given[3]:
            raise CropError('--wdl-roi lies outside the WDL image (684 x 1350)')
        box = G.wdl_box_to_slub(wdl_given)
    elif frac is not None:
        kind = 'frac'
        try:
            f = [Fraction(str(v)) for v in frac]
        except (TypeError, ValueError):
            raise CropError('--frac needs four numbers (per mille, 0..1000)')
        if len(f) != 4 or any(v < 0 or v > 1000 for v in f):
            raise CropError('--frac needs four per-mille numbers in 0..1000')
        box = [_half_up(G.FRAME_W * f[0] / 1000), _half_up(G.FRAME_H * f[1] / 1000),
               _half_up(G.FRAME_W * f[2] / 1000), _half_up(G.FRAME_H * f[3] / 1000)]
    else:
        kind, box = 'page', [0, 0, G.FRAME_W, G.FRAME_H]
    if box[0] >= box[2] or box[1] >= box[3]:
        raise CropError('ROI must have X0 < X1 and Y0 < Y1, got %s' % box)
    clamped = [max(0, box[0]), max(0, box[1]), min(G.FRAME_W, box[2]), min(G.FRAME_H, box[3])]
    if clamped[0] >= clamped[2] or clamped[1] >= clamped[3]:
        raise CropError('ROI %s lies outside the page frame (0 0 %d %d)' % (box, G.FRAME_W, G.FRAME_H))
    return {'kind': kind, 'slub': clamped, 'requested': box if clamped != box else None, 'wdl': wdl_given}


# ---------------------------------------------------------------- ticks

def _nice_step(px_per_unit, min_px=80.0):
    target = max(1.0, min_px / px_per_unit)
    e = int(math.floor(math.log10(target)))
    for m in (1, 2, 5, 10):
        step = m * (10 ** e)
        if step >= target:
            return max(1, int(step))
    return max(1, int(10 ** (e + 1)))


def axis_ticks(lo, hi, out_len):
    """Tick list [(pos_px, label, major)] for an axis whose source range is [lo, hi) mapped onto
    out_len output px; labels are integer coordinates in the source frame of that axis."""
    span = float(hi - lo)
    ppu = out_len / span
    step = _nice_step(ppu)
    if step % 5 == 0 and step >= 5:
        minor = step // 5
    elif step % 2 == 0:
        minor = step // 2
    else:
        minor = 0
    ticks = []
    first = (int(math.ceil(lo / float(step))) * step)
    t = first
    while t < hi:
        pos = int(round((t - lo) * ppu))
        ticks.append((min(max(pos, 0), out_len - 1), str(t), True))
        t += step
    if minor:
        t = int(math.ceil(lo / float(minor))) * minor
        majors = set(int(lbl) for _, lbl, _ in ticks)
        while t < hi:
            if t not in majors:
                pos = int(round((t - lo) * ppu))
                ticks.append((min(max(pos, 0), out_len - 1), '', False))
            t += minor
    return ticks


def decorate(interior, x_axes, y_axis, margin=MARGIN_PX):
    """Paste the interior (unaltered) into a larger white canvas and draw ticks in the margin.
    x_axes: list of (x_offset_of_panel_in_interior, ticks); y_axis: ticks."""
    w, h = interior.size
    canvas = Image.new('RGB', (w + margin, h + margin), (255, 255, 255))
    canvas.paste(interior, (margin, margin))
    d = ImageDraw.Draw(canvas)
    font = _font(13)
    black = (0, 0, 0)
    for off, ticks in x_axes:
        for pos, label, major in ticks:
            x = margin + off + pos
            d.line([(x, margin - (10 if major else 5)), (x, margin - 1)], fill=black, width=1)
            if major and label:
                bb = d.textbbox((0, 0), label, font=font)
                tw, th = bb[2] - bb[0], bb[3] - bb[1]
                tx = min(max(x - tw // 2, 0), canvas.width - tw)
                d.text((tx - bb[0], margin - 12 - th - 3 - bb[1]), label, fill=black, font=font)
    for pos, label, major in y_axis:
        y = margin + pos
        d.line([(margin - (10 if major else 5), y), (margin - 1, y)], fill=black, width=1)
        if major and label:
            bb = d.textbbox((0, 0), label, font=font)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            d.text((margin - 12 - tw - bb[0], y - th // 2 - bb[1]), label, fill=black, font=font)
    return canvas


# ---------------------------------------------------------------- tile sheet

def tile_boxes(roi, rows, cols):
    x0, y0, x1, y1 = roi
    w, h = x1 - x0, y1 - y0
    if rows < 1 or cols < 1 or rows > h or cols > w:
        raise CropError('bad tile grid %dx%d for ROI %s' % (rows, cols, roi))
    xs = [x0 + (w * c) // cols for c in range(cols + 1)]
    ys = [y0 + (h * r) // rows for r in range(rows + 1)]
    tiles = []
    for r in range(rows):
        for c in range(cols):
            tiles.append({'row': r + 1, 'col': c + 1, 'label': 'r%dc%d' % (r + 1, c + 1),
                          'roi_slub': [xs[c], ys[r], xs[c + 1], ys[r + 1]]})
    return tiles, xs, ys


def _draw_tile_grid(panel, roi, tiles, xs, ys):
    """Overlay a grid and tile labels on a panel (this ALTERS pixels: navigation only)."""
    d = ImageDraw.Draw(panel)
    x0, y0, x1, y1 = roi
    sx = panel.width / float(x1 - x0)
    sy = panel.height / float(y1 - y0)
    line = (255, 0, 255)
    for xb in xs[1:-1]:
        px = min(panel.width - 1, int(round((xb - x0) * sx)))
        d.line([(px, 0), (px, panel.height - 1)], fill=line, width=1)
    for yb in ys[1:-1]:
        py = min(panel.height - 1, int(round((yb - y0) * sy)))
        d.line([(0, py), (panel.width - 1, py)], fill=line, width=1)
    font = _font(14)
    for t in tiles:
        tx0, ty0 = t['roi_slub'][0], t['roi_slub'][1]
        px = int(round((tx0 - x0) * sx)) + 2
        py = int(round((ty0 - y0) * sy)) + 2
        bb = d.textbbox((0, 0), t['label'], font=font)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.rectangle([px, py, px + tw + 5, py + th + 5], fill=(0, 0, 0))
        d.text((px + 3 - bb[0], py + 3 - bb[1]), t['label'], fill=(255, 255, 0), font=font)


# ---------------------------------------------------------------- the crop function

def _parse_tilesheet(tilesheet):
    if tilesheet is None:
        return None
    if isinstance(tilesheet, (tuple, list)) and len(tilesheet) == 2:
        rows, cols = int(tilesheet[0]), int(tilesheet[1])
    else:
        m = re.match(r'^\s*(\d+)\s*[xX]\s*(\d+)\s*$', str(tilesheet))
        if not m:
            raise CropError('--tilesheet needs ROWSxCOLS, e.g. 8x4')
        rows, cols = int(m.group(1)), int(m.group(2))
    return rows, cols


def _scale_panel(im, box, num, den, resample_name):
    c = im.crop(tuple(box))
    if num != den:
        ow, oh = out_size(c.width, c.height, num, den)
        c = c.resize((ow, oh), _FILTERS[resample_name])
    return c


def _src_record(path):
    return {'path': path, 'sha256': G.sha256_file(path), 'size': list(_image_size(path))}


def crop(page, src='slub', roi=None, wdl_roi=None, frac=None, scale=None, ticks=False,
         out=None, tilesheet=None, resample='auto', reg_dir=None):
    """Cut an evidence crop (or a tile-sheet) and write PNG + JSON sidecar.  Returns a CropResult."""
    if src not in SRC_CHOICES:
        raise CropError('unknown --src %r (choose %s)' % (src, ', '.join(SRC_CHOICES)))
    rec = G.get_page(page)
    pdf = int(rec['pdf'])
    f_number = rec.get('f_number')
    label = rec.get('label')
    tiles_rc = _parse_tilesheet(tilesheet)
    if src in ('fors', 'fors_reg', 'pair') and not f_number:
        raise CropError('page %d (%s) is an unnumbered pale leaf: it has no Forstemann plate, so --src %s is '
                        'unavailable (use --src slub or wdl)' % (pdf, label, src))
    if tiles_rc and src in ('fors', 'pair'):
        raise CropError('--tilesheet works with --src slub, wdl or fors_reg only')
    if scale is not None:
        try:
            num, den = int(scale[0]), int(scale[1])
        except (TypeError, ValueError, IndexError):
            raise CropError('--scale needs two integers NUM DEN')
        if num < 1 or den < 1:
            raise CropError('--scale NUM DEN must both be positive integers')
        g = math.gcd(num, den)
        num, den = num // g, den // g
        scale_given = True
    else:
        num = den = None
        scale_given = False

    spec = resolve_roi(roi, wdl_roi, frac)
    roi_slub = spec['slub']
    sidecar = {
        'tool': TOOL, 'page': pdf, 'label': label, 'f_number': f_number, 'src': src,
        'transform': 'none', 'overlay': False, 'margin_px': 0, 'ticks': bool(ticks),
        'tick_units': None, 'roi_kind': spec['kind'],
    }
    if spec['requested']:
        sidecar['roi_slub_requested'] = spec['requested']
    panel_boxes = None
    reg = None
    reg_info = None

    def registration():
        r = G.load_registration(f_number, reg_dir)
        info = {'json': r['_json_path'], 'sha256': G.sha256_file(r['_json_path']),
                'status': r.get('status'), 'method': r.get('method')}
        return r, info

    # ---- choose the source(s) and the source-pixel box
    if src == 'slub':
        path = rec['slub_path']
        im = _open_rgb(path)
        box = list(roi_slub)
        eff_slub = list(roi_slub)
        src_rec = _src_record(path)
    elif src == 'wdl':
        path = rec['wdl_path']
        im = _open_rgb(path)
        box = list(spec['wdl']) if spec['wdl'] else G.slub_box_to_wdl(roi_slub)
        box = [max(0, box[0]), max(0, box[1]), min(G.WDL_W, box[2]), min(G.WDL_H, box[3])]
        if box[2] <= box[0]:
            box[2] = min(G.WDL_W, box[0] + 1)
            box[0] = box[2] - 1
        if box[3] <= box[1]:
            box[3] = min(G.WDL_H, box[1] + 1)
            box[1] = box[3] - 1
        eff_slub = G.wdl_box_to_slub(box)
        src_rec = _src_record(path)
    elif src == 'fors_reg':
        reg, reg_info = registration()
        path = G.reg_paths(f_number, reg_dir)['image']
        sz = _image_size(path)
        if tuple(sz) != (G.FRAME_W, G.FRAME_H):
            raise CropError('registered plate %s has size %s, expected %dx%d' % (path, sz, G.FRAME_W, G.FRAME_H))
        im = _open_rgb(path)
        box = list(roi_slub)
        eff_slub = list(roi_slub)
        src_rec = _src_record(path)
    elif src == 'fors':
        path = rec['fors_path']
        im = _open_rgb(path)
        pw, ph = im.size
        if spec['kind'] == 'page':
            box = [0, 0, pw, ph]            # whole plate; no registration needed
            eff_slub = None
            try:
                reg, reg_info = registration()
            except G.GeometryError:
                reg = None
        else:
            reg, reg_info = registration()
            box, fbox = G.slub_box_to_plate_box(reg, roi_slub, (pw, ph))
            sidecar['roi_src_float_unclamped'] = [round(v, 3) for v in fbox]
            if box[0] >= box[2] or box[1] >= box[3]:
                raise CropError('ROI %s maps outside the plate of F%d (plate box %s)' % (roi_slub, f_number, fbox))
            eff_slub = None
        if reg is not None and eff_slub is None:
            c = G.plate_to_slub(reg, [[box[0] - 0.5, box[1] - 0.5], [box[2] - 0.5, box[1] - 0.5],
                                      [box[2] - 0.5, box[3] - 0.5], [box[0] - 0.5, box[3] - 0.5]])
            eff_slub = [int(math.floor(c[:, 0].min() + 0.5)), int(math.floor(c[:, 1].min() + 0.5)),
                        int(math.ceil(c[:, 0].max() + 0.5)), int(math.ceil(c[:, 1].max() + 0.5))]
        src_rec = _src_record(path)
    else:  # pair
        reg, reg_info = registration()
        path = rec['slub_path']
        reg_img_path = G.reg_paths(f_number, reg_dir)['image']
        sz = _image_size(reg_img_path)
        if tuple(sz) != (G.FRAME_W, G.FRAME_H):
            raise CropError('registered plate %s has size %s, expected %dx%d' % (reg_img_path, sz, G.FRAME_W, G.FRAME_H))
        im = _open_rgb(path)
        im2 = _open_rgb(reg_img_path)
        box = list(roi_slub)
        eff_slub = list(roi_slub)
        src_rec = _src_record(path)
        src_rec2 = _src_record(reg_img_path)

    # ---- scale
    bw, bh = box[2] - box[0], box[3] - box[1]
    if not scale_given:
        num, den = default_scale(bw, bh)
    rs_name = pick_resample(num, den, resample)
    if src == 'pair':
        left = _scale_panel(im, box, num, den, rs_name)
        right = _scale_panel(im2, box, num, den, rs_name)
        assert left.size == right.size
        interior = Image.new('RGB', (left.width * 2 + SEPARATOR_PX, left.height), (255, 255, 255))
        interior.paste(left, (0, 0))
        interior.paste(right, (left.width + SEPARATOR_PX, 0))
        panel_boxes = {'left': [0, 0, left.width, left.height],
                       'right': [left.width + SEPARATOR_PX, 0, 2 * left.width + SEPARATOR_PX, left.height],
                       'separator_px': SEPARATOR_PX}
    else:
        interior = _scale_panel(im, box, num, den, rs_name)

    # ---- tile sheet
    tiles = None
    if tiles_rc:
        rows, cols = tiles_rc
        tiles, xs, ys = tile_boxes(roi_slub, rows, cols)
        interior = interior.copy()
        _draw_tile_grid(interior, roi_slub, tiles, xs, ys)
        sidecar['transform'] = 'tile_grid_v1'
        sidecar['overlay'] = True
        sidecar['tile_grid'] = {'rows': rows, 'cols': cols, 'tiles': tiles}

    # ---- ticks / margin
    out_img = interior
    if ticks or tiles_rc:
        if tiles_rc:
            ppx = interior.width / float(roi_slub[2] - roi_slub[0])
            ppy = interior.height / float(roi_slub[3] - roi_slub[1])
            x_t = [(min(interior.width - 1, int(round((v - roi_slub[0]) * ppx))), str(v), True) for v in xs]
            y_t = [(min(interior.height - 1, int(round((v - roi_slub[1]) * ppy))), str(v), True) for v in ys]
            x_axes = [(0, x_t)]
            units = 'slub_px'
        elif src == 'fors':
            x_axes = [(0, axis_ticks(box[0], box[2], interior.width))]
            y_t = axis_ticks(box[1], box[3], interior.height)
            units = 'plate_px'
        elif src == 'pair':
            lw = panel_boxes['left'][2]
            xt = axis_ticks(roi_slub[0], roi_slub[2], lw)
            x_axes = [(0, xt), (lw + SEPARATOR_PX, xt)]
            y_t = axis_ticks(roi_slub[1], roi_slub[3], interior.height)
            units = 'slub_px'
        else:
            lo_x, hi_x, lo_y, hi_y = eff_slub[0], eff_slub[2], eff_slub[1], eff_slub[3]
            x_axes = [(0, axis_ticks(lo_x, hi_x, interior.width))]
            y_t = axis_ticks(lo_y, hi_y, interior.height)
            units = 'slub_px'
        if not tiles_rc:
            pass
        out_img = decorate(interior, x_axes, y_t, MARGIN_PX)
        sidecar['margin_px'] = MARGIN_PX
        sidecar['tick_units'] = units

    # ---- sidecar
    sidecar.update({
        'source_path': src_rec['path'], 'source_sha256': src_rec['sha256'], 'source_size': src_rec['size'],
        'roi_slub': list(roi_slub),
        'roi_slub_effective': eff_slub,
        'roi_src_px': list(box),
        'scale_num': num, 'scale_den': den, 'resample': rs_name,
        'out_size': list(out_img.size), 'interior_size': list(interior.size),
    })
    if src == 'pair':
        sidecar['pair'] = {'left': src_rec, 'right': src_rec2, 'panels_in_interior': panel_boxes}
    if reg_info:
        sidecar['registration'] = reg_info

    # ---- write
    if out is None:
        name = '%s_p%d_%d_%d_%d_%d_%d-%d' % (src, pdf, roi_slub[0], roi_slub[1], roi_slub[2], roi_slub[3], num, den)
        if tiles_rc:
            name += '_tiles%dx%d' % tiles_rc
        elif ticks:
            name += '_ticks'
        out = os.path.join(G.CROP_DIR, name + '.png')
    if not str(out).lower().endswith('.png'):
        raise CropError('--out must end in .png (evidence crops are lossless)')
    out = os.path.abspath(out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    out_img.save(out, format='PNG')
    side = os.path.splitext(out)[0] + '.json'
    with open(side, 'w', encoding='utf-8') as fh:
        json.dump(sidecar, fh, indent=1, sort_keys=True)
        fh.write('\n')
    return CropResult(out_img, out, side, sidecar, tiles=tiles, panels=panel_boxes)


# ---------------------------------------------------------------- CLI

def build_parser():
    ap = argparse.ArgumentParser(prog='crop.py', description='Traceable crops of the Dresden Codex photographs and plates.',
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument('--page', required=True, help='pdf page number 1..78')
    ap.add_argument('--src', default='slub', choices=SRC_CHOICES)
    g = ap.add_mutually_exclusive_group()
    g.add_argument('--roi', nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='SLUB px box (edges, X1/Y1 exclusive)')
    g.add_argument('--wdl-roi', nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='WDL px box')
    g.add_argument('--frac', nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='per mille of the page (0..1000)')
    ap.add_argument('--scale', nargs=2, type=int, metavar=('NUM', 'DEN'), help='rational scale (default: integer shrink to <= 1400 px)')
    ap.add_argument('--resample', default='auto', choices=RESAMPLE_CHOICES)
    ap.add_argument('--ticks', action='store_true', help='48 px white margin with SLUB-px ticks (interior unchanged)')
    ap.add_argument('--tilesheet', metavar='ROWSxCOLS', help='navigation overview with a labelled tile grid (alters pixels)')
    ap.add_argument('--out', help='output .png path (default: deterministic name under the work crops dir)')
    ap.add_argument('--reg-dir', default=os.environ.get('DCCMS_REG_DIR'), help='directory of registered plates (tool 2 output)')
    return ap


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        res = crop(args.page, src=args.src, roi=args.roi, wdl_roi=args.wdl_roi, frac=args.frac,
                   scale=tuple(args.scale) if args.scale else None, ticks=args.ticks, out=args.out,
                   tilesheet=args.tilesheet, resample=args.resample, reg_dir=args.reg_dir)
    except G.GeometryError as exc:
        sys.stderr.write('error: %s\n' % exc)
        return 2
    sc = res.sidecar
    if sc.get('roi_slub_requested'):
        sys.stderr.write('note: ROI clamped to the page frame: requested %s, used %s\n' % (sc['roi_slub_requested'], sc['roi_slub']))
    reg = sc.get('registration')
    if reg and reg.get('status') not in (None, 'OK'):
        sys.stderr.write('warning: registration of this page is %s (%s): plate geometry is a best attempt\n' % (reg['status'], reg.get('method')))
    print(res.image_path)
    print(res.sidecar_path)
    if res.tiles:
        for t in res.tiles:
            print('tile %s roi_slub %d %d %d %d' % ((t['label'],) + tuple(t['roi_slub'])))
    return 0


if __name__ == '__main__':
    sys.exit(main())

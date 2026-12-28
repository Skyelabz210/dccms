"""enhance.py - NAMED, fixed-parameter views of the Dresden photographs (tool 3).

An enhanced view is NAVIGATION and a reading aid, never an unaltered image.  Every output carries a sidecar that
says: transform name, fixed parameters, source file and its sha256, ROI in SLUB px, scale, output sha256,
overlay = false, enhanced = true.  Reads taken from such a view are written with the tier suffix (enh:NAME).

  enhance.py --page 29 --name stretch_v1 --roi X0 Y0 X1 Y1 [--scale NUM DEN]

Transforms (parameters are fixed here, not tunable on the command line):
  stretch_v1   per channel linear stretch between the 1st and 99th percentile of the ROI
  gray_stretch_v1   luminance (ITU-R 601 weights) stretched between the 1st and 99th percentile of the ROI
  clahe_v1     CLAHE on the L channel of Lab: clipLimit 2.0, tileGridSize 8 x 8
  unsharp_v1   unsharp mask: Gaussian sigma 3 px (SLUB scale), amount 1.0 (result = 2*img - blur)
  darkness_v1  per-pixel darkness = 255 - min(R,G,B), stretched between the 50th and 99.5th percentile (ink and pigment show dark)

Run with the venv interpreter and -I:  $SP/venv/bin/python -I enhance.py ...
Prints two lines: image path, sidecar path.  Default scale: largest integer shrink so the long side is <= 1400 px.
"""
import argparse
import hashlib
import json
import os
import sys

import numpy as np
from PIL import Image

SP = '/tmp/claude-0/s/781055622031/scratchpad'
R = '/home/user/dccms/research/dresden_cram_visual_decode'
WORK = os.path.join(SP, 'work', 'enh')
NAMES = ('stretch_v1', 'gray_stretch_v1', 'clahe_v1', 'unsharp_v1', 'darkness_v1')
PARAMS = {
    'stretch_v1': {'low_pct': 1, 'high_pct': 99, 'per_channel': True},
    'gray_stretch_v1': {'low_pct': 1, 'high_pct': 99, 'weights': '299/587/114'},
    'clahe_v1': {'clip_limit': 2, 'tile_grid': [8, 8], 'channel': 'L of Lab'},
    'unsharp_v1': {'sigma_px': 3, 'amount': 1},
    'darkness_v1': {'low_pct': 50, 'high_pct_x10': 995, 'definition': '255 - min(R,G,B)'},
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def _stretch(a, lo, hi):
    a = a.astype(np.float32)
    span = max(hi - lo, 1.0)
    return np.clip((a - lo) * 255.0 / span, 0, 255).astype(np.uint8)


def apply(name, rgb):
    import cv2
    if name == 'stretch_v1':
        out = np.empty_like(rgb)
        for ch in range(3):
            lo, hi = np.percentile(rgb[..., ch], [1, 99])
            out[..., ch] = _stretch(rgb[..., ch], lo, hi)
        return out
    if name == 'gray_stretch_v1':
        g = (299 * rgb[..., 0].astype(np.int32) + 587 * rgb[..., 1].astype(np.int32) + 114 * rgb[..., 2].astype(np.int32)) // 1000
        lo, hi = np.percentile(g, [1, 99])
        s = _stretch(g, lo, hi)
        return np.stack([s, s, s], axis=-1)
    if name == 'clahe_v1':
        lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
        cl = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        lab[..., 0] = cl.apply(lab[..., 0])
        return cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)
    if name == 'unsharp_v1':
        blur = cv2.GaussianBlur(rgb, (0, 0), 3)
        return np.clip(2 * rgb.astype(np.int32) - blur.astype(np.int32), 0, 255).astype(np.uint8)
    if name == 'darkness_v1':
        d = 255 - rgb.min(axis=-1).astype(np.int32)
        lo = np.percentile(d, 50)
        hi = np.percentile(d, 99.5)
        s = _stretch(d, lo, hi)
        s = 255 - s            # ink dark on white, as in the photograph
        return np.stack([s, s, s], axis=-1)
    raise ValueError(name)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--page', type=int, required=True)
    ap.add_argument('--name', choices=NAMES, required=True)
    ap.add_argument('--roi', type=int, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'))
    ap.add_argument('--scale', type=int, nargs=2, metavar=('NUM', 'DEN'))
    ap.add_argument('--out')
    a = ap.parse_args(argv[1:])
    if not 1 <= a.page <= 78:
        sys.exit('page must be 1..78')
    src = os.path.join(SP, 'src', 'slub', 'slub_%08d.jpg' % a.page)
    im = Image.open(src).convert('RGB')
    W, H = im.size
    x0, y0, x1, y1 = a.roi if a.roi else (0, 0, W, H)
    if not (0 <= x0 < x1 <= W and 0 <= y0 < y1 <= H):
        sys.exit('roi outside the frame %dx%d' % (W, H))
    rgb = np.asarray(im.crop((x0, y0, x1, y1)))
    out = apply(a.name, rgb)
    w, h = x1 - x0, y1 - y0
    if a.scale:
        num, den = a.scale
    else:
        den = 1
        while max(w, h) * 1 // den > 1400:
            den += 1
        num = 1
    img = Image.fromarray(out)
    nw, nh = max(1, w * num // den), max(1, h * num // den)
    if (nw, nh) != (w, h):
        img = img.resize((nw, nh), Image.BICUBIC if num > den else Image.LANCZOS)
    os.makedirs(WORK, exist_ok=True)
    path = a.out or os.path.join(WORK, '%s_p%d_%d_%d_%d_%d_%d-%d.png' % (a.name, a.page, x0, y0, x1, y1, num, den))
    img.save(path)
    side = {'tool': 'enhance.py', 'transform': a.name, 'params': PARAMS[a.name], 'enhanced': True, 'overlay': False,
            'page': a.page, 'source_path': src, 'source_sha256': sha256_file(src), 'source_size': [W, H],
            'roi_slub': [x0, y0, x1, y1], 'scale_num': num, 'scale_den': den,
            'resample': 'none' if num == den else ('bicubic' if num > den else 'lanczos'),
            'output_sha256': sha256_file(path)}
    sp = os.path.splitext(path)[0] + '.json'
    with open(sp, 'w') as fh:
        json.dump(side, fh, indent=1, sort_keys=True)
        fh.write('\n')
    print(path)
    print(sp)


if __name__ == '__main__':
    main(sys.argv)

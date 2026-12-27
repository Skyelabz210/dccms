"""1/4-scale cache of the SLUB photographs (T2 measurement helper, not the CRAM path).

load4(pdf): decode SPR/src/slub/slub_%08d.jpg (3874 x 7649), crop to a multiple of 4 (3872 x 7648: the last 2 columns and
the last row are not used) and average every 4 x 4 block (integer mean) -> uint8 array 1912 x 968 x 3.
Coordinates: a coarse pixel (i, j) covers SLUB pixels x in [4i, 4i + 4), y in [4j, 4j + 4); its centre is SLUB (4i + 1.5, 4j + 1.5).
Cached as SP/cache4/pNN.npy (SP = /tmp/claude-0/s/781055622031/scratchpad/work/t2).
"""
import os

import numpy as np
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
SPR = '/tmp/claude-0/s/781055622031/scratchpad'
SP = SPR + '/work/t2'
SLUB = SPR + '/src/slub/slub_%08d.jpg'
FULL_W, FULL_H = 3874, 7649
S = 4


def load4(pdf, use_cache=True):
    path = '%s/cache4/p%02d.npy' % (SP, pdf)
    if use_cache and os.path.exists(path):
        return np.load(path)
    a = np.asarray(Image.open(SLUB % pdf).convert('RGB'))
    H, W = a.shape[:2]
    assert (W, H) == (FULL_W, FULL_H), (pdf, W, H)
    h4, w4 = H // S, W // S
    a = a[:h4 * S, :w4 * S].astype(np.uint16).reshape(h4, S, w4, S, 3).sum(axis=(1, 3)) // (S * S)
    a = a.astype(np.uint8)
    os.makedirs(SP + '/cache4', exist_ok=True)
    np.save(path, a)
    return a

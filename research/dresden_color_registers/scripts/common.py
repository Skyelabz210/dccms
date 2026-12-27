# Shared integer helpers. All arithmetic is integer (A1): numpy int64 arrays, // division, no float variables.
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

PHOTOS = {
 'IMG_2187': ('4a30bb4f-2a01-4e4e-9b50-59dbef45cad3', 78),
 'IMG_2189': ('612f0ed4-9b0f-492f-b366-ccfba861522a', 76),
 'IMG_2190': ('4d9e468d-7ab1-433c-aff6-ccbcbbba485c', 75),
 'IMG_2199': ('897510fd-ae0e-49cd-a444-60cd113a83b6', 66),
 'IMG_2200': ('56cedeb5-750f-4475-8ec0-c115472c63fc', 65),
 'IMG_2201': ('6af85676-fd1f-422c-a556-038508f4fe12', 64),
}
UP = '/mnt/project-files/uploads/hearth/'

def load_rgb(path):
    return np.asarray(Image.open(path).convert('RGB'), dtype=np.int64)

def wdl_path(p):
    return 'wdl/p-%03d.jpg' % (p - 1)

def channels(a):
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    Y = (299 * R + 587 * G + 114 * B) // 1000
    mx = np.maximum(np.maximum(R, G), B)
    mn = np.minimum(np.minimum(R, G), B)
    C = mx - mn
    return R, G, B, Y, C, mx, mn

def hue(a):
    # integer hue 0..359; -1 where chroma is 0
    R, G, B, Y, C, mx, mn = channels(a)
    h = np.full(R.shape, -1, dtype=np.int64)
    Cs = np.where(C == 0, 1, C)
    hr = (60 * (G - B)) // Cs
    hg = 120 + (60 * (B - R)) // Cs
    hb = 240 + (60 * (R - G)) // Cs
    h = np.where(mx == R, hr, np.where(mx == G, hg, hb))
    h = np.mod(h, 360)
    h = np.where(C == 0, -1, h)
    return h

def _valley_edge(prof, lo, hi, inward, leafmed):
    seg = prof[lo:hi]
    v = lo + int(np.argmin(seg))
    vmin = int(prof[v])
    thr = (vmin + leafmed) // 2
    x = v
    n = len(prof)
    while 0 <= x < n and int(prof[x]) < thr:
        x += inward
    return x

def leaf_rect(a):
    """Leaf rectangle between the shadow valleys that separate it from its neighbours and the frame.
    Integer only. Returns (x0,x1,y0,y1) half-open."""
    R, G, B, Y, C, mx, mn = channels(a)
    H, W = Y.shape
    band = np.sort(Y[H * 2 // 10:H * 8 // 10], axis=0)
    colmed = band[band.shape[0] // 2]
    leafmed = int(np.sort(colmed[W // 4:W * 3 // 4])[(W * 3 // 4 - W // 4) // 2])
    x0 = _valley_edge(colmed, W * 2 // 100, W * 22 // 100, +1, leafmed)
    x1 = _valley_edge(colmed, W * 78 // 100, W * 98 // 100, -1, leafmed) + 1
    cb = np.sort(Y[:, x0 + (x1 - x0) // 4: x1 - (x1 - x0) // 4], axis=1)
    rowmed = cb[:, cb.shape[1] // 2]
    lm = int(np.sort(rowmed[H // 4:H * 3 // 4])[(H * 3 // 4 - H // 4) // 2])
    y0 = _valley_edge(rowmed, 0, H * 10 // 100, +1, lm)
    y1 = _valley_edge(rowmed, H * 90 // 100, H, -1, lm) + 1
    return x0, x1, y0, y1

def leaf_mask(a):
    x0, x1, y0, y1 = leaf_rect(a)
    sub = a[y0:y1, x0:x1]
    R, G, B, Y, C, mx, mn = channels(sub)
    mount = (Y < 70) & (C < 25)
    lab, n = ndi.label(mount)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])).tolist()) - {0}
    rm = np.isin(lab, list(border)) if border else np.zeros_like(mount)
    m = ~rm
    m = ndi.binary_fill_holes(m)
    return (x0, x1, y0, y1), m

def edge_distance(mask):
    # chamfer (integer) distance from the outside of the leaf, in pixels (chessboard metric)
    pad = np.pad(mask, 1, constant_values=False)
    d = ndi.distance_transform_cdt(pad, metric='chessboard')
    return d[1:-1, 1:-1].astype(np.int64)

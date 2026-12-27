"""TONE5_v1 transform, copied from the previous session's harness (T2 measurement script, not the CRAM path).

SOURCE: /tmp/claude-0/s/781055622031/scratchpad/harness_x/white_field.py (read, never executed; 6028 bytes).
The block between the two BEGIN/END VERBATIM markers is a character-for-character copy of lines 24-26 (constants),
43-53 (classify) and 56-78 (page_metrics) of that file; only the module name of the local variable R (red channel)
is unchanged as in the source.  Nothing else of white_field.py is used (the PDF extraction and the video matching
are not needed: the 78 page images are the unaltered WDL streams already on disk).

Integers only: 8-bit R, G, B of the embedded page JPEG; no rescaling, no filter.
  ROI      x 12..88 per cent, y 6..94 per cent of the page image (fixed)
  classes  mx = max(R,G,B), mn = min(R,G,B), w = R - B
           ink mx < 80 | blue B - R >= 10 | red w >= 45 and R - G >= 20 | white mn >= 200 and mx - mn <= 30
           grey mx - mn <= 22 and 80 <= mx and mn < 200 | beige: everything else
  grid     24 rows x 12 columns inside the ROI; per cell the white share in per mille (integer division)

Extension used only by part B (node F4): classify_white_T() and white_stats_T() below differ from the verbatim
classify() in exactly one constant, the white rule 'mn >= 200' -> 'mn >= white_mn'.
"""
import numpy as np
from PIL import Image

# ---------------------------------------------------------------- BEGIN VERBATIM (white_field.py)
ROWS, COLS = 24, 12
X0, X1, Y0, Y1 = 12, 88, 6, 94          # per cent
CLASSES = ('ink', 'blue', 'red', 'white', 'grey', 'beige')


def classify(rgb):
    R, G, B = (rgb[..., i].astype(np.int16) for i in range(3))
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    w = R - B
    cls = np.full(R.shape, 5, dtype=np.int8)                     # beige
    cls[(mx - mn <= 22) & (mx >= 80) & (mn < 200)] = 4           # grey
    cls[(mn >= 200) & (mx - mn <= 30)] = 3                       # white
    cls[(w >= 45) & (R - G >= 20)] = 2                           # red earthy
    cls[(B - R >= 10)] = 1                                       # blue
    cls[mx < 80] = 0                                             # ink
    return cls, w, (R + G + B) // 3


def page_metrics(path):
    rgb = np.asarray(Image.open(path).convert('RGB'))
    H, W = rgb.shape[:2]
    x0, x1, y0, y1 = W * X0 // 100, W * X1 // 100, H * Y0 // 100, H * Y1 // 100
    cls, w, br = classify(rgb[y0:y1, x0:x1])
    h, wd = cls.shape
    n = h * wd
    share = {c: int(np.count_nonzero(cls == i)) * 1000 // n for i, c in enumerate(CLASSES)}
    white = cls == 3
    grid = np.zeros((ROWS, COLS), dtype=np.int32)
    warm = np.zeros((ROWS, COLS), dtype=np.int32)
    for r in range(ROWS):
        for c in range(COLS):
            ys, ye, xs, xe = h * r // ROWS, h * (r + 1) // ROWS, wd * c // COLS, wd * (c + 1) // COLS
            cell = white[ys:ye, xs:xe]
            grid[r, c] = int(np.count_nonzero(cell)) * 1000 // cell.size
            ok = cls[ys:ye, xs:xe] >= 2                           # paint ground only: red, white, grey, beige
            warm[r, c] = int(w[ys:ye, xs:xe][ok].sum()) // max(1, int(np.count_nonzero(ok)))
    cnt = int(np.count_nonzero(white))
    yy, xx = np.nonzero(white)
    cx = int(xx.sum()) * 1000 // (cnt * wd) if cnt else -1
    cy = int(yy.sum()) * 1000 // (cnt * h) if cnt else -1
    return dict(share=share, grid=grid, warm=warm, cx=cx, cy=cy, size=(W, H), mask=white, cls=cls)
# ---------------------------------------------------------------- END VERBATIM


# ---------------------------------------------------------------- part A: the ledger columns that white_field.py does not compute
# white_field.py returns grid and warm but contains no code for the ledger columns row_profile, col_profile,
# warmth_left, warmth_right.  The definitions below were INFERRED by testing candidates against the ledger
# (see ledger_repro.md); they are integer-only.

def tdiv(a, b):
    """integer division truncating toward zero (equal to int(a / b) for the means the ledger holds)"""
    return a // b if a >= 0 else -((-a) // b)


def row_profile(grid):
    """one digit per row band: mean of the 12 cell shares (per mille) // 100, capped at 9"""
    return ''.join(str(min(9, int(grid[r].sum()) // (COLS * 100))) for r in range(ROWS))


def col_profile(grid):
    """one digit per column band: mean of the 24 cell shares (per mille) // 100, capped at 9"""
    return ''.join(str(min(9, int(grid[:, c].sum()) // (ROWS * 100))) for c in range(COLS))


def warmth_halves(warm):
    """(left, right): mean over the 24 x 6 cells of the left / right half of the per-cell warmth, truncated"""
    n = ROWS * (COLS // 2)
    return tdiv(int(warm[:, :COLS // 2].sum()), n), tdiv(int(warm[:, COLS // 2:].sum()), n)


# ---------------------------------------------------------------- part B: the one-constant variant

def classify_white_T(rgb, white_mn=200):
    """classify() with the white rule 'mn >= 200' replaced by 'mn >= white_mn'; every other rule (including the
    grey bound mn < 200 and the order in which red, blue and ink override) is unchanged.  With white_mn = 200 the
    result equals classify() exactly (checked on all 78 pages by f4_rerun.py)."""
    R, G, B = (rgb[..., i].astype(np.int16) for i in range(3))
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    w = R - B
    cls = np.full(R.shape, 5, dtype=np.int8)
    cls[(mx - mn <= 22) & (mx >= 80) & (mn < 200)] = 4
    cls[(mn >= white_mn) & (mx - mn <= 30)] = 3
    cls[(w >= 45) & (R - G >= 20)] = 2
    cls[(B - R >= 10)] = 1
    cls[mx < 80] = 0
    return cls


def roi_of(rgb):
    H, W = rgb.shape[:2]
    return rgb[H * Y0 // 100:H * Y1 // 100, W * X0 // 100:W * X1 // 100]


def white_stats_T(rgb_roi, white_mn):
    """(white count, white share per mille of the ROI, cx per mille or -1, cy per mille or -1), integers"""
    cls = classify_white_T(rgb_roi, white_mn)
    h, wd = cls.shape
    white = cls == 3
    cnt = int(np.count_nonzero(white))
    yy, xx = np.nonzero(white)
    cx = int(xx.sum()) * 1000 // (cnt * wd) if cnt else -1
    cy = int(yy.sum()) * 1000 // (cnt * h) if cnt else -1
    return cnt, cnt * 1000 // (h * wd), cx, cy

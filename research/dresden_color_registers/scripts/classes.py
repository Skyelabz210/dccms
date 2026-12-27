# Rule-based integer pixel classes keyed to the flood page (PDF 78) histogram peaks and valleys.
import sys
sys.path.insert(0, 'scripts')
from common import *
NAMES = ['maroon', 'orange', 'yellow', 'turq_light', 'turq_dark', 'black_deep', 'black_second', 'gray_mid', 'white_pale', 'other_chromatic']
FALSE = [(150, 20, 30), (255, 140, 0), (255, 230, 0), (0, 220, 220), (0, 70, 200), (0, 0, 0), (110, 60, 160), (140, 140, 140), (255, 255, 255), (255, 0, 255)]
# thresholds (integers) measured on the flood page, see report C1
T = dict(S_chrom=64, black_split=68, black_top=100, gray_white_split=164, turq_split=120)
def classify(sub, T=T):
    R, G, B, Y, C, mx, mn = channels(sub)
    S = C * 255 // np.maximum(mx, 1)
    h = hue(sub)
    cls = np.full(Y.shape, 9, dtype=np.int64)
    neutral = S < T['S_chrom']
    chrom = ~neutral
    red = chrom & ((h >= 345) | ((h >= 0) & (h < 12)))
    ora = chrom & (h >= 12) & (h < 35)
    yel = chrom & (h >= 35) & (h < 70)
    tur = chrom & (h >= 160) & (h < 230)
    cls[red] = 0
    cls[ora] = 1
    cls[yel] = 2
    cls[tur & (Y >= T['turq_split'])] = 3
    cls[tur & (Y < T['turq_split'])] = 4
    cls[neutral & (Y < T['black_split'])] = 5
    cls[neutral & (Y >= T['black_split']) & (Y < T['black_top'])] = 6
    cls[neutral & (Y >= T['black_top']) & (Y < T['gray_white_split'])] = 7
    cls[neutral & (Y >= T['gray_white_split'])] = 8
    return cls
def false_color(cls, mask=None):
    lut = np.array(FALSE, dtype=np.uint8)
    img = lut[cls]
    if mask is not None:
        img[~mask] = (60, 90, 60)
    return img

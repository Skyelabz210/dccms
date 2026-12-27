# build 1/4-scale area-averaged RGB caches of the 78 SLUB photographs (for viewing and segmentation)
import sys, os, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
SPR = '/tmp/claude-0/s/781055622031/scratchpad'
SP = SPR + '/work/t2'
os.makedirs(SP + '/cache4', exist_ok=True)
def load4(pdf):
    im = Image.open(f'{SPR}/src/slub/slub_{pdf:08d}.jpg').convert('RGB')
    a = np.asarray(im)
    H, W = a.shape[:2]
    h4, w4 = H // 4, W // 4
    a = a[:h4 * 4, :w4 * 4].astype(np.uint16)
    a = a.reshape(h4, 4, w4, 4, 3).sum(axis=(1, 3)) // 16
    return a.astype(np.uint8), (W, H)
if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for pdf in range(lo, hi + 1):
        a, sz = load4(pdf)
        np.save(f'{SP}/cache4/p{pdf:02d}.npy', a)
        print(pdf, sz, a.shape, flush=True)

import sys, numpy as np
from PIL import Image
SP = '/tmp/claude-0/s/781055622031/scratchpad/work/t2'
# usage: mk_crop.py out.jpg pdf x0 y0 x1 y1 [scale_div]   coords in 1/4-cache pixels
out, pdf = sys.argv[1], int(sys.argv[2])
x0, y0, x1, y1 = [int(v) for v in sys.argv[3:7]]
sd = int(sys.argv[7]) if len(sys.argv) > 7 else 1
a = np.load(f'{SP}/cache4/p{pdf:02d}.npy')[y0:y1, x0:x1]
im = Image.fromarray(a)
if sd > 1:
    im = im.resize((im.width // sd, im.height // sd), Image.BILINEAR)
im.save(out, quality=90)
print(im.size)

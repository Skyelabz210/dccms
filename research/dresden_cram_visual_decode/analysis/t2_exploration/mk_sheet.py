import sys, numpy as np
from PIL import Image, ImageDraw
SP = '/tmp/claude-0/s/781055622031/scratchpad/work/t2'
pages = [int(x) for x in sys.argv[2].split(',')]
ncol = int(sys.argv[3]); sc = int(sys.argv[4])  # downscale factor relative to the 1/4 cache
tiles = []
for p in pages:
    a = np.load(f'{SP}/cache4/p{p:02d}.npy')
    im = Image.fromarray(a).resize((a.shape[1] // sc, a.shape[0] // sc), Image.BILINEAR)
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 60, 14], fill=(255, 255, 0)); d.text((2, 1), f'pdf{p}', fill=(0, 0, 0))
    tiles.append(im)
w, h = tiles[0].size
nrow = (len(tiles) + ncol - 1) // ncol
sheet = Image.new('RGB', (ncol * (w + 4), nrow * (h + 4)), (90, 0, 90))
for i, t in enumerate(tiles):
    sheet.paste(t, ((i % ncol) * (w + 4), (i // ncol) * (h + 4)))
sheet.save(sys.argv[1], quality=88)
print(sheet.size)

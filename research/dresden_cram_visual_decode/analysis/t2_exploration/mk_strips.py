import sys
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np, cv2
from PIL import Image, ImageDraw
import slub_cache as SC
side = sys.argv[2]; pages = [int(x) for x in sys.argv[3].split(',')]
x0, x1 = (20, 180) if side == 'L' else (768, 948)
tiles = []
for p in pages:
    a = SC.load4(p)
    s = a[:, x0:x1]
    s = cv2.resize(s, (s.shape[1], s.shape[0] // 2), interpolation=cv2.INTER_AREA)
    im = Image.fromarray(s); d = ImageDraw.Draw(im); d.text((4, 4), 'p%d' % p, fill=(255, 255, 0))
    # x tick marks every 20 px of coarse coordinates
    for xx in range(x0, x1, 20):
        d.line([(xx - x0, 0), (xx - x0, 6)], fill=(0, 255, 255))
        d.text((xx - x0 + 1, 8), str(xx), fill=(0, 255, 255))
    tiles.append(np.array(im))
sheet = np.concatenate([np.pad(t, ((0, 0), (0, 3), (0, 0)), constant_values=128) for t in tiles], axis=1)
Image.fromarray(sheet).save(sys.argv[1], quality=90); print(sheet.shape)

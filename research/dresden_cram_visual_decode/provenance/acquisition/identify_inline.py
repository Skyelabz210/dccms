import sys, glob, os
import numpy as np
from PIL import Image
inline_path, raw_dir = sys.argv[1], sys.argv[2]
def thumb(p, size=(171, 338)):
    return np.asarray(Image.open(p).convert('RGB').resize(size, Image.BILINEAR)).astype(np.int32)
q = thumb(inline_path)
rows = []
for p in sorted(glob.glob(os.path.join(raw_dir, 'wdl_pdf*.jpg'))):
    t = thumb(p)
    mad = float(np.abs(q - t).mean())
    rows.append((mad, os.path.basename(p)))
rows.sort()
print("best 6 matches by mean abs diff on 171x338 thumbnails (lower = closer):")
for mad, name in rows[:6]:
    print(f"  {name}  MAD={mad:.3f}")
print("worst:", rows[-1])

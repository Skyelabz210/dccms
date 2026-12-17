"""Crop a region of a native WDL facsimile page and upscale it for viewing.
Usage: python3 -I crop.py PDF x0 y0 x1 y1 scale out.png
PDF is the 1-based WDL PDF page; coordinates are native pixels (page image 684 x 1350).
Upscaling adds no information; it only makes small marks easier to see and count."""
import sys
from PIL import Image
pdf, x0, y0, x1, y1, scale = (int(v) for v in sys.argv[1:7])
out = sys.argv[7]
im = Image.open(f"/tmp/shell/native/p-{pdf-1:03d}.jpg").convert("RGB")
x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(im.width, x1), min(im.height, y1)
c = im.crop((x0, y0, x1, y1))
c = c.resize(((x1 - x0) * scale, (y1 - y0) * scale), Image.LANCZOS)
c.save(out)
print(out, c.size)

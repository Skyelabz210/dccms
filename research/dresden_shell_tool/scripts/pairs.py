# Make side-by-side labeled pairs of native WDL page images (684x1350) for visual survey.
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
def page(n):  # PDF page n (1-based) -> native image
    return Image.open(f"{src}/p-{n-1:03d}.jpg").convert("RGB")
for a in range(1, 79, 2):
    A, B = page(a), page(a+1)
    W = A.width + B.width + 10
    im = Image.new("RGB", (W, 1350 + 24), "white")
    im.paste(A, (0, 24)); im.paste(B, (A.width + 10, 24))
    d = ImageDraw.Draw(im)
    d.text((5, 5), f"PDF {a}", fill="black"); d.text((A.width + 15, 5), f"PDF {a+1}", fill="black")
    im.save(f"{out}/pair_{a:02d}_{a+1:02d}.png")

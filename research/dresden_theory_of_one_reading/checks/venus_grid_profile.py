"""Profile black-ink density of the Venus-table date grids (WDL PDF 50-53) to locate
row and column centres. Integer arithmetic only. Usage: python3 -I venus_grid_profile.py <pages_dir> <out_dir>"""
import sys
from PIL import Image
pages, out = sys.argv[1], sys.argv[2]
BOX = {50: (40, 150, 370, 680), 51: (40, 150, 380, 680), 52: (40, 150, 380, 680), 53: (40, 150, 380, 680)}
def black(p):
    r, g, b = p[:3]
    return r < 120 and g < 120 and b < 120 and (r - g) < 35
for n, (x0, y0, x1, y1) in BOX.items():
    im = Image.open(f'{pages}/p-{n-1:03d}.jpg').convert('RGB')
    px = im.load()
    rows = [sum(1 for x in range(x0, x1) if black(px[x, y])) for y in range(y0, y1)]
    cols = [sum(1 for y in range(y0, y1) if black(px[x, y])) for x in range(x0, x1)]
    # smooth with integer window sums
    def smooth(v, w):
        return [sum(v[max(0, i - w):i + w + 1]) for i in range(len(v))]
    rs, cs = smooth(rows, 4), smooth(cols, 6)
    def peaks(v, mind, off):
        idx = sorted(range(len(v)), key=lambda i: -v[i]); chosen = []
        for i in idx:
            if all(abs(i - j) >= mind for j in chosen): chosen.append(i)
            if len(chosen) >= 20: break
        return sorted(off + i for i in chosen if v[i] * 3 >= max(v))
    print(n, 'row peaks', peaks(rs, 24, y0))
    print(n, 'col peaks', peaks(cs, 45, x0))

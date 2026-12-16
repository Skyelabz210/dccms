"""Ground colour of the three picture registers on PDF 49-53 (F46-F50), WDL facsimile renders 684x1350.
Integer pixel classes only: blue (B > R + 15 and B > 90), red (R > G + 40 and R > B + 40),
cream (all channels > 170 and max - min < 50). Counts are per mille of the box. Boxes are the picture
interiors, set by eye from a 0.7x crop of x 290..684, y 80..1340 (page px = 290 + rel/0.7, 80 + my/0.7)."""
import sys
from PIL import Image
PAGES = {49: 'F46', 50: 'F47', 51: 'F48', 52: 'F49', 53: 'F50'}
BOX = {  # rel x0, x1, my y0, y1 for top, middle, bottom
 49: [(40,200,110,330),(30,200,455,640),(25,210,720,860)],
 50: [(40,210,110,335),(30,215,440,640),(25,210,720,860)],
 51: [(40,210,120,335),(30,215,440,635),(30,215,720,860)],
 52: [(30,210,125,345),(25,210,455,645),(25,210,720,860)],
 53: [(20,210,130,350),(20,210,460,650),(20,210,725,860)],
}
def cls(r,g,b):
    if b > r + 15 and b > 90: return 'blue'
    if r > g + 40 and r > b + 40: return 'red'
    if min(r,g,b) > 170 and max(r,g,b) - min(r,g,b) < 50: return 'cream'
    return 'other'
for p, boxes in BOX.items():
    im = Image.open(f'/tmp/pages/p-{p-1:03d}.jpg').convert('RGB'); px = im.load()
    row = []
    for name,(a,b,c,d) in zip(('top','middle','bottom'), boxes):
        x0, x1 = 290 + a*10//7, 290 + b*10//7; y0, y1 = 80 + c*10//7, 80 + d*10//7
        n = {'blue':0,'red':0,'cream':0,'other':0}
        for y in range(y0,y1):
            for x in range(x0,x1): n[cls(*px[x,y])] += 1
        t = sum(n.values())
        pm = {k: v*1000//t for k,v in n.items()}
        lead = max(('blue','red','cream'), key=lambda k: n[k])
        row.append(f"{name}: {lead} (blue {pm['blue']}, red {pm['red']}, cream {pm['cream']} per mille)")
    print(f'PDF {p} [{PAGES[p]}]  ' + ' | '.join(row))

"""Drop red candidates that coincide with a dot/bar group already recorded by Tests A-I, then lay the rest out
as numbered crops on contact sheets for classification by eye. Integers only.
Frame coordinates of Tests A-I = native * 1774 // 684."""
import csv, sys
from PIL import Image, ImageDraw
cand = list(csv.DictReader(open("data/red_shell_candidates.csv")))
groups = list(csv.DictReader(open("/mnt/project-files/dresden_tests_A_I/dotbar_groups.csv")))
byp = {}
for g in groups:
    if g["shell"] == "1": continue
    byp.setdefault(int(g["pdf_page"]), []).append((int(g["x"]), int(g["y"]), g["ink"]))
keep = []
for c in cand:
    p = int(c["pdf"]); x0, y0, x1, y1 = (int(c[k]) for k in ("x0", "y0", "x1", "y1"))
    X0, Y0, X1, Y1 = x0*1774//684 - 8, y0*1774//684 - 8, x1*1774//684 + 8, y1*1774//684 + 8
    hit = [g for g in byp.get(p, []) if X0 <= g[0] <= X1 and Y0 <= g[1] <= Y1]
    c["recorded_group_inside"] = len(hit)
    keep.append(c)
with open("data/red_shell_candidates_checked.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(keep[0].keys())); w.writeheader(); w.writerows(keep)
todo = [c for c in keep if c["recorded_group_inside"] == 0]
print("candidates", len(keep), "not on a recorded group", len(todo))
# contact sheets: 8 x 6 cells, each crop at 3x with margin 6 px
cw, chh = 240, 90
per = 48
for s in range(0, len(todo), per):
    sheet = Image.new("RGB", (8*cw, 6*chh), "white"); d = ImageDraw.Draw(sheet)
    for i, c in enumerate(todo[s:s+per]):
        p = int(c["pdf"]); x0, y0, x1, y1 = (int(c[k]) for k in ("x0", "y0", "x1", "y1"))
        im = Image.open(f"/tmp/shell/native/p-{p-1:03d}.jpg").convert("RGB")
        cr = im.crop((x0-6, y0-6, x1+6, y1+6)); cr = cr.resize((cr.width*3, cr.height*3), Image.NEAREST)
        cr.thumbnail((cw-4, chh-16))
        gx, gy = (i % 8)*cw, (i // 8)*chh
        sheet.paste(cr, (gx+2, gy+14)); d.text((gx+2, gy+1), f"{s+i} p{p} {x0},{y0}", fill=(0, 0, 255))
    sheet.save(f"/tmp/shell/redsheet_{s//per:02d}.png")
print("sheets", (len(todo)+per-1)//per)

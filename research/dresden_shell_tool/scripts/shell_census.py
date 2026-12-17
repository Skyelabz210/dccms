"""Census of red shell signs: the 75 recorded by Tests A-I plus red lens signs found by find_red_shells.py
and accepted by eye on the contact sheets (accepted indices listed below, in contact-sheet order).
A detected sign counts as already recorded when a recorded S lies within 12 native px of its box. Integers only."""
import csv
from collections import Counter
cand = list(csv.DictReader(open("data/red_shell_candidates_checked.csv")))
todo = [c for c in cand if c["recorded_group_inside"] == "0"]
accepted = [46,47,48,49,50,51,52,53,54,65,66,92,93,94,95,96,98,99,101,103,105,106,107,117,122,123,129,130,135,138,139,
            143,144,150,158,162] + list(range(164,181)) + [191] + list(range(194,203)) + [210,211,218,219,220,221,222,223,227,228,238,239]
g = list(csv.DictReader(open("/mnt/project-files/dresden_tests_A_I/dotbar_groups.csv")))
rec = [(int(x["pdf_page"]), int(x["x"])*684//1774, int(x["y"])*684//1774, x["group_id"], x["register"], x["pos"]) for x in g if x["shell"] == "1"]
rows = []
for r in rec:
    rows.append(dict(pdf=r[0], x=r[1], y=r[2], source="Tests A-I " + r[3], register=r[4], pos=r[5]))
new = 0
for i in accepted:
    c = todo[i]; p = int(c["pdf"]); x0, y0, x1, y1 = (int(c[k]) for k in ("x0", "y0", "x1", "y1"))
    if any(q[0] == p and x0 - 12 <= q[1] <= x1 + 12 and y0 - 12 <= q[2] <= y1 + 12 for q in rec):
        continue
    new += 1
    rows.append(dict(pdf=p, x=(x0+x1)//2, y=(y0+y1)//2, source=f"this task, detector row {i}", register="", pos="table or text row"))
rows.sort(key=lambda d: (d["pdf"], d["y"], d["x"]))
with open("data/shell_signs_census.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["pdf", "x", "y", "register", "pos", "source"]); w.writeheader(); w.writerows(rows)
print("recorded", len(rec), "new", new, "total", len(rows))
print(sorted(Counter(d["pdf"] for d in rows if d["source"].startswith("this")).items()))

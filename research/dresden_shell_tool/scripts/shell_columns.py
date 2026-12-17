"""For each recorded shell sign (Tests A-I, symbol S) rebuild its place-value column from the recorded groups:
groups whose x lies within DX native px of the shell, stacked by y, cut where the vertical gap exceeds GAP.
The lowest group of the run is the units place. Prints the column top to bottom, the shell's place index
(0 = units) and, when every place is a recorded value or S, the integer value with places 1, 20, 360, 7200, 144000.
Integers only. This is a proposal from the recorded data: every column is then checked by eye."""
import csv, sys
DX, GAP = 16, 34
g = list(csv.DictReader(open('/mnt/project-files/dresden_tests_A_I/dotbar_groups.csv')))
pts = {}
for x in g:
    p = int(x['pdf_page'])
    pts.setdefault(p, []).append(dict(id=x['group_id'], x=int(x['x'])*684//1774, y=int(x['y'])*684//1774,
                     v=('S' if x['shell'] == '1' else int(x['value'])), ink=x['ink'], reg=x['register']))
W = [1, 20, 360, 7200, 144000, 2880000]
out = []
for p, L in sorted(pts.items()):
    for s in [q for q in L if q['v'] == 'S']:
        col = sorted([q for q in L if abs(q['x'] - s['x']) <= DX and q['reg'] == s['reg']], key=lambda q: q['y'])
        i = col.index(s)
        lo = i
        while lo > 0 and col[lo]['y'] - col[lo-1]['y'] <= GAP: lo -= 1
        hi = i
        while hi < len(col)-1 and col[hi+1]['y'] - col[hi]['y'] <= GAP: hi += 1
        run = col[lo:hi+1]
        place = hi - i
        # a red non-shell group at the bottom of the run is a date coefficient, not a place
        while run and run[-1]['v'] != 'S' and run[-1]['ink'] == 'red' and len(run) > 1 and run[-1] is not s:
            run = run[:-1]
        place = len(run) - 1 - run.index(s)
        digits = [q['v'] for q in run]
        val = sum((0 if d == 'S' else d) * W[k] for k, d in enumerate(reversed(digits))) if len(digits) <= 6 else None
        ok3 = all(d == 'S' or d < 18 for k, d in enumerate(reversed(digits)) if k == 1)
        out.append([p, s['reg'], s['id'], s['x'], s['y'], place, '.'.join('0' if d == 'S' else str(d) for d in digits),
                    len(digits), val, val % 20 if val is not None else '', val % 13 if val is not None else '',
                    val % 260 if val is not None else '', 'ok' if ok3 else 'second place >= 18'])
with open('data/shell_columns_proposed.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['pdf', 'register', 'group_id', 'x_native', 'y_native', 'shell_place', 'column_digits', 'n_places', 'value',
                'mod20', 'mod13', 'mod260', 'check'])
    w.writerows(out)
from collections import Counter
print(Counter(r[5] for r in out))
for r in out: print(r)

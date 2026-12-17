# R1, R2: red state lane advanced by black steps. Reproduces Tests A-I's 93/152 first, then scores every
# modulus 2..30 against a step-shuffle baseline, and tests the swapped roles (black state, red step).
import sys, json
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common_lanes import *

G = load_groups()
by = by_register(G)

def triples(pattern):
    out = []
    a_ink, d_ink = pattern
    for key, gs in sorted(by.items()):
        for row in rows_of(gs):
            for a, d, b in zip(row, row[1:], row[2:]):
                if a['ink'] == a_ink and d['ink'] == d_ink and b['ink'] == a_ink and '' not in (a['value'], d['value'], b['value']):
                    out.append((key, a, d, b))
    return out

def closures(tr, m, steps=None):
    h = 0
    for i, (key, a, d, b) in enumerate(tr):
        dv = d['value'] if steps is None else steps[i]
        if (a['value'] + dv - b['value']) % m == 0:
            h += 1
    return h

res = {}
for name, pat in (('red_state_black_step', ('red', 'black')), ('black_state_red_step', ('black', 'red'))):
    tr = triples(pat)
    N = 10000
    rng = Rng(20261216)
    steps0 = [t[2]['value'] for t in tr]
    obs = {m: closures(tr, m) for m in range(2, 31)}
    sums = {m: 0 for m in obs}; ge = {m: 0 for m in obs}; mx = {m: 0 for m in obs}
    for k in range(N):
        s = steps0[:]
        rng.shuffle(s)
        for m in obs:
            c = closures(tr, m, s)
            sums[m] += c
            if c >= obs[m]: ge[m] += 1
            if c > mx[m]: mx[m] = c
    rows = []
    for m in sorted(obs):
        # mean of the shuffle baseline as an exact fraction
        mean = Fraction(sums[m], N)
        rows.append({'modulus': m, 'closures': obs[m], 'triples': len(tr),
                     'shuffle_mean_x1000': sums[m] * 1000 // N,
                     'excess_over_shuffle_x1000': obs[m] * 1000 - sums[m] * 1000 // N,
                     'shuffles_at_or_above': ge[m], 'shuffles': N, 'shuffle_max': mx[m]})
    res[name] = rows
    best = max(rows, key=lambda r: r['excess_over_shuffle_x1000'])
    print(name, 'triples', len(tr), 'best excess at modulus', best['modulus'])
    for r in rows:
        print('  mod %2d  closes %3d/%d  shuffle mean %d/1000  excess %6d/1000  shuffles>=obs %5d/%d  shuffle max %d' % (
            r['modulus'], r['closures'], r['triples'], r['shuffle_mean_x1000'], r['excess_over_shuffle_x1000'], r['shuffles_at_or_above'], N, r['shuffle_max']))

json.dump(res, open(OUT + 'data/red_lane.json', 'w'), indent=1)
import csv as _c
w = _c.writer(open(OUT + 'red_lane_moduli.csv', 'w', newline=''))
w.writerow(['lane_pattern', 'modulus', 'closures', 'triples', 'shuffle_mean_x1000', 'excess_over_shuffle_x1000', 'shuffles_at_or_above', 'shuffles', 'shuffle_max'])
for name, rows in res.items():
    for r in rows:
        w.writerow([name, r['modulus'], r['closures'], r['triples'], r['shuffle_mean_x1000'], r['excess_over_shuffle_x1000'], r['shuffles_at_or_above'], r['shuffles'], r['shuffle_max']])

# W1 fill-and-drop runs, periodicity; W2 moving front of the white's centroid. Baselines: shuffled orders.
import sys, csv, json
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common_lanes import *
rows = {int(r['pdf_page']): r for r in csv.DictReader(open(OUT + 'white_per_leaf.csv'))}
def series(key, order):
    return [int(rows[p][key]) if rows[p].get(key) not in (None, '') else None for p in order]

def drop_events(v, minpeak=8):
    ev = []
    for i in range(1, len(v) - 1):
        if v[i] is None or v[i + 1] is None: continue
        if v[i] >= minpeak and v[i + 1] * 4 <= v[i]:
            k = 0; j = i
            while j > 0 and v[j - 1] is not None and v[j - 1] < v[j]:
                k += 1; j -= 1
            if k >= 2:
                ev.append((i, k))
    return ev

def acf(v, lag):
    xs = [x for x in v if x is not None]; n = len(xs)
    mean_num = sum(xs)
    s = 0; c = 0
    for i in range(len(v) - lag):
        if v[i] is None or v[i + lag] is None: continue
        s += (v[i] * n - mean_num) * (v[i + lag] * n - mean_num); c += 1
    return s, c

def persistence(v):
    st = [v[i + 1] - v[i] for i in range(len(v) - 1) if v[i] is not None and v[i + 1] is not None]
    same = sum(1 for a, b in zip(st, st[1:]) if a * b > 0)
    longest = cur = 0; prev = 0
    for d in st:
        if d != 0 and prev != 0 and (d > 0) == (prev > 0): cur += 1
        else: cur = 1 if d != 0 else 0
        longest = max(longest, cur); prev = d
    return same, len(st) - 1, longest

orders = {'pdf_order': [list(range(1, 79))], 'mounted_strips': [STRIPS[k] for k in ('P1', 'P2', 'P3', 'P4')]}
N = 10000
out = {}
rng = Rng(46474849)
for key in ('bright_pm', 'white_touching_red_pm', 'white_pm'):
    for oname, segs in orders.items():
        vs = [series(key, s) for s in segs]
        ev = [e for v in vs for e in drop_events(v)]
        obs_n = len(ev); obs_k = sorted(k for _, k in ev)
        ge_n = 0; kcount = {}
        for t in range(N):
            tot = 0
            for v in vs:
                w = v[:]; rng.shuffle(w)
                e = drop_events(w); tot += len(e)
                for _, k in e: kcount[k] = kcount.get(k, 0) + 1
            if tot >= obs_n: ge_n += 1
        rec = {'events': obs_n, 'rise_lengths': obs_k, 'event_places': [(segs[si][i] if False else None) for si in []],
               'shuffles_with_at_least_as_many_events': ge_n, 'shuffles': N,
               'shuffle_rise_length_totals': dict(sorted(kcount.items()))}
        # where the events are (pdf pages of the peak and the drop)
        places = []
        for s, v in zip(segs, vs):
            for i, k in drop_events(v):
                places.append({'rise_from': s[i - k], 'peak': s[i], 'drop_to': s[i + 1], 'rise_length': k,
                               'values': v[i - k:i + 2]})
        rec['event_places'] = places
        # periodicity, lags 2..30, pooled over segments
        lagres = {}
        for L in range(2, 31):
            so = 0; co = 0
            for v in vs:
                s_, c_ = acf(v, L); so += s_; co += c_
            if co == 0: continue
            ge = 0
            for t in range(300):
                st = 0
                for v in vs:
                    w = v[:]; rng.shuffle(w); s_, c_ = acf(w, L); st += s_
                if st >= so: ge += 1
            lagres[L] = {'acf_sign': (so > 0) - (so < 0), 'shuffles_at_or_above_of_300': ge}
        rec['lags_upper_tail'] = {L: r['shuffles_at_or_above_of_300'] for L, r in lagres.items() if r['shuffles_at_or_above_of_300'] <= 6}
        out[key + '|' + oname] = rec
        print(key, oname, 'events', obs_n, 'rise lengths', obs_k, 'shuffles>=', ge_n, '/', N, 'lags in top 2%:', rec['lags_upper_tail'])
        for pl in places: print('    ', pl)

# W2 moving front
front = {}
for key in ('bright_cx_pm', 'bright_cy_pm', 'wred_cx_pm', 'wred_cy_pm'):
    for oname, segs in orders.items():
        vs = [series(key, s) for s in segs]
        same = pairs = longest = 0
        for v in vs:
            a, b, c = persistence(v); same += a; pairs += b; longest = max(longest, c)
        ge_same = ge_long = 0
        for t in range(N):
            s2 = l2 = 0
            for v in vs:
                w = v[:]; rng.shuffle(w); a, b, c = persistence(w); s2 += a; l2 = max(l2, c)
            if s2 >= same: ge_same += 1
            if l2 >= longest: ge_long += 1
        front[key + '|' + oname] = {'same_direction_step_pairs': same, 'step_pairs': pairs, 'longest_same_direction_run': longest,
                                    'shuffles_same_at_or_above': ge_same, 'shuffles_longest_at_or_above': ge_long, 'shuffles': N}
        print(key, oname, front[key + '|' + oname])
json.dump({'fill_and_drop': out, 'moving_front': front}, open(OUT + 'data/white_lane.json', 'w'), indent=1, default=str)

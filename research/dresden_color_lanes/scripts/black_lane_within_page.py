# K1 control: compare chain-step blacks with the other black numerals on the SAME page (page exposure removed).
# Label shuffle within each page and mark type. Integers only.
import sys, csv, json
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from common_lanes import *
rows = list(csv.DictReader(open(OUT + 'black_groups_levels.csv')))
for r in rows:
    r['y_q10'] = int(r['y_q10']); r['pdf_page'] = int(r['pdf_page'])
strata = {}
for r in rows:
    strata.setdefault((r['pdf_page'], r['mark_type']), []).append(r)
def stat(groups):
    # sum over strata of (sum of step coreY * n_other - sum of other coreY * n_step), and weight n_step*n_other
    num = 0; wt = 0
    for gs in groups:
        S = [g['y_q10'] for g in gs if g['lane_role'].startswith('step')]
        O = [g['y_q10'] for g in gs if not g['lane_role'].startswith('step')]
        if S and O:
            num += sum(S) * len(O) - sum(O) * len(S)
            wt += len(S) * len(O)
    return num, wt
res = {}
rng = Rng(7)
for mt in ('dots_only', 'dots_and_bars', 'bars_only', 'all'):
    gs = [v for (p, m), v in strata.items() if mt == 'all' or m == mt]
    num, wt = stat(gs)
    nsteps = sum(1 for v in gs for g in v if g['lane_role'].startswith('step'))
    nother = sum(1 for v in gs for g in v if not g['lane_role'].startswith('step') and any(h['lane_role'].startswith('step') for h in v))
    N = 5000; le = 0
    labs = [[g['lane_role'] for g in v] for v in gs]
    for k in range(N):
        sh = []
        for v, l in zip(gs, labs):
            l2 = l[:]; rng.shuffle(l2)
            sh.append([dict(g, lane_role=x) for g, x in zip(v, l2)])
        n2, w2 = stat(sh)
        if n2 <= num: le += 1
    res[mt] = {'step_groups_with_same_page_partners': nsteps, 'other_black_groups_on_those_pages_and_types': nother,
               'mean_step_minus_other_coreY_x100': (num * 100 // wt) if wt else None,
               'shuffles_at_or_below_observed': le, 'shuffles': N}
    print(mt, res[mt])
json.dump(res, open(OUT + 'data/black_lane_within_page.json', 'w'), indent=1)

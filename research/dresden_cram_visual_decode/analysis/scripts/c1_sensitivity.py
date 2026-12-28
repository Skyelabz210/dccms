"""Part C1 sensitivity: re-run the edge analysis on all 78 pages with one constant of the rule changed at a time and compare the
flagged (page, edge) sets with the baseline.  T2 measurement script.  Run: SP/venv/bin/python -I c1_sensitivity.py
Writes R/analysis/edge_loss/edge_loss_sensitivity.csv and prints the same table."""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import edge_lib as E

OUT = '/home/user/dccms/research/dresden_cram_visual_decode/analysis/edge_loss'
PRIOR = dict(L=(76.0, 0.0), R=(880.2, 0.0))
BASE = dict(T_MOUNT=E.T_MOUNT, K=E.K, DISP=E.DISP, FLAG_RUN=E.FLAG_RUN, FLAG_DEPTH=E.FLAG_DEPTH, BH=E.BH, TOL_TB=E.TOL_TB)
VARIANTS = [
    ('baseline', {}),
    ('T_MOUNT=100', dict(T_MOUNT=100)), ('T_MOUNT=130', dict(T_MOUNT=130)),
    ('K=6', dict(K=6)), ('K=10', dict(K=10)),
    ('DISP=FLAG_DEPTH=12', dict(DISP=12, FLAG_DEPTH=12)), ('DISP=FLAG_DEPTH=18', dict(DISP=18, FLAG_DEPTH=18)),
    ('FLAG_RUN=60', dict(FLAG_RUN=60)), ('FLAG_RUN=100', dict(FLAG_RUN=100)),
    ('TOL_TB=4', dict(TOL_TB=4)), ('TOL_TB=8', dict(TOL_TB=8)),
    ('BH=48', dict(BH=48)), ('BH=96', dict(BH=96)),
]


def run(over):
    for k, v in BASE.items():
        setattr(E, k, v)
    for k, v in over.items():
        setattr(E, k, v)
    flagged = {}
    miss = {}
    for pdf in range(1, 79):
        r = E.analyse(pdf, prior=PRIOR)
        for e in E.EDGES:
            if r['E'][e]['flag'] == 'yes':
                flagged[(pdf, e)] = (r['E'][e]['missing_per_mille'], r['E'][e]['notch'], r['E'][e]['run'])
    return flagged


def main():
    base = None
    rows = []
    for name, over in VARIANTS:
        f = run(over)
        if base is None:
            base = f
            top10 = sorted(base, key=lambda k: -base[k][0])[:10]
        keep = len(set(f) & set(base))
        lost = len(set(base) - set(f))
        gained = len(set(f) - set(base))
        pages = sorted({p for p, _ in f})
        top_keep = sum(1 for k in top10 if k in f)
        rows.append(dict(variant=name, flagged_edges=len(f), flagged_pages=len(pages), kept_of_baseline=keep, lost=lost, gained=gained,
                         top10_by_missing_area_kept=top_keep, lost_edges=' '.join('p%d%s' % k for k in sorted(set(base) - set(f))),
                         gained_edges=' '.join('p%d%s' % k for k in sorted(set(f) - set(base)))))
        print('%-20s edges %2d pages %2d kept %2d/%d lost %2d gained %2d top10 kept %2d/10 | lost: %s | gained: %s' %
              (name, len(f), len(pages), keep, len(base), lost, gained, top_keep, rows[-1]['lost_edges'], rows[-1]['gained_edges']), flush=True)
    for k, v in BASE.items():
        setattr(E, k, v)
    with open(OUT + '/edge_loss_sensitivity.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print('top10 by missing area (baseline):', ['p%d%s' % k for k in top10])


if __name__ == '__main__':
    main()

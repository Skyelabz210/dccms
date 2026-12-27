#!/usr/bin/env python3
"""Part B: node F4 of R/prior_session/follow_the_front_report.md, threshold rerun.

Node F4: "The white thresholds are one choice. Test: rerun the ledger at white mn >= 190 and >= 210 and count the side
changes again. Gate: the three runs still change side at every fold."

Here: white mn thresholds 180, 190, 200 (baseline), 210, 220, 230; every other rule of TONE5_v1 unchanged (white also
requires mx - mn <= 30; red, blue and ink still override; grey bound untouched, it cannot change the white mask).
Side of a page = L if white_cx < 500 per mille else R (white_cx = -1: no white, reported separately).
Exact chances with fractions.Fraction.  MEASURED, integers and exact fractions only.

Run:  SP/venv/bin/python -I R/analysis/scripts/b_f4_rerun.py
Writes R/analysis/f4_rerun/f4_rerun.csv, f4_white_cx_by_threshold.csv, f4_rerun.md, f4_rerun_output.txt
"""
import csv
import itertools
import json
import os
import sys
from fractions import Fraction
from math import comb

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tone5_v1 as T                # noqa: E402

SPR = '/tmp/claude-0/s/781055622031/scratchpad'
R = '/home/user/dccms/research/dresden_cram_visual_decode'
OUT = R + '/analysis/f4_rerun'
WDL = SPR + '/shared/wdl_raw/wdl_pdf%02d.jpg'
THRESHOLDS = (180, 190, 200, 210, 220, 230)
BASE = 200
DECLARED = (190, 210)                # the two reruns named by node F4
# run definitions used in the report: (name, first pdf, last pdf, long run used in the product?)
RUNS = (('F29-F45', 32, 48, True), ('F61-F74', 65, 78, True), ('F51-F60', 54, 63, True),
        ('F46-F50', 49, 53, False), ('F1-F24', 1, 24, False), ('F25-F28', 25, 28, False))


# ---------------------------------------------------------------- exact combinatorics
def n_alternating(a, b):
    """number of arrangements of a L and b R (a + b >= 2) that change side at every fold:
    2 if a == b, 1 if |a - b| == 1, else 0.  (The brief's shorthand '1 if a != b' is right whenever a perfectly
    alternating run was observed, because then |a - b| <= 1; for any other counts the number is 0.)"""
    if a == b:
        return 2
    return 1 if abs(a - b) == 1 else 0


def chance_perfect(a, b):
    return Fraction(n_alternating(a, b), comb(a + b, a))


def n_with_runs(a, b, r):
    """number of 0/1 sequences with a L and b R that consist of exactly r maximal runs (r >= 1)"""
    if a == 0 or b == 0:
        return 1 if r == 1 else 0

    def c(n, k):
        return comb(n, k) if 0 <= k <= n else 0
    if r % 2 == 0:
        m = r // 2
        return 2 * c(a - 1, m - 1) * c(b - 1, m - 1)
    m = r // 2
    return c(a - 1, m) * c(b - 1, m - 1) + c(a - 1, m - 1) * c(b - 1, m)


def tail_changes(a, b, changes):
    """exact P(number of side changes >= changes) over uniformly random arrangements with a L and b R"""
    n = a + b
    tot = sum(n_with_runs(a, b, r) for r in range(changes + 1, n + 1))
    return Fraction(tot, comb(n, a))


def self_test():
    """exhaustive check of the formulas for every a + b <= 12 (all C(n, a) arrangements enumerated by the positions of the L pages)"""
    for n in range(2, 13):
        for a in range(0, n + 1):
            b = n - a
            seqs = []
            for pos in itertools.combinations(range(n), a):
                s = [1] * n
                for i in pos:
                    s[i] = 0
                seqs.append(s)
            assert len(seqs) == comb(n, a)
            alt = sum(1 for s in seqs if all(s[i] != s[i + 1] for i in range(n - 1)))
            assert alt == n_alternating(a, b), (a, b, alt)
            runs = [1 + sum(1 for i in range(n - 1) if s[i] != s[i + 1]) for s in seqs]
            for r in range(1, n + 1):
                assert runs.count(r) == n_with_runs(a, b, r), (a, b, r)
    return True


def fr(f):
    return '%d/%d' % (f.numerator, f.denominator) if f.denominator != 1 else '%d' % f.numerator


def main():
    os.makedirs(OUT, exist_ok=True)
    key = json.load(open(R + '/page_key.json'))
    label = {p['pdf']: ('F%d' % p['f_number'] if p['f_number'] else 'pale-pdf%d' % p['pdf']) for p in key['pages']}
    led = {}
    with open(R + '/prior_session/white_field_ledger.csv', newline='') as fh:
        for row in csv.DictReader(fh):
            led[int(row['pdf_page'])] = row
    out = []
    P = lambda s='': (print(s), out.append(s))  # noqa: E731

    P('self-test of the exact formulas (exhaustive enumeration, every n <= 12): %s' % self_test())

    # ---------------------------------------------------------------- measure
    cx = {t: {} for t in THRESHOLDS}
    share = {t: {} for t in THRESHOLDS}
    base_equal_arrays = 0
    for pdf in range(1, 79):
        rgb = np.asarray(Image.open(WDL % pdf).convert('RGB'))
        roi = T.roi_of(rgb)
        for t in THRESHOLDS:
            cnt, sh, cxx, cyy = T.white_stats_T(roi, t)
            cx[t][pdf], share[t][pdf] = cxx, sh
        # baseline identity: the one-constant variant at 200 equals the verbatim classify() pixel for pixel
        cls_v, _, _ = T.classify(roi)
        if np.array_equal(cls_v, T.classify_white_T(roi, BASE)):
            base_equal_arrays += 1
    base_cx_ok = sum(1 for pdf in range(1, 79) if cx[BASE][pdf] == int(led[pdf]['white_cx']))
    base_sh_ok = sum(1 for pdf in range(1, 79) if share[BASE][pdf] == int(led[pdf]['white_per_mille']))
    P('baseline check at white mn >= 200: classify_white_T equals the verbatim classify() pixel for pixel on %d of 78 pages;'
      ' white_cx equals the ledger on %d of 78; white share equals the ledger on %d of 78' % (base_equal_arrays, base_cx_ok, base_sh_ok))
    nowhite = {t: [p for p in range(1, 79) if cx[t][p] == -1] for t in THRESHOLDS}
    P('pages with no white at all (white_cx = -1): ' + '; '.join('mn>=%d: %s' % (t, nowhite[t] or 'none') for t in THRESHOLDS))
    P('')

    def side(t, pdf):
        v = cx[t][pdf]
        return '-' if v < 0 else ('L' if v < 500 else 'R')

    rows = []                       # for csv
    results = {}                    # (t, runname) -> dict
    for t in THRESHOLDS:
        for name, p0, p1, longrun in RUNS:
            pdfs = list(range(p0, p1 + 1))
            s = ''.join(side(t, p) for p in pdfs)
            n = len(pdfs)
            folds = n - 1
            nofold = [(label[pdfs[i]], label[pdfs[i + 1]]) for i in range(folds) if s[i] == '-' or s[i + 1] == '-']
            changed = [i for i in range(folds) if '-' not in (s[i], s[i + 1]) and s[i] != s[i + 1]]
            same = [i for i in range(folds) if '-' not in (s[i], s[i + 1]) and s[i] == s[i + 1]]
            a, b = s.count('L'), s.count('R')
            assert a + b + s.count('-') == n
            if s.count('-') == 0:
                ch = chance_perfect(a, b)
                tl = tail_changes(a, b, len(changed))
                perfect = len(changed) == folds
            else:
                ch = tl = None
                perfect = False
            margins = [(abs(cx[t][p] - 500), label[p], cx[t][p]) for p in pdfs if cx[t][p] >= 0]
            mm = min(margins)
            results[(t, name)] = dict(t=t, run=name, pdf0=p0, pdf1=p1, n=n, s=s, folds=folds, changes=len(changed), perfect=perfect,
                                      a=a, b=b, nowhite=s.count('-'),
                                      stay=['%s|%s' % (label[pdfs[i]], label[pdfs[i + 1]]) for i in same],
                                      chance=ch, tail=tl, nalt=n_alternating(a, b) if ch is not None else None,
                                      comb=comb(n, a), minmargin=mm, longrun=longrun)

    # ---------------------------------------------------------------- print, results first
    P('FOLD COUNTS AND SIDE STRINGS (L = white centre left of 500 per mille, R = right)')
    for t in THRESHOLDS:
        P('')
        P('white mn >= %d%s' % (t, '   (baseline: the ledger)' if t == BASE else ('   (declared by node F4)' if t in DECLARED else '   (extra, for sensitivity)')))
        for name, p0, p1, longrun in RUNS:
            r = results[(t, name)]
            P('  %-8s (pdf %2d-%2d)  %-*s  changes side at %2d of %2d folds%s' % (name, p0, p1, 25, r['s'], r['changes'], r['folds'],
                                                                                   '' if r['perfect'] else ('   not at: ' + ', '.join(r['stay']) if r['stay'] else '')))
    P('')
    P('EXACT CHANCE OF PERFECT ALTERNATION under uniformly random arrangement of the same side counts (n pages, a on L, b on R)')
    P('  arrangements = C(n, a); perfectly alternating arrangements = 2 if a == b, 1 if |a - b| = 1, else 0')
    prod = {}
    prod_tail = {}
    for t in THRESHOLDS:
        P('')
        P('white mn >= %d' % t)
        pr, pt = Fraction(1), Fraction(1)
        nperf = 0
        for name, p0, p1, longrun in RUNS:
            r = results[(t, name)]
            tag = ' *' if longrun else '  '
            P(' %s%-8s n=%2d a(L)=%2d b(R)=%2d  C(n,a)=%-9d alternating arrangements=%d  chance of perfect alternation = %s   [observed: %d of %d folds change%s]   exact P(changes >= observed) = %s'
              % (tag, name, r['n'], r['a'], r['b'], r['comb'], r['nalt'], fr(r['chance']), r['changes'], r['folds'], '; perfect' if r['perfect'] else '', fr(r['tail'])))
            if longrun:
                pr *= r['chance']
                pt *= r['tail']
                nperf += int(r['perfect'])
        prod[t], prod_tail[t] = pr, pt
        P('  product of the three long runs (*): %s   (perfect alternation observed in %d of 3 long runs)' % (fr(pr), nperf))
        if pr != 0:
            P('  that is 1 in %d' % (pr.denominator // pr.numerator) if pr.denominator % pr.numerator == 0 else '  that is about 1 in %.6g (exact fraction above)' % (pr.denominator / pr.numerator))
        P('  product of the exact tails P(changes >= observed) over the three long runs: %s' % fr(pt))
    P('')

    # ---------------------------------------------------------------- sensitivity
    P('SENSITIVITY')
    broke = []
    for t in THRESHOLDS:
        for name, p0, p1, longrun in RUNS:
            if longrun and not results[(t, name)]['perfect']:
                broke.append((t, name, results[(t, name)]['stay'], results[(t, name)]['changes'], results[(t, name)]['folds']))
    if broke:
        for t, name, stay, ch, fo in broke:
            P('  mn >= %d: long run %s stops alternating: %d of %d folds change; the side stays across %s' % (t, name, ch, fo, ', '.join(stay)))
    else:
        P('  no long run stops alternating at any of the six thresholds')
    P('  closest page to the 500 line in each long run (margin in per mille, page, its cx):')
    for t in THRESHOLDS:
        P('    mn >= %d: ' % t + '; '.join('%s %d (%s, cx %d)' % ((name,) + (results[(t, name)]['minmargin'][0], results[(t, name)]['minmargin'][1], results[(t, name)]['minmargin'][2])) for name, _, _, lr in RUNS if lr))
    # flips of the side label of any page between the baseline and each threshold
    P('  pages whose side label differs from the baseline (mn >= 200), by threshold:')
    for t in THRESHOLDS:
        if t == BASE:
            continue
        fl = [(label[p], side(BASE, p), side(t, p), cx[BASE][p], cx[t][p]) for p in range(1, 79) if side(t, p) != side(BASE, p)]
        P('    mn >= %d: %d pages: %s' % (t, len(fl), '; '.join('%s %s->%s (cx %d->%d)' % f for f in fl) if fl else 'none'))
    P('')

    # ---------------------------------------------------------------- node F4
    decl_ok = all(results[(t, name)]['perfect'] for t in DECLARED for name, _, _, lr in RUNS if lr)
    all_ok = all(results[(t, name)]['perfect'] for t in THRESHOLDS for name, _, _, lr in RUNS if lr)
    n_long_folds = sum(results[(BASE, name)]['folds'] for name, _, _, lr in RUNS if lr)
    P('NODE F4 (gate: the three runs still change side at every fold, at mn >= 190 and mn >= 210)')
    for t in DECLARED:
        P('  mn >= %d: ' % t + ', '.join('%s %d of %d' % (name, results[(t, name)]['changes'], results[(t, name)]['folds']) for name, _, _, lr in RUNS if lr))
    P('  F4: %s' % ('PASS' if decl_ok else 'FAIL'))
    P('  over all six thresholds 180..230: %s' % ('every long run changes side at every fold at every threshold' if all_ok else 'NOT every long run alternates at every threshold (see SENSITIVITY)'))
    P('')

    # ---------------------------------------------------------------- csv
    with open(OUT + '/f4_rerun.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['white_mn', 'run', 'pdf_first', 'pdf_last', 'n_pages', 'side_string', 'n_L', 'n_R', 'n_no_white',
                    'folds', 'folds_changing_side', 'every_fold_changes', 'folds_not_changing',
                    'C_n_a', 'alternating_arrangements', 'chance_perfect_alternation', 'chance_num', 'chance_den',
                    'exact_P_changes_ge_observed', 'long_run_in_product', 'closest_to_500_margin', 'closest_page', 'closest_cx',
                    'product_long_runs_chance', 'product_long_runs_tail'])
        for t in THRESHOLDS:
            for name, p0, p1, longrun in RUNS:
                r = results[(t, name)]
                w.writerow([t, name, p0, p1, r['n'], r['s'], r['a'], r['b'], r['nowhite'], r['folds'], r['changes'],
                            'yes' if r['perfect'] else 'no', ' '.join(r['stay']) or '-', r['comb'], r['nalt'],
                            fr(r['chance']), r['chance'].numerator, r['chance'].denominator, fr(r['tail']),
                            'yes' if longrun else 'no', r['minmargin'][0], r['minmargin'][1], r['minmargin'][2],
                            fr(prod[t]) if longrun else '', fr(prod_tail[t]) if longrun else ''])
    with open(OUT + '/f4_white_cx_by_threshold.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['pdf', 'label'] + ['cx_mn%d' % t for t in THRESHOLDS] + ['white_per_mille_mn%d' % t for t in THRESHOLDS] + ['side_mn%d' % t for t in THRESHOLDS])
        for pdf in range(1, 79):
            w.writerow([pdf, label[pdf]] + [cx[t][pdf] for t in THRESHOLDS] + [share[t][pdf] for t in THRESHOLDS] + [side(t, pdf) for t in THRESHOLDS])
    with open(OUT + '/f4_rerun_output.txt', 'w') as fh:
        fh.write('\n'.join(out) + '\n')

    # ---------------------------------------------------------------- markdown
    md = []
    A = md.append
    A('# Part B: node F4, white-threshold rerun')
    A('')
    A('MEASURED, integers and exact fractions. Script: `R/analysis/scripts/b_f4_rerun.py` (with `tone5_v1.py`). Not the owner\'s CRAM path.')
    A('')
    A('## 1. Result')
    A('')
    A('**Node F4: %s.** At white mn >= 190 and mn >= 210 the three long runs change side at every fold:' % ('PASS' if decl_ok else 'FAIL'))
    A('')
    A('| white mn | F29-F45 (pdf 32-48) | F61-F74 (pdf 65-78) | F51-F60 (pdf 54-63) | product of exact chances (the three runs) |')
    A('|---|---|---|---|---|')
    for t in THRESHOLDS:
        A('| %d%s | %d of %d | %d of %d | %d of %d | %s |' % (t, ' (baseline = ledger)' if t == BASE else (' (declared)' if t in DECLARED else ''),
                                                              results[(t, 'F29-F45')]['changes'], results[(t, 'F29-F45')]['folds'],
                                                              results[(t, 'F61-F74')]['changes'], results[(t, 'F61-F74')]['folds'],
                                                              results[(t, 'F51-F60')]['changes'], results[(t, 'F51-F60')]['folds'], fr(prod[t])))
    A('')
    if all_ok:
        A('Sensitivity: over all six thresholds (180 to 230) every long run changes side at every fold; no fold stops alternating.')
    else:
        A('Sensitivity: the long runs do NOT all alternate at every threshold: ' + '; '.join('mn >= %d: %s %d of %d (stays across %s)' % (t, n_, c, f, ', '.join(s_)) for t, n_, s_, c, f in broke) + '.')
    A('')
    A('Baseline check: at mn >= 200 the one-constant variant equals the verbatim classifier pixel for pixel on %d of 78 pages, and `white_cx` equals the ledger on %d of 78 pages.' % (base_equal_arrays, base_cx_ok))
    A('')
    A('## 2. Method')
    A('')
    A('- Same 78 images, same ROI (x 12 to 88 per cent, y 6 to 94 per cent), same classifier as `tone5_v1.classify` except one constant: the white rule `mn >= 200` becomes `mn >= T` for T in 180, 190, 200, 210, 220, 230. White still requires `mx - mn <= 30`; red, blue and ink still override white; the grey bound `mn < 200` is left as it was (it cannot change the white mask, because white is assigned after grey).')
    A('- Side of a page: L if `white_cx` < 500 per mille, else R (the ledger rule, also `side` in `page_key.json`). `white_cx = -1` (no white) would be shown as `-` and left out of the fold counts: pages with no white at any threshold: %s.' % ('none' if not any(nowhite.values()) else str(nowhite)))
    A('- A run of n pages has n - 1 folds; a fold "changes side" when the two neighbouring pages have different sides.')
    A('- Exact chance: with a pages on L and b on R there are C(n, a) arrangements; the number that change side at every fold is 2 if a = b, 1 if |a - b| = 1 and 0 otherwise (the brief\'s shorthand "1 if a != b" holds whenever a perfect alternation was observed, since then |a - b| <= 1; the general rule is used here so that a run that stops alternating is not mis-stated). The chance is that number over C(n, a). Formulas checked by exhaustive enumeration for every n <= 12 before use.')
    A('- Extra, not asked for: exact P(number of side changes >= the observed number) for the same counts (equal to the perfect-alternation chance whenever the run alternates perfectly); the number of arrangements with r runs is the standard 2 C(a-1, r/2-1) C(b-1, r/2-1) (r even) and C(a-1, (r-1)/2) C(b-1, (r-3)/2) + C(a-1, (r-3)/2) C(b-1, (r-1)/2) (r odd).')
    A('')
    A('## 3. Side strings, fold counts and exact chances (all runs of the report)')
    A('')
    for t in THRESHOLDS:
        A('### white mn >= %d%s' % (t, ' (baseline)' if t == BASE else ''))
        A('')
        A('| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |')
        A('|---|---|---|---|---|---|---|')
        for name, p0, p1, longrun in RUNS:
            r = results[(t, name)]
            A('| %s (pdf %d-%d)%s | `%s` | %d of %d | %d / %d | %d | %s | %s |' % (name, p0, p1, ' *' if longrun else '', r['s'], r['changes'], r['folds'], r['a'], r['b'], r['comb'], fr(r['chance']), fr(r['tail'])))
        A('')
        A('Product over the three long runs (*): **%s**%s.' % (fr(prod[t]), (' = 1 in %d' % (prod[t].denominator // prod[t].numerator)) if prod[t] != 0 and prod[t].denominator % prod[t].numerator == 0 else ''))
        A('')
    A('## 4. Per-page white centre in the three long runs (per mille; side in brackets)')
    A('')
    A('| pdf | page | ' + ' | '.join('mn>=%d' % t for t in THRESHOLDS) + ' |')
    A('|---|---|' + '---|' * len(THRESHOLDS))
    for name, p0, p1, lr in RUNS:
        if not lr:
            continue
        for pdf in range(p0, p1 + 1):
            A('| %d | %s | ' % (pdf, label[pdf]) + ' | '.join('%d (%s)' % (cx[t][pdf], side(t, pdf)) for t in THRESHOLDS) + ' |')
    A('')
    A('Full table for all 78 pages: `f4_white_cx_by_threshold.csv`; all numbers of section 3 in `f4_rerun.csv`.')
    A('')
    A('Closest page to the 500 line in each long run (margin, page, cx):')
    A('')
    for t in THRESHOLDS:
        A('- mn >= %d: ' % t + '; '.join('%s: %d per mille (%s, cx %d)' % (name, results[(t, name)]['minmargin'][0], results[(t, name)]['minmargin'][1], results[(t, name)]['minmargin'][2]) for name, _, _, lr in RUNS if lr))
    A('')
    A('## 5. Exact printed output (also `f4_rerun_output.txt`)')
    A('')
    A('Command: `/tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I /home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts/b_f4_rerun.py`')
    A('')
    A('```')
    md.extend(out)
    A('```')
    A('')
    A('## 6. Reading')
    A('')
    A('READING_PLACEHOLDER')
    with open(OUT + '/f4_rerun.md', 'w') as fh:
        fh.write('\n'.join(md) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())

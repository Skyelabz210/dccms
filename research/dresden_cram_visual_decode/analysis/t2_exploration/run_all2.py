import sys, time, pickle
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np
import edge_lib as E
t0 = time.time()
res = {}
for pdf in range(1, 79):
    res[pdf] = E.analyse(pdf)
# priors from the pages that have a valley
def mid(r, e):
    a, s = r['lines'][e]
    ym = 0.5 * (r['lines']['T'][0] + r['lines']['B'][0])
    return a + s * ym
Ls = [mid(r, 'L') for r in res.values() if r['basis']['L'] == 'valley']
Rs = [mid(r, 'R') for r in res.values() if r['basis']['R'] == 'valley']
print('valley L pages', len(Ls), 'median', np.median(Ls), 'IQR', np.percentile(Ls, [25, 75]))
print('valley R pages', len(Rs), 'median', np.median(Rs), 'IQR', np.percentile(Rs, [25, 75]))
prior = dict(L=(float(np.median(Ls)), 0.0), R=(float(np.median(Rs)), 0.0))
for pdf, r in list(res.items()):
    if 'closed' in r['basis'].values():
        res[pdf] = E.analyse(pdf, prior=prior)
pickle.dump(dict(res=res, prior=prior), open('res_all2.pkl', 'wb'))
print('pdf  quadW quadH leaf | L(basis) flag miss notch run | R | T | B')
for pdf in range(1, 79):
    r = res[pdf]
    Er = r['E']
    print('%3d %4d %4d %4d | ' % (pdf, r['Wq'], r['Hq'], r['leaf_per_mille']) + ' | '.join('%s%s %-3s %3d %4d %4d' % (e, Er[e]['basis'][0] if e in 'LR' else 's', Er[e]['flag'], Er[e]['missing_per_mille'], Er[e]['notch'], Er[e]['run']) for e in E.EDGES) + ('  nan%d' % r['nan_cols'] if r['nan_cols'] else ''))
print('time %.0fs' % (time.time() - t0))
fl = {e: [p for p in range(1, 79) if res[p]['E'][e]['flag'] == 'yes'] for e in E.EDGES}
print({e: len(v) for e, v in fl.items()})
print('flagged pages', sorted(set(p for v in fl.values() for p in v)))

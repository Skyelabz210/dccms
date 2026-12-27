import sys, time
sys.path.insert(0, '/home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts')
import numpy as np
import edge_lib as E
t0 = time.time()
print('pdf  Wr  Hr  phi  leaf  | L miss notch run | R miss notch run | T miss notch run | B miss notch run | flags')
for pdf in range(1, 79):
    r = E.analyse(pdf)
    fl = ''.join(e if (r['E'][e]['run'] >= E.FLAG_RUN and r['E'][e]['notch'] >= E.FLAG_DEPTH) else '.' for e in E.EDGES)
    print('%3d %4d %4d %5.2f %4d | ' % (pdf, r['Wr'], r['Hr'], np.degrees(r['phi']), r['leaf_per_mille']) +
          ' | '.join('%3d %4d %4d' % (r['E'][e]['missing_per_mille'], r['E'][e]['notch'], r['E'][e]['run']) for e in E.EDGES) + ' | ' + fl, flush=True)
print('time %.0fs' % (time.time() - t0))

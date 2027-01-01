"""G1: the general projection theorem, checked exhaustively. Run: python3 -I theorem_exhaustive.py [Mmax Rmax]"""
import sys, os, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import gcd
from bo_lib import split, tau, tau_by_valuation, order, orbit, lcm, factor
def exps(n): return list(factor(n).values()) if n > 1 else []

here = os.path.dirname(os.path.abspath(__file__))
print("PREREG sha256", hashlib.sha256(open(os.path.join(here, '..', 'PREREG.md'), 'rb').read()).hexdigest())
Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 120
Rmax = int(sys.argv[2]) if len(sys.argv) > 2 else 400
bad, pairs = [], 0
mut = {"T taken as ord of M mod R (undefined or wrong when R_M > 1)": 0,
       "tau taken as max e (valuation of R only, v_p(M) ignored)": 0,
       "count taken as T alone (transient dropped)": 0,
       "count taken as lcm over prime powers of per-part state counts": 0}
edge = {"R_M = 1 (tau = 0)": 0, "R_M' = 1 (T = 1)": 0, "both > 1": 0, "R = 1": 0}
for m in range(1, Mmax + 1):
    for R in range(1, Rmax + 1):
        pairs += 1
        Rm, Rc = split(R, m)
        t1, t2 = tau(R, m), tau_by_valuation(R, m)
        T = order(m % Rc, Rc) if Rc > 1 else 1
        n, i, j = orbit(R, m)
        ok = (t1 == t2) and (n == t1 + T) and (i == t1) and (j == t1 + T) and (Rm * Rc == R) and gcd(Rc, m) == 1 and pow(m, t1, Rm) % Rm == 0
        if not ok:
            bad.append((m, R, Rm, Rc, t1, t2, T, n, i, j))
        if R == 1: edge["R = 1"] += 1
        elif Rm == 1: edge["R_M = 1 (tau = 0)"] += 1
        elif Rc == 1: edge["R_M' = 1 (T = 1)"] += 1
        else: edge["both > 1"] += 1
        # mutants: each must disagree with the enumeration somewhere
        if gcd(m, R) != 1 or order(m, R) != n:
            mut["T taken as ord of M mod R (undefined or wrong when R_M > 1)"] += 1
        maxe = max([0] + [e for e in exps(Rm)])
        if maxe + T != n:
            mut["tau taken as max e (valuation of R only, v_p(M) ignored)"] += 1
        if T != n:
            mut["count taken as T alone (transient dropped)"] += 1
        if t1 * T + (T if t1 == 0 else 0) != n:
            mut["count taken as lcm over prime powers of per-part state counts"] += 1

print(f"pairs (M, R) with 1 <= M <= {Mmax}, 1 <= R <= {Rmax}: {pairs}")
print("cases by component:", edge)
print(f"GATE count = tau + T, first repeat B_tau = B_(tau+T), tau by gcd = tau by valuation, R = R_M R_M': {'ok' if not bad else 'MISMATCH'} | failures {len(bad)}")
for b in bad[:20]: print("  failure", b)
print("mutants (number of pairs where the mutant disagrees with the enumeration; each must be > 0):")
for k, v in mut.items():
    print(f"  GATE mutant caught: {k}: {'ok' if v > 0 else 'NOT CAUGHT'} | disagrees on {v} pairs")
sys.exit(1 if bad or any(v == 0 for v in mut.values()) else 0)

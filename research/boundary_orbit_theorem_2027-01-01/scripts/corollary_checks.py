"""Corollaries 2 and 4, checked exhaustively. Run: python3 -I corollary_checks.py"""
import sys, os, hashlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from bo_lib import split, tau, order, orbit, lcm
print("PREREG sha256", hashlib.sha256(open(os.path.join(here, '..', 'PREREG.md'), 'rb').read()).hexdigest())
def T(R, m):
    Rc = split(R, m)[1]
    return order(m % Rc, Rc) if Rc > 1 else 1
bad2 = bad4 = n2 = n4 = 0
for m in range(1, 61):
    for R in range(1, 121):
        for R2 in range(R, 121):
            n2 += 1
            J = lcm(R, R2)
            if (tau(J, m), T(J, m)) != (max(tau(R, m), tau(R2, m)), lcm(T(R, m), T(R2, m))): bad2 += 1
        n4 += 1
        up = [(pow(m, k, R) + 1) % R for k in range(tau(R, m) + T(R, m) + 1)]
        first = next((up.index(v), j) for j, v in enumerate(up) if up.index(v) < j)
        if len(set(up)) != tau(R, m) + T(R, m) or first != (tau(R, m), tau(R, m) + T(R, m)): bad4 += 1
print(f"GATE Corollary 2 (tau and T of lcm(R, R')) on {n2} triples (m <= 60, R <= R' <= 120): {'ok' if bad2 == 0 else 'MISMATCH'} | failures {bad2}")
print(f"GATE Corollary 4 (upper flank M^k + 1: tau + T states, first repeat (tau, tau + T)) on {n4} pairs: {'ok' if bad4 == 0 else 'MISMATCH'} | failures {bad4}")
sys.exit(1 if bad2 or bad4 else 0)

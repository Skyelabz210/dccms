"""The six Codex search targets of the pasted analysis, written as exact tests, each run on a positive control
(the boundary orbit itself), a negative control (the additive 65-step fixture and a reordered orbit), and the
record's source-checked values where the test applies to them. Run: python3 -I codex_signatures.py"""
import sys, os, hashlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from math import gcd
from bo_lib import M, B, lcm, split, tau, order, fstr, orbit, rho, lag_pairs, kind
def orbit_count(R, m): return orbit(R, m)[0]
print("PREREG sha256", hashlib.sha256(open(os.path.join(here, '..', 'PREREG.md'), 'rb').read()).hexdigest())

fails = []
def gate(name, got, want):
    ok = got == want
    if not ok: fails.append(name)
    print(f"  GATE {name}: {'ok' if ok else 'MISMATCH'} | got {got} | want {want}")

L = lcm(260, 365, 584, 11960); P = lcm(L, M)
SEVEN = (34, 57, 115, 203, 341, 481, 584); R7 = lcm(*SEVEN)
orbitB = [B(k) for k in range(120)]
add65 = [7 + 65 * K for K in range(1300)]          # the additive fixture X_K = r + 65K, r = 7 (any r gives the same verdicts)
perm = orbitB[:]; perm[10], perm[70] = perm[70], perm[10]   # the orbit with two positions exchanged

print("\nS1  a three-state entry before a recurring configuration (projected sequence, page order kept)")
print("    minimum length to confirm (mu, lam) = (3, 44): 3 + 2 x 44 = 91 terms; to see the first repeat: 48 terms")
gate("S1 on B_0..B_119 mod L: confirmed (mu, lam)", rho(orbitB, L)[2], (3, 44))
gate("S1 on B_0..B_119 mod P: confirmed (mu, lam)", rho(orbitB, P)[2], (3, 44))
gate("S1 negative: additive fixture mod 584 has no transient", rho(add65, 584)[2], (0, 584))
gate("S1 negative: orbit with positions 10 and 70 exchanged is not (3, 44)", rho(perm, L)[2] != (3, 44), True)
gate("S1 on B_0..B_46 only (47 terms): no repeat seen yet", rho(orbitB[:47], L)[1], None)

print("\nS2  a 44-step relationship between repeated observations")
gate("S2 on the orbit mod L: positions i with y_i = y_(i+44)", lag_pairs(orbitB, L, 44) == list(range(3, 120 - 44)), True)
gate("S2 negative: additive fixture mod 584, lag 44", lag_pairs(add65, 584, 44), [])
print("    S2 at lag 22 on the orbit mod 11,960 (the 23-part alone):", lag_pairs(orbitB, 11960, 22)[:5], "...")

print("\nS3  47 states with the first repeat between positions 3 and 47")
gate("S3 on the orbit mod L", rho(orbitB, L)[:2], (47, (3, 47)))
gate("S3 on the orbit mod P", rho(orbitB, P)[:2], (47, (3, 47)))
gate("S3 negative: additive fixture mod 584 (584 states, first repeat (0, 584))", rho(add65, 584)[:2], (584, (0, 584)))

print("\nS4  the factor-23 extension of a closed 37,960-day system")
base = (260, 365, 584)
gate("lcm(260, 365, 584) = 37,960 and adding 11,960 multiplies it by exactly 23", (lcm(*base), lcm(*base, 11960) // lcm(*base)), (37960, 23))
gate("in orbit terms: 37,960 gives 3 + 4 = 7 states, 873,080 gives 3 + 44 = 47: the 23 multiplies the cycle by 11 and keeps the transient",
     (rho(orbitB, 37960)[:2], rho(orbitB, L)[:2], order(M, 23) // gcd(order(M, 23), order(M, 73))), ((7, (3, 7)), (47, (3, 47)), 11))
# the record's source-checked values: the 34 values of the audit's table (audit_open_items_2027-01-01, D1, all 34 confirmed)
T34 = [78, 91, 260, 364, 780, 1820, 819, 54, 702, 4914, 360, 365, 18980, 584, 2920, 37960, 1332, 11960, 33280, 35620, 68900,
       185120, 873080, 1366560, 1364360, 1435980, 5482096, 7857720, 12381728, 12391470, 12394740, 12438810, 12454459, 12466942]
with23 = [v for v in T34 if v % 23 == 0]
print("    the 34 source-checked values that carry 23:", with23, [fstr(v) for v in with23])
print("    of them, v = 23 x (a divisor of 37,960):", [v for v in with23 if 37960 % (v // 23) == 0])
gate("S4 control: 11,960 = 23 x 520 and 520 | 37,960; 873,080 = 23 x 37,960", (11960 // 23, 37960 % 520, 873080 // 23), (520, 0, 37960))

print("\nS5  additive against multiplicative progression")
gate("S5 on the additive fixture mod 584", kind(add65[:60], 584), ("additive", 65))
k5 = kind(orbitB[:60], 584)
gate("S5 on the orbit mod 584: affine x -> M x + (M - 1) (the star with B_1)", (k5[0], (M % 584, (M - 1) % 584) in k5[1]), ("affine", True))
gate("S5 on the orbit mod 11,960", (kind(orbitB[:60], 11960)[0], (M % 11960, (M - 1) % 11960) in kind(orbitB[:60], 11960)[1]), ("affine", True))
mixed = add65[:20] + orbitB[20:40]
gate("S5 negative: a splice of the two kinds is neither", kind(mixed, 584)[0], "neither")

print("\nS6  the transient survives added sister observations while the cycle lengthens")
chain = [("37,960", 37960), ("L", L), ("P", P), ("R7 (standard seven sisters)", R7)]
rows = [(n, split(R), tau(R), order(M % split(R)[1], split(R)[1]) if split(R)[1] > 1 else 1) for n, R in chain]
for n, s, t, T in rows:
    print(f"    {n:30s} R_M = {s[0]:>7}  R_M' = {s[1]:>12}  tau = {t}  T = {T:>6}  states = {t + T}")
gate("S6: tau stays 3 from 37,960 to R7 while T goes 4, 44, 44, 27,720", [(t, T) for _, _, t, T in rows], [(3, 4), (3, 44), (3, 44), (3, 27720)])
gate("S6 negative: a sister that raises the 2-part (16 on top of L) moves the transient to 4", tau(lcm(L, 16)), 4)
gate("S6: a sister adding 9 leaves tau at 3 (lane 2 at depth 3 in L is already the deepest)", tau(lcm(L, 9)), 3)
gate("S6: 27, 16 and 32 on top of L give tau 3, 4, 5 (the deepest lane decides)", (tau(lcm(L, 27)), tau(lcm(L, 16)), tau(lcm(L, 2 ** 5))), (3, 4, 5))
print("\nS7 (added by Claude)  which multiplier makes the 47: the same projection read with the Codex's own counts as the base")
print("    the theorem applies to any base m; (tau, T) on L = 873,080 for m = M and for Codex counts (each orbit also enumerated):")
S7 = {}
for m in (M, 20, 13, 52, 260, 360, 364, 819, 1820, 2340):
    Rc = split(L, m)[1]
    S7[m] = (tau(L, m), order(m % Rc, Rc) if Rc > 1 else 1)
    assert orbit_count(L, m) == sum(S7[m])
    print(f"    base {m:>6}: R_m = {split(L, m)[0]:>6}  R_m' = {split(L, m)[1]:>6}  tau = {S7[m][0]}  T = {S7[m][1]:>5}  states = {sum(S7[m]):>5} (enumerated: equal)")
gate("S7: (3, 44) on L belongs to the base M = 30,030; none of the Codex counts tried gives it", [m for m, v in S7.items() if v == (3, 44)], [M])
print("\nSUMMARY:", "all gates ok" if not fails else f"{len(fails)} MISMATCH: {fails}")
sys.exit(1 if fails else 0)

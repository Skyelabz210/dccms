"""Every number in the pasted analysis, checked with exact integers. Run: python3 -I verify_numbers.py"""
import sys, os, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import gcd
from bo_lib import M, lcm, star, B, split, tau, tau_by_valuation, order, factor, fstr, orbit

here = os.path.dirname(os.path.abspath(__file__))
print("PREREG sha256", hashlib.sha256(open(os.path.join(here, '..', 'PREREG.md'), 'rb').read()).hexdigest())
fails = []
def gate(name, got, want):
    ok = got == want
    if not ok: fails.append(name)
    print(f"  GATE {name}: {'ok' if ok else 'MISMATCH'} | got {got} | want {want}")

print("\nV1 star homomorphism")
gate("1 + (x*y) = (1+x)(1+y) on x, y in [-300, 300]", all(1 + star(x, y) == (1 + x) * (1 + y) for x in range(-300, 301) for y in range(-300, 301)), True)
gate("B_(a+b) = B_a * B_b for a, b in 0..40 (exact integers, up to 360 digits)", all(B(a + b) == star(B(a), B(b)) for a in range(41) for b in range(41)), True)
gate("the same law read mod L = 873,080 for a, b in 0..200", all(B(a + b, 873080) == star(B(a, 873080), B(b, 873080)) % 873080 for a in range(201) for b in range(201)), True)
gate("B_0 is the identity of the star (x * 0 = x)", all(star(x, 0) == x for x in range(-50, 51)), True)
gate("B_1 = 30,029 = M - 1 (lower flank of the shell M)", B(1), 30029)
gate("B_2 = M^2 - 1 = 30,029 x 30,031 (Dec 29 paper: lower flank of shell M^2)", (B(2), 30029 * 30031), (901800899, 901800899))
gate("B_k = M * B_(k-1) + (M - 1) = B_(k-1) * B_1 for k in 1..60", all(B(k) == M * B(k - 1) + (M - 1) == star(B(k - 1), B(1)) for k in range(1, 61)), True)

print("\nV2, V3 the two projection moduli")
L = lcm(260, 365, 584, 11960); P = lcm(L, M)
for n in (260, 365, 584, 11960, M):
    print(f"  {n:>7} = {fstr(n)}")
gate("L = lcm(260, 365, 584, 11960)", L, 873080)
gate("L factored", fstr(L), "2^3 x 5 x 13 x 23 x 73")
gate("gcd(L, M)", gcd(L, M), 130)
gate("split(L) = (R_M, R_M')", split(L), (520, 1679))
gate("1,679 = 23 x 73", fstr(1679), "23 x 73")
gate("P = lcm(L, M)", P, 201681480)
gate("P = L x 231 (231 = 3 x 7 x 11, the lanes L lacks)", (P // L, fstr(P // L)), (231, "3 x 7 x 11"))
gate("P factored", fstr(P), "2^3 x 3 x 5 x 7 x 11 x 13 x 23 x 73")
gate("split(P)", split(P), (120120, 1679))
gate("120,120 = 4 x 30,030 = 2^3 x 3 x 5 x 7 x 11 x 13", (120120 // M, fstr(120120)), (4, "2^3 x 3 x 5 x 7 x 11 x 13"))

print("\nV4 transient and period")
gate("M mod 8", M % 8, 6)
gate("tau(L), tau(P) by gcd stabilization", (tau(L), tau(P)), (3, 3))
gate("tau(L), tau(P) by max ceil(e / v_p(M))", (tau_by_valuation(L), tau_by_valuation(P)), (3, 3))
gate("M mod 23, M mod 73", (M % 23, M % 73), (15, 27))
gate("ord_23(M)", order(M, 23), 22)
gate("ord_73(M)", order(M, 73), 4)
gate("M^2 mod 73 (the quarter turn: M^2 = -1 mod 73)", pow(M, 2, 73), 72)
gate("T = ord_1679(M) = lcm(22, 4)", (order(M, 1679), lcm(22, 4)), (44, 44))
gate("M^44 mod 1,679", pow(M, 44, 1679), 1)
gate("M^44 mod 8 (zero, not 1)", pow(M, 44, 8), 0)
gate("M^44 mod 520 and mod 120,120 (shared part fixed at 0)", (pow(M, 44, 520), pow(M, 44, 120120)), (0, 0))
gate("M^44 mod L is not 1", pow(M, 44, L) != 1, True)
gate("M^3 mod 520, M^2 mod 520 (index 3 is the first where the shared part reads 0)", (pow(M, 3, 520), pow(M, 2, 520) != 0), (0, True))

print("\nV5 the beginning of the orbit mod 8")
gate("B_k mod 8, k = 0..5", [B(k, 8) for k in range(6)], [0, 5, 3, 7, 7, 7])
print("  B_k mod 520, k = 0..5:", [B(k, 520) for k in range(6)], "  (519 = -1 from k = 3 on)")

print("\nV6 the 47-state orbits")
for name, R in (("L", L), ("P", P)):
    n, i, j = orbit(R)
    gate(f"{name}: distinct states, first repeat (i, j)", (n, i, j), (47, 3, 47))
    states = [B(k, R) for k in range(47)]
    gate(f"{name}: B_0..B_46 pairwise distinct", len(set(states)), 47)
    gate(f"{name}: B_(k+44) = B_k for every k in 3..500", all(B(k + 44, R) == B(k, R) for k in range(3, 501)), True)
    gate(f"{name}: B_(k+44) != B_k for k in 0..2", [B(k + 44, R) == B(k, R) for k in range(3)], [False, False, False])
    gate(f"{name}: no shorter period d | 44 from k = 3 on", [d for d in (1, 2, 4, 11, 22) if all(B(k + d, R) == B(k, R) for k in range(3, 50))], [])
    print(f"  {name} orbit, k = 0..6:", [B(k, R) for k in range(7)])

print("\nV7 the standard seven sisters (Acid's Dec 29 record: 34, 57, 115, 203, 341, 481, 584)")
SEVEN = (34, 57, 115, 203, 341, 481, 584)
for s in SEVEN:
    print(f"  {s:>4} = {fstr(s):8}  gcd with M = {gcd(s, M):>2}  reduced {s // gcd(s, M)}")
R7 = lcm(*SEVEN)
Rc7 = 17 * 19 * 23 * 29 * 31 * 37 * 73
gate("R7 = lcm(seven sisters) = 120,120 x 17 x 19 x 23 x 29 x 31 x 37 x 73", (R7, R7 == 120120 * Rc7), (120120 * Rc7, True))
print("  R7 =", R7, "=", fstr(R7))
gate("split(R7)", split(R7), (120120, Rc7))
gate("R_M'(R7) = 17 x 19 x 23 x 29 x 31 x 37 x 73", Rc7, 17 * 19 * 23 * 29 * 31 * 37 * 73)
print("  R_M'(R7) =", Rc7)
gate("lcm(P, seven sisters) = R7 (P sits inside R7)", lcm(P, R7), R7)
orders = {q: order(M, q) for q in (17, 19, 23, 29, 31, 37, 73)}
gate("orders of M at 17, 19, 23, 29, 31, 37, 73", orders, {17: 8, 19: 18, 23: 22, 29: 28, 31: 30, 37: 12, 73: 4})
print("  M mod q:", {q: M % q for q in orders})
gate("T = lcm of the orders", lcm(*orders.values()), 27720)
gate("T = 27,720 = 2^3 x 3^2 x 5 x 7 x 11", fstr(27720), "2^3 x 3^2 x 5 x 7 x 11")
gate("ord_(R_M'(R7))(M) read directly", order(M, Rc7), 27720)
gate("tau(R7)", (tau(R7), tau_by_valuation(R7)), (3, 3))
n, i, j = orbit(R7)
gate("R7: distinct states, first repeat (i, j)", (n, i, j), (27723, 3, 27723))
gate("M^27720 mod R_M'(R7)", pow(M, 27720, Rc7), 1)

print("\nV8 the additive fixture X_K = r + 65K mod 584")
gate("gcd(65, 584)", gcd(65, 584), 1)
per = {r: min(t for t in range(1, 585) if (65 * t) % 584 == 0) for r in (0, 1, 583)}
gate("period of K -> r + 65K mod 584 (least t with 65t = 0 mod 584)", per, {0: 584, 1: 584, 583: 584})
gate("584 / gcd(65, 584)", 584 // gcd(65, 584), 584)
gate("additive orbit has no transient: every state recurs (K = 0 returns at K = 584)", all((r + 65 * 584) % 584 == r % 584 for r in range(584)), True)

print("\nV9 the Codex closures")
gate("lcm(260, 365, 584)", lcm(260, 365, 584), 37960)
gate("lcm(260, 365, 584, 11960)", lcm(260, 365, 584, 11960), 873080)
gate("873,080 = 23 x 37,960", 23 * 37960, 873080)
gate("873,080 = 73 x 11,960 (73 eclipse tables, 23 Venus tables)", 73 * 11960, 873080)
gate("11,960 = 520 x 23 and 37,960 = 520 x 73", (520 * 23, 520 * 73), (11960, 37960))
gate("44 = 4 x 11; 22 = 2 x 11", (4 * 11, 2 * 11), (44, 22))
gate("R_M'(37,960) = 73, T = 4; tau = 3: B_k mod 37,960 has 3 + 4 = 7 states", (split(37960)[1], orbit(37960)), (73, (7, 3, 7)))
gate("B_k mod 11,960: R_M' = 23, T = 22, states 3 + 22 = 25", (split(11960)[1], orbit(11960)), (23, (25, 3, 25)))

print("\nSUMMARY:", "all gates ok" if not fails else f"{len(fails)} MISMATCH: {fails}")
sys.exit(1 if fails else 0)

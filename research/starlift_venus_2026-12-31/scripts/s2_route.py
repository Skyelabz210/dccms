"""Q1 to Q9, Q11 to Q13, Q15: second route. Plain exact integers written from the equations, nothing imported from the machine.

Run:  python3 s2_route.py [SEED]      a fresh seed is drawn and printed when none is given
"""
import sys, secrets, random
from math import gcd, lcm
from itertools import combinations
from fractions import Fraction as F
seed = int(sys.argv[1]) if len(sys.argv) > 1 else secrets.randbits(48)
rng = random.Random(seed); BAD = 0
T, P, GC, CF = 260, 584, 37960, 2340
def ok(name, cond, note=""):
    global BAD
    BAD += not cond
    print(("PASS " if cond else "FAIL ") + name + ("  " + note if note else ""))
print("seed", seed)

print("\nQ1  split theorem, every count T from 2 to 200, every period P from 2 to 700 with T | P(P + 1)")
pairs = sols = mutant_ok = mutant_need = 0; good = True; eq_good = True; eq_n = 0
for t in range(2, 201):
    for p in range(2, 701):
        s = gcd(p, t); f = gcd(p + 1, t); lock = p * (p + 1) % t == 0
        eq_n += 1
        # equal counts: the least day step gcd(P, T), taken with the same number of rounds, closes the count exactly on these periods
        eq_good &= ((p * s + s) % t == 0) == lock
        if not lock: continue
        pairs += 1
        real = {(a, -p * a % t) for a in range(t)}
        want = {(a, b) for b in range(0, t, s) for a in range(b % f, t, f)}
        good &= real == want and s * f == t; sols += len(real)
        if f > 2:
            mutant_need += 1
            mutant_ok += {(a, b) for b in range(0, t, s) for a in range(-b % f, t, f)} != real
ok("Q1", good, f"{pairs} pairs (T, P), {sols} solutions (a, b), set equality in every one")
ok("Q1 mutant a = -b", mutant_ok == mutant_need, f"fails in {mutant_ok} of {mutant_need}")
ok("Q1 addition (found while writing this run): equal counts", eq_good, f"{eq_n} pairs: dropping gcd(P,T) rounds and gcd(P,T) days closes T exactly when T | P(P + 1)")

print("\nQ2  Venus against 260")
sol = [(a, b) for a in range(T) for b in range(T) if (P * a + b) % T == 0]
ok("Q2", all(b % 4 == 0 and (a - b) % 65 == 0 for a, b in sol) and len(sol) == T and min(b for a, b in sol if b) == 4, f"{T*T} pairs tried, {len(sol)} close the 260; days used {sorted({b for a, b in sol})[:6]} ...")
for b in (1, 2, 3, 4, 8, 12): print(f"  drop {b:>2} days with a = {[a for a, c in sol if c == b]} rounds" )

print("\nQ3  null step 585 over the whole rung 584 x 585")
W = P * (P + 1); g3 = m1 = m2 = 0
for x in range(W):
    y = x - 585
    g3 += y % 585 == x % 585 and (y - x + 1) % 584 == 0 and (y - x + 2) % 583 == 0
    m1 += (x - 584) % 585 == x % 585; m2 += (x - 583) % 585 == x % 585
ok("Q3", g3 == W, f"{g3} of {W}"); ok("Q3 mutants 584 and 583", m1 == m2 == 0, f"{m1} and {m2} of {W} keep the upper neighbour")

print("\nQ4  where 36 comes from")
div = [h for h in range(1, CF + 1) if CF % h == 0]
ok("Q4", lcm(260, 585) // gcd(260, 585) == 36 and [h for h in div if gcd(h, 65) == 1 and CF // h == 65] == [36] and 4 * 585 // 65 == 36, f"36 = lcm(260,585)/gcd(260,585) = 4 x 585/65; {len(div)} divisors of 2,340 searched")

print("\nQ5  two readings of n GC - j CF")
seen = {}; r5 = True
for n in range(9):
    for j in range(146):
        x = (n * GC - j * CF) % W; seen[(n, j)] = x
        r5 &= x % 584 == -4 * j % 584 and x % 585 == 65 * (8 * n % 9) and x % 36 == 4 * (4 * n % 9)
        r5 &= (-(x % 584) // 4) % 146 == j and 8 * (x % 585 // 65) % 9 == n and 7 * (x % 36 // 4) % 9 == n
ok("Q5", r5 and set(seen.values()) == set(range(0, W, 260)), f"{len(seen)} classes, {len(set(seen.values()))} different numbers = every multiple of 260 below {W}")
big = True
for _ in range(20000):
    n, j = rng.randrange(-10**9, 10**9), rng.randrange(-10**9, 10**9); x = n * GC - j * CF
    u, v, w = x % 583, x % 585, x % 584; k = x // 584
    big &= (w - v) % 585 == k % 585 and (u - w) % 583 == k % 583 and 8 * (v // 65) % 9 == n % 9 and (-w // 4) % 146 == j % 146
    r, a, b = x % 36, x % 37, x % 35; k = x // 36
    big &= (r - a) % 37 == k % 37 and (b - r) % 35 == k % 35 and (k - (n * 1054 + (4 * (4 * n % 9) != 0) * 0 - 65 * j + (16 * n) // 36 - n * 0)) % 1 == 0 and k == (16 * n) // 36 + 1054 * n - 65 * j
ok("Q5 far out", big, "20,000 random n and j up to a thousand million each way: both neighbours give the winding, on 584 and on 36")

print("\nQ6  the page's three offsets")
off = [1 * GC - 33280, 2 * GC - 68900, 5 * GC - 185120]
ok("Q6 the page alone gives the unit", off == [4680, 7020, 4680] and gcd(*off) == CF, f"offsets {off}, greatest common part {gcd(*off)}")
mult = [260 * i for i in range(W // 260)]
inv = {x: c for c, x in seen.items()}
def tail(p, k, m):
    from math import comb
    return sum(comb(m, i) * p**i * (1 - p)**(m - i) for i in range(k, m + 1))
for lab, js in (("j in 0..3", {0, 1, 2, 3}), ("j in -4..4", {j % 146 for j in range(-4, 5)})):
    hit = sum(inv[x][1] in js for x in mult); p = F(hit, len(mult)); q = tail(p, 3, 4)
    print(f"  control, {lab}: {hit} of {len(mult)} multiples of 260 = {p}; three or more of four by chance = {q} = 1 in {int(1/q)}")
print("  nearest reading of 9,100: n, j =", inv[9100], "; 9,100/260 =", 9100 // 260, "; 9,360/260 =", 9360 // 260, "; 9,360 =", 9360 // CF, "corrections")

print("\nQ7  month places")
pl = [(338 + 215 * j) % 365 for j in range(73)]
ok("Q7", len(set(pl)) == 73 and [pl.index(v) for v in (338, 38, 253, 103)] == [0, 2, 3, 4], "places of 18 Kayab, 18 Uo, 13 Mac, 3 Xul read j = 0, 2, 3, 4; the 73 places are all different")
c = sum(1 for t in combinations(range(1, 73), 3) if max(t) <= 4); tot = sum(1 for _ in combinations(range(1, 73), 3))
print(f"  control: three of the other 72 places all inside j = 1..4: {c} of {tot} = 1 in {tot // c}")

print("\nQ8  closing rung")
def least(*c):
    m = 1
    while any(m * (m + 1) % x for x in c): m += 1
    return m
L = lcm(260, 360, 365)
ok("Q8", L == 341640 == 584 * 585 and least(260, 360, 365) == 584 and 1366560 == 4 * L, "the 260, 360 and 365 counts alone pick the shell 584; no Venus number goes in")
print("  split:", {x: (gcd(x, 584), gcd(x, 585)) for x in (260, 360, 365, 780, 2340, 2920)}, "(part on 584, part on 585)")
print("  least shell closing each set, with what is left over (rung / lcm):")
for c in ((260,), (365,), (360,), (260, 365), (260, 360), (360, 365), (260, 360, 365), (260, 364), (260, 819), (260, 360, 365, 780), (260, 360, 365, 364), (260, 360, 365, 819), (260, 365, 584)):
    m = least(*c); print(f"    {c}: {m}, left over {m*(m+1)//lcm(*c)}")
pron = {m * (m + 1) for m in range(1, 9000)}
for w in (5, 10, 20, 40):
    n = h = 0
    for a in range(260 - w, 261 + w):
        for b in range(360 - w, 361 + w):
            for d in range(365 - w, 366 + w):
                n += 1; h += lcm(a, b, d) in pron
    print(f"  control, each period moved by up to {w}: {h} of {n} triples close on a product of two neighbours = 1 in {n // h if h else 'none'}")

print("\nQ9  layout of F30c to F33c: 4 columns, 5 rows, 9 stations 13 days apart")
def lay(st, rows, cols):
    d = [((c, k, s), 13 * (s + st * k + st * rows * c)) for c in range(cols) for k in range(rows) for s in range(st)]
    return d, 13 * st * rows * cols
d, tot = lay(9, 5, 4)
head = {(c, k): x % 20 for (c, k, s), x in d if s == 0}
print("  day-sign steps from Ahau at the head of each row:", [[head[(c, k)] for k in range(5)] for c in range(4)])
seats = {}
for (c, k, s), x in d: seats.setdefault(k, []).append(x % 36)
ok("Q9", tot == 2340 and len(set(head.values())) == 20 and tot % 260 == 0 and all(sorted(v) == list(range(36)) for v in seats.values()), "180 steps; all 20 day signs once; in each row the 36 stops visit all 36 seats once")
cols = [585 * c for c in range(5)]
ok("Q9 each column is one null step", all((x % 584, x % 585) == (c % 584, 0) for c, x in enumerate(cols)) and [x % 260 for x in cols] == [0, 65, 130, 195, 0], "column c sits at seat c of 584 with the 585 reading still; 260 comes home after the fourth column")
for st in (7, 8, 10, 11):
    d2, t2 = lay(st, 5, 4); h2 = {x % 20 for (c, k, s), x in d2 if s == 0}
    ok(f"Q9 control, {st} stations", not (t2 % 260 == 0 and len(h2) == 20 and t2 // 4 == 585), f"total {t2}, signs met {len(h2)}, column {t2 // 4}")

print("\nQ11  the older 36/37 table repeats, and the lower neighbour 35 agrees")
tab = {6585: (33, 36, -3), 6586: (34, 0, -3), 583: (7, 28, 16), 584: (8, 29, 16), 11959: (7, 8, -1), 11960: (8, 9, -1), 18980: (8, 36, 9)}
ok("Q11 table", all((x % 36, x % 37, k % 37) == (r, s, (x % 36 - x % 37) % 37) for x, (r, s, k) in tab.items()))
ok("Q11 lower neighbour", all((x % 36 - x % 37) % 37 == x // 36 % 37 and (x % 35 - x % 36) % 35 == x // 36 % 35 for x in range(35 * 36 * 37)), f"every X below {35*36*37}: 37 and 35 each give the winding")
ok("Q11 seam", gcd(18981, 6586) == 37 and 18981 == 37 * 513 and 6586 == 37 * 178)
print("  why three periods share seat 8 on 36: 73 mod 36 =", 73 % 36, ", 260 mod 36 =", 260 % 36, ", 46 mod 9 =", 46 % 9, "; so 8 x 73, 260 x 73 and 46 x 260 all read 8:", [8 * 73 % 36, 260 * 73 % 36, 46 * 260 % 36])

print("\nQ12  every divisor of 2,340 keeps its seat under a correction; which ones still tell the nine great cycles apart")
tell = [h for h in div if len({n * GC % h for n in range(9)}) == 9]
ok("Q12", tell == [h for h in div if h % 9 == 0], f"{len(tell)} of {len(div)}: {tell}")
print("  of these, coprime to the lock 65:", [h for h in tell if gcd(h, 65) == 1], "; the largest is", max(h for h in tell if gcd(h, 65) == 1))

print("\nQ13  other table periods against the 260")
cls = [p for p in range(260) if p * (p + 1) % 260 == 0]
ok("Q13 classes", len(cls) == 8, f"P mod 260 in {cls}")
for p, what in ((584, "Venus"), (585, "null step"), (819, "819-day count"), (364, "52 weeks"), (365, "year"), (360, "tun"), (177, "eclipse half-year"), (178, ""), (148, ""), (6585, "Saros"), (11960, "eclipse table"), (116, "Mercury"), (780, "Mars"), (399, "Jupiter"), (378, "Saturn"), (117, "9 x 13"), (2920, "8 years"), (18980, "Calendar Round")):
    s = gcd(p, 260); a = next(a for a in range(1, 261) if (p * a + s) % 260 == 0); lk = p % 260 in cls
    print(f"  {p:>6} {what:<18} least day step {s:>3}, rounds dropped {a:>3}, {'STAR LOCK ' + str(s) + ' | ' + str(260 // s) + ', correction ' + str(s * (p + 1)) if lk else 'no star lock'}")
ok("Q13 prediction", all((p % 260 in cls) == w for p, w in ((584, 1), (819, 1), (364, 0), (365, 0), (177, 0), (178, 0), (148, 0), (223, 0))))
h36 = [p for p in range(1, 100001) if p * (p + 1) % 260 == 0 and gcd(p, 260) * (p + 1) * gcd(p, 260) == 36 * 260]
print("  periods up to 100,000 whose correction is 65-type shell 36, s x s x (P + 1) = 9,360:", h36)
fr = sum(p % 260 in cls for p in range(100, 1000)); print(f"  control: {fr} of 900 periods from 100 to 999 have the star lock at all")

print("\nQ15  a slip of the brush against the 1 Ahau under the number")
place = [1, 20, 360, 7200, 144000]
strokes = [e * k * pv for pv in place for k in range(1, 20) for e in (1, -1)]
ok("Q15", all(x % 260 for v in place for x in (v, 5 * v)), "one dot or one bar too many or too few in any place moves the 260 count")
quiet = sorted({abs(x) for x in strokes if x % 260 == 0}); print("  whole-place changes that the 260 count cannot see:", quiet, "= 13 units in one place")
def digs(x):
    out = []
    for pv in reversed(place): out.append(x // pv); x %= pv
    return out
print("  9,100 =", digs(9100), " 9,360 =", digs(9360), " difference", 9360 - 9100, "= one 260")
print("\nRESULT:", "ALL PASS" if BAD == 0 else f"{BAD} FAILED")

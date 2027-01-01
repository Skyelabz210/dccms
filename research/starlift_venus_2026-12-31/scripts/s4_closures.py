"""V1 to V5. Exact integers and exact fractions only; decimals are printed by integer division."""
import csv, os
from math import gcd, lcm
from fractions import Fraction as F
from itertools import product
HERE = os.path.dirname(os.path.abspath(__file__)); BAD = 0
def ok(name, cond, note=""):
    global BAD
    BAD += not cond
    print(("PASS " if cond else "FAIL ") + name + ("  " + note if note else ""))
def dec(q, n=6):
    q = F(q); s = "-" if q < 0 else "+"; q = abs(q); v = (q.numerator * 10**n * 2 + q.denominator) // (2 * q.denominator)
    return f"{s}{v // 10**n}.{v % 10**n:0{n}d}"

print("V1  the two closures of a shell")
n = g = 0; miss = 0; nolock = 0
for t in range(2, 201):
    for p in range(2, 701):
        a, b = lcm(t, p), lcm(t, p + 1); law = a * b == t * p * (p + 1) and lcm(a, b) == p * (p + 1)
        if p * (p + 1) % t == 0: n += 1; g += law
        else: nolock += 1; miss += not law
ok("V1", g == n and miss == nolock, f"{g} of {n} with the lock; without the lock the law fails in {miss} of {nolock}")
for p in (364, 584):
    a, b = lcm(260, p), lcm(260, p + 1)
    print(f"  shell {p}: seat closure {a} = {a//p} x {p} = {a//260} x 260; neighbour closure {b} = {b//(p+1)} x {p+1} = {b//260} x 260; rung {p*(p+1)} = {p} x {p+1}")
ok("V1 values", (lcm(260,364), lcm(260,365), lcm(260,584), lcm(260,585)) == (1820, 18980, 37960, 2340))
print("  both rungs together: 1,820 and 2,340 meet at", lcm(1820, 2340), "= 20 x 819 =", 20 * 819, "; 18,980 and 37,960 at", lcm(18980, 37960))

print("\nV2  scan of 901 shells against the fixed list")
LIST = {780, 1820, 2340, 2392, 2920, 3276, 3640, 11960, 16380, 18980, 37960, 113880}
both = []; one = 0
for p in range(100, 1001):
    a, b = lcm(260, p) in LIST, lcm(260, p + 1) in LIST
    one += a or b
    if a and b: both.append(p)
ok("V2", both == [364, 584], f"both closures on the list: {both}; at least one: {one} of 901")

print("\nV3  the first number of the row")
ok("V3 base row", (338 - 9360) % 365 == 103 and 9360 == 4 * 2340 == 16 * 585 == 36 * 260 == 11960 - 2600, "18 Kayab less 9,360 days = 3 Xul; four corrections; sixteen null steps; 36 rounds of 260; the short eclipse cycle")
def near(d):
    b, o = divmod(d, 5); return {5 * y + z for y, z in ((b + 1, o), (b - 1, o), (b, o + 1), (b, o - 1)) if 0 <= y <= 3 and 0 <= z <= 4}
def step(t): return {t[:i] + (e,) + t[i + 1:] for i in range(4) for e in near(t[i])}
one_ = step((1, 5, 5, 0)); two = one_ | set().union(*(step(t) for t in one_))
vals = {a * 7200 + b * 360 + c * 20 + d for a, b, c, d in two}
cand = {n * 37960 - 2340 * j: (n, j) for n in range(6) for j in range(-6, 7)}
ok("V3 brush", sorted(vals & set(cand)) == [9360], f"{len(two)} numbers within two strokes of 1.5.5.0, {len(cand)} small combinations, common: {[(x, cand[x]) for x in sorted(vals & set(cand))]}")

print("\nV4  four of 35,620 and one of 33,280, 301 rounds (sky minus schedule, days)")
def ratio(m): return (57 * m - 33280) / (35620 - 61 * m)
for lab, m in (("583.92", F(58392, 100)), ("583.9214", F(5839214, 10000))):
    print(f"  mean {lab}: 301 rounds {dec(301*m - 175760)}; one 61-round step {dec(61*m - 35620)}; one 57-round step {dec(57*m - 33280)}; balance {ratio(m)} = {dec(ratio(m), 4)} long to one short; 65 plain rounds {dec(65*m - 37960)}")
m = F(58392, 100); ok("V4 pasted figures", 301 * m - 175760 == F(-2, 25) and 43 * (61 * m - 35620) + 11 * (57 * m - 33280) == 0 and 43 * 61 + 11 * 57 == 3250)
rows = [F(r["de441_jd_tt"]) for r in csv.DictReader(open(os.path.join(HERE, "..", "inputs", "venus_t1_conjunctions_two_ephemerides.csv"))) if r["kind"].startswith("inf")]
for k, days in ((65, 37960), (61, 35620), (57, 33280), (301, 175760)):
    d = [rows[i + k] - rows[i] - days for i in range(len(rows) - k)]
    print(f"  DE441 inferior conjunctions, {k} rounds against {days} days: least {dec(min(d), 3)}, mean {dec(sum(d) / len(d), 3)}, greatest {dec(max(d), 3)} over {len(d)} windows")
mm = (rows[-1] - rows[0]) / (len(rows) - 1); print(f"  mean round over all {len(rows)} conjunctions: {dec(mm)}; balance {dec(ratio(mm), 4)} long to one short")
best = []
for s in range(1, 8):
    for l in range(1, 40):
        if gcd(l, s) == 1: best.append((abs(l * (61 * mm - 35620) + s * (57 * mm - 33280)) / (61 * l + 57 * s), l, s))
print("  best small schedules at that mean (long, short, days left per round x 1,000,000):", [(l, s, int(e * 10**6)) for e, l, s in sorted(best)[:3]], "; 4 to 1 gives", int([e for e, l, s in best if (l, s) == (4, 1)][0] * 10**6), "; no correction gives", int(abs(65 * mm - 37960) / 65 * 10**6))

print("\nV5  the Moon")
syn, dr = F("29.530588853"), F("27.212220817")
ok("V5 Lounsbury", 10 * 11960 + 9360 == 128960 and 10 * 405 + 317 == 4367, f"4,367 moons less 128,960 days = {dec(4367 * syn - 128960, 4)}; 317 moons less 9,360 = {dec(317 * syn - 9360, 4)}; 405 moons less 11,960 = {dec(405 * syn - 11960, 4)}")
x = 1655 * syn - 1796 * dr
ok("V5 Saros and Inex", 4 * 358 + 223 == 1655 and dec(x) == "-0.024036", f"node {dec(x)} days over 1,655 moons; whole-day count 48,873: {dec(1655 * syn - 48873)}; one Inex {dec(358 * syn - F(777, 2) * dr)}, one Saros {dec(223 * syn - 242 * dr)}")
print("  16 Venus rounds of 584 less 9,360:", 16 * 584 - 9360, "; so 1.6.0.0 is 16 rounds and 16 days, and 317 moons less a day and a fifth")
print("\nRESULT:", "ALL PASS" if BAD == 0 else f"{BAD} FAILED")

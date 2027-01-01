"""R1 to R6: what the missed line of the first run showed. Exact integers only."""
from math import gcd, lcm
from itertools import product
BAD = 0
def ok(name, cond, note=""):
    global BAD
    BAD += not cond
    print(("PASS " if cond else "FAIL ") + name + ("  " + note if note else ""))
n = g = m = 0
for t in range(2, 201):
    for p in range(2, 701):
        if p * (p + 1) % t == 0:
            s = gcd(p, t); n += 1; g += s * (p + 1) == lcm(p + 1, t); m += s * (p - 1) == lcm(p + 1, t)
ok("R1", g == n and m == 0, f"{g} of {n}; mutant s(P - 1) agrees in {m}")
print("  shell 364: 52 x 365 =", 52 * 365, " lcm(260, 365) =", lcm(260, 365), "= the Calendar Round")
print("  shell 584:  4 x 585 =", 4 * 585, "  lcm(260, 585) =", lcm(260, 585), "= the Venus correction")
W = 364 * 365
r = sum((x - 365) % 365 == x % 365 and ((x - 365) - x + 1) % 364 == 0 and ((x - 365) - x + 2) % 363 == 0 for x in range(W))
home = [k for k in range(1, 105) if 365 * k % 260 == 0]
ok("R2", r == W and home == [52, 104], f"{r} of {W} places; the 260 comes home after {home} years")
least_cache = {}
def least(*c):
    x = 1
    while any(x * (x + 1) % y for y in c): x += 1
    return x
hits = tot = 0; who = []
for a in range(240, 281):
    for b in range(340, 381):
        tot += 1; v = least(a, b)
        if v in (583, 584, 585): hits += 1; who.append((a, b, v))
print(f"R3 pairs: {hits} of {tot} give a least shell of 583, 584 or 585 = 1 in {tot // hits}: {who}")
hits = tot = 0; who = []
for a in range(240, 281):
    for b in range(340, 361):
        for c in range(361, 370):
            tot += 1; L = lcm(a, b, c)
            if L in (583 * 584, 584 * 585, 585 * 586): hits += 1; who.append((a, b, c))
print(f"R3 triples closing exactly: {hits} of {tot} = 1 in {tot // hits}: {who}")
ok("R3 repeats", least(260, 360) == least(360, 365) == least(260, 360, 365) == 584)
keep = {x: least(260, 360, 365, x) for x in (9, 13, 20, 117, 819)}
ok("R4", all((v == 584) == (x != 819) for x, v in keep.items()), str(keep))
ok("R5", 9100 == 25 * 364 == 35 * 260 and lcm(260, 364) == 7 * 260, "one multiple of 260 in 7 is also a multiple of 364")
def near(d):
    """digit d as (bars, dots); all digits one stroke away"""
    b, o = divmod(d, 5); return {5 * y + z for y, z in ((b + 1, o), (b - 1, o), (b, o + 1), (b, o - 1)) if 0 <= y <= 3 and 0 <= z <= 4}
base = (1, 5, 5, 0); place = (7200, 360, 20, 1); one = set()
def step(t): return {t[:i] + (e,) + t[i + 1:] for i in range(4) for e in near(t[i])}
one = step(base); two = set().union(*(step(t) for t in one)) - {base}
val = lambda t: sum(u * v for u, v in zip(t, place))
def nj(x):
    for n in range(9):
        for j in range(146):
            if (n * 37960 - 2340 * j - x) % 341640 == 0: return n, j if j <= 73 else j - 146
l1 = [val(t) for t in one if val(t) % 260 == 0]; l2 = sorted((val(t), t) for t in one | two if val(t) % 260 == 0 and val(t) > 0)
print("R6 one stroke, 1 Ahau kept:", l1)
for x, t in l2: print("   within two strokes:", ".".join(map(str, t)), "=", x, " n, j =", nj(x))
ok("R6", [x for x, t in l2 if abs(nj(x)[1]) <= 6] == [9360], "the one near number with a small j")
print("RESULT:", "ALL PASS" if BAD == 0 else f"{BAD} FAILED")

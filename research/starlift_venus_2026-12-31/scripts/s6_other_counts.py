"""Which periods have the star lock with which counts. T | P(P + 1), split s on P and f on P + 1. Exact integers only."""
from math import gcd, lcm
P = {116: "Mercury", 117: "9 x 13", 148: "five moons", 177: "six moons", 178: "six moons", 260: "day count", 360: "tun", 364: "year of 364", 365: "year", 378: "Saturn", 399: "Jupiter", 584: "Venus", 780: "Mars", 819: "819 days", 2392: "81 moons", 2920: "8 years", 6585: "Saros", 11960: "eclipse round"}
C = (9, 13, 20, 117, 260, 360, 364, 365, 584, 780, 819)
print("period              counts with a true split lock (s and f both above 1): count: s on P | f on P + 1, step rounds s, days s(P + 1)")
for p, w in P.items():
    out = []
    for t in C:
        s, f = gcd(t, p), gcd(t, p + 1)
        if p * (p + 1) % t == 0 and s > 1 and f > 1: out.append(f"{t}: {s}|{f}, {s * (p + 1)}"); assert s * (p + 1) == lcm(t, p + 1)
    print(f"{p:>6} {w:<14}", "; ".join(out) or "none")
tot = {t: sum(p * (p + 1) % t == 0 and gcd(t, p) > 1 and gcd(t, p + 1) > 1 for p in range(100, 1000)) for t in C}
print("how many periods from 100 to 999 have a split lock with each count:", tot)

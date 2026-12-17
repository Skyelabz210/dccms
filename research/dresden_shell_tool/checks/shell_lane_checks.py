"""Exact-integer checks for the shell-tool task (16 Dec 2026). No floats, no Garner or mixed-radix step.
Place values are read the way the codex writes them (1, 20, 360, 7200, 144000); every value below is a
plain integer and every lane residue is taken from that integer directly.
K is derived only where it is read: K = (s - r) * 2 mod 13, with 2 = 20^-1 mod 13 (READING section 12, K1/K6)."""
import csv, math, sys
from itertools import combinations, product

def places(*d):                      # digits top to bottom -> integer
    w = [1, 20, 360, 7200, 144000]
    return sum(x * w[i] for i, x in enumerate(reversed(d)))

def lane(v):
    r, s = v % 20, v % 13
    return r, s, (s - r) * 2 % 13

out = []
def say(*a):
    line = " ".join(str(x) for x in a); out.append(line); print(line)

say("== 1. F24 (PDF 24): the twelve multiples, read by eye from the native page ==")
F24 = {(3,13,0,0): "top block, col 4", (4,1,2,0): "top 3", (4,9,4,0): "top 2", (4,17,6,0): "top 1",
       (2,0,10,0): "middle 4 (red curl in the 360-place)", (2,8,12,0): "middle 3", (2,16,14,0): "middle 2", (3,4,16,0): "middle 1",
       (8,2,0): "bottom 4", (16,4,0): "bottom 3", (1,4,6,0): "bottom 2", (1,12,8,0): "bottom 1"}
vals = sorted((places(*d), d, w) for d, w in F24.items())
for k, (v, d, w) in enumerate(vals, 1):
    r, s, K = lane(v)
    assert v == 2920 * k
    say(f"  {'.'.join(map(str, d)):>10} = {v:6d} = 2920 x {k:2d} | r={r} s={s:2d} K={K:2d} | both lanes closed: {r == 0 and s == 0} | {w}")
say("  every units place is a shell (r = 0); s = 8k mod 13 is never 0 for k = 1..12; both close first at 2920 x 13 =", 2920 * 13)

say("== 2. Eclipse totals (his stations.csv): the stations whose total has a zero place ==")
rows = list(csv.DictReader(open(sys.argv[1])))
for x in rows:
    v = int(x["corrected_upper"])
    d = []; t = v
    d.append(t % 20); t //= 20; d.append(t % 18); t //= 18
    while t: d.append(t % 20); t //= 20
    zero = [i for i, q in enumerate(d) if q == 0]
    if zero:
        r, s, K = lane(v)
        say(f"  station {x['station']:>2} {x['leaf']} col {x['column_0based']}: {v:5d} = {'.'.join(map(str, reversed(d)))} zero place(s) {zero} | r={r} s={s} | date {x['transcribed_coefficient']} {x['transcribed_day']}")
lam = [x for x in rows if x["transcribed_day"] == "Lamat"]
say("  stations dated Lamat:", [x["station"] for x in lam], "; totals = 0 mod 20:", [x["station"] for x in rows if int(x["corrected_upper"]) % 20 == 0])
say("  -> a units shell and a return to the base day sign are the same event (sign lane r = 0)")

say("== 3. F63-F64 (PDF 67-68): multiples of 91 with a red curl as the empty 20s place ==")
F68 = [(1,13,17), (1,9,6), (1,4,15), (1,0,4), (13,13), (9,2), (4,11)]
for d in F68:
    v = places(*d); r, s, K = lane(v)
    say(f"  {'.'.join(map(str, d)):>8} = {v:4d} = 91 x {v // 91} (rem {v % 91}) | s = {s} (coefficient lane closed) r = {r}")
v = places(2, 0, 8); say(f"  PDF 67 col x570: 2.[curl].8 = {v} = 91 x {v // 91} rem {v % 91}")
say("  under these columns one red coefficient repeats across the row (3 on PDF 68), as s = 0 requires")

say("== 4. F59 (PDF 62): three shell rows, each above one repeated red coefficient (13) and one repeated day sign ==")
say("  same coefficient and same sign across a row means every pair of entries differs by 0 mod 260 = lcm(13, 20)")
say("  so in these rows the shell (r = 0) and the repeated red 13 (s fixed) together mark both lanes closed")

say("== 5. Where the 75 recorded shell signs sit (Tests A-I dotbar_groups.csv) ==")
g = list(csv.DictReader(open(sys.argv[2])))
S = [x for x in g if x["shell"] == "1"]
from collections import Counter
say("  count", len(S), "by position:", dict(Counter(x["pos"] for x in S)))
chainpages = sorted({int(x["pdf_page"]) for x in g if x["pos"] in ("top_band", "bottom_band", "in_scene") and int(x["pdf_page"]) <= 48})
say("  shell signs on the picture-and-number pages 2-48 (where the red/black mod-13 chains run):",
    sum(1 for x in S if int(x["pdf_page"]) <= 48))

say("== 6. Dotted cartouches F25-F28: numerals and dot counts ==")
cart = {25: (9, 30, 35, 57, 53), 26: (7, 40, 44, 73, 49), 27: (11, 31, 35, 64, 53), 28: (6, 37, 42, 67, 52)}
for p, (c, lo, hi, w, h) in cart.items():
    caps = sorted({a // math.gcd(30030, a) for a in range(lo, hi + 1)})
    say(f"  PDF {p}: numeral {c:2d}; dots {lo}-{hi}; box {w}x{h}, w+h = {w + h}; dots per 10 px of w+h: {lo*10//(w+h)}-{hi*10//(w+h)}; capacities A/gcd(30030,A) over the range: {caps}")
say("  numeral steps page to page mod 13:", [(b - a) % 13 for a, b in zip([9, 7, 11], [7, 11, 6])],
    "(365-day year = +1, 65-day stride = 0)")
ranges = [range(lo, hi + 1) for (c, lo, hi, w, h) in cart.values()]
tot = good = 0
for t in product(*ranges):
    tot += 1; good += all(math.gcd(a, b) == 1 for a, b in combinations(t, 2))
say(f"  4-tuples inside the count ranges: {tot}; pairwise coprime: {good}")
order_numeral = [p for p, _ in sorted(cart.items(), key=lambda kv: kv[1][0])]
order_dots = [p for p, _ in sorted(cart.items(), key=lambda kv: kv[1][1] + kv[1][2])]
say("  order by numeral:", order_numeral, "| order by dot count:", order_dots, "| page order: [25, 26, 27, 28] | mount: 25-27 on strip P2, 28 on strip P3")

say("== 7. Shell objects: division counts as a fixture ==")
objs = {
 "F39 R3 banded oval (PDF 42)": {"discs": 3, "upper crescent bands": 2, "lower bands": 3},
 "F69 R2 scalloped seat (PDF 73)": {"top hooks": 4, "under-strokes": 6},
 "F4 R2 plated body (PDF 4)": {"compartments": 4, "neck discs": 6},
 "F27 waist disc, visible half (PDF 27)": {"rim knobs": 6, "ring marks": 7},
 "F52/F54 rimmed disc (PDF 55, 57)": {"sides with paired marks": 4, "rims": 2, "centre rings": 1},
 "F69 R1 banded legs (PDF 73)": {"turquoise bands": 5, "red bands": 7, "edge spikes per side": 5},
}
poster = {"base": (3, 5, 7, 13), "shadow": (2, 11, 17, 19), "rim": (23,)}
for name, c in objs.items():
    v = sorted(set(c.values()))
    cop = all(math.gcd(a, b) == 1 for a, b in combinations(v, 2))
    span = math.lcm(*v)
    caps = {a: a // math.gcd(30030, a) for a in v}
    say(f"  {name}: {c} | distinct {v} pairwise coprime {cop} | lcm {span} | capacity {caps}")
allv = sorted({x for c in objs.values() for x in c.values()})
say("  every count seen:", allv, "| in the poster's moduli:", [x for x in allv if any(x in m for m in poster.values())])
pairs = []
names = list(objs)
for a, b in combinations(names, 2):
    A = math.lcm(*set(objs[a].values())); B = math.lcm(*set(objs[b].values()))
    pairs.append((a, b, A, B, math.gcd(A, B), math.lcm(A, B)))
for a, b, A, B, gg, L in pairs:
    say(f"  seam {a} | {b}: spans {A}, {B}; gcd {gg}; joint span {L}")
say("  his workbench: 30030 and 7106 share gcd", math.gcd(30030, 7106), "; joint", math.lcm(30030, 7106))
open(sys.argv[3], "w").write("\n".join(out) + "\n")

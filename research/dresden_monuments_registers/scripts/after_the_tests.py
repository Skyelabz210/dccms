"""Checks run AFTER the nine pre-registered tests, on questions their results raised.
Nothing here was predicted in PREREGISTRATION.md; every result is reported as exploratory, with its chance level.
Exact integers and Fractions only; no float anywhere.

Usage:  python3 -I after_the_tests.py <stations.csv>
"""
import csv, sys, os
from fractions import Fraction
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from records import MONUMENTS

STATIONS = sys.argv[1]

def place(k):
    return 1 if k == 0 else 20 if k == 1 else 360 * 20 ** (k - 2)

def value(s):
    ds = [int(x) for x in s.split('.')]
    return sum(d * place(len(ds) - 1 - i) for i, d in enumerate(ds))

def lcm(*xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out

def factor(x):
    f, p = [], 2
    while p * p <= x:
        while x % p == 0:
            f.append(p); x //= p
        p += 1
    if x > 1:
        f.append(x)
    return f

def whole_and_part(q):
    w = q.numerator // q.denominator
    return w, q - w

rec = {r[0]: r for r in MONUMENTS}

print('=' * 100)
print('Checks run after the pre-registered tests (exploratory; not predicted in advance)')
print('=' * 100)

# ---------------------------------------------------------------------------------------------
print('\n[E1] Moon age carried from the Coba Stela 1 creation record under each monument lunar rule')
print('     anchor: Coba St. 1 creation record, n = 0, moon age 23 (carved, Fuls 2007).')
print('     The anchor\'s fraction of a day is not carved, so a record agrees when its carved moon age is')
print('     the whole part of (23 + n) mod L, or one more. Chance for a random carved age: 2/30 = 1/15 per record.')
targets = []
for rid in ('COB_1_d2', 'PAL_TS_ecl', 'TIK_T6_5b'):
    r = rec[rid]
    n = value(r[4])
    targets.append((rid, n, r[7]['MA']))
rules = [('Palenque, 2392 days in 81 months (Teeple via Fuls 2007)', Fraction(2392, 81)),
         ('149 months in 4400 days (Wikipedia, Maya calendar)', Fraction(4400, 149)),
         ('Coba backward count, 29 1/2 days (Fuls 2007)', Fraction(59, 2))]
for name, L in rules:
    hits = 0
    print(f'  {name}')
    for rid, n, ma in targets:
        pos = (Fraction(23) + n) % L
        w, part = whole_and_part(pos)
        window = sorted({w % 30, (w + 1) % 30})
        ok = ma in window
        hits += ok
        print(f'     {rid:11s} n = {n:>9,}  carried age {w} + {part}  allowed {window}  carved {ma}  '
              f'{"agrees" if ok else "outside"}')
    print(f'     agrees {hits} of {len(targets)}')

# ---------------------------------------------------------------------------------------------
print('\n[E2] The eclipse total: where 11,958, 11,959 and 11,960 differ')
rows = list(csv.DictReader(open(STATIONS)))
adv = [int(x['corrected_advance']) for x in rows]
c177, c178, c148 = adv.count(177), adv.count(178), adv.count(148)
print(f'  his corrected transcription ({len(adv)} steps): {c177} x 177 + {c148} x 148 + {c178} x 178 = {sum(adv):,}')
print(f'    178-day steps at stations {[x["station"] for x in rows if x["corrected_advance"] == "178"]}')
for k178 in (6, 7, 8):
    k177 = 60 - k178
    total = k177 * 177 + 9 * 148 + k178 * 178
    print(f'  {k177} x 177 + 9 x 148 + {k178} x 178 = {total:,}  (69 steps, 405 months)')
six = 6 * Fraction(2392, 81)
five = 5 * Fraction(2392, 81)
print(f'  under the Palenque rule a six-month step is {six} = {whole_and_part(six)[0]} + {whole_and_part(six)[1]} days;'
      f' a five-month step is {five} = {whole_and_part(five)[0]} + {whole_and_part(five)[1]} days')
need = 405 * Fraction(2392, 81) - 9 * 148 - 60 * 177
print(f'  with every five-month step written 148, the Palenque total 11,960 leaves {need} days for the 178s '
      f'among the sixty six-month steps')

# ---------------------------------------------------------------------------------------------
print('\n[E3] The night lane closing with the Calendar Round: lcm(9, 18,980)')
night_cr = lcm(9, 18980)
print(f'  lcm(9, 18,980) = {night_cr:,} = {" * ".join(map(str, factor(night_cr)))}')
for label, v, src in [('Dresden Venus distance 9.9.16.0.0 (Fuls, Venus page)', value('9.9.16.0.0'), 'FVT'),
                      ('Xultun Number A (MacLeod and Kinsman 2012)', 1195740, 'MKX')]:
    q, r = divmod(v, night_cr)
    print(f'  {label}: {v:,} = {q} x {night_cr:,} + {r};  mod 7 = {v % 7}, mod 584 = {v % 584}, mod 819 = {v % 819}')
venus_cr = lcm(260, 365, 584)
print(f'  lcm(260, 365, 584) = {venus_cr:,}; 1,366,560 / {venus_cr:,} = {Fraction(1366560, venus_cr)}; '
      f'with the 9 lane, lcm(260, 365, 584, 9) = {lcm(260, 365, 584, 9):,}; 1,366,560 / that = '
      f'{Fraction(1366560, lcm(260, 365, 584, 9))}')
print('  chance that a whole multiple of 37,960 is also 0 mod 9: 1/9')

# ---------------------------------------------------------------------------------------------
print('\n[E4] The two Tortuguero G7 dates: what their spacing allows the night cycle to be')
a, b = value(rec['TRT_6_ded'][4]), value(rec['TRT_6_bir'][4])
d = a - b
divs = [k for k in range(2, 40) if d % k == 0]
print(f'  spacing {a:,} - {b:,} = {d:,} = {" * ".join(map(str, factor(d)))}')
print(f'  cycle lengths from 2 to 39 that let both carry the same night: {divs}  (13 is {"in" if 13 in divs else "not in"} the list)')

# ---------------------------------------------------------------------------------------------
print('\n[E5] The 5 seam, rescored: among periods already 0 mod 260 (so already holding one 5)')
print('  chance of exactly one 5, given at least one: 4/5 per period; all six of six: (4/5)^6 = '
      f'{Fraction(4, 5) ** 6}')

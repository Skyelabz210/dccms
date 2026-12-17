# Shared helpers for the color-lane tests. Integers and fractions only (A1): no float variables.
import csv
from fractions import Fraction

TESTS = '/mnt/project-files/dresden_tests_A_I/'
COLOR = '/mnt/project-files/dresden_color_registers/'
OUT = '/mnt/project-files/dresden_color_lanes/'

def load_groups():
    gs = []
    for r in csv.DictReader(open(TESTS + 'dotbar_groups.csv')):
        g = dict(r)
        g['pdf_page'] = int(g['pdf_page']); g['register'] = g['register']
        g['x'] = int(g['x']); g['y'] = int(g['y'])
        g['dots'] = int(g['dots']) if g['dots'] != '' else 0
        g['bars'] = int(g['bars']) if g['bars'] != '' else 0
        g['value'] = int(g['value']) if g['value'] not in ('', 'S') else ''
        gs.append(g)
    return gs

def rows_of(groups, tol=45):
    gs = sorted(groups, key=lambda g: (g['y'], g['x']))
    rows = []
    for g in gs:
        if rows and abs(g['y'] - rows[-1][0]['y']) <= tol:
            rows[-1].append(g)
        else:
            rows.append([g])
    return [sorted(r, key=lambda g: g['x']) for r in rows]

def by_register(gs):
    by = {}
    for g in gs:
        by.setdefault((g['pdf_page'], g['register']), []).append(g)
    return by

class Rng:
    """splitmix64: an integer-only, seeded generator so every shuffle is reproducible."""
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFFFFFFFFFF
    def next(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        return z ^ (z >> 31)
    def below(self, n):
        # unbiased integer in [0, n)
        lim = (1 << 64) - ((1 << 64) % n)
        while True:
            v = self.next()
            if v < lim:
                return v % n
    def shuffle(self, a):
        for i in range(len(a) - 1, 0, -1):
            j = self.below(i + 1)
            a[i], a[j] = a[j], a[i]

def pm(num, den):
    """per mille, rounded down, integer"""
    return num * 1000 // den if den else 0

# Page key (from the collection review): PDF -> Forstemann label
def fkey(p):
    if p <= 28: return 'F%d' % p
    if p in (29, 30, 31, 64): return 'unnumbered'
    if p <= 63: return 'F%d' % (p - 3)
    return 'F%d' % (p - 4)

# Mounted strips from Tests A-I, check L (faces left to right, PDF numbers)
STRIPS = {
 'P1': list(range(1, 18)) + [22, 23, 24],
 'P2': [25, 26, 27] + list(range(32, 49)),
 'P3': [49] + list(range(65, 78)) + [64, 28, 29, 30, 31],
 'P4': [18, 19, 20, 21, 63] + list(range(50, 63)) + [78],
}

"""Chain-link items, the staffs of F25-F28 and the sled frame of F27-F28, tested as operations at register boundaries.
Integers and exact rationals only. K is read where it is needed: for a step d, r = d mod 20 (sign lane),
s = d mod 13 (coefficient lane), K = (s - r) * 2 mod 13 (u = 20^-1 mod 13 = 2), and d mod 260 = r + 20K.
Readings are tagged: [testsAI] = dresden_tests_A_I transcription, [pixel] = read in this task from the WDL facsimile
render (1774 x 3500 at 140 dpi) or from his WDL-viewer photos of PDF 25-28, [derived] = forced by the coefficient lane."""
from fractions import Fraction
from math import gcd

def K(d):
    r, s = d % 20, d % 13
    k = (s - r) * 2 % 13
    assert (r + 20 * k) % 260 == d % 260
    return r, s, k

def lanes(d):
    r, s, k = K(d)
    return 'd=%d: r=%d s=%d K=%d' % (d, r, s, k)

def chain_ok(c0, steps, coefs):
    c, bad = c0, []
    for d, w in zip(steps, coefs):
        c = (c + d - 1) % 13 + 1
        if c != w: bad.append((d, w, c))
    return bad

print('== 1. Coefficient-lane checks of the almanac registers that hold chain items ==')
alm = [
 ('PDF 15 [F15] reg 3', 3, [12, 14], [2, 3], '[testsAI 3-01..3-06][pixel]'),
 ('PDF 10 [F10] reg 3 + PDF 11 [F11] reg 3 (as written)', 13, [1, 5, 10, 13, 15, 9], [1, 6, 3, 3, 5, 13], '[testsAI][pixel: second step one bar = 5]'),
 ('PDF 10 + PDF 11 with the last step 8', 13, [1, 5, 10, 13, 15, 8], [1, 6, 3, 3, 5, 13], '[derived]'),
 ('PDF 5 [F5] reg 3 + PDF 6 reg 3, second almanac (as written)', 12, [9, 11, 18, 7], [2, 13, 5, 12], '[testsAI 5/3-05..3-08, 6/3-04..3-07]'),
 ('PDF 5 + PDF 6 with the first step 16', 12, [16, 11, 18, 7], [2, 13, 5, 12], '[derived: 5 signs -> total 52]'),
 ('PDF 12 [F12] reg 3 (20-glyph + 6 = 26)', 13, [26, 26, 13], [13, 13, 13], '[reading 4.2][testsAI][pixel]'),
 ('PDF 42 [F39] reg 2 (start back-solved)', 2, [10, 1, 12], [12, 13, 12], '[testsAI 2-02..2-07]'),
 ('PDF 4 reg 3 -> PDF 5 reg 3, first almanac end (as written, start 3)', 3, [10], [12], '[testsAI 4/3-08, 5/3-03..3-04]'),
]
for name, c0, steps, coefs, tag in alm:
    bad = chain_ok(c0, steps, coefs)
    print('  %-62s start %2d steps %-24s reds %-22s total %3d  %s %s' % (name, c0, steps, coefs, sum(steps),
          'all steps agree' if not bad else 'disagree at ' + ', '.join('step %d -> red %d (lane gives %d)' % b for b in bad), tag))
assert not chain_ok(3, [12, 14], [2, 3])
assert not chain_ok(13, [1, 5, 10, 13, 15, 8], [1, 6, 3, 3, 5, 13])
assert not chain_ok(12, [16, 11, 18, 7], [2, 13, 5, 12])
# the PDF 5 second almanac: 5 signs in its column -> 260 / 5 = 52; the only first step in 1..52 with 12 + d = 2 mod 13
# and total 52 with the other three steps (11, 18, 7) is 16
need = [d for d in range(1, 53) if (12 + d - 2) % 13 == 0 and d + 11 + 18 + 7 == 52]
print('  PDF 5 second almanac: first step forced by the lane and the 5-sign column = %s (written: 9)' % need)
assert need == [16]

print('\n== 2. Each item at its boundary ==')
# candidate set, fixed the same way for every item: for each step on either side of the item's boundary, d, r, s, K;
# for the register's total T (when known): 260/T lines, 20/gcd(20,T) signs visited, T/gcd(20,T) steps per sign.
def cands(steps, T=None, extra=()):
    c = set()
    for d in steps:
        r, s, k = K(d); c |= {d, r, s, k}
    if T:
        c |= {260 // T if 260 % T == 0 else None, 20 // gcd(20, T), T // gcd(20, T)}
    c |= set(extra)
    return {v for v in c if v and 1 <= v <= 20}

items = []
def item(iid, where, form, count, alts, held, place, steps, T, states, extra=(), note=''):
    C = cands(steps, T, extra)
    hit = count in C
    p = Fraction(len(C), 20)
    items.append(dict(iid=iid, where=where, count=count, alts=alts, C=C, hit=hit, p=p))
    print('\n  %s  %s' % (iid, where))
    print('    form: %s; count %d (possible %s); held: %s' % (form, count, alts, held))
    print('    place: %s' % place)
    for d in steps: print('    step on the boundary: %s' % lanes(d))
    if T: print('    register total T = %d: 260/T = %s, 20/gcd(20,T) = %d, T/gcd(20,T) = %d' % (T, 260 // T if 260 % T == 0 else '-', 20 // gcd(20, T), T // gcd(20, T)))
    print('    states (coefficient, sign offset from the register start) %s' % states)
    print('    candidate values in 1..20: %s  -> count %d %s  (chance of a hit for a count in 1..20: %s)' % (sorted(C), count, 'MATCHES' if hit else 'matches none', p))
    alt_hits = [a for a in alts if a in C]
    if alt_hits: print('    alternative counts that match: %s' % alt_hits)
    if note: print('    note: %s' % note)

def st(c, o): return '(%d, %d)' % (c, o % 20)

item('D1', 'PDF 5 [F5] reg 3', 'hanging strand ending in a ring, from the upper end of the left figure\'s staff', 11, [10, 12, 13], 'yes',
     'x 484-528, the right edge of picture 1; to its right the next register starts (red 12 over a 5-sign column)',
     [10, 16], 52, 'picture 1 under 10 -> red 12; across the junction red 12 -> red 12 (coefficient lane held); next step 16 (written 9) -> red 2',
     note='the end of the earlier register is off by one on the coefficient lane (red 3 on PDF 4 + 10 = 13, written 12)')
item('D2', 'PDF 10 [F10] reg 3', 'strand of small links from the right end of the left figure\'s staff to a knot by the bottom rule', 18, [17, 19], 'yes',
     'x 720-745, the right edge of picture 1, the boundary with picture 2',
     [1, 5], 52, '%s -> step 1 -> %s | boundary | step 5 -> %s' % (st(13, 0), st(1, 1), st(6, 6)),
     note='18 = 5 + 13: the next step plus one lap of the coefficient lane (18 mod 13 = 5); not in the fixed candidate set')
item('D3', 'PDF 12 [F12] reg 3', 'band of 7 filled discs worn across the middle figure\'s torso', 7, [6], 'no (worn)',
     'middle of picture 2, not at an edge', [26, 26, 13], 65, '%s -> 26 -> %s -> 26 -> %s -> 13 -> %s' % (st(13, 0), st(13, 6), st(13, 12), st(13, 5)),
     note='26 is written as a 20-glyph plus 6: the lap (K = 1) is written as its own sign')
item('D4', 'PDF 15 [F15] reg 3', 'chain of linked ovals from under the left figure\'s arm to a dark block on the ground', 14, [13, 15, 16], 'yes',
     'ends at the block at x 925-965, the right edge of picture 1, the boundary with picture 2',
     [12, 14], 26, '%s -> step 12 -> %s | boundary | step 14 -> %s' % (st(3, 0), st(2, 12), st(3, 26)))
for pg, f, b, j in ((25, 'F25', 2, 3), (26, 'F26', 3, 5), (27, 'F27', 3, 5), (28, 'F28', 3, 5)):
    item('D5-%s' % f, 'PDF %d [%s] upper scene' % (pg, f), 'staff of slotted bulges held by the lifter, who carries a second figure', b, [b + 1] if pg == 25 else [4], 'yes',
         'one lift per page: carrier class k = %d (sign gap %d from F25)' % (pg - 25, 5 * (pg - 25)),
         [65, 365], None, 'page step 65 (his DresdenLifts) or 365 (same on the sign lane, +1 on the coefficient lane)',
         extra=(20 // gcd(20, 65), 65 // gcd(20, 65)),
         note='bulges plus the joints between them = %d' % j)
item('D6', 'PDF 42 [F39] reg 2', 'three overlapping elongated loops twisted around a staff-like element at the waist', 3, [4], 'attached, not gripped',
     'x 400-440, middle of picture 1', [10, 1], None, '%s -> 10 -> %s | 1 -> %s' % (st(2, 0), st(12, 10), st(13, 11)))
venus = [236, 90, 250, 8, 584]
for iid, where, form, cnt, alts in (('D7', 'PDF 50 [F47] middle picture', 'arc of 10 discs, head ornament to a masked head', 10, [8, 12]),
                                    ('D8', 'PDF 52 [F49] bottom picture', 'bead string', 5, [4, 6]),
                                    ('D9', 'PDF 53 [F50] middle picture', 'bead pendant', 4, [3, 5])):
    item(iid, where, form, cnt, alts, 'no (worn or ornament)', 'a picture register beside the Venus grid; not on a numeral boundary',
         venus, None, 'Venus cycle steps 236, 90, 250, 8; page step 584', extra=(20 // gcd(20, 584), 4, 5))
for pg, f in ((27, 'F27'), (28, 'F28')):
    item('S-%s' % f, 'PDF %d [%s] upper scene' % (pg, f), 'U-shaped frame with two curled ends and 4 round discs, under the lifter\'s feet', 4, [], 'the lifter stands on it',
         'the lower edge of the upper scene, where it meets the middle glyph band; carrier k = %d' % (pg - 25),
         [65, 365], None, 'cumulative stride from F25: %d (K = %d)' % (65 * (pg - 25), K(65 * (pg - 25))[2]),
         extra=(20 // gcd(20, 65), 65 // gcd(20, 65)))

print('\n== 3. Tally against chance (candidate sets fixed above, counts uniform in 1..20) ==')
def tail(ps, k):
    dist = [Fraction(1)]
    for p in ps:
        new = [Fraction(0)] * (len(dist) + 1)
        for i, q in enumerate(dist):
            new[i] += q * (1 - p); new[i + 1] += q * p
        dist = new
    return sum(dist[k:])
groups = {
 'all 14 entries': [x for x in items],
 'held chains and staffs (D1, D2, D4, D5 x 4)': [x for x in items if x['iid'] in ('D1', 'D2', 'D4') or x['iid'].startswith('D5')],
 'held chains in almanac registers (D1, D2, D4)': [x for x in items if x['iid'] in ('D1', 'D2', 'D4')],
 'worn beads and ornaments (D3, D6, D7, D8, D9)': [x for x in items if x['iid'] in ('D3', 'D6', 'D7', 'D8', 'D9')],
}
for g, xs in groups.items():
    obs = sum(1 for x in xs if x['hit']); exp = sum(x['p'] for x in xs)
    pt = tail([x['p'] for x in xs], obs)
    print('  %-48s hits %d of %d; expected by chance %s; P(at least %d by chance) = %s, about %d in 1,000' % (
        g, obs, len(xs), exp, obs, pt, pt.numerator * 1000 // pt.denominator))
print('  The three F26-F28 staffs repeat one construction (Test D), so they are one match, not three independent ones:')
xs = [x for x in items if x['iid'] in ('D1', 'D2', 'D4', 'D5-F25', 'D5-F26')]
obs = sum(1 for x in xs if x['hit']); pt = tail([x['p'] for x in xs], obs)
print('  held chains with F26-F28 as one entry (D1, D2, D4, D5-F25, D5-F26..28): hits %d of %d; P(at least %d by chance) = %s, about %d in 1,000' % (
    obs, len(xs), obs, pt, pt.numerator * 1000 // pt.denominator))

print('\n== 4. The F25-F28 staffs against the page step ==')
for d in (65, 105):
    r, s, k = K(d); print('  %3d = %d + 20 x %d  (r = %d, s = %d, K = %d)' % (d, r, k, r, s, k))
print('  365 mod 260 = %d; 4 x 65 = %d; 20/gcd(20,65) = %d carriers; 65/gcd(20,65) = %d rows' % (365 % 260, 4 * 65, 20 // gcd(20, 65), 65 // gcd(20, 65)))
print('  slotted bulges 2, 3, 3, 3: F26-F28 equal K(65) = 3; F25 is one short')
print('  bulges plus joints 3, 5, 5, 5: F26-F28 equal r = 5 (the sign-lane residue of 65 and of 365) and K(365 mod 260) = 5; F25 equals K(65) = 3')
print('  cumulative strides 0, 65, 130, 195 from F25 have K = %s; the staffs do not count the cumulative lap' % [K(65 * k)[2] for k in range(4)])

print('\n== 5. The dotted-cartouche dates above the lifters (open item O8), read from his photos of PDF 25-28 ==')
dates = [('F25', 9, 7), ('F26', 7, 16), ('F27', 11, None), ('F28', 6, 6)]
for f, a, b in dates: print('  %s: %d [dotted cartouche] %s' % (f, a, b if b is not None else '(page edge)'))
print('  The cartouche is the same sign on all four pages, so a page-to-page step between these dates is 0 mod 20:')
for (f1, a1, _), (f2, a2, _) in zip(dates, dates[1:]):
    dc = (a2 - a1) % 13; k = (dc - 0) * 2 % 13
    print('    %s -> %s: coefficient %d -> %d (difference %d mod 13), sign held: step = 20 x %d = %d mod 260' % (f1, f2, a1, a2, dc, k, 20 * k))
print('  65 and 365 both move the sign by 5, so these dates are not the lifted state; they are a held-sign register.')
print('  F25\'s trailing 7 equals F26\'s leading 7.')

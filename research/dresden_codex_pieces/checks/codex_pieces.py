"""Exact checks for the codex pieces of his monograph "The Prime Family as Forced Role Structure"
(sections 7, 10, 12, 14), restated as registers.  Integers only: no floats, no Garner, no mixed radix.
K is derived where it is read: K = (s - r) * u mod A, u = M^-1 mod A (shared factor g: divide through by g)."""
from math import gcd

M = 2 * 3 * 5 * 7 * 11 * 13          # Safe Basis product, 30,030
assert M == 30030

def factor(n):
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p); n //= p
        p += 1
    if n > 1: out.append(n)
    return out

def fstr(n):
    f = factor(n); s = []
    for p in sorted(set(f)):
        e = f.count(p); s.append(str(p) if e == 1 else '%d^%d' % (p, e))
    return ' x '.join(s)

def lcm(a, b): return a * b // gcd(a, b)

def kelim(r, s, Mm, A):
    """Lap count K with value = r + Mm*K, from r = value mod Mm, s = value mod A. Shared factor g handled."""
    g = gcd(Mm, A)
    assert (s - r) % g == 0, 'incompatible pair'
    Mg, Ag = Mm // g, A // g
    u = pow(Mg, -1, Ag) if Ag > 1 else 0
    return ((s - r) // g) * u % Ag if Ag > 1 else 0

print('== 1. Register arithmetic quoted in the monograph section 12 ==')
c = {
 'lcm(260, 365)': (lcm(260, 365), 18980),
 'gcd(260, 365)': (gcd(260, 365), 5),
 '5 x 584': (5 * 584, 2920),
 '8 x 365': (8 * 365, 2920),
 '365 = 18 x 20 + 5': (18 * 20 + 5, 365),
 '260 = 13 x 20': (13 * 20, 260),
 'lcm(260, 584)': (lcm(260, 584), 37960),
 'lcm(260, 365, 584)': (lcm(lcm(260, 365), 584), 37960),
 'lcm(260, 819)': (lcm(260, 819), 16380),
 '46 x 260': (46 * 260, 11960),
 '920 x 13': (920 * 13, 11960),
 '2392 x 405 (= 11960 x 81)': (2392 * 405, 11960 * 81),
}
for k, (got, want) in c.items():
    print('  %-24s = %7d   %s' % (k, got, 'PASS' if got == want else 'FAIL (expected %d)' % want))
    assert got == want

print('\n== 2. Capacity rule: shared part g = gcd(30,030, A) and independent capacity A/g ==')
print('  g is the number of states per fiber of the pullback R_30030 x R_A -> R_lcm (his Prop. 10.1 form: (30030*A)/lcm = g).')
print('  ln g is kept as a label only (A1). Every value below is an integer.')
print('  %7s  %-22s %6s  %-14s %7s  %-12s %12s' % ('A', 'A factored', 'g', 'g factored', 'A/g', 'A/g factored', 'lcm(M, A)'))
table = [260, 365, 584, 819, 11960, 18980, 6585, 6586]
rows = {}
for A in table:
    g = gcd(M, A); cap = A // g; L = lcm(M, A)
    assert (M * A) // L == g and cap * g == A
    rows[A] = (g, cap)
    print('  %7d  %-22s %6d  %-14s %7d  %-12s %12d' % (A, fstr(A), g, fstr(g) if g > 1 else '1', cap, fstr(cap) if cap > 1 else '1', L))
assert rows[365] == (5, 73) and rows[584] == (2, 292) and 292 == 4 * 73
assert rows[260] == (130, 2) and rows[18980] == (130, 146) and 146 == 2 * 73
print('  365 leaves 73; 584 leaves 292 = 4 x 73; 18,980 leaves 146 = 2 x 73; 11,960 leaves 92 = 4 x 23.')
print('  Every A in the table shares at least one Safe Basis prime with 30,030; 6,586 = 2 x 37 x 89 shares only 2.')

print('\n  Sister trays (his R2, section 7): capacity A/g on M = 30,030')
for A in (121, 1331, 25, 125, 49, 343, 169, 4, 8, 9, 27):
    g = gcd(M, A); print('    A = %5d (%s): g = %3d, capacity A/g = %4d' % (A, fstr(A), g, A // g))
assert gcd(M, 121) == 11 and 121 // 11 == 11 and 1331 // gcd(M, 1331) == 121
C8 = 3 * 5 * 7 * 13 * 17 * 19 * 2   # an 11-free payload for his "C_8" example is not specified; show 121 on any 11-free modulus
assert gcd(C8, 121) == 1
print('    on any 11-free modulus the 121 sister keeps capacity 121 (gcd = 1).')

print('\n  The pullback example of his Prop. 10.1: R_77 x R_143 -> R_1001')
print('    (77 x 143) / lcm(77, 143) = %d / %d = %d states per fiber = gcd(77, 143) = %d' % (77 * 143, lcm(77, 143), 77 * 143 // lcm(77, 143), gcd(77, 143)))
assert 77 * 143 // lcm(77, 143) == 11 == gcd(77, 143)
agree = sum(1 for a in range(77) for b in range(143) if a % 11 == b % 11)
print('    pairs (a mod 77, b mod 143) that agree mod 11: %d of %d = 1/11 of all pairs; each agreeing pair is one value mod 1001' % (agree, 77 * 143))
assert agree * 11 == 77 * 143 and agree == 1001

print('\n  The codex registers on the 20-sign lane (shared-anchor form, the reading section 12 K3/K4):')
for A in (65, 365, 584, 260, 52, 26, 13, 2920):
    g = gcd(20, A)
    print('    A = %5d: gcd(20, A) = %2d, signs visited 20/g = %2d, steps per sign A/g = %4d' % (A, g, 20 // g, A // g))

print('\n== 3. The 37 tower (his SHELL 6,585 and SPINE 6,586) ==')
for n in (6585, 6586, 18980, 260, 365, 584, 11960, 11959, 2920, 36, 72, 108, 144):
    print('  %6d mod 37 = %2d   (%s)' % (n, n % 37, fstr(n) if n > 1 else '1'))
assert 6585 % 37 == 36 and 6586 % 37 == 0 and 18980 % 37 == 36 and 260 % 37 == 1
assert 6586 == 37 * 178 and 18980 == 37 * 513 - 1 and 6585 == 37 * 178 - 1
print('  6,586 = 37 x 178 (178 is the eclipse step read on F51-F58); 6,585 = 37 x 178 - 1; 18,980 = 37 x 513 - 1.')
print('  36 = -1 mod 37 and 36 x 36 = %d = 1 mod 37, so 36 is its own inverse.' % (36 * 36))
assert (36 * 36) % 37 == 1 and pow(36, -1, 37) == 36
# adjacent-anchor (StarLift) form: A = M + 1 = 37, M = 36, u = 36^-1 = -1 mod 37, so N mod 37 = (r - K) mod 37
bad = 0
for N in range(5000):
    r, K = N % 36, N // 36
    s = N % 37
    if s != (r - K) % 37: bad += 1
    if kelim(r, s, 36, 37) != K % 37: bad += 1
print('  v37 = N mod 37 = (r - K) mod 37 with r = N mod 36, K read by K-Elimination (u = -1): %d failures for N < 5000' % bad)
assert bad == 0
print('  closed shells N = 36, 72, 108, 144: v37 = %s' % [N % 37 for N in (36, 72, 108, 144)])
assert [N % 37 for N in (36, 72, 108, 144)] == [36, 35, 34, 33]
print('  This is the same adjacent-anchor form as the Venus 72/73 frame (reading section 12, K5).')

print('\n== 4. Mock theta placement: which codex integers sit on Ramanujan progressions ==')
ints = {260: '13 x 20 state count', 365: '365', 584: '584 Venus step', 819: '819 = 7 x 9 x 13',
        364: '364', 2920: '2,920', 11960: '11,960', 11959: '11,959 (eclipse dates total)', 18980: '18,980',
        6585: '6,585', 6586: '6,586', 65: '65 stride', 52: '52', 26: '26', 178: '178', 177: '177', 148: '148'}
on = []
for n in sorted(ints):
    tags = [t for t, ok in (('5n+4', n % 5 == 4), ('7n+5', n % 7 == 5), ('11n+6', n % 11 == 6)) if ok]
    if tags: on.append((n, tags))
    print('  %6d %-28s mod5=%d mod7=%d mod11=%2d  %s' % (n, ints[n], n % 5, n % 7, n % 11, ' '.join(tags) or '-'))
# exact partition numbers by Euler's pentagonal recurrence, to confirm the congruences at these integers
NMAX = 11960
p = [0] * (NMAX + 1); p[0] = 1
for n in range(1, NMAX + 1):
    s, k = 0, 1
    while True:
        g1 = k * (3 * k - 1) // 2
        if g1 > n: break
        sg = 1 if k % 2 else -1
        s += sg * p[n - g1]
        g2 = k * (3 * k + 1) // 2
        if g2 <= n: s += sg * p[n - g2]
        k += 1
    p[n] = s
assert p[5] == 7 and p[10] == 42 and p[100] == 190569292
for n, tags in on:
    res = []
    for t in tags:
        mod = int(t.split('n')[0]); res.append('p(%d) mod %d = %d' % (n, mod, p[n] % mod))
        assert p[n] % mod == 0
    print('  %6d on %s: %s (%d digits)' % (n, ', '.join(tags), '; '.join(res), len(str(p[n]))))
print('  On 5n+4 in this list: %s' % [n for n, t in on if '5n+4' in t])

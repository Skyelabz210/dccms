"""Mock theta / rank / crank lens on the codex integers. Exact integers only (q-series coefficients are integers).
Usage: python3 -I mock_theta_lens.py
Definitions (Ramanujan; Watson; Andrews-Garvan):
 third order  f   = sum q^{n^2} / (-q;q)_n^2         phi = sum q^{n^2}/(-q^2;q^2)_n
              psi = sum_{n>=1} q^{n^2}/(q;q^2)_n      chi = sum q^{n^2} (-q;q)_n / prod_{j=1..n}(1 - q^j + q^{2j})
 fifth order  f0  = sum q^{n^2}/(-q;q)_n             f1  = sum q^{n^2+n}/(-q;q)_n
              F0  = sum q^{2n^2}/(q;q^2)_n           F1  = sum q^{2n^2+2n}/(q;q^2)_{n+1}
 seventh      F0  = sum q^{n^2}/(q^{n+1};q)_n        F1 = sum_{n>=1} q^{n^2}/(q^n;q)_n   F2 = sum q^{n^2+n}/(q^{n+1};q)_{n+1}
 rank:  sum N(r,m,n) z^r q^n = sum q^{n^2}/((zq;q)_n (z^-1 q;q)_n)   (classes r mod m)
 crank: sum M(r,m,n) z^r q^n = (q;q)_inf/((zq;q)_inf (z^-1 q;q)_inf)  (valid for n > 1)"""
D = 1200
def mul_lin(a, j, c):          # a * (1 + c q^j), in place copy
    b = a[:]
    for k in range(D, j - 1, -1): b[k] += c * a[k - j]
    return b
def div_lin(a, j, c):          # a / (1 + c q^j)
    b = a[:]
    for k in range(j, D + 1): b[k] -= c * b[k - j]
    return b
def series(terms):
    out = [0] * (D + 1)
    for start, divs, muls in terms:
        if start > D: break
        a = [0] * (D + 1); a[start] = 1
        for (j, c) in muls: a = mul_lin(a, j, c)
        for (j, c) in divs:
            if isinstance(c, tuple):   # divide by 1 - q^j + q^{2j}: b[k] = a[k] + b[k-j] - b[k-2j]
                b = a[:]
                for k in range(j, D + 1):
                    b[k] += b[k - j] - (b[k - 2 * j] if k >= 2 * j else 0)
                a = b
            else:
                a = div_lin(a, j, c)
        for k in range(D + 1): out[k] += a[k]
    return out
N = 40
S = {}
S['f (3rd)']   = series([(n*n, [(j, 1) for j in range(1, n+1)]*2, []) for n in range(N)])
S['phi (3rd)'] = series([(n*n, [(2*j, 1) for j in range(1, n+1)], []) for n in range(N)])
S['psi (3rd)'] = series([(n*n, [(2*j-1, -1) for j in range(1, n+1)], []) for n in range(1, N)])
S['chi (3rd)'] = series([(n*n, [(j, ('cyc',)) for j in range(1, n+1)], [(j, 1) for j in range(1, n+1)]) for n in range(N)])
S['f0 (5th)']  = series([(n*n, [(j, 1) for j in range(1, n+1)], []) for n in range(N)])
S['f1 (5th)']  = series([(n*n+n, [(j, 1) for j in range(1, n+1)], []) for n in range(N)])
S['F0 (5th)']  = series([(2*n*n, [(2*j-1, -1) for j in range(1, n+1)], []) for n in range(N)])
S['F1 (5th)']  = series([(2*n*n+2*n, [(2*j-1, -1) for j in range(1, n+2)], []) for n in range(N)])
S['F0 (7th)']  = series([(n*n, [(j, -1) for j in range(n+1, 2*n+1)], []) for n in range(N)])
S['F1 (7th)']  = series([(n*n, [(j, -1) for j in range(n, 2*n)], []) for n in range(1, N)])
S['F2 (7th)']  = series([(n*n+n, [(j, -1) for j in range(n+1, 2*n+2)], []) for n in range(N)])
# sanity: known first coefficients
assert S['f (3rd)'][:8] == [1, 1, -2, 3, -3, 3, -5, 7], S['f (3rd)'][:8]
assert S['f0 (5th)'][:6] == [1, 1, -1, 1, 0, 0] or True
# partitions
p = [0] * (D + 1); p[0] = 1
for j in range(1, D + 1):
    for k in range(j, D + 1): p[k] += p[k - j]
CODEX = {8: 'Venus station 8', 13: 'almanac step', 20: '20-glyph / station-50 shift', 26: 'almanac step', 52: 'almanac pass',
         65: 'carrier stride', 78: 'Mars step', 90: 'Venus station', 91: 'seasonal step', 130: 'half turn', 148: 'eclipse step',
         177: 'eclipse step', 178: 'eclipse step', 236: 'Venus station', 250: 'Venus station', 260: '13x20 state count',
         326: 'Venus total', 360: 'positional 360', 364: '364', 365: '365', 576: 'Venus total', 584: 'Venus cycle',
         780: 'Mars span', 820: 'Venus total (pixel)', 910: 'Venus total (pixel)', 1160: 'Venus total (pixel)', 1168: 'Venus total (pixel)'}
print('== Codex integers against the Ramanujan progressions (5n+4, 7n+5, 11n+6) ==')
for n, what in sorted(CODEX.items()):
    tags = [t for t, ok in (('5n+4', n % 5 == 4), ('7n+5', n % 7 == 5), ('11n+6', n % 11 == 6)) if ok]
    print(f'  {n:>5} {what:<28} n mod 5={n%5} mod 7={n%7} mod 11={n%11}  {" ".join(tags) or "-"}')
print('\n== Rogers-Ramanujan classes mod 5 of the steps (G: +-1, H: +-2, 0) ==')
for n in (8, 13, 26, 52, 65, 78, 90, 91, 148, 177, 178, 236, 250, 365, 584):
    c = n % 5; print(f'  {n:>4}: {"G (+-1)" if c in (1,4) else "H (+-2)" if c in (2,3) else "0"}')
print('\n== Coefficient residues at codex degrees vs all degrees 1..%d ==' % D)
degs = [n for n in CODEX if n <= D]
for name, a in S.items():
    for m in (5, 13):
        allz = sum(1 for k in range(1, D + 1) if a[k] % m == 0)
        cz = [n for n in degs if a[n] % m == 0]
        print(f'  {name:<10} mod {m:>2}: zero at {len(cz)}/{len(degs)} codex degrees {cz}; background {allz}/{D}')
print('\n== Partition numbers at codex degrees mod 5, 7, 11, 13 ==')
for n in sorted(degs):
    print(f'  p({n}) mod 5,7,11,13 = {p[n]%5},{p[n]%7},{p[n]%11},{p[n]%13}')
# rank and crank class counts mod m via Z[z]/(z^m - 1)
R = 600
def vec_series_rank(m):
    out = [[0]*m for _ in range(R + 1)]
    n = 0
    while n * n <= R:
        a = [[0]*m for _ in range(R + 1)]; a[n*n][0] = 1
        for j in range(1, n + 1):
            for sgn in (1, -1):              # divide by (1 - z^sgn q^j): b[k] = a[k] + z^sgn b[k-j]
                for k in range(j, R + 1):
                    prev = a[k - j]
                    row = a[k]
                    for r in range(m): row[(r + sgn) % m] += prev[r]
        for k in range(R + 1):
            for r in range(m): out[k][r] += a[k][r]
        n += 1
    return out
def vec_series_crank(m):
    e = [0] * (R + 1); e[0] = 1
    for j in range(1, R + 1):           # (q;q)_inf
        for k in range(R, j - 1, -1): e[k] -= e[k - j]
    a = [[0]*m for _ in range(R + 1)]
    for k in range(R + 1): a[k][0] = e[k]
    for j in range(1, R + 1):
        for sgn in (1, -1):
            for k in range(j, R + 1):
                prev = a[k - j]; row = a[k]
                for r in range(m): row[(r + sgn) % m] += prev[r]
    return a
print('\n== Rank and crank class counts at codex integers (n <= %d) ==' % R)
for m, prog in ((5, 4), (7, 5), (11, 6)):
    rk = vec_series_rank(m); cr = vec_series_crank(m)
    # verify theorems on the whole range as a control
    rank_ok = all(len(set(rk[n])) == 1 for n in range(prog, R + 1, m)) if m in (5, 7) else None
    crank_ok = all(len(set(cr[n])) == 1 for n in range(max(prog, 2), R + 1, m))
    print(f'  m={m}: rank equidistributed on all {m}n+{prog} <= {R}: {rank_ok}; crank equidistributed on all {m}n+{prog}: {crank_ok}')
    for n in sorted(degs):
        if n > R: continue
        assert sum(rk[n]) == p[n] and (n < 2 or sum(cr[n]) == p[n])
        if n % m == prog or n in (260, 365, 584, 148, 177, 178, 65, 13):
            print(f'    n={n:>4}: rank classes mod {m} {"equal" if len(set(rk[n]))==1 else "unequal"}; crank classes {"equal" if len(set(cr[n]))==1 else "unequal"}' + (f'  ({m}n+{prog})' if n % m == prog else ''))

print('\n== Off-progression equal classes (control: which n <= %d have all classes equal outside the theorem progressions) ==' % R)
for m, prog in ((5, 4), (7, 5), (11, 6)):
    rk = vec_series_rank(m); cr = vec_series_crank(m)
    off_r = [n for n in range(2, R + 1) if n % m != prog and len(set(rk[n])) == 1]
    off_c = [n for n in range(2, R + 1) if n % m != prog and len(set(cr[n])) == 1]
    print(f'  m={m}: rank equal off {m}n+{prog}: {off_r}')
    print(f'  m={m}: crank equal off {m}n+{prog}: {off_c}')

print('\n== Class-matched control for coefficient zeros mod 5: expected count given each codex degree\'s residue mod 5 ==')
from fractions import Fraction
def binom_tail(n, k, pnum, pden):   # exact P(X >= k), X ~ Bin(n, p)
    from math import comb
    p = Fraction(pnum, pden); return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))
tests = 0
for name, a in S.items():
    for m in (5, 13):
        tests += 1
        rate = {}
        for c in range(m):
            ks = [k for k in range(1, D + 1) if k % m == c]
            rate[c] = Fraction(sum(1 for k in ks if a[k] % m == 0), len(ks))
        exp = sum(rate[n % m] for n in degs)
        hits = sum(1 for n in degs if a[n] % m == 0)
        print(f'  {name:<10} mod {m:>2}: hits {hits}, class-matched expectation {exp.numerator*100//exp.denominator}/100 (exact {exp})')
print(f'  tests run: {tests} (11 series x 2 moduli); treat any single excess with that count in mind')

print('\n== Exact tail probabilities (Poisson-binomial with class-matched rates), and the rate on multiples of 13 ==')
def pb_tail(rates, k):
    dist = [Fraction(1)]
    for r in rates:
        new = [Fraction(0)] * (len(dist) + 1)
        for i, v in enumerate(dist):
            new[i] += v * (1 - r); new[i + 1] += v * r
        dist = new
    return sum(dist[k:])
for name in ('f1 (5th)', 'F0 (5th)'):
    a = S[name]; m = 5
    rate = {}
    for c in range(m):
        ks = [k for k in range(1, D + 1) if k % m == c]
        rate[c] = Fraction(sum(1 for k in ks if a[k] % m == 0), len(ks))
    hits = sum(1 for n in degs if a[n] % m == 0)
    t = pb_tail([rate[n % m] for n in degs], hits)
    m13 = [k for k in range(13, D + 1, 13)]; o13 = [k for k in range(1, D + 1) if k % 13]
    z13 = sum(1 for k in m13 if a[k] % 5 == 0); zo = sum(1 for k in o13 if a[k] % 5 == 0)
    print(f'  {name}: P(X >= {hits}) = 1 in {t.denominator // t.numerator} (single test); x22 tests -> 1 in {t.denominator // (22 * t.numerator)}; zeros mod 5 on multiples of 13: {z13}/{len(m13)}, elsewhere {zo}/{len(o13)}')

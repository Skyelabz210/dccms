"""Exact-integer helpers for the boundary orbit theorem. Standard library only; no floats anywhere."""
from math import gcd

M = 30030
SAFE_BASIS = (2, 3, 5, 7, 11, 13)

def lcm(*xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out

def star(x, y):
    """Acid's star: x * y = x + y + xy."""
    return x + y + x * y

def B(k, R=None):
    """B_k = M^k - 1, read directly at index k (a jump, no stepping); mod R when R is given."""
    return pow(M, k) - 1 if R is None else (pow(M, k, R) - 1) % R

def split(R, m=M):
    """R = R_m * R_m' with R_m the part of R on the primes of m and gcd(R_m', m) = 1.
    Read by gcd alone, no factoring: R_m = lim gcd(R, m^k); the limit is reached when gcd stops growing."""
    Rm, g = 1, gcd(R, m)
    while g > 1:
        Rm *= g
        g = gcd(R // Rm, m)
    return Rm, R // Rm

def tau(R, m=M):
    """Least k >= 0 with R_m | m^k (0 when R_m = 1)."""
    Rm, _ = split(R, m)
    k, pk = 0, 1
    while pk % Rm:
        k += 1
        pk = pk * m
    return k

def order(m, n):
    """Multiplicative order of m mod n for gcd(m, n) = 1 (1 when n = 1): least t >= 1 with m^t = 1 mod n."""
    if n == 1:
        return 1
    assert gcd(m, n) == 1
    t, x = 1, m % n
    while x != 1:
        x = x * m % n
        t += 1
    return t

def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def fstr(n):
    return ' x '.join(f"{p}^{e}" if e > 1 else f"{p}" for p, e in sorted(factor(n).items())) if n > 1 else "1"

def vp(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def tau_by_valuation(R, m=M):
    """Second route: max over p^e || R_m of ceil(e / v_p(m)) (0 when R_m = 1)."""
    Rm, _ = split(R, m)
    best = 0
    for p, e in factor(Rm).items():
        v = vp(m, p)
        best = max(best, -(-e // v))
    return best

def orbit(R, m=M, kmax=None):
    """Enumerate B_k mod R for k = 0, 1, ... reading each index directly; stop at the first repeat.
    Returns (number of distinct states, index of first state that repeats, index where it repeats)."""
    seen = {}
    k = 0
    while True:
        s = (pow(m, k, R) - 1) % R
        if s in seen:
            return len(seen), seen[s], k
        seen[s] = k
        k += 1
        if kmax is not None and k > kmax:
            return len(seen), None, None


# ---- sequence tests used by codex_signatures.py and codex_stations.py ----
def rho(seq, R):
    """S1/S3: the projected sequence y_i = x_i mod R in the given order. Returns (distinct count up to the first repeat,
    first repeat (i, j) or None, confirmed (mu, lam): least mu then least lam with y_(k+lam) = y_k for every k >= mu that
    the sequence holds, and at least one full second lap seen (len >= mu + 2 lam))."""
    y = [x % R for x in seq]
    seen, first = {}, None
    for j, v in enumerate(y):
        if v in seen:
            first = (seen[v], j); break
        seen[v] = j
    conf = None
    n = len(y)
    for mu in range(n):
        for lam in range(1, (n - mu) // 2 + 1):
            if all(y[k + lam] == y[k] for k in range(mu, n - lam)):
                conf = (mu, lam); break
        if conf: break
    return len(seen), first, conf

def lag_pairs(seq, R, lag):
    """S2: positions i with y_i = y_(i+lag)."""
    y = [x % R for x in seq]
    return [i for i in range(len(y) - lag) if y[i] == y[i + lag]]

def kind(seq, R):
    """S5: 'additive' if x_(i+1) - x_i is one constant mod R; 'affine' if one (a, c) with x_(i+1) = a x_i + c mod R fits
    every step and a != 1; 'neither' otherwise. (a, c) is read from the data by exhaustive check of a over Z/R on the
    first steps, then confirmed on every step; no inverse is needed."""
    y = [x % R for x in seq]
    d = {(y[i + 1] - y[i]) % R for i in range(len(y) - 1)}
    if len(d) == 1:
        return ("additive", d.pop())
    fits = []
    for a in range(R):
        c = (y[1] - a * y[0]) % R
        if all((a * y[i] + c - y[i + 1]) % R == 0 for i in range(len(y) - 1)):
            fits.append((a, c))
            if len(fits) > 1: break
    return ("affine", fits) if fits and fits[0][0] != 1 else ("neither", None)


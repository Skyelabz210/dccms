# Exact spectral core for the eclipse-light model. Fractions and integers only (A1).
# Sources (all filed under ../sources): CIE V, V', x y z bar, D65 (01_cie); sRGB matrices and transfer function
# (IEC 61966-2-1 as implemented in colour-science, 05_daylight_series); CIE daylight series S0 S1 S2 and the
# CCT -> chromaticity formulas (CIE 15 / Wyszecki & Stiles, colour-science, 05_daylight_series);
# Neckel & Labs 1994 limb darkening (03_eclipse_spectra); CIE 191:2010 MES2 (01_cie).
from fractions import Fraction as Fr
import csv, re

SRC = '/mnt/project-files/dresden_color_lanes/sources/'
WL = list(range(380, 781, 5))

def _cie(name, cols=1):
    d = {}
    for line in open(SRC + '01_cie/' + name):
        line = line.strip()
        if not line: continue
        parts = line.split(',')
        w = int(Fr(parts[0]))
        d[w] = [Fr(p) for p in parts[1:1 + cols]] if cols > 1 else Fr(parts[1])
    return d

V = _cie('CIE_sle_photopic.csv')
VS = _cie('CIE_sle_scotopic.csv')
XYZ = _cie('CIE_xyz_1931_2deg.csv', 3)
D65 = _cie('CIE_std_illum_D65.csv')

# sRGB (IEC 61966-2-1), XYZ -> linear RGB matrix
M_XYZ2RGB = [[Fr('3.2406'), Fr('-1.5372'), Fr('-0.4986')], [Fr('-0.9689'), Fr('1.8758'), Fr('0.0415')], [Fr('0.0557'), Fr('-0.2040'), Fr('1.0570')]]

def iroot(n, k):
    """floor of the k-th root of a non-negative integer n"""
    if n < 2: return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x: return x
        x = y

SCALE = 10 ** 6
def srgb_decode(c):
    """linear value of an 8-bit sRGB code, as an integer in units of 1/10^6 (floor).
    V <= 0.04045 -> V/12.92 ; else ((V+0.055)/1.055)^2.4 = ((40c+561)/10761)^(12/5)"""
    if c * 100000 <= 4045 * 255:
        return (c * SCALE * 100) // (255 * 1292)
    num = (40 * c + 561) ** 12 * SCALE ** 5
    den = 10761 ** 12
    return iroot(num // den, 5)
LUT = [srgb_decode(c) for c in range(256)]

def lin_rgb(rgb):
    return [Fr(LUT[int(v)], SCALE) for v in rgb]

def spd_to_lin_rgb(rho, S=None):
    """reflectance rho (dict wl -> Fr) under D65 (the scan's assumed white balance) -> linear sRGB, white -> Y = 1"""
    S = S or D65
    k = sum(S[w] * XYZ[w][1] for w in WL)
    X = sum(S[w] * rho[w] * XYZ[w][0] for w in WL) / k
    Y = sum(S[w] * rho[w] * XYZ[w][1] for w in WL) / k
    Z = sum(S[w] * rho[w] * XYZ[w][2] for w in WL) / k
    return [M_XYZ2RGB[i][0] * X + M_XYZ2RGB[i][1] * Y + M_XYZ2RGB[i][2] * Z for i in range(3)]

# ---------- reflectance families: rho = sum_j c_j * basis_j(lambda); fitted to measured linear RGB ----------
def basis_neutral():
    return [{w: Fr(1) for w in WL}, {w: Fr(w - 380, 400) for w in WL}]

def step(w, li, hw):
    if w <= li - hw: return Fr(0)
    if w >= li + hw: return Fr(1)
    return Fr(w - (li - hw), 2 * hw)

def basis_hematite(li, hw):
    return [{w: 1 - step(w, li, hw) for w in WL}, {w: step(w, li, hw) for w in WL}]

def maya_template(lp):
    # 1 up to the reflectance maximum at 430 nm; falls linearly to 0 at the absorption peak lp (656 dilute, 635
    # concentrated, Grazia et al. 2020); rises linearly back to 1 at 780 nm (the absorption band ends near 730 nm).
    t = {}
    for w in WL:
        if w <= 430: t[w] = Fr(1)
        elif w <= lp: t[w] = Fr(lp - w, lp - 430)
        else: t[w] = Fr(w - lp, 780 - lp)
    return t

def basis_maya(lp):
    return [{w: Fr(1) for w in WL}, maya_template(lp)]

_bcache = {}
def _basis_rgb(B, key):
    if key not in _bcache:
        _bcache[key] = [spd_to_lin_rgb(b) for b in B]
    return _bcache[key]

def lsq(cols, target):
    # least squares for 2 unknowns, exact
    a11 = sum(x * x for x in cols[0]); a12 = sum(x * y for x, y in zip(cols[0], cols[1])); a22 = sum(y * y for y in cols[1])
    b1 = sum(x * t for x, t in zip(cols[0], target)); b2 = sum(y * t for y, t in zip(cols[1], target))
    det = a11 * a22 - a12 * a12
    c1 = (b1 * a22 - b2 * a12) / det; c2 = (a11 * b2 - a12 * b1) / det
    res = sum((c1 * x + c2 * y - t) ** 2 for x, y, t in zip(cols[0], cols[1], target))
    return [c1, c2], res

def fit(rgb, family):
    tgt = lin_rgb(rgb)
    best = None
    if family == 'neutral':
        opts = [('neutral', None)]
    elif family == 'hematite':
        opts = [('hematite', (li, hw)) for li in range(540, 646, 5) for hw in (20, 30, 40, 50)]
    elif family == 'maya':
        opts = [('maya', lp) for lp in (635, 656)]
    for fam, par in opts:
        B = basis_neutral() if fam == 'neutral' else basis_hematite(*par) if fam == 'hematite' else basis_maya(par)
        cols = _basis_rgb(B, (fam, par))
        c, r = lsq(cols, tgt)
        if best is None or r < best[2]:
            best = (fam, par, r, c, B)
    fam, par, r, c, B = best
    rho = {w: c[0] * B[0][w] + c[1] * B[1][w] for w in WL}
    return {'family': fam, 'param': par, 'residual': r, 'coef': c, 'rho': rho}

# ---------- illuminants ----------
S0 = {}; S1 = {}; S2 = {}
def _dseries():
    txt = open(SRC + '05_daylight_series/colour_sds_d_illuminant_series.py.txt').read()
    for name, dd in (('S0', S0), ('S1', S1), ('S2', S2)):
        blk = txt.split('"%s": {' % name)[1].split('}')[0]
        for w, v in re.findall(r'(\d+):\s*(-?[\d.]+)', blk):
            dd[int(w)] = Fr(v)
_dseries()

def daylight(T):
    """CIE D-series SPD at correlated colour temperature T (kelvin, integer), exact rationals."""
    T = Fr(T)
    if T <= 7000:
        x = Fr('-4.607e9') / T ** 3 + Fr('2.9678e6') / T ** 2 + Fr('0.09911e3') / T + Fr('0.244063')
    else:
        x = Fr('-2.0064e9') / T ** 3 + Fr('1.9018e6') / T ** 2 + Fr('0.24748e3') / T + Fr('0.23704')
    y = -3 * x * x + Fr('2.870') * x - Fr('0.275')
    M = Fr('0.0241') + Fr('0.2562') * x - Fr('0.7341') * y
    M1 = (Fr('-1.3515') - Fr('1.7703') * x + Fr('5.9114') * y) / M
    M2 = (Fr('0.0300') - Fr('31.4424') * x + Fr('30.0717') * y) / M
    return {w: S0[w] + M1 * S1[w] + M2 * S2[w] for w in WL}

NL = []
for r in csv.DictReader(open(SRC + '03_eclipse_spectra/limb_darkening_NeckelLabs1994_TableI.csv')):
    NL.append((Fr(r['lambda_nm']), [Fr(r['A%d' % i]) for i in range(6)]))

def limb_factor(mu):
    """spectral factor of light from the solar limb at mu relative to the whole disc: I(mu)/I_c divided by the
    disc average F/I = 2 * sum A_n/(n+2) (Neckel & Labs 1994 polynomial), interpolated linearly in wavelength."""
    pts = []
    for lam, A in NL:
        I = sum(A[n] * mu ** n for n in range(6))
        Fi = 2 * sum(A[n] / (n + 2) for n in range(6))
        pts.append((lam, I / Fi))
    f = {}
    for w in WL:
        for (l0, f0), (l1, f1) in zip(pts, pts[1:]):
            if l0 <= w <= l1:
                f[w] = f0 + (f1 - f0) * (Fr(w) - l0) / (l1 - l0); break
    return f

def reddened(power):
    """modeled stand-in: D65 weighted by (lambda/560)^power (one Rayleigh order = 4). Not a published spectrum."""
    return {w: D65[w] * Fr(w, 560) ** power for w in WL}

# ---------- vision ----------
def vmix(m):
    return {w: m * V[w] + (1 - m) * VS[w] for w in WL}

def lum(S, rho, Vm):
    return sum(S[w] * rho[w] * Vm[w] for w in WL)

PI_LO, PI_HI = Fr(333, 106), Fr(355, 113)   # bracket around pi, used only to set adaptation luminance

def log10_floor(q, digits=4):
    """floor(10^digits * log10(q)) for a positive rational q, by exact integer powers"""
    q = Fr(q); N = 10 ** digits
    p, r = q.numerator ** N, q.denominator ** N
    # find n with 10^n * r <= p < 10^(n+1) * r
    n = ((p.bit_length() - r.bit_length()) * 30103) // 100000
    def ge(k):  # p >= 10^k * r
        return p >= 10 ** k * r if k >= 0 else p * 10 ** (-k) >= r
    while ge(n + 1): n += 1
    while not ge(n): n -= 1
    return n

def mes2_m(Lp, Ls, a=Fr('0.7670'), b=Fr('0.3334')):
    """CIE 191:2010 MES2 adaptation coefficient, iterated from m0 = 1/2; log10 taken to 1/10000 (floor)."""
    if Ls <= Fr('0.005'): return Fr(0)
    if Lp >= 5: return Fr(1)
    C = Fr(683, 1699)
    m = Fr(1, 2)
    for _ in range(40):
        Lmes = (m * Lp + (1 - m) * Ls * C) / (m + (1 - m) * C)
        mn = a + b * Fr(log10_floor(Lmes), 10000)
        mn = min(Fr(1), max(Fr(0), mn))
        mn = Fr(int(mn * 10000), 10000)
        if mn == m: break
        m = mn
    return m

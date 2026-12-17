"""Monument number blocks in the codex's registers. Exact integers and Fractions only; no float anywhere.

Usage:  python3 -I monument_registers.py <out_dir> <stations.csv> <per_page_color_registers.csv>
Writes  <out_dir>/data/monument_values.csv, <out_dir>/data/codex_values.csv, prints every check to stdout.

Residues are taken lanewise from the carved digits (digit x (place mod m), summed mod m, minus the frame's
offset mod m) and, separately, from the integer n on the number line; the two are asserted equal.
The carved Calendar Round is read back to its place in the 18,980-day round by K-Elimination only
(K1: M = 20, A = 13, u = 2; K4: shared anchor 5, M/g = 52, A/g = 73, u = 66). No Garner, no mixed radix
in residue space; K is derived only where a lane is read.
"""
import csv, sys, os
from fractions import Fraction
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from records import SOURCES, MONUMENTS, DISTANCES, INTEGERS, CODEX, CODEX_DISTANCES, PERIODS

OUT, STATIONS, COLOURS = sys.argv[1], sys.argv[2], sys.argv[3]

# --- names (Wikipedia, Maya calendar: day list Imix = 1 ... Ajaw = 20; months Pop ... Wayeb)
DAYS = ['Imix', 'Ik', 'Akbal', 'Kan', 'Chikchan', 'Kimi', 'Manik', 'Lamat', 'Muluk', 'Ok',
        'Chuwen', 'Eb', 'Ben', 'Ix', 'Men', 'Kib', 'Kaban', 'Etznab', 'Kawak', 'Ajaw']
MONTHS = ['Pop', 'Wo', 'Sip', 'Sotz', 'Sek', 'Xul', 'Yaxkin', 'Mol', 'Chen', 'Yax', 'Sak', 'Keh',
          'Mak', 'Kankin', 'Muwan', 'Pax', 'Kayab', 'Kumku', 'Wayeb']

def day_index(name):           # 1..20, Ajaw = 20
    return DAYS.index(name) + 1

def month_pos(day, month):     # 0..364
    return MONTHS.index(month) * 20 + day

# --- place values and frames
def place(k):
    return 1 if k == 0 else 20 if k == 1 else 360 * 20 ** (k - 2)

def digits_of(s):
    return [int(x) for x in s.split('.')]

def value(ds):
    return sum(d * place(len(ds) - 1 - i) for i, d in enumerate(ds))

OFFSET = {'era': 0, 'prior': 13 * 144000, 'T': 1 * 1152000000 + 13 * 57600000,
          'Thab': 460800000000 + 1 * 1152000000 + 13 * 57600000}

def n_of(ds, frame):
    if frame == 'priorneg':
        return -value(ds)
    return value(ds) - OFFSET[frame]

def lanewise(ds, frame, m):
    """residue of n mod m computed lane by lane from the carved digits, never forming n"""
    r = sum(d * (place(len(ds) - 1 - i) % m) for i, d in enumerate(ds)) % m
    if frame == 'priorneg':
        return (-r) % m
    return (r - OFFSET[frame] % m) % m

LANES = [2, 3, 5, 7, 9, 11, 13, 20, 37, 73, 260, 365, 819, 18980, 30030]

def state(n):
    c = (4 + n) % 13 or 13
    s = n % 20 or 20
    h = (348 + n) % 365
    return c, DAYS[s - 1], h % 20, MONTHS[h // 20]

def fmt_state(n):
    c, d, hd, hm = state(n)
    return f'{c} {d} {hd} {hm}'

# --- K-Elimination read-back of a carved Calendar Round
def kelim_cr(cr):
    coef, day, hday, month = cr
    s = (coef - 4) % 13                 # coefficient lane: n mod 13
    r = day_index(day) % 20             # sign lane: n mod 20 (Ajaw = 0)
    K1 = ((s - r) * 2) % 13             # u = 20^-1 mod 13 = 2
    x260 = r + 20 * K1
    h = (month_pos(hday, month) - 348) % 365   # haab lane: n mod 365
    if (h - x260) % 5:
        return x260, None, 'incompatible: 260-place and 365-place differ mod 5'
    K4 = (((h - x260) // 5) * 66) % 73  # u = 52^-1 mod 73 = 66
    return x260, x260 + 260 * K4, 'ok'

assert (2 * 20) % 13 == 1 and (66 * 52) % 73 == 1

def lane_check(n, cr):
    coef, day, hday, month = cr
    return ((coef - 4 - n) % 13 == 0, (day_index(day) - n) % 20 == 0, (month_pos(hday, month) - 348 - n) % 365 == 0)

def v5(x):
    x = abs(x); k = 0
    while x and x % 5 == 0:
        x //= 5; k += 1
    return k

def factor(x, bound=100000):
    """trial division by every integer up to `bound`; a larger leftover is printed as [cofactor]"""
    x = abs(x); f = {}; p = 2
    while p * p <= x and p <= bound:
        while x % p == 0:
            f[p] = f.get(p, 0) + 1; x //= p
        p += 1
    parts = [f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(f.items())]
    if x > 1:
        parts.append(str(x) if p * p > x else f'[{x}]')
    return ' * '.join(parts)

print('=' * 100)
print('Monument number blocks in the codex registers. Every value is from the source named in records.py.')
print('=' * 100)

# ---------------------------------------------------------------------------------------------------------
# Build every record's n, check lanewise residues against the number line
recs = {}
for (rid, site, mon, block, dg, frame, cr, extra, status, src, sch) in MONUMENTS:
    ds = digits_of(dg); n = n_of(ds, frame)
    for m in LANES:
        assert lanewise(ds, frame, m) == n % m, (rid, m)
    recs[rid] = dict(kind='monument', site=site, monument=mon, block=block, digits=dg, frame=frame, cr=cr,
                     extra=extra, status=status, src=src, scholarly=sch, n=n)
codex = {}
for (rid, label, dg, frame, cr, status, src) in CODEX:
    ds = digits_of(dg); n = n_of(ds, frame)
    for m in LANES:
        assert lanewise(ds, frame, m) == n % m, (rid, m)
    codex[rid] = dict(kind='codex', site='Dresden Codex', monument=label, block='', digits=dg, frame=frame, cr=cr,
                      extra={}, status=status, src=src, scholarly='', n=n)
ALL = dict(recs); ALL.update(codex)
print(f'\n[0] {len(recs)} monument records and {len(codex)} codex long numbers turned into n.')
print(f'    Lanewise residues from the carved digits equal n mod m for every record and every m in {LANES}: PASS')

# ---------------------------------------------------------------------------------------------------------
print('\n[DN] Distance-number equations, exact integers')
dn_ok = dn_bad = 0
for (did, dg, b, op, t, status, src) in DISTANCES + CODEX_DISTANCES:
    d = value(digits_of(dg))
    nb, nt = ALL[b]['n'], ALL[t]['n']
    got = nb + d if op == '+' else nb - d
    ok = got == nt
    dn_ok += ok; dn_bad += (not ok)
    print(f'  {did:15s} {b:16s} {op} {dg:22s} = {got:>18,}   target {t:16s} n = {nt:>18,}   {"agree" if ok else "DIFFER by " + format(got - nt, ",")}   ({status})')
print(f'  {dn_ok} agree, {dn_bad} differ')

# ---------------------------------------------------------------------------------------------------------
print('\n[T1] Two-lane state plus haab lane: carved magnitude against carved Calendar Round')
print('     lanes: coefficient = 4 + n mod 13, sign = n mod 20, haab = 348 + n mod 365')
rows_cr = [(rid, r) for rid, r in ALL.items() if r['cr']]
full = 0; lane_tot = [0, 0, 0]; fails = []
for rid, r in rows_cr:
    a = lane_check(r['n'], r['cr'])
    x260, x18980, note = kelim_cr(r['cr'])
    for i in range(3):
        lane_tot[i] += a[i]
    if all(a):
        full += 1
        assert x18980 == r['n'] % 18980
    else:
        fails.append((rid, r, a, x260, x18980, note))
N = len(rows_cr)
print(f'  records with a magnitude and a carved CR: {N}')
print(f'  all three lanes agree: {full} of {N};  coefficient lane {lane_tot[0]}/{N}, sign lane {lane_tot[1]}/{N}, haab lane {lane_tot[2]}/{N}')
for rid, r, a, x260, x18980, note in fails:
    lanes = ', '.join(nm for nm, ok in zip(('coefficient', 'sign', 'haab'), a) if not ok)
    nC, nS, nHd, nHm = state(r['n'])
    off13 = (r['cr'][0] - nC) % 13; off20 = (day_index(r['cr'][1]) - (r['n'] % 20 or 20)) % 20
    offh = (month_pos(r['cr'][2], r['cr'][3]) - (348 + r['n']) % 365) % 365
    print(f'   - {rid}: carved {r["cr"]}, magnitude gives {nC} {nS} {nHd} {nHm}; lanes off: {lanes} '
          f'(carved minus computed: coef {off13} mod 13, sign {off20} mod 20, haab {offh} mod 365); K-Elim read-back {note}'
          f'{"" if x18980 is None else ", position " + str(x18980) + " in the 18,980"}; status: {r["status"]}')
# baseline: magnitude i against CR j, i != j
pairs = hits = 0; lane_pairs = [0, 0, 0]
for i, ri in rows_cr:
    for j, rj in rows_cr:
        if i == j: continue
        a = lane_check(ri['n'], rj['cr'])
        pairs += 1; hits += all(a)
        for k in range(3): lane_pairs[k] += a[k]
print(f'  baseline (magnitude of one record against the CR of another, {pairs} ordered pairs): all three lanes agree in {hits};'
      f' coefficient {lane_pairs[0]}, sign {lane_pairs[1]}, haab {lane_pairs[2]}')
print(f'  chance per pair: all three 1/18,980; coefficient 1/13, sign 1/20, haab 1/365 (sign lane is high in the baseline because'
      f' most records are period endings, all 0 mod 20)')

# ---------------------------------------------------------------------------------------------------------
print('\n[T2] Which lane each closing period holds still (0 residue), with neighbouring moduli as baseline')
mods = [11, 12, 13, 14, 15, 17, 19]
cnt = {m: 0 for m in mods}
for v, lab, src in PERIODS:
    zs = [m for m in mods if v % m == 0]
    for m in zs: cnt[m] += 1
    print(f'  {v:>9,}  {lab:45s} = {factor(v):28s} zero mod: {zs}   mod 20 = {v % 20:>2}  mod 260 = {v % 260:>3}')
print('  periods that are 0 mod m:', '  '.join(f'{m}: {cnt[m]}/{len(PERIODS)}' for m in mods))
print(f'  prediction: mod-13 count ({cnt[13]}) exceeds mod 11 + 17 + 19 together ({cnt[11] + cnt[17] + cnt[19]}): '
      f'{"HOLDS" if cnt[13] > cnt[11] + cnt[17] + cnt[19] else "does not hold"}')

# ---------------------------------------------------------------------------------------------------------
print('\n[T3] The 5 seam on the monuments\' closing periods (v5 = number of factors of 5)')
for v, lab, src in PERIODS:
    closes260 = v % 260 == 0
    print(f'  {v:>9,}  v5 = {v5(v)}  0 mod 260: {"yes" if closes260 else "no ":3s}  {lab}')
c260 = [(v, lab) for v, lab, s in PERIODS if v % 260 == 0]
print(f'  periods that close against the 260: {len(c260)}; with exactly one 5: {sum(1 for v, l in c260 if v5(v) == 1)}')
for base in (819, 2392, 3276, 4400):
    print(f'  {base:,}: v5 = {v5(base)}; lcm with 260 = {base * 260 // gcd(base, 260):,} (v5 = {v5(base * 260 // gcd(base, 260))});'
          f' lcm with 20 = {base * 20 // gcd(base, 20):,}; x5 = {base * 5:,}')
print('  baseline: an integer has exactly one factor of 5 at rate 4/25 (rejecting the 4/5 with none and the 1/25 with two or more)')

# ---------------------------------------------------------------------------------------------------------
print('\n[T4] The eclipse total: 405 lunations under each monument lunar unit (exact rationals)')
units = [('Palenque formula, 2392 days / 81 months (Teeple via Fuls 2007)', Fraction(2392, 81)),
         ('149 months in 4400 days (Wikipedia, Maya calendar)', Fraction(4400, 149)),
         ('Coba backward count, 29 1/2 days (Fuls 2007)', Fraction(59, 2)),
         ('modern mean synodic month 29.5305877 days (Wikipedia, Maya calendar), as an exact decimal', Fraction(295305877, 10000000))]
for lab, u in units:
    tot = 405 * u
    fl = tot.numerator // tot.denominator
    print(f'  {lab}:\n      405 x {u} = {tot} = {fl} + {tot - fl}')
print('  the codex: written total 11,960; dates sum 11,959 (READING.md 4.4)')
# eclipse steps on the six-month counter (Glyph C counts lunations in groups of six)
rows = list(csv.DictReader(open(STATIONS)))
adv = [int(r['corrected_advance']) for r in rows]
months = {177: 6, 178: 6, 148: 5}
print(f'  his corrected advances: {sum(1 for a in adv if a in (177, 178))} six-month steps, {sum(1 for a in adv if a == 148)} five-month steps; total {sum(adv):,} days')
print(f'  the date reading (53 x 177 + 9 x 148 + 7 x 178) = {53*177 + 9*148 + 7*178:,} days in {60*6 + 9*5} months')
C = 0; trace = []
for i, a in enumerate(adv, 1):
    C = (C + months[a]) % 6
    if a == 148:
        trace.append((i, C))
print('  Glyph C lane (months mod 6) after each five-month step, station: C =', trace)
print(f'  Glyph C lane at the end of 405 months: 405 mod 6 = {405 % 6}; 81 mod 6 = {81 % 6}; 149 mod 6 = {149 % 6}')
print(f'  six-month steps hold the C lane (6 = 0 mod 6); each 148 moves it by 5 = -1 mod 6; nine of them move it by {9*5 % 6}')

# ---------------------------------------------------------------------------------------------------------
print('\n[T5] Glyph G, the night lane: G = n mod 9, written G9 when 0 (anchor Coba Stela 1, G9 at n = 0)')
for rid, r in ALL.items():
    g = r['extra'].get('G')
    if g is None: continue
    calc9 = r['n'] % 9 or 9
    calc13 = (r['n'] % 13) or 13
    print(f'  {rid:12s} n = {r["n"]:>12,}  written G{g}; n mod 9 -> G{calc9} ({"agree" if calc9 == g else "DIFFER"}); n mod 13 -> {calc13}')
a, b = recs['TRT_6_ded']['n'], recs['TRT_6_bir']['n']
print(f'  Tortuguero: the two G7 dates differ by {a - b:,} days = {(a - b) // 9} x 9 + {(a - b) % 9}; mod 13 the difference is {(a - b) % 13}')
print('  chance for both under a 9-night lane: 1/81; under a 13-night lane both nights can never be equal (difference not 0 mod 13)')
print(f'  joint closure of the night lane with the 260: lcm(9, 260) = {9 * 260 // gcd(9, 260):,}; with 13 nights: lcm(13, 260) = {260}')
print(f'  819 = {factor(819)}; with 13 nights in place of 9 the 819 cannot form: lcm(13, 7, 13) = {13 * 7}')
print('  the codex writes 2,340 (Venus-Mercury almanac 30c-33c, Wikipedia Maya astronomy) = lcm(9, 260) = 9 x 260')

# ---------------------------------------------------------------------------------------------------------
print('\n[T6] The 819-day stations (station base 12.19.19.17.17 1 Kaban 5 Kumk\'u, n = -3)')
for rid in ('ERA_819', 'PAL_TXIX_819'):
    n = recs[rid]['n']
    k, rem = divmod(n + 3, 819)
    print(f'  {rid:14s} n = {n:>10,}  (n + 3) mod 819 = {rem}  station index {k}  index mod 4 = {k % 4}  coefficient {state(n)[0]}  sign {state(n)[1]}')
print(f'  4 x 819 = {4*819:,}: mod 13 = {4*819 % 13}, mod 20 = {4*819 % 20} (sign moves -4), mod 4 = {4*819 % 4}')
print(f'  4 x 365 = {4*365:,}: mod 13 = {4*365 % 13} (coefficient +4), mod 20 = {4*365 % 20}')
L = 4*819*4*365 // gcd(4*819, 4*365)
print(f'  lcm(4 x 819, 4 x 365) = {L:,}  (Xultun Number A = 1,195,740: {"equal" if L == 1195740 else "different"})')
L4 = 18980 * 819 // gcd(18980, 819)
print(f'  lcm(260, 365, 9, 819) = lcm(18,980, 819) = {L4:,} = {factor(L4)}')
X = 1195740
print('  Xultun Number A residues:', {m: X % m for m in (5, 9, 13, 20, 37, 73, 260, 365, 584, 819, 2340, 11960, 18980, 30030)})
print(f'  successive 819 stations on the sign lane: 819 mod 20 = {819 % 20}, mod 4 = {819 % 4}, mod 5 = {819 % 5};'
      f' lcm(819, 20) = {819 * 20 // gcd(819, 20):,} = 20 stations; inverse of 20 mod 819 = {pow(20, -1, 819)}')
on = [rid for rid, r in recs.items() if (r['n'] + 3) % 819 == 0]
print(f'  monument records on an 819 station (n = -3 mod 819): {on}; chance {len(recs)}/819 expected')
# colours (Wikipedia: red east, white north, black west, yellow south) against the codex's measured classes
crow = list(csv.DictReader(open(COLOURS)))
def pages_with(col, thr=5):
    return sum(1 for r in crow if r[col].strip() and int(r[col]) >= thr)
print('  codex colour classes, pages (of 78) where the class reaches 5 per mille (colour task data):')
for col in ('maroon_pm', 'orange_pm', 'white_pale_pm', 'black_fill_pm', 'black_line_pm', 'turquoise_light_pm', 'turquoise_dark_pm', 'offkey_ochre_family_pm'):
    print(f'     {col:26s} {pages_with(col)}')
print('  F25-F28 (PDF 25-28) per mille, page by page:')
for r in crow:
    if r['pdf_page'] in ('25', '26', '27', '28'):
        print(f'     PDF {r["pdf_page"]}: maroon {r["maroon_pm"]}, orange/red ink {r["orange_pm"]}, white {r["white_pale_pm"]}, black fill {r["black_fill_pm"]},'
              f' black line {r["black_line_pm"]}, turquoise {int(r["turquoise_light_pm"]) + int(r["turquoise_dark_pm"])}, ochre {r["offkey_ochre_family_pm"]}')

# ---------------------------------------------------------------------------------------------------------
print('\n[T7] Codex long numbers against the monument dates')
for rid, r in codex.items():
    n = r['n']; cr = r['cr']
    if cr:
        a = lane_check(n, cr)
        res = 'all lanes agree' if all(a) else 'lanes off: ' + ', '.join(nm for nm, ok in zip(('coefficient', 'sign', 'haab'), a) if not ok)
    else:
        res = 'no CR given'
    print(f'  {rid:16s} n = {n:>16,}  state {fmt_state(n):22s} G{n % 9 or 9}  819 offset {(n + 3) % 819:>3}  mod 37 = {n % 37:>2}  carved CR {cr}: {res}')
mons = [(rid, r['n']) for rid, r in recs.items()]
cods = [(rid, r['n']) for rid, r in codex.items()]
pairs = len(mons) * len(cods)
for m in (260, 365, 819, 18980):
    same = [(c, mo) for c, nc in cods for mo, nm in mons if (nc - nm) % m == 0]
    print(f'  pairs (codex, monument) on the same station mod {m:>5}: {len(same):>3} of {pairs} (expected {Fraction(pairs, m)} = '
          f'{pairs // m} + {Fraction(pairs % m, m)})' + (f'  e.g. {same[:6]}' if m >= 819 and same else ''))
exact = [(c, mo) for c, nc in cods for mo, nm in mons if nc == nm]
print(f'  exactly equal n: {exact}')

# ---------------------------------------------------------------------------------------------------------
print('\n[T8] The 73 lane on the Quirigua deep-time records (Thompson: chance 1 in 73 each for the haab position)')
for rid in ('QRG_F_deep', 'QRG_D_deep'):
    r = recs[rid]; n = r['n']
    a = lane_check(n, r['cr'])
    print(f'  {rid}: n = {n:,}  computed {fmt_state(n)}  carved {r["cr"]}  coefficient {a[0]}, sign {a[1]}, haab {a[2]};'
          f' n mod 360 = {n % 360}, n mod 1,152,000,000 relative to the creation frame = {(n + OFFSET["T"]) % 1152000000}')
print(f'  F to D period-ending gap = {recs["QRG_F_deep"]["n"] - recs["QRG_D_deep"]["n"]:,} days = '
      f'{(recs["QRG_F_deep"]["n"] - recs["QRG_D_deep"]["n"]) // 23040000000} alautuns')

# ---------------------------------------------------------------------------------------------------------
print('\n[T9] Strings of 13s read as numbers')
for rid in ('COB_1_13s', 'YAX_HS2_13s', 'DRS_p52_13s'):
    r = ALL[rid]; n = r['n']
    a = lane_check(n, r['cr'])
    print(f'  {rid}: n = {n:,}\n      = {factor(n)}\n      mod 13 = {n % 13}, mod 20 = {n % 20}, mod 365 = {n % 365}, mod 73 = {n % 73}, mod 9 = {n % 9},'
          f' mod 819 = {n % 819}, mod 37 = {n % 37}, mod 18980 = {n % 18980}; carved CR {r["cr"]}: lanes {a}')
base_y = recs['YAX_HS2']['n']
print(f'  Yaxchilan: the eight 13s add {recs["YAX_HS2_13s"]["n"] - base_y:,} days; mod 18980 = {(recs["YAX_HS2_13s"]["n"] - base_y) % 18980}')
# which lengths of a 13-string above a zero bak'tun land on the creation CR
print('  string of k thirteens from the bak\'tun up, lower places 0 (prior frame): lanes against 4 Ajaw 8 Kumk\'u')
for k in range(1, 25):
    ds = [13] * k + [0, 0, 0, 0]
    n = n_of(ds, 'prior')
    a = lane_check(n, (4, 'Ajaw', 8, 'Kumku'))
    print(f'     k = {k:>2}: n mod 18980 = {n % 18980:>5}  haab lane {"agrees" if a[2] else "off by " + str((-n) % 365)}  mod 73 = {n % 73:>2}  mod 9 = {n % 9}  mod 819 = {n % 819:>3}  mod 37 = {n % 37:>2}')

# ---------------------------------------------------------------------------------------------------------
print('\n[37] Exploratory: records at 0 or 36 mod 37 (his 37 tower: 6586 = 0, 6585 = 18980 = 36)')
hit = [rid for rid, r in recs.items() if r['n'] % 37 in (0, 36)]
print(f'  monument records: {len(hit)} of {len(recs)} ({hit}); expected {Fraction(2 * len(recs), 37)}')
counts = [sum(1 for r in recs.values() if (r['n'] + k) % 37 in (0, 36)) for k in range(37)]
print(f'  offset baseline (same records shifted by k = 0..36 days): counts {counts}; rank of k = 0: '
      f'{sorted(counts, reverse=True).index(counts[0]) + 1} of 37')

# ---------------------------------------------------------------------------------------------------------
# CSVs
os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
hdr = ['id', 'site', 'monument', 'block', 'carved_digits', 'frame', 'n_days_from_creation', 'carved_CR', 'computed_state',
       'lanes_agree(coef,sign,haab)', 'K_elim_position_in_18980_from_carved_CR', 'night_G', 'offset_819', 'mod5', 'mod9', 'mod13',
       'mod20', 'mod37', 'mod73', 'mod260', 'mod365', 'mod819', 'mod18980', 'safe_basis(2,3,5,7,11,13)', 'mod30030', 'lunar_series',
       'status', 'source', 'source_url', 'scholarly_reading_context_only']
for name, table in (('monument_values.csv', recs), ('codex_values.csv', codex)):
    with open(os.path.join(OUT, 'data', name), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(hdr)
        for rid, r in table.items():
            n = r['n']; cr = r['cr']
            crs = f'{cr[0]} {cr[1]} {cr[2]} {cr[3]}' if cr else ''
            la = lane_check(n, cr) if cr else ''
            ke = kelim_cr(cr)[1] if cr else ''
            w.writerow([rid, r['site'], r['monument'], r['block'], r['digits'], r['frame'], n, crs, fmt_state(n),
                        '' if not cr else ','.join('1' if x else '0' for x in la), '' if ke is None else ke,
                        n % 9 or 9, (n + 3) % 819, n % 5, n % 9, n % 13, n % 20, n % 37, n % 73, n % 260, n % 365, n % 819,
                        n % 18980, '(' + ','.join(str(n % p) for p in (2, 3, 5, 7, 11, 13)) + ')', n % 30030,
                        ' '.join(f'{k}={v}' for k, v in r['extra'].items()), r['status'], SOURCES[r['src']][1],
                        SOURCES[r['src']][0], r['scholarly']])
    print(f'\nwrote data/{name}')
with open(os.path.join(OUT, 'data', 'integers_and_periods.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id_or_label', 'integer', 'factorisation', 'v5', 'mod13', 'mod20', 'mod260', 'mod365', 'mod819',
                                   'mod9', 'mod37', 'mod73', 'capacity_A_over_gcd(30030,A)', 'source', 'source_url', 'note'])
    for (rid, site, lab, v, src, note) in INTEGERS:
        w.writerow([rid, v, factor(v), v5(v), v % 13, v % 20, v % 260, v % 365, v % 819, v % 9, v % 37, v % 73,
                    v // gcd(30030, v), SOURCES[src][1], SOURCES[src][0], f'{site}: {lab}; {note}'])
    for (v, lab, src) in PERIODS:
        w.writerow([lab, v, factor(v), v5(v), v % 13, v % 20, v % 260, v % 365, v % 819, v % 9, v % 37, v % 73,
                    v // gcd(30030, v), SOURCES[src][1], SOURCES[src][0], ''])
print('wrote data/integers_and_periods.csv')
print('\nintegers given in days by the sources:')
for (rid, site, lab, v, src, note) in INTEGERS:
    print(f'  {rid:16s} {v:>14,} = {factor(v):30s} v5 = {v5(v)}  mod 819 = {v % 819:>3}  mod 18980 = {v % 18980:>5}  mod 260 = {v % 260:>3}')
g = recs['TIK_10_g2']['n']  # Grofe's DN is a span; check it against Thompson's reading
print(f'  Tikal 10 DN as carved with k\'in 0 = {value(digits_of("1.11.19.9.3.11.2.0")):,} (Grofe gives 1,841,641,600);'
      f' Thompson\'s reading 1.12.19.9.3.11.2.13 = {value(digits_of("1.12.19.9.3.11.2.13")):,}')

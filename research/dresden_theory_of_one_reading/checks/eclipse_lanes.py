"""Theory of the One lane checks on his eclipse-station transcription (stations.csv, half-cycle zip).
Integers only. Usage: python3 -I eclipse_lanes.py <stations.csv>
Checks, station to station, using only what the codex writes:
  coefficient lane: c[i] == c[i-1] + step[i] (mod 13)   (T08, T25)
  sign lane:        s[i] == s[i-1] + step[i] (mod 20)   (T08, T25)
step = transcribed lower step (the codex's own written interval); also run with corrected advance.
Then step arithmetic: units mod 13 and 20 (T21), totals mod 23 and 260 (T20)."""
import csv, sys
from math import gcd
SIGNS = ['Imix','Ik','Akbal','Kan','Chicchan','Cimi','Manik','Lamat','Muluc','Oc','Chuen','Eb','Ben','Ix','Men','Cib','Caban','Etznab','Cauac','Ahau']
ALIAS = {'Enzab': 'Etznab', 'Eznab': 'Etznab'}
def rank(name):
    n = name.strip('()?')
    n = ALIAS.get(n, n)
    return SIGNS.index(n) + 1 if n in SIGNS else None   # Imix = 1 ... Ahau = 20
def coef(v):
    v = v.strip('()')
    return int(v) if v.isdigit() else None
rows = list(csv.DictReader(open(sys.argv[1])))
for label, key in (('written lower step', 'transcribed_lower_step'), ('corrected advance', 'corrected_advance')):
    cok = cbad = sok = sbad = 0; cmiss = []; smiss = []
    for prev, cur in zip(rows, rows[1:]):
        step = int(cur[key]) if cur[key].lstrip('-').isdigit() else None
        if step is None: continue
        c0, c1 = coef(prev['transcribed_coefficient']), coef(cur['transcribed_coefficient'])
        s0, s1 = rank(prev['transcribed_day']), rank(cur['transcribed_day'])
        if c0 is not None and c1 is not None:
            if (c0 + step - c1) % 13 == 0: cok += 1
            else: cbad += 1; cmiss.append((cur['station'], c0, step, c1, (c1 - c0 - step) % 13))
        if s0 is not None and s1 is not None:
            if (s0 + step - s1) % 20 == 0: sok += 1
            else: sbad += 1; smiss.append((cur['station'], prev['transcribed_day'], step, cur['transcribed_day'], (s1 - s0 - step) % 20))
    print(f'[{label}] coefficient lane: {cok} agree, {cbad} differ  {cmiss}')
    print(f'[{label}] sign lane:        {sok} agree, {sbad} differ  {smiss}')
steps = {}
for r in rows:
    s = int(r['corrected_advance']); steps[s] = steps.get(s, 0) + 1
print('corrected advances:', steps)
for s in sorted(steps):
    print(f'  step {s}: mod13={s%13} mod20={s%20} gcd(.,260)={gcd(s,260)} orbit period on 260 = {260//gcd(s,260)}')
for total in (11958, 11959, 11960):
    print(f'  total {total}: mod260={total%260} mod23={total%23} mod365={total%365} mod584={total%584} mod11={total%11}')

# --- K-Elimination on the codex's own two date lanes (Theory of the One Thm 3 / IntegerSpecialization.query)
# shell M = 20 (day-sign lane), anchor A = 13 (coefficient lane); public inverse u = 20^-1 mod 13 = 2.
# For each station, the displacement d between (previous date + written step) and the written date has
# readings r = d mod 20 (sign lane) and s = d mod 13 (coefficient lane); K = (s - r) * u mod 13; d = r + 20 K.
print('\nK-Elimination of each written-step disagreement (M=20 sign lane, A=13 coefficient lane, u=2):')
U = 2
assert (U * 20) % 13 == 1
for prev, cur in zip(rows, rows[1:]):
    st = cur['transcribed_lower_step']
    if not st.lstrip('-').isdigit(): continue
    step = int(st)
    c0, c1 = coef(prev['transcribed_coefficient']), coef(cur['transcribed_coefficient'])
    s0, s1 = rank(prev['transcribed_day']), rank(cur['transcribed_day'])
    if None in (c0, c1, s0, s1): continue
    r = (s1 - s0 - step) % 20
    s = (c1 - c0 - step) % 13
    if r == 0 and s == 0: continue
    K = ((s - r) * U) % 13
    d = r + 20 * K          # displacement class mod 260, read without forming the dates as day counts
    signed = d - 260 if d > 130 else d
    print(f"  station {cur['station']:>2} ({cur['leaf']} col {cur['column_0based']}): written step {step}, lane residues (sign {r}, coef {s}) -> displacement {d} mod 260 = {signed:+d}; step read by the dates = {step + signed}; corrected_advance in his table = {cur['corrected_advance']}")

# Steps as read by the dates (written step + K-Elimination displacement), a half turn counted as a displaced state
steps = []
for i, cur in enumerate(rows):
    st = int(cur['transcribed_lower_step']) if cur['transcribed_lower_step'].lstrip('-').isdigit() else None
    if i == 0: steps.append(st); continue
    prev = rows[i - 1]
    c0, c1 = coef(prev['transcribed_coefficient']), coef(cur['transcribed_coefficient'])
    s0, s1 = rank(prev['transcribed_day']), rank(cur['transcribed_day'])
    if None in (c0, c1, s0, s1): steps.append(st); continue
    r = (s1 - s0 - st) % 20; s = (c1 - c0 - st) % 13
    d = r + 20 * (((s - r) * U) % 13)
    signed = d - 260 if d > 130 else d
    steps.append(st if signed in (130, -130) else st + signed)
from collections import Counter
cnt = Counter(steps)
print('\nsteps read by written steps + dates (half turns as displaced states):', dict(cnt), 'total', sum(steps))
print('canonical 52x177 + 9x148 + 8x178 =', 52*177 + 9*148 + 8*178)

# Page-by-page map: which content keeps its own tone, which reads as black, which reads as ground, under each light.
# Each page's own class colors (per_page_color_registers.csv) are fitted to spectra the same way as the key classes.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from spectral_core import *
from common_lanes import fkey
OUT = '/mnt/project-files/dresden_color_lanes/'
lf2 = limb_factor(Fr(1, 2)); lf10 = limb_factor(Fr(1, 10))
lev = json.load(open(OUT + 'data/eclipse_classes.json'))['levels']
LEVELS = [
 ('daylight', D65), ('last_sliver_mu_1_10', {w: D65[w] * lf10[w] for w in WL}),
 ('totality_zenith_11100K', daylight(11100)), ('totality_horizon_glow', reddened(4)),
 ('full_moon_bright', D65), ('full_moon_dim', D65), ('lunar_eclipse_total', reddened(8)),
]
M = {k: Fr(lev[k]['mes2_m_x10000'], 10000) for k, _ in LEVELS}
LEVELS.append(('scotopic_neutral', D65)); M['scotopic_neutral'] = Fr(0)
VMS = {k: vmix(M[k]) for k in M}
CL = [('maroon', 'hematite'), ('orange', 'hematite'), ('offkey_red_family', 'hematite'), ('turquoise_light', 'maya'),
      ('turquoise_dark', 'maya'), ('black_fill', 'neutral'), ('black_line', 'neutral')]
rows = []
summary = {}
pages = list(csv.DictReader(open('/mnt/project-files/dresden_color_registers/per_page_color_registers.csv')))
for r in pages:
    p = int(r['pdf_page'])
    def rgb(k):
        return [int(v) for v in r[k + '_mean_rgb'].split()]
    present = {}
    for n, fam in CL:
        pmv = int(r[n + '_pm'])
        if pmv >= 3 and sum(rgb(n)) > 0:
            present[n] = (pmv, fit(rgb(n), fam))
    gfit = fit(rgb('white_pale'), 'neutral')
    if 'black_fill' not in present or 'black_line' not in present:
        bf = fit((55, 54, 56), 'neutral'); bl = fit((88, 84, 83), 'neutral')
        present.setdefault('black_fill', (0, bf)); present.setdefault('black_line', (0, bl))
    for key, S in LEVELS:
        Vm = VMS[key]
        Lg = lum(S, gfit['rho'], Vm)
        L = {n: lum(S, f['rho'], Vm) for n, (pmv, f) in present.items()}
        gap = L['black_line'] - L['black_fill']
        if gap <= 0: gap = Fr(1, 1000) * Lg
        rec = {'pdf_page': p, 'f_key': fkey(p), 'light': key, 'm_x10000': int(M[key] * 10000)}
        share = {'black': 0, 'own_tone': 0, 'ground': 0}
        for n, (pmv, f) in present.items():
            rec[n + '_pm_of_ground'] = int(L[n] * 1000 / Lg)
            if n in ('black_fill', 'black_line'):
                cat = 'black'
            else:
                cat = 'black' if L[n] <= L['black_line'] + gap else ('ground' if L[n] >= Lg - gap else 'own_tone')
                rec[n + '_reads_as'] = cat
            share[cat] += pmv
        tot = sum(share.values())
        for c in share: rec['pigment_reading_as_%s_pm' % c] = share[c] * 1000 // tot if tot else 0
        rows.append(rec)
    print(p, fkey(p), {k: [x for x in rows[-len(LEVELS):] if x['light'] == k][0].get('orange_reads_as') for k, _ in LEVELS})
keys = []
for r in rows:
    for k in r:
        if k not in keys: keys.append(k)
w = csv.DictWriter(open(OUT + 'eclipse_light_by_page.csv', 'w', newline=''), fieldnames=keys); w.writeheader(); w.writerows(rows)

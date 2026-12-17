# Part 2: how each measured pigment class reads under daylight, the crescent, totality, moonlight and a total
# lunar eclipse. Exact rationals; outputs in integers (per mille) only.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from spectral_core import *
OUT = '/mnt/project-files/dresden_color_lanes/'

CLASSES = [  # name, measured RGB (flood key on WDL p78 unless noted), spectral family
 ('ground_white', (209, 199, 187), 'neutral'),
 ('bright_white_F47', (223, 214, 200), 'neutral'),
 ('gray_fiber', (137, 135, 128), 'neutral'),
 ('black_fill', (55, 54, 56), 'neutral'),
 ('black_line', (88, 84, 83), 'neutral'),
 ('maroon', (106, 65, 64), 'hematite'),
 ('red_ink', (145, 111, 95), 'hematite'),
 ('red_card_F47', (162, 111, 98), 'hematite'),
 ('light_red', (180, 140, 125), 'hematite'),
 ('turquoise_light', (113, 149, 159), 'maya'),
 ('turquoise_dark', (76, 104, 116), 'maya'),
 ('blue_card_F47', (65, 91, 105), 'maya'),
]
fits = {}
for name, rgb, fam in CLASSES:
    f = fit(rgb, fam)
    back = spd_to_lin_rgb(f['rho'])
    fits[name] = f
    rmin = min(f['rho'].values()); rmax = max(f['rho'].values())
    print('%-17s %-8s param %-10s fit lin-RGB x1000 %s vs measured %s  rho range x1000 [%d, %d]' % (
        name, f['family'], f['param'], [int(v * 1000) for v in back], [int(v * 1000) for v in lin_rgb(rgb)], int(rmin * 1000), int(rmax * 1000)))

# illuminants: (key, SPD, photopic illuminance in lux as a Fraction, note)
LEVELS = [
 ('daylight', D65, Fr(32000), 'D65; direct sun 32,000-100,000 lux'),
 ('crescent_99pct_mu_1_2', {w: D65[w] * limb_factor(Fr(1, 2))[w] for w in WL}, Fr(1000), 'limb light at mu = 1/2; 1,000 lux at 99% (AAS)'),
 ('last_sliver_mu_1_10', {w: D65[w] * limb_factor(Fr(1, 10))[w] for w in WL}, Fr(10), 'limb light at mu = 1/10; two orders below 1,000 lux'),
 ('totality_zenith_11100K', daylight(11100), Fr(5), 'zenith sky 11,100 K (Dandekar 1968), about 5 lux (AAS)'),
 ('totality_horizon_glow', reddened(4), Fr(5), 'modeled stand-in: D65 x (lambda/560)^4, horizon reddened (Shaw 1975, Gedzelman 1975)'),
 ('full_moon_bright', D65, Fr(3, 10), 'full moon 0.3 lux; moonlight modeled with the D65 shape'),
 ('full_moon_dim', D65, Fr(5, 100), 'full moon 0.05 lux'),
 ('lunar_eclipse_total', reddened(8), Fr(3, 10) / 20000, 'modeled stand-in: D65 x (lambda/560)^8; moon dimmed 10.75 mag (factor ~20,000)'),
]
flat = {w: Fr(1) for w in WL}
g = fits['ground_white']['rho']
results = {}
rows = []
for key, S, E, note in LEVELS:
    rho_p = lum(S, g, V) / lum(S, flat, V)
    Lp = E * rho_p / PI_HI
    SP = 1700 * lum(S, g, VS) / (683 * lum(S, g, V))
    Ls = Lp * SP
    m = mes2_m(Lp, Ls)
    Vm = vmix(m)
    L = {n: lum(S, fits[n]['rho'], Vm) for n, _, _ in CLASSES}
    Lg = L['ground_white']; gap = L['black_line'] - L['black_fill']
    rec = {'illuminant': key, 'note': note, 'illuminance_lux_x1000': int(E * 1000), 'ground_photopic_cd_m2_x1000': int(Lp * 1000),
           'ground_scotopic_cd_m2_x1000': int(Ls * 1000), 'S_over_P_x1000': int(SP * 1000), 'mes2_m_x10000': int(m * 10000)}
    for n in L:
        rec['lum_' + n + '_pm_of_ground'] = int(L[n] * 1000 / Lg)
    def reads_black(n):
        return L[n] <= L['black_line'] + gap
    def reads_ground(n):
        return L[n] >= Lg - gap
    rec['black_gap_pm_of_ground'] = int(gap * 1000 / Lg)
    for n in ('maroon', 'red_ink', 'red_card_F47', 'light_red', 'turquoise_light', 'turquoise_dark', 'blue_card_F47', 'gray_fiber', 'bright_white_F47'):
        rec['reads_as_' + n] = 'black' if reads_black(n) else ('ground' if reads_ground(n) else 'own_tone')
        rec['gap_' + n + '_to_line_black_in_black_gaps_x100'] = int((L[n] - L['black_line']) * 100 / gap)
    order = sorted(L, key=lambda n: L[n])
    rec['dark_to_light_order'] = ' < '.join(order)
    # Maya blue emission against its own reflected light (turquoise_dark), at 730 nm (Buti 2014 shoulder) and 653 nm (indigo, DMF)
    rho_b = fits['turquoise_dark']['rho']
    refl = lum(S, rho_b, Vm)
    for lem in (730, 655):
        absorbed_ph = sum(S[w] * (1 - rho_b[w]) * w for w in WL if w < lem)
        em = absorbed_ph / lem * Vm[lem]
        rec['emission_%dnm_phi_0p0023_parts_per_million' % lem] = int(Fr(23, 10000) * em / refl * 10 ** 6)
        rec['emission_%dnm_phi_1_bound_parts_per_thousand' % lem] = int(em / refl * 1000)
    results[key] = rec
    rows.append(rec)
    print('\n==', key, '| lux x1000', rec['illuminance_lux_x1000'], '| ground cd/m2 x1000 P', rec['ground_photopic_cd_m2_x1000'], 'S', rec['ground_scotopic_cd_m2_x1000'], '| m x1e4', rec['mes2_m_x10000'])
    print('   luminance per mille of ground:', {n: rec['lum_' + n + '_pm_of_ground'] for n in L})
    print('   reads as:', {n: rec['reads_as_' + n] for n in ('maroon', 'red_ink', 'red_card_F47', 'light_red', 'turquoise_light', 'turquoise_dark', 'blue_card_F47')})
    print('   order:', rec['dark_to_light_order'])
    print('   Maya blue emission / reflected: phi 0.0023 at 730 nm %d ppm, at 655 nm %d ppm; phi 1 bound %d / %d per mille' % (
        rec['emission_730nm_phi_0p0023_parts_per_million'], rec['emission_655nm_phi_0p0023_parts_per_million'],
        rec['emission_730nm_phi_1_bound_parts_per_thousand'], rec['emission_655nm_phi_1_bound_parts_per_thousand']))

# pure-vision ladder under neutral D65 light: where does red ink cross into the black lane?
ladder = []
for k in range(0, 11):
    m = Fr(k, 10); Vm = vmix(m)
    L = {n: lum(D65, fits[n]['rho'], Vm) for n, _, _ in CLASSES}
    gap = L['black_line'] - L['black_fill']
    ladder.append({'m_x10': k, **{n + '_pm_of_ground': int(L[n] * 1000 / L['ground_white']) for n in L},
                   'red_ink_in_black_gaps_above_line_x100': int((L['red_ink'] - L['black_line']) * 100 / gap),
                   'maroon_in_black_gaps_above_line_x100': int((L['maroon'] - L['black_line']) * 100 / gap)})
# exact crossing: m where red_ink = black_line + gap (linear in m)
def at(m, n): return lum(D65, fits[n]['rho'], vmix(m))
f0 = at(Fr(0), 'red_ink') - 2 * at(Fr(0), 'black_line') + at(Fr(0), 'black_fill')
f1 = at(Fr(1), 'red_ink') - 2 * at(Fr(1), 'black_line') + at(Fr(1), 'black_fill')
cross = f0 / (f0 - f1) if f0 != f1 else None
print('\nred ink joins the black lane (within one black-gap of line black) for m below', cross, '=', int(cross * 10000) if cross is not None else None, '/10000')
spec = {n: {'family': fits[n]['family'], 'param': fits[n]['param'], 'rho_x1000': {w: int(fits[n]['rho'][w] * 1000) for w in WL}} for n in fits}
json.dump({'levels': results, 'ladder_D65': ladder, 'red_ink_crossing_m': [cross.numerator, cross.denominator] if cross is not None else None,
           'class_spectra': spec}, open(OUT + 'data/eclipse_classes.json', 'w'), indent=1)
keys = list(rows[0].keys())
w = csv.DictWriter(open(OUT + 'eclipse_light_by_class.csv', 'w', newline=''), fieldnames=keys); w.writeheader(); w.writerows(rows)
w = csv.DictWriter(open(OUT + 'vision_ladder_D65.csv', 'w', newline=''), fieldnames=list(ladder[0].keys())); w.writeheader(); w.writerows(ladder)

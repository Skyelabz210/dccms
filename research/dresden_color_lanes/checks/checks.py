# Exact checks behind the report's numbers. Each line prints PASS or FAIL.
import sys, json, csv
sys.path.insert(0, '/mnt/project-files/dresden_color_lanes/scripts')
from spectral_core import *
from common_lanes import *
ok = 0; bad = 0
def check(name, cond):
    global ok, bad
    print(('PASS ' if cond else 'FAIL ') + name)
    if cond: ok += 1
    else: bad += 1
red = json.load(open(OUT + 'data/red_lane.json'))
r13 = [r for r in red['red_state_black_step'] if r['modulus'] == 13][0]
check('red-black-red triples close mod 13 in 93 of 152 (Tests A-I figure reproduced)', r13['closures'] == 93 and r13['triples'] == 152)
check('no step shuffle out of 10,000 reaches 93 at mod 13 (shuffle max 27)', r13['shuffles_at_or_above'] == 0 and r13['shuffle_max'] == 27)
best = max(red['red_state_black_step'], key=lambda r: r['excess_over_shuffle_x1000'])
check('mod 13 has the largest excess over the shuffle baseline of moduli 2-30', best['modulus'] == 13)
sw = [r for r in red['black_state_red_step'] if r['modulus'] == 13][0]
check('swapped roles (black state, red step) at mod 13: 18 of 158, inside the shuffle range', sw['closures'] == 18 and sw['shuffles_at_or_above'] > 500)
bl = json.load(open(OUT + 'data/black_lane_within_page.json'))
check('within the same page, chain-step blacks match other blacks (dots only: mean gap 0)', bl['dots_only']['mean_step_minus_other_coreY_x100'] == 0)
check('sRGB decode: code 255 -> 1, code 0 -> 0', LUT[255] == SCALE and LUT[0] == 0)
check('integer 5th root: iroot(3^5, 5) == 3, iroot(3^5 - 1, 5) == 2, iroot(3^5*7, 5) == 4', iroot(3 ** 5, 5) == 3 and iroot(3 ** 5 - 1, 5) == 2 and iroot(3 ** 5 * 7, 5) == 4)
check('sRGB decode: code 128 -> 215860 millionths (0.2158605 in the standard curve)', LUT[128] == 215860)
check('V(555) = 1 and V\'(507) = 1 in the CIE tables', V[555] == 1 and VS[507] == 1)
d = daylight(6504)
check('CIE daylight formula at 6504 K reproduces D65 to 1/1000 at 400, 560, 700 nm', all(abs(d[w] - D65[w]) * 1000 <= D65[w] for w in (400, 560, 700)))
check('log10 bracket: floor(10^4 log10 2) = 3010', log10_floor(2) == 3010)
lf = limb_factor(Fr(1, 10))
check('limb light at mu = 1/10 is redder: factor at 700 nm > 560 nm > 400 nm', lf[700] > lf[560] > lf[400])
ec = json.load(open(OUT + 'data/eclipse_classes.json'))
lv = ec['levels']
check('daylight is photopic (m = 1) and the total lunar eclipse scotopic (m = 0)', lv['daylight']['mes2_m_x10000'] == 10000 and lv['lunar_eclipse_total']['mes2_m_x10000'] == 0)
check('totality (5 lux, 11,100 K sky) is mesopic: 0 < m < 1', 0 < lv['totality_zenith_11100K']['mes2_m_x10000'] < 10000)
check('dark turquoise rises against the ground from daylight to dim moonlight (208 -> 263 per mille)', lv['daylight']['lum_turquoise_dark_pm_of_ground'] == 208 and lv['full_moon_dim']['lum_turquoise_dark_pm_of_ground'] == 263)
check('red ink falls against the ground from daylight to dim moonlight (314 -> 260 per mille)', lv['daylight']['lum_red_ink_pm_of_ground'] == 314 and lv['full_moon_dim']['lum_red_ink_pm_of_ground'] == 260)
check('maroon sits between fill black and line black under every light', all(l['lum_black_fill_pm_of_ground'] < l['lum_maroon_pm_of_ground'] < l['lum_black_line_pm_of_ground'] for l in lv.values()))
check('Maya blue emission at 730 nm with phi 0.0023 is under 20 parts per million of its reflected light in every light', all(l['emission_730nm_phi_0p0023_parts_per_million'] < 20 for l in lv.values()))
check("V(730) = 13/25000 and V'(730) = 1273/500000000 (CIE tables)", V[730] == Fr(13, 25000) and VS[730] == Fr(1273, 500000000))
lad = ec['ladder_D65']
check('F47 card: red and blue grounds 184 per mille apart in daylight, 40 apart in pure rod vision', lad[10]['red_card_F47_pm_of_ground'] - lad[10]['blue_card_F47_pm_of_ground'] == 184 and lad[0]['red_card_F47_pm_of_ground'] - lad[0]['blue_card_F47_pm_of_ground'] == 40)
print('%d PASS, %d FAIL' % (ok, bad))

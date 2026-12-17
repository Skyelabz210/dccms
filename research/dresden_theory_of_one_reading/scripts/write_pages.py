"""Write the per-page reading CSV (78 WDL PDF pages). Page key from dresden_collected_review/RECORD.md sec 2.
Evidence tags: PIXEL (read in this task from the WDL facsimile, 684x1350 per page), HIS (his transcription or Lean file),
CHECK (exact-integer script in checks/), EPIGRAPHIC (standard published value, not re-read here), INVENTORY (blind inventory text),
OPEN (not read in this task). Function ids refer to catalog_and_predictions.csv. Register wording is Claude's."""
import csv, sys
def F(pdf):
    if pdf <= 28: return f'F{pdf}'
    if pdf in (29, 30, 31, 64): return 'no F number (pale leaf)'
    if pdf <= 63: return f'F{pdf-3}'
    return f'F{pdf-4}'
rows = {}
def put(pdfs, **kw):
    for p in pdfs: rows[p] = kw
CHAIN = dict(register='three stacked state-chain registers (inventory: red rules between them)',
             states='head state = red coefficient over a left column of sign values; each later state = red coefficient',
             transitions='black step numbers between states', functions='T01 T08 T11 T16 T17 T25 (by layout)',
             five='bar = 5 inside every digit (dots = residue mod 5, bars = winding of 5)',
             evidence='INVENTORY layout; numbers OPEN in this task', status='same register type as F12-F13 by layout')
put(range(2, 24), **CHAIN)
put(range(32, 46), **dict(CHAIN, register='stacked state-chain registers (inventory: three registers on most; 2 on PDF 32, 4-5 bands on PDF 34)'))
put([1], register='pale leaf face', states='none read', transitions='none read', functions='none observed in this task',
    five='-', evidence='INVENTORY; colour task', status='pale areas described by place only (his rule); see dresden_color_registers')
put([29, 30, 31, 64], register='pale leaf (no Förstemann number); faint traces', states='none read', transitions='none read',
    functions='none observed in this task', five='4 unnumbered leaves = 3 + 1 (positions after F28 and after F60)',
    evidence='RECORD sec 2; colour task', status='his reading: intended pale/streaming effect; colour task measures it')
rows[12] = dict(register='three state-chain registers', states='middle: head red 1 over a column of 5 sign values; lower: head red 13 over a column of 5 cartouches',
    transitions='middle: 13 -> 1, (20-glyph + 6) = 26 -> 1, 13 -> 1 (sum 52 = 260/5). Lower: 26 -> 13, 26 -> 13, 13 -> 13 (sum 65)',
    functions='T01 T08 T16 T17 T18(generalized: 5 carriers on the 52 stride) T25; codex adds: constant coefficient rewritten after each step',
    five='middle stride 52 visits the 5 sign values of one class mod 4; 5 cartouches in each column',
    evidence='PIXEL (3x zoom); the 20-glyph read as 20 because the next red coefficient requires the step to be 0 mod 13', status='OPEN: lower register 5 x 65 = 325; does the 5th cartouche repeat the 1st (a 65 stride moves the sign by 5, so the 5th would)?')
rows[13] = dict(register='three state-chain registers', states='middle head red 6; lower head red 2',
    transitions='middle: 13 -> 6, 9 -> 2, 7 -> 9 (continues off page); lower: 7 -> 9, 3 -> 12 (last coefficient with two faint dots)',
    functions='T01 T08 T11 T25 (coefficient lane c + step mod 13 at every step read)', five='-',
    evidence='PIXEL', status='sign lane OPEN (glyph identification for the Tests A-I pass)')
rows[24] = dict(register='magnitude register (positional numbers, units place a red shell) plus dated cells; left column with a ringed lowest place',
    states='every dated cell in the right-hand table shows the same sign form (one face sign, standardly Ahau) with different red coefficients',
    transitions='multiples of one stride (standardly 2,920; also 37,960); left: 6 | 2 | ring = 6.2.0 = 2,200 counted backward',
    functions='T03 T10 T14 T17 (2,920 = 0 mod 20 keeps the sign lane fixed and the units place 0) T24 (corrections 33,280 = 57x584-8 and 35,620 = 61x584-4 are 0 mod 260)',
    five='2,200 = 2^3 x 5^2 x 11: one of two integers here with 5 more than once (250 is the other) and the only one divisible by 11; every closing span has exactly one 5',
    evidence='PIXEL (ring, faces, shells); EPIGRAPHIC (2,920 multiples, 33,280, 35,620)', status='full transcription OPEN')
for p, pair in zip((25, 26, 27, 28), ('Eb then Ben', 'Caban then Etznab', 'Ik then Akbal', 'Manik then Lamat')):
    rows[p] = dict(register='left carrier stack (about 26 cartouches by eye: two blocks of about 13, two sign forms) beside three registers with figures',
        states=f'block 1 = one sign value repeated, block 2 = the next sign value ({pair} in his transcription); no coefficients written; the coefficient lane is carried by place in the block',
        transitions='page to page: sign +5 (65 and 365 are both 5 mod 20, so the sign lane alone cannot tell them apart); rows carry the coefficient lane by place; page x row is a 4 x 13 grid of 52 cells = the 52 days of one class mod 5 of the 260 = the year starts of a 52-year round (k = page + 4 x K, K-Elimination with u = 10)',
        functions='T18 (proved, DresdenLifts.lean) T17 T01 T07 (the 5 seam: the four carriers are one class mod 5)',
        five='four carriers = 20/5; each block of 13 enumerates the full fiber of one sign value',
        evidence='PIXEL (block change of sign form on PDF 25-28; PDF 26 lower block = 13 cartouches); HIS (four-carriers image; Lean; his photo of this page, 16 Dec)', status='one chain-staff figure carrying a second figure: one of his four lifts = carrier k mod 4 = ' + str((25, 26, 27, 28).index(p)) + '; K-Elimination site K3 (READING sec 12); cartouche counts on the other blocks and the dotted-cartouche dates OPEN (O8, O11)')
rows[46] = dict(register='lower: row of states (red coefficient + sign) with black steps under each; upper: sign grid',
    states='red coefficients ..., 12, 7, 2, 10, 5, 13', transitions='black 8 under each state: coefficient +8 mod 13 at each step',
    functions='T08 T25; cross-page T17 (same coefficient sequence on F43 and F44: offset 0 mod 13, standardly 78)',
    five='8 visits 5 sign values (one class mod 4)', evidence='PIXEL', status='sign lane OPEN')
rows[47] = dict(register='as F43', states='red coefficients 4, 12, 7, 2, 10, 5, (13)', transitions='black 8 under each: +8 mod 13 each step; 6th sign form matches the 1st and 7th matches the 2nd (period 5)',
    functions='T08 T25 T17 (cross-page)', five='sign period 5 under the 8 step, seen in the drawing', evidence='PIXEL', status='glyph identity of the repeats by eye only')
rows[48] = dict(CHAIN, register='as F43-F44 (not read)', evidence='INVENTORY', status='OPEN')
for p in range(49, 54):
    rows[p] = dict(register='13 x 4 state grid (red coefficient + sign) at upper left; magnitude register of running totals at lower left; three framed pictures at right',
        states='four columns per page; on PDF 51 each column repeats one sign form down 13 rows', transitions='within a row: steps 236, 90, 250, 8; between rows: 2,920 (sign lane unchanged)',
        functions='T04 (576 -> 584 = 8 x 72 -> 8 x 73) T05 T06 T13 T17 T19 T23', five='5 pages = 5 cycles of 584 in 2,920; 584 visits the 5 sign values of one class mod 4',
        evidence='PIXEL totals on PDF 50 (820, 910, 1160, 1168) and PDF 51 (1404, 1494, 1744, 1752)', status='')
for p, cols3 in zip(range(49, 54), ('cream / cream (red 204 per mille) / cream (red 140 per mille)', 'red / cream / blue', 'blue / cream / red', 'cream / red / blue', 'blue / cream / cream')):
    rows[p]['status'] = f'picture grounds top / middle / bottom: {cols3} (checks/venus_register_colours.out.txt); K-Elimination sites K1, K5 (and K4 standardly)'
rows[50]['status'] += '; his IMG_1971 = this page, his "fully completed attribute card": red, cream (his white) and blue each once, as on F48 and F49; pale lines cross the top picture\'s red ground (O9)'
rows[49]['evidence'] = 'PIXEL grid visible, left part pale; totals not read'
rows[52]['evidence'] = rows[53]['evidence'] = 'PIXEL grid; totals not read in this task'
for p in range(54, 62):
    rows[p] = dict(register='station register: running total (magnitude), written step, coefficient over three consecutive signs per station',
        states='coefficient lane and sign lane written for every station', transitions='177 (54 times), 148 (9), 178 (6) in his corrected chronology',
        functions='T03 T07 T08 T12 T16 T20 T21 T26', five='148 visits 5 sign values; 11,960 carries one 5',
        evidence='HIS stations.csv; CHECK eclipse_lanes.py', status='see READING sec 4')
for p in (62, 63) + tuple(range(67, 73)):
    rows[p] = dict(CHAIN, register='not read in this task', states='OPEN', transitions='OPEN', functions='OPEN', five='OPEN', evidence='-', status='OPEN')
for p in (65, 66, 73):
    rows[p] = dict(register='large serpent figure(s) with positional numbers set in or beside the body; turquoise', states='OPEN (numbers not read)',
        transitions='OPEN', functions='T15 predicted (deep stages divisible by working cycles): OPEN', five='OPEN', evidence='his photos IMG_2200 (F61), IMG_2199 (F62); WDL', status='OPEN')
for p in (74, 75, 76, 77):
    rows[p] = dict(register='dense magnitude registers (columns of positional numbers with red shells) and rows of states', states='OPEN',
        transitions='OPEN', functions='T14 (red knotted rings: two on F70 around black 6s; rings on F73) T15 predicted (58,240 and 1,820): OPEN',
        five='OPEN', evidence='PIXEL rings (F70); turquoise dotted streams on F71-F73 (his photos, colour task)', status='OPEN')
rows[78] = dict(register='flood page (his reading: colour key / sampling page)', states='none read', transitions='none read', functions='none observed in this task',
    five='-', evidence='colour task; his IMG_2187', status='colour task')
w = csv.writer(open(sys.argv[1], 'w', newline='', encoding='utf-8'))
cols = ['register', 'states', 'transitions', 'functions', 'five', 'evidence', 'status']
w.writerow(['pdf_page', 'forstemann'] + ['registers (Claude\'s wording)', 'states held', 'transitions', 'Theory of the One functions carried (ids in catalog)', '5 lens', 'evidence', 'status / open'])
for p in range(1, 79):
    r = rows[p]; w.writerow([p, F(p)] + [r.get(c, '') for c in cols])
print('pages written:', len(rows))

import csv, json, sys, os
sp, repo = sys.argv[1], sys.argv[2]
ledger = {int(r['pdf_page']): r for r in csv.DictReader(open(f'{repo}/prior_session/white_field_ledger.csv'))}
reading = {}
rd = csv.reader(open('/home/user/dccms/research/dresden_theory_of_one_reading/per_page_reading.csv', newline=''))
hdr = next(rd)
for row in rd:
    reading[int(row[0])] = dict(zip(hdr, row))
SECTIONS = [  # (id, first pdf, last pdf, name)
    ('S1', 1, 12, 'front almanacs A'), ('S2', 13, 23, 'front almanacs B'), ('S3', 24, 35, 'F24 multiples, carrier pages, pale leaves, almanacs'),
    ('S4', 36, 48, 'middle almanacs and the F43-F45 rows'), ('S5', 49, 63, 'Venus, eclipse, F59-F60'), ('S6', 64, 78, 'pale leaf, serpent / dense-number pages, flood page')]
def f_of(pdf):
    if 1 <= pdf <= 28: return pdf
    if 32 <= pdf <= 63: return pdf - 3
    if 65 <= pdf <= 78: return pdf - 4
    return None
HIS = {25: 'IMG_1957, IMG_1953', 26: 'IMG_1956, IMG_1953', 27: 'IMG_1955, IMG_1953', 28: 'IMG_1954', 50: 'IMG_1971 (the attribute card)', 65: 'IMG_2200', 66: 'IMG_2199', 78: 'IMG_2187'}
OPEN = {12: 'O1 O4', 13: 'O4', 24: 'F24 long numbers, ring', 25: 'O3 O8', 26: 'O3 O8', 27: 'O3 O8', 28: 'O3 O8', 46: 'O9 O10', 47: 'O9 O10', 48: 'O10', 49: 'O10', 50: 'O10', 43: 'O4', 44: 'O4',
        54: 'O2 stations', 55: 'O2 stations', 56: 'O2 stations', 57: 'O2 stations', 58: 'O2 stations', 59: 'O2 stations', 60: 'O2 stations', 61: 'O2 stations',
        65: 'O5', 66: 'O5', 73: 'O5', 74: 'O5 rings', 75: 'O5', 76: 'O5', 77: 'O5'}
pages = []
for pdf in range(1, 79):
    sec = next(s for s in SECTIONS if s[1] <= pdf <= s[2])
    f = f_of(pdf)
    L = ledger[pdf]
    cx = int(L['white_cx'])
    pages.append(dict(
        pdf=pdf, f_number=f, label=(f'F{f}' if f else f'pale-pdf{pdf}'), section=sec[0],
        slub_sheet=pdf, wdl_path=f'{sp}/shared/wdl_raw/wdl_pdf{pdf:02d}.jpg', slub_path=f'{sp}/src/slub/slub_{pdf:08d}.jpg',
        fors_path=(f'{sp}/shared/fors_raw/fors_F{f:02d}.jpg' if f else None),
        registers_prior_reading=reading[pdf]['registers (Claude\'s wording)'], status_prior_reading=reading[pdf]['status / open'],
        ledger=dict(white_per_mille=int(L['white_per_mille']), red_per_mille=int(L['red_per_mille']), blue_per_mille=int(L['blue_per_mille']), ink_per_mille=int(L['ink_per_mille']),
                    grey_per_mille=int(L['grey_per_mille']), beige_per_mille=int(L['beige_per_mille']), white_cx_per_mille=cx, white_cy_per_mille=int(L['white_cy']),
                    side=('L' if cx < 500 else 'R'), video_order=int(L['order']), row_profile=L['row_profile'], col_profile=L['col_profile']),
        his_photos=HIS.get(pdf), open_items=OPEN.get(pdf)))
key = dict(
    notes=['canonical frame = SLUB full-resolution pixel coordinates (3874 x 7649); WDL pixel (x, y) maps to SLUB (x*5.6637, y*5.6659); sheet n = WDL pdf page n for all 78 (verified)',
           'Forstemann plates exist for F1-F74 only (1552 x 3332; F61-F74 slightly smaller); the 4 unnumbered pale leaves (pdf 29, 30, 31, 64) have none',
           'side = L if the white centre is left of the interior midpoint (cx < 500 per mille), else R (as in the prior ledger)'],
    sections=[dict(id=s[0], first_pdf=s[1], last_pdf=s[2], pages=s[2] - s[1] + 1, name=s[3], dir=f'sections/{s[0].lower()}_pdf{s[1]:02d}-{s[2]:02d}') for s in SECTIONS],
    pages=pages)
json.dump(key, open(f'{repo}/page_key.json', 'w'), indent=1)
json.dump(key, open(f'{sp}/shared/page_key.json', 'w'), indent=1)
with open(f'{repo}/page_key.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['pdf', 'label', 'section', 'slub_sheet', 'side', 'white_per_mille', 'registers_prior_reading', 'status_prior_reading', 'his_photos', 'open_items'])
    for p in pages: w.writerow([p['pdf'], p['label'], p['section'], p['slub_sheet'], p['ledger']['side'], p['ledger']['white_per_mille'], p['registers_prior_reading'][:80], p['status_prior_reading'][:80], p['his_photos'] or '', p['open_items'] or ''])
print('sections:', [(s['id'], s['pages']) for s in key['sections']], 'total', sum(s['pages'] for s in key['sections']))

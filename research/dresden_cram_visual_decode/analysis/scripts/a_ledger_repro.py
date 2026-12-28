#!/usr/bin/env python3
"""Part A (gate A): recompute the white-field ledger of the previous session from the 78 WDL page images and
compare every column of every page with R/prior_session/white_field_ledger.csv.

Run:  SP/venv/bin/python -I R/analysis/scripts/a_ledger_repro.py
Writes (all under R/analysis/ledger_repro/): ledger_repro.csv, ledger_compare.txt, input_sha256.txt, ledger_repro.md
MEASURED, integers only.  Not the owner's CRAM path.
"""
import csv
import hashlib
import json
import os
import sys

import numpy as np
from PIL import Image, features

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # -I removes the script directory from sys.path; this directory holds only my scripts
import tone5_v1 as T                # noqa: E402

SPR = '/tmp/claude-0/s/781055622031/scratchpad'
R = '/home/user/dccms/research/dresden_cram_visual_decode'
OUT = R + '/analysis/ledger_repro'
LEDGER = R + '/prior_session/white_field_ledger.csv'
SOURCE_TXT = R + '/prior_session/dresden_page_images_source.txt'
PAGE_KEY = R + '/page_key.json'
WDL = SPR + '/shared/wdl_raw/wdl_pdf%02d.jpg'

COLS_OUT = ['order', 'pdf_page', 'page', 'ink_per_mille', 'blue_per_mille', 'red_per_mille', 'white_per_mille',
            'grey_per_mille', 'beige_per_mille', 'white_cx', 'white_cy', 'row_profile', 'col_profile',
            'warmth_left', 'warmth_right']
RECOMPUTED = COLS_OUT[3:]            # 12 columns computed from the pixels
CARRIED = COLS_OUT[:3]               # order (from the video, not recomputable here), pdf_page (key), page (label)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def row_from_metrics(m):
    s = m['share']
    wl, wr = T.warmth_halves(m['warm'])
    return {
        'ink_per_mille': s['ink'], 'blue_per_mille': s['blue'], 'red_per_mille': s['red'],
        'white_per_mille': s['white'], 'grey_per_mille': s['grey'], 'beige_per_mille': s['beige'],
        'white_cx': m['cx'], 'white_cy': m['cy'],
        'row_profile': T.row_profile(m['grid']), 'col_profile': T.col_profile(m['grid']),
        'warmth_left': wl, 'warmth_right': wr,
    }


def metrics_cv2(path):
    """same verbatim page_metrics code, but the pixels come from OpenCV's JPEG decoder instead of PIL's"""
    import cv2
    rgb = cv2.imread(path, cv2.IMREAD_COLOR)[..., ::-1].copy()

    class _Img:                     # minimal stand-in so the verbatim function body runs unchanged on these pixels
        def __init__(self, a): self.a = a
        def convert(self, mode): return self
        def __array__(self, dtype=None, copy=None): return self.a if dtype is None else self.a.astype(dtype)
    orig_open = Image.open
    try:
        Image.open = lambda p: _Img(rgb)
        return T.page_metrics(path), rgb
    finally:
        Image.open = orig_open


def main():
    os.makedirs(OUT, exist_ok=True)
    key = json.load(open(PAGE_KEY))
    pages = {p['pdf']: p for p in key['pages']}

    led = {}
    with open(LEDGER, newline='') as fh:
        rd = csv.DictReader(fh)
        assert rd.fieldnames == COLS_OUT, rd.fieldnames
        for row in rd:
            led[int(row['pdf_page'])] = row
    assert sorted(led) == list(range(1, 79))

    lines = []
    P = lambda s='': (print(s), lines.append(s))  # noqa: E731

    # ---------------------------------------------------------------- inputs and their hashes
    sha_lines, sizes = [], {}
    for pdf in range(1, 79):
        p = WDL % pdf
        sha_lines.append('%s  %s' % (sha256_file(p), p))
        sizes[pdf] = Image.open(p).size
    with open(OUT + '/input_sha256.txt', 'w') as fh:
        fh.write('\n'.join(sha_lines) + '\n')
    all_sizes = sorted(set(sizes.values()))

    # six pages hashed by the earlier session
    prior6 = {}
    for ln in open(SOURCE_TXT):
        f = ln.split()
        if len(f) >= 7 and f[0].startswith('dresden_wdl11621_pdf'):
            prior6[int(f[3])] = f[-1]
    sha_by_pdf = {int(l.split()[1].split('wdl_pdf')[1][:2]): l.split()[0] for l in sha_lines}
    six_ok = {pdf: (sha_by_pdf[pdf] == h) for pdf, h in sorted(prior6.items())}

    # ---------------------------------------------------------------- recompute
    rows_new, rows_cv = {}, {}
    cv_pixel_diff = {}
    try:
        import cv2   # noqa: F401
        have_cv = True
    except Exception:
        have_cv = False
    for pdf in range(1, 79):
        m = T.page_metrics(WDL % pdf)
        rows_new[pdf] = row_from_metrics(m)
        # cross-check: the integer warmth halves against numpy's float mean truncated (how a one-line 'int(mean)' would give it)
        wl_f, wr_f = int(m['warm'][:, :T.COLS // 2].mean()), int(m['warm'][:, T.COLS // 2:].mean())
        assert (wl_f, wr_f) == (rows_new[pdf]['warmth_left'], rows_new[pdf]['warmth_right']), pdf
        if have_cv:
            m2, rgb_cv = metrics_cv2(WDL % pdf)
            rows_cv[pdf] = row_from_metrics(m2)
            rgb_pil = np.asarray(Image.open(WDL % pdf).convert('RGB'))
            d = np.abs(rgb_pil.astype(np.int16) - rgb_cv.astype(np.int16))
            cv_pixel_diff[pdf] = (int(np.count_nonzero(d)), int(d.max()))

    # ---------------------------------------------------------------- compare
    def label_of(pdf):
        pg = pages[pdf]
        return 'F%d' % pg['f_number'] if pg['f_number'] else 'no F number (pale leaf)'

    mism = []                                   # (pdf, column, new, old)
    col_match = {c: 0 for c in COLS_OUT}
    page_match = {}
    for pdf in range(1, 79):
        old = led[pdf]
        bad = []
        # carried columns
        if int(old['pdf_page']) != pdf:
            bad.append(('pdf_page', pdf, old['pdf_page']))
        if old['page'] != label_of(pdf):
            bad.append(('page', label_of(pdf), old['page']))
        if int(old['order']) != pages[pdf]['ledger']['video_order']:
            bad.append(('order', pages[pdf]['ledger']['video_order'], old['order']))
        for c in RECOMPUTED:
            new = rows_new[pdf][c]
            o = old[c]
            if str(new) != str(o):
                bad.append((c, new, o))
        page_match[pdf] = not bad
        for c in COLS_OUT:
            if not any(b[0] == c for b in bad):
                col_match[c] += 1
        for b in bad:
            mism.append((pdf,) + b)

    n_ok = sum(page_match.values())
    n_values = len(RECOMPUTED) * 78
    n_values_bad = sum(1 for m_ in mism if m_[1] in RECOMPUTED)

    # ---------------------------------------------------------------- ledger_repro.csv (same columns, same row order as the ledger)
    order_pdf = sorted(range(1, 79), key=lambda p: int(led[p]['order']))
    with open(OUT + '/ledger_repro.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\r\n')      # the earlier ledger uses CRLF (csv module default); same bytes if the values agree
        w.writerow(COLS_OUT)
        for pdf in order_pdf:
            r = rows_new[pdf]
            w.writerow([led[pdf]['order'], pdf, label_of(pdf)] + [r[c] for c in RECOMPUTED])

    # ---------------------------------------------------------------- ledger_compare.txt
    P('LEDGER COMPARE  (MEASURED; integers; TONE5_v1 copied from white_field.py, diff against the source lines empty)')
    P('inputs: 78 WDL page images SPR/shared/wdl_raw/wdl_pdfNN.jpg, sizes found: %s' % ', '.join('%d x %d (%d pages)' % (a, b, sum(1 for v in sizes.values() if v == (a, b))) for a, b in all_sizes))
    P('reference: R/prior_session/white_field_ledger.csv (78 rows, 15 columns)')
    P('decoder: Pillow %s, JPEG library libjpeg-turbo=%s (version tag %s)' % (Image.__version__, features.check_feature('libjpeg_turbo'), features.version('jpg')))
    P('')
    P('RESULT  rows matching in every column: %d of 78' % n_ok)
    P('        recomputed values matching: %d of %d  (12 recomputed columns x 78 pages); values differing: %d' % (n_values - n_values_bad, n_values, n_values_bad))
    P('        carried columns (order, pdf_page, page) consistent with page_key.json: %s' % ('yes, 78 of 78' if all(col_match[c] == 78 for c in CARRIED) else 'NO, see list'))
    P('GATE A: %s' % ('PASS' if n_ok == 78 else 'FAIL'))
    sha_new, sha_old = sha256_file(OUT + '/ledger_repro.csv'), sha256_file(LEDGER)
    P('file level: ledger_repro.csv sha256 %s ; prior white_field_ledger.csv sha256 %s ; byte-identical: %s' % (sha_new, sha_old, 'yes' if sha_new == sha_old else 'no'))
    P('')
    P('per column (pages matching of 78):')
    for c in COLS_OUT:
        tag = 'recomputed' if c in RECOMPUTED else 'carried   '
        P('  %-16s %s %2d / 78' % (c, tag, col_match[c]))
    P('')
    if mism:
        P('first 5 mismatches (page, column, recomputed value, ledger value):')
        for m_ in mism[:5]:
            P('  pdf %d %s : recomputed %r  ledger %r' % m_)
        P('number of columns that differ: %d; largest absolute difference among numeric columns: %s'
          % (len({m_[1] for m_ in mism}), max((abs(int(m_[2]) - int(m_[3])) for m_ in mism if m_[1] not in ('row_profile', 'col_profile', 'page')), default=0)))
    else:
        P('mismatches: none (no page, no column).')
    P('')
    P('definitions that white_field.py does not contain (inferred, see ledger_repro.md section 2):')
    P('  row_profile[r]  = min(9, sum of the 12 cell shares of row r // 1200)')
    P('  col_profile[c]  = min(9, sum of the 24 cell shares of column c // 2400)')
    P('  warmth_left/right = truncation toward zero of (sum of the per-cell warmth over the 24 x 6 cells of that half) / 144')
    P('  the float form int(numpy.mean(...)) gives the same warmth values on all 78 pages (asserted)')
    P('')
    P('six pages hashed by the earlier session (dresden_page_images_source.txt): sha256 of my input files')
    for pdf, ok in six_ok.items():
        P('  pdf %d F%d : %s' % (pdf, pages[pdf]['f_number'], 'identical' if ok else 'DIFFERENT'))
    P('')
    if have_cv:
        import cv2
        n_same = sum(1 for v in cv_pixel_diff.values() if v[0] == 0)
        cv_rows_ok = sum(1 for pdf in range(1, 79) if all(str(rows_cv[pdf][c]) == str(led[pdf][c]) for c in RECOMPUTED))
        P('decoder cross-check (not part of the gate): OpenCV %s decode vs Pillow decode of the same 78 files' % cv2.__version__)
        P('  pages whose decoded pixel arrays are identical: %d of 78; largest pixel difference on any page: %d; pages with any differing pixel: %s'
          % (n_same, max(v[1] for v in cv_pixel_diff.values()), [p for p, v in cv_pixel_diff.items() if v[0]] or 'none'))
        P('  ledger rows matching in all 12 recomputed columns with the OpenCV decode: %d of 78' % cv_rows_ok)
    P('')
    P('per-page status (pdf, label, recomputed columns matching of 12):')
    for pdf in order_pdf:
        nbad = sum(1 for m_ in mism if m_[0] == pdf and m_[1] in RECOMPUTED)
        P('  pdf %2d %-24s %2d / 12 %s' % (pdf, label_of(pdf), 12 - nbad, 'MATCH' if page_match[pdf] else 'MISMATCH'))
    with open(OUT + '/ledger_compare.txt', 'w') as fh:
        fh.write('\n'.join(lines) + '\n')

    # ---------------------------------------------------------------- ledger_repro.md
    gate = 'PASS' if n_ok == 78 else 'FAIL'
    md = []
    A = md.append
    A('# Part A: ledger reproduction (gate A)')
    A('')
    A('MEASURED. Integers only. Script: `R/analysis/scripts/a_ledger_repro.py` (with `tone5_v1.py`). Not the owner\'s CRAM path.')
    A('')
    A('## 1. Result')
    A('')
    A('**Gate A: %s.** %d of 78 ledger rows match in every column.' % (gate, n_ok))
    A('')
    A('- File level: `ledger_repro.csv` is %s `prior_session/white_field_ledger.csv` (sha256 of mine `%s`, of the earlier file `%s`).' % ('byte-identical to', sha256_file(OUT + '/ledger_repro.csv'), sha256_file(LEDGER)) if sha256_file(OUT + '/ledger_repro.csv') == sha256_file(LEDGER) else '- File level: `ledger_repro.csv` is NOT byte-identical to the earlier ledger (see the comparison for the differing values; line endings are the usual cause).')
    A('- 12 columns recomputed from the pixels (6 class shares, white centre cx and cy, row profile, column profile, warmth left and right) x 78 pages = %d values; **%d match exactly, %d differ**.' % (n_values, n_values - n_values_bad, n_values_bad))
    A('- The 3 identity columns (`order`, `pdf_page`, `page`) are carried: `pdf_page` is the key I recompute under, `page` is the label from `page_key.json`, `order` is the order of the owner\'s stitched video (not recomputable without the video; compared with `page_key.json` ledger.video_order, which was copied from the same ledger, so this is a consistency check, not an independent one).')
    if mism:
        A('- First mismatches: ' + '; '.join('pdf %d %s recomputed %r ledger %r' % m_ for m_ in mism[:5]) + '.')
        A('- Columns that differ: %d. Cause: see section 3.' % len({m_[1] for m_ in mism}))
    else:
        A('- No mismatch in any page or column. The JPEG decoder (Pillow %s, libjpeg-turbo) gives exactly the pixels the earlier session\'s decoder gave, at least to the resolution of these statistics.' % Image.__version__)
    A('')
    if n_ok == 78:
        A('**What the pass verifies, stated plainly:** the 78 page images on disk are content-identical to the ones the earlier session measured. The earlier session hashed only six of them (pdf 24, 49, 50, 51, 52, 53); those six are also byte-identical here (sha256 equal, section 4). For the other 72 pages this is a content check by 936 recomputed statistics (class shares in per mille, white centroid, 24 row bands, 12 column bands, warmth halves) rather than a byte hash, because no earlier hashes of those 72 exist. A different image giving all 12 statistics identical on a page is not impossible in principle but would be a coincidence on every one of 78 pages.')
    A('')
    A('Scope limit: three of the twelve statistic groups (row profile, column profile, warmth halves) are computed by code that is not in `white_field.py`; I inferred their definitions (section 2) and they reproduce all 78 rows exactly. That shows the inferred definitions equal the earlier ones on these images; it is not independent of the inference.')
    A('')
    A('## 2. Setup')
    A('')
    A('- Inputs: `SPR/shared/wdl_raw/wdl_pdf01.jpg` .. `wdl_pdf78.jpg` (SPR = `/tmp/claude-0/s/781055622031/scratchpad`). Note: the brief defines SP as `.../work/t2/` but the shared inputs sit under the scratchpad root, so inputs are read from SPR and my intermediates go to `.../work/t2/`. Sizes: %s.' % ', '.join('%d x %d (%d pages)' % (a, b, sum(1 for v in sizes.values() if v == (a, b))) for a, b in all_sizes))
    A('- Transform: TONE5_v1 copied verbatim from `harness_x/white_field.py` (sha256 of that file `5d4826549b444c91437c9a30a3dfdb5f06ec114337038e373336050de1abaffa`; lines 24-26, 43-53 and 56-78 copied; `diff` of my block against those source lines is empty). The harness file was read, not run. Same classes, same ROI (x 12 to 88 per cent, y 6 to 94 per cent), same 24 x 12 grid, integer arithmetic.')
    A('- Pixel decoder: Pillow %s `Image.open(path).convert(\'RGB\')` (libjpeg-turbo), the same call as the source.' % Image.__version__)
    A('- Columns that `white_field.py` does not compute. The ledger has `row_profile`, `col_profile`, `warmth_left`, `warmth_right`; the source file returns the 24 x 12 `grid` and `warm` arrays but has no code that writes the ledger. I coded 8 (row profile), 7 (column profile) and 8 (warmth) candidate definitions in a scratch script (cell-mean vs band pixel count, floor vs round, cell maximum, grid halves vs pixel halves, mean vs median, outer thirds; some candidates are mathematically equivalent to each other) and tested them against the ledger; exactly one definition of each column reproduces all 78 pages:')
    A('  - `row_profile[r]` = `min(9, (sum of the 12 cell shares of row r) // 1200)` (digit = mean cell share in hundreds of per mille, floor; the cap never acts).')
    A('  - `col_profile[c]` = `min(9, (sum of the 24 cell shares of column c) // 2400)`.')
    A('  - `warmth_left` / `warmth_right` = mean of the per-cell warmth `warm[r][c]` over the 24 x 6 cells of the left / right half of the 12 grid columns, truncated toward zero (integer: `sum // 144`; numpy `int(mean)` gives the same on all 78 pages, asserted in the script).')
    A('  The band-count variant of the profiles (white pixels of the band over the band area) matches 74 of 78 pages, so the profiles are the mean of the grid cells, not a recount of pixels.')
    A('- Comparison: string equality of every recomputed column with `R/prior_session/white_field_ledger.csv`, page by page (key `pdf_page`).')
    A('')
    A('## 3. Decoder sensitivity')
    A('')
    if have_cv:
        import cv2
        n_same = sum(1 for v in cv_pixel_diff.values() if v[0] == 0)
        cv_rows_ok = sum(1 for pdf in range(1, 79) if all(str(rows_cv[pdf][c]) == str(led[pdf][c]) for c in RECOMPUTED))
        A('A second decoder was run as a cross-check only (not the gate): OpenCV %s on the same 78 files, same verbatim transform on its pixels. Pixel arrays identical to Pillow\'s on %d of 78 pages (largest single-pixel difference on any page: %d). Ledger rows matching in all 12 recomputed columns with the OpenCV decode: %d of 78.' % (cv2.__version__, n_same, max(v[1] for v in cv_pixel_diff.values()), cv_rows_ok))
    if not mism:
        A('')
        A('Because the gate passed there is no decoder-induced difference to describe for the Pillow decode.')
    A('')
    A('## 4. Input hashes')
    A('')
    A('The sha256 of every input page image is in `R/analysis/ledger_repro/input_sha256.txt` (78 lines, `sha256sum -c` format, absolute paths); sha256 of that list itself: `%s`.' % hashlib.sha256(('\n'.join(sha_lines) + '\n').encode()).hexdigest())
    A('')
    A('The six pages the earlier session hashed (`prior_session/dresden_page_images_source.txt`):')
    A('')
    A('| pdf | page | sha256 of the file used here | equals the earlier hash |')
    A('|---|---|---|---|')
    for pdf, ok in six_ok.items():
        A('| %d | F%d | `%s` | %s |' % (pdf, pages[pdf]['f_number'], sha_by_pdf[pdf], 'yes' if ok else '**NO**'))
    A('')
    A('Full list (pdf, sha256):')
    A('')
    A('```')
    for pdf in range(1, 79):
        A('%2d  %s' % (pdf, sha_by_pdf[pdf]))
    A('```')
    A('')
    A('## 5. Exact printed output (also `ledger_compare.txt`)')
    A('')
    A('Command: `/tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I /home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts/a_ledger_repro.py`')
    A('')
    A('```')
    md.extend(lines)
    A('```')
    A('')
    with open(OUT + '/ledger_repro.md', 'w') as fh:
        fh.write('\n'.join(md) + '\n')
    return 0 if n_ok == 78 else 1


if __name__ == '__main__':
    sys.exit(main())

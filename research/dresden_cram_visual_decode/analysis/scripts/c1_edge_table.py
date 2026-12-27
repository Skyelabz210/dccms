"""Part C1: edge-loss table from the SLUB photographs only.  T2 measurement script.

Run:  SP/venv/bin/python -I c1_edge_table.py        (imports edge_lib and slub_cache from this directory)

Reads   R/page_key.json, SPR/src/slub/slub_000000NN.jpg (through slub_cache.load4)
Writes  R/analysis/edge_loss/edge_loss_table.csv, edge_loss_overview.jpg, READY_edge_photo.json, flagged_edge_regions.json,
        edge_loss_summary.txt ; per-page label masks (PNG) under SP/masks/ (not in the repository)
Every reported figure is an integer or a per-mille integer (MEASURED).
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cv2
import numpy as np
from PIL import Image, ImageDraw

import edge_lib as E
import slub_cache as SC

R = '/home/user/dccms/research/dresden_cram_visual_decode'
OUT = R + '/analysis/edge_loss'
MASKS = SC.SP + '/masks'
os.makedirs(OUT, exist_ok=True)
os.makedirs(MASKS, exist_ok=True)

# strokes_cut rule (flagged edges only): painted pixels among the leaf pixels within 6 coarse px (24 SLUB px) of the missing region
PAINT_YES = 150      # per mille of those pixels: >= -> yes
PAINT_NO = 50        # per mille: < -> no ; between -> unclear
NEAR = 6


# Visual verdicts on strokes_cut, one per flagged edge, from the crop sheets of the largest missing region of each flagged edge
# (1/4-scale crops with the region outlined, viewed by the analyst; yes = a painted frame line or glyph stroke visibly runs into
# and stops at the boundary of the missing region, no = the boundary runs through unpainted paper / fibre / pale leaf only,
# unclear = cannot tell at this scale).  Keys are (pdf, edge).
VISUAL = {
    (1, 'T'): 'no', (48, 'T'): 'unclear', (48, 'R'): 'unclear', (64, 'T'): 'no', (1, 'L'): 'no', (63, 'L'): 'no',
    (9, 'R'): 'yes', (31, 'T'): 'no', (13, 'B'): 'yes', (66, 'T'): 'no', (49, 'T'): 'no', (62, 'T'): 'no',
    (78, 'T'): 'no', (1, 'B'): 'no', (18, 'T'): 'no', (47, 'L'): 'unclear', (65, 'T'): 'no', (72, 'T'): 'no',
    (20, 'B'): 'no', (25, 'T'): 'no', (34, 'T'): 'no', (51, 'T'): 'no', (3, 'B'): 'unclear', (24, 'T'): 'no',
    (46, 'B'): 'unclear', (48, 'B'): 'unclear', (49, 'L'): 'no', (61, 'T'): 'no', (78, 'R'): 'no', (7, 'T'): 'no',
    (47, 'T'): 'no', (64, 'L'): 'no', (16, 'L'): 'unclear',
}


def paint_mask(a):
    """TONE5_v1-style classes on the unsmoothed 1/4-scale RGB: ink (mx < 80), red (R-B >= 45 and R-G >= 20), blue (B-R >= 10)"""
    f = a.astype(np.int32)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    mx = f.max(axis=2)
    ink = mx < 80
    red = ((r - b) >= 45) & ((r - g) >= 20)
    blue = ((b - r) >= 10) & (mx >= 80)
    return ink | red | blue


def two_pass():
    res = {}
    for pdf in range(1, 79):
        res[pdf] = E.analyse(pdf)
    def mid(r, e):
        a, s = r['lines'][e]
        ym = 0.5 * (r['lines']['T'][0] + r['lines']['B'][0])
        return a + s * ym
    Ls = [mid(r, 'L') for r in res.values() if r['basis']['L'] == 'valley']
    Rs = [mid(r, 'R') for r in res.values() if r['basis']['R'] == 'valley']
    prior = dict(L=(float(np.median(Ls)), 0.0), R=(float(np.median(Rs)), 0.0))
    for pdf, r in list(res.items()):
        if 'closed' in r['basis'].values():
            res[pdf] = E.analyse(pdf, prior=prior)
    return res, prior, len(Ls), len(Rs)


def main():
    pk = json.load(open(R + '/page_key.json'))
    label = {p['pdf']: p['label'] for p in pk['pages']}
    res, prior, nL, nR = two_pass()
    print('valley lines found: left on %d pages, right on %d pages; closed-fold prior (1/4-scale px): left %.1f, right %.1f'
          % (nL, nR, prior['L'][0], prior['R'][0]))
    rows = []
    regions = []
    keep = {}
    for pdf in range(1, 79):
        r0 = E.analyse(pdf, keep=True, prior=prior)
        E_ = r0['E']
        a, miss, leafm, qmask, owner = r0['a'], r0['miss'], r0['leafm'], r0['qmask'], r0['owner']
        # label mask
        lab = np.zeros(miss.shape, np.uint8)
        lab[qmask] = 1
        for k in range(4):
            lab[miss & (owner == k)] = 2 + k
        Image.fromarray(lab).save('%s/p%02d_edge_mask.png' % (MASKS, pdf))
        paint = paint_mask(a)
        row = dict(pdf=pdf, label=label[pdf])
        for name, (x, y) in zip(('TL', 'TR', 'BR', 'BL'), r0['corners']):
            row['rect_%sx' % name] = x
            row['rect_%sy' % name] = y
        row['leaf_area_per_mille_of_rect'] = r0['leaf_per_mille']
        flagged = ''
        for k, e in enumerate(E.EDGES):
            d = E_[e]
            m = miss & (owner == k)
            sc = 'na'
            shares = None
            if d['flag'] == 'yes':
                gq = r0['Q']['g']
                nm_ = max(int(m.sum()), 1)
                bl = 1000 * int((gq[m] < 60).sum()) // nm_          # deep black (mount showing)
                br = 1000 * int((gq[m] >= 150).sum()) // nm_        # bright (mat / backing showing)
                shares = (bl, 1000 - bl - br, br)                  # black, shadow / dark brown, bright
                flagged += e
                near = cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * NEAR + 1, 2 * NEAR + 1))).astype(bool) & leafm
                n = int(near.sum())
                frac = 1000 * int((near & paint).sum()) // max(n, 1)
                sc = 'yes' if frac >= PAINT_YES else ('no' if frac < PAINT_NO else 'unclear')
                ys_, xs_ = np.nonzero(m)
                if len(xs_):
                    regions.append(dict(pdf=pdf, label=label[pdf], edge=e,
                                        bbox_slub=[int(4 * xs_.min()), int(4 * ys_.min()), int(4 * (xs_.max() + 1)), int(4 * (ys_.max() + 1))],
                                        missing_px_quarter_scale=int(m.sum()), missing_area_per_mille=d['missing_per_mille'],
                                        notch_per_mille=d['notch'], displaced_run_per_mille=d['run'],
                                        paint_near_boundary_per_mille=frac, strokes_cut_auto=sc, strokes_cut=VISUAL[(pdf, e)],
                                        missing_black_shadow_bright_per_mille=list(shares),
                                        mask_png='%s/p%02d_edge_mask.png (label %d = missing, owner %s)' % (MASKS, pdf, 2 + k, e)))
            row['%s_missing_area_per_mille' % e] = d['missing_per_mille']
            row['%s_max_notch_per_mille' % e] = d['notch'] if d['flag'] != 'na' else 'NA'
            row['%s_displaced_run_per_mille' % e] = d['run'] if d['flag'] != 'na' else 'NA'
            row['%s_flag' % e] = d['flag']
            row['%s_strokes_cut_auto' % e] = sc
            row['%s_strokes_cut' % e] = VISUAL[(pdf, e)] if d['flag'] == 'yes' else 'na'
            row['%s_black_share_per_mille' % e] = shares[0] if shares else 'NA'
        row['L_basis'] = r0['basis']['L']
        row['R_basis'] = r0['basis']['R']
        row['flagged_edges'] = flagged
        row['any_flag'] = 'yes' if flagged else 'no'
        rows.append(row)
        keep[pdf] = dict(a=a, miss=miss, qmask=qmask, owner=owner, quad=r0['quad'], flagged=flagged)
        print('%3d %-10s %-3s leaf %4d | ' % (pdf, label[pdf], flagged or '-', r0['leaf_per_mille']) +
              ' | '.join('%s %-3s miss %3d notch %4s run %4s sc %-7s auto %-7s' % (e, E_[e]['flag'], E_[e]['missing_per_mille'],
                                                                         row['%s_max_notch_per_mille' % e], row['%s_displaced_run_per_mille' % e], row['%s_strokes_cut' % e], row['%s_strokes_cut_auto' % e]) for e in E.EDGES), flush=True)
    cols = list(rows[0].keys())
    with open(OUT + '/edge_loss_table.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow(r)
    json.dump(regions, open(OUT + '/flagged_edge_regions.json', 'w'), indent=1)
    flagged_pages = [r['pdf'] for r in rows if r['any_flag'] == 'yes']
    # overview at 1/12 scale
    ncol = 7
    tiles = []
    for pdf in flagged_pages:
        k = keep[pdf]
        a = k['a']
        H, W = a.shape[:2]
        small = cv2.resize(a, (W // 3, H // 3), interpolation=cv2.INTER_AREA)
        mm = cv2.resize(k['miss'].astype(np.uint8), (W // 3, H // 3), interpolation=cv2.INTER_NEAREST)
        small[mm > 0] = (0.55 * small[mm > 0] + 0.45 * np.array([255, 60, 60])).astype(np.uint8)
        cnts, _ = cv2.findContours(mm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(small, cnts, -1, (255, 0, 0), 1)
        q = np.round(k['quad'] / 3).astype(np.int32)
        cv2.polylines(small, [q], True, (255, 255, 0), 1)
        im = Image.fromarray(small)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 120, 12], fill=(0, 0, 0))
        d.text((3, 1), '%s p%d %s' % (label[pdf], pdf, k['flagged']), fill=(255, 255, 0))
        tiles.append(im)
    w, h = tiles[0].size
    nrow = (len(tiles) + ncol - 1) // ncol
    sheet = Image.new('RGB', (ncol * (w + 3), nrow * (h + 3)), (60, 0, 60))
    for i, im in enumerate(tiles):
        sheet.paste(im, ((i % ncol) * (w + 3), (i // ncol) * (h + 3)))
    sheet.save(OUT + '/edge_loss_overview.jpg', quality=90)
    print('overview', sheet.size)
    # ready file
    rule = ('Leaf silhouette (mat -> black mount -> leaf; mount-like = g<115 and -6<=R-B<40, sustained 8 px at 1/4 scale) against a '
            'fitted quadrilateral (top/bottom: two lines with a common slope; left/right: the fold-valley edge, found only where a dark '
            'valley exists, otherwise the edge is closed and flagged na). Per edge: missing area, largest notch (per mille of page '
            'width/height), longest run displaced by >15 per mille of the page dimension (per mille of the edge length). '
            'EDGE_LOSS = yes when run >= 80 per mille AND notch >= 15 per mille. See analysis/edge_loss/edge_loss.md. '
            'Coordinates are SLUB px (3874x7649).')
    ready = dict(status='done', pages_flagged=flagged_pages,
                 edges_flagged={str(r['pdf']): r['flagged_edges'] for r in rows if r['any_flag'] == 'yes'},
                 pages_flagged_labels=[label[p] for p in flagged_pages],
                 closed_edges={str(r['pdf']): ''.join(e for e in 'LR' if r['%s_basis' % e] == 'closed') for r in rows if 'closed' in (r['L_basis'], r['R_basis'])},
                 table='analysis/edge_loss/edge_loss_table.csv', overview='analysis/edge_loss/edge_loss_overview.jpg',
                 regions='analysis/edge_loss/flagged_edge_regions.json', rule=rule,
                 label_note='label from page_key.json; pale-pdf29/30/31/64 are the pale leaves with no plate')
    json.dump(ready, open(OUT + '/READY_edge_photo.json', 'w'), indent=1)
    print('flagged pages (%d):' % len(flagged_pages), flagged_pages)
    cnt = {e: sum(1 for r in rows if r['%s_flag' % e] == 'yes') for e in E.EDGES}
    na = {e: sum(1 for r in rows if r['%s_flag' % e] == 'na') for e in E.EDGES}
    print('edges flagged yes:', cnt, ' na (closed fold):', na)
    agree = sum(1 for g in regions if g['strokes_cut'] == g['strokes_cut_auto'])
    print('strokes_cut: visual verdicts on %d flagged edges: %s ; automatic rule agrees on %d' %
          (len(regions), {v: sum(1 for g in regions if g['strokes_cut'] == v) for v in ('yes', 'no', 'unclear')}, agree))


if __name__ == '__main__':
    main()

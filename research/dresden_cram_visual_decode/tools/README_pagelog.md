# README_pagelog: writing page records (pagelog.py), the audit (audit.py), named enhancements (enhance.py)

`R` = `/home/user/dccms/research/dresden_cram_visual_decode`, `SP` = `/tmp/claude-0/s/781055622031/scratchpad`, `PY` = `$SP/venv/bin/python`.
All three tools: integers only on the CRAM side, stdlib for pagelog and audit. Run pagelog and audit with `python3 -I`.

## 1. pagelog.py: the only way to write a page record

```python
import sys; R = '/home/user/dccms/research/dresden_cram_visual_decode'
sys.path.insert(0, R + '/tools')
from pagelog import PageLog, place_value, SIGNS
LANE = R + '/sections/s5_pdf49-63/streamV'            # the lane directory from your brief
p = PageLog(50, 'S5V-c2', outdir=LANE + '/pages')      # reloads pages/pdf_50.json if it exists (resume), else starts a new record
p.zone('Z1', [300, 900, 1700, 2300], 'numeral row', 'row of black bar-and-dot numerals under the glyph text', ground='cream', expected='totals row')
p.cell('n1', 'Z1', 'numeral', [420, 1010, 620, 1210], {'value': 8, 'bars': 1, 'dots': 3, 'shell': False},
       'READ', 4, colour='black', note='counted twice: 1 bar 3 dots at 1/2 and at 2/1')
p.cell('g1', 'Z1', 'sign', [700, 1000, 1000, 1300], {'sign': 'Kan', 'shape': 'face in profile, curved band across the brow'}, 'READ', 3, alt=['Cimi'])
p.cell('g2', 'Z1', 'sign', [1100, 1000, 1400, 1300], {'sign': '?', 'candidates': ['Ik', 'Ix'], 'shape': '...'}, 'READ', 2)
p.cell('x1', 'Z1', 'numeral', [10, 10, 90, 90], {'unreadable': True, 'where': 'right third of the cartouche, between two bars'}, 'UNREADABLE', 1)
p.cell('q1', 'Z1', 'numeral', [10, 10, 90, 90], {'unreadable': True, 'where': 'inside the white field'}, 'NO_READ(pale)', 1)
p.save()                                               # do this after every zone
```

Cell kinds: `numeral` (value 0..19; `bars` 0..3, `dots` 0..4, value 0 needs `shell: True`), `sign` (name from SIGNS or `'?'` with `candidates`), `month`, `placeval` (`{'places': [8, 17]}`, highest place first, value computed), `glyph-block`, `picture`, `count`, `other`.
Tiers: `READ`, `READ+FORS`, `READ+FORS(fill)`, `FORS_ONLY`, `INFERRED`, `UNREADABLE`, `NO_READ(pale)`; an enhanced view adds a suffix, e.g. `READ(enh:darkness_v1)`.
`conf` 1..5 (5 clear at 1:1, 4 small doubt, 3 plausible alternative in `alt`, 2 guess, 1 barely there). All ROIs are SLUB pixels `[x0, y0, x1, y1]` inside 0..3873 x 0..7648.
The first `cell()` call fixes the cell's `blind` read. It cannot change afterwards.

Numbers in place notation (highest place first):
```python
p.cell('t_a', 'Z1', 'numeral', roi, {'value': 11, 'bars': 2, 'dots': 1, 'shell': False}, 'READ', 4)   # one numeral per place
p.cell('t_b', 'Z1', 'numeral', roi, {'value': 16, 'bars': 3, 'dots': 1, 'shell': False}, 'READ', 4)
p.number('N236', 'Z1', ['t_a', 't_b'], 236, 'READ')       # raises if 236 != place_value([11, 16])
```
or one `placeval` cell: `p.cell('s1', 'Z1', 'placeval', roi, {'places': [8, 17]}, 'READ', 4)` (value 177).

### Chains (R3): coefficient lane, sign lane and joint, with exact chance
```python
states = [{'coef': 'c0', 'sign': 'g0'}, {'coef': 'c1', 'sign': 'g1'}, {'coef': 'c2', 'sign': None}]    # cell ids; None = not read
steps  = ['s0', {'implied': 26, 'tier': 'INFERRED'}]                                                   # cell id, number id, or implied step
res = p.chain_check('C1', 'Z1', 'middle register', states, steps)      # prints the verbatim report; copy it into the page report
```
`len(steps) == len(states) - 1`. A step may be a numeral or placeval cell id, a number id from `p.number`, or `{'implied': int, 'tier': ...}`.
The report gives sets A, B, C separately (see PROTOCOL section 5), per lane: count, chance per link (coef 1/13, sign 1/20, joint 1/260) and the exact tail; per link the residuals r (sign lane) and s (coefficient lane) and the kit's diagnosis for a failing link; then shuffle controls on set A (needs at least 6 testable links and at least two distinct steps; all-equal steps report `degenerate` and the exact tail stands alone).

### Written totals against written steps
```python
p.sum_check('S1', 'Z1', 'page totals', ['t0', 't1', 't2', 't3'], ['s0', 's1', 's2'])    # total[i+1] - total[i] == step[i]
```
This compares written integers (it is not a state update); a failing link prints the difference modulo 20 and 13.

### Re-look and revision (R4)
```python
p.relook('n1', {'value': 9, 'bars': 1, 'dots': 4, 'shell': False}, crop_ref=PATH_TO_NEW_CROP)       # write the second read FIRST
p.revise('n1', {'value': 9, 'bars': 1, 'dots': 4, 'shell': False}, 'R4', 'new crop at 4/1 shows 4 dots, crop ' + PATH, rule_suggested=True)
```
`revise` refuses without a prior `relook` and without a `support` string. `r4_changes` and `rule_suggested` are counted in the page summary.

### Other records
`p.picture(pid, zone, roi, describe, counts={'links': 14}, count_alt={'links': [13, 16]}, adjacent=['n7'], ground='blue')`
`p.fill(fid, edge, roi, cells)` (edge fill, R6) | `p.fors_note(roi, text)` (plate shows marks where the photograph is pale) | `p.reference_comparison(ref, item, ref_says, photo_says, evidence, resolution)`
`p.test(tid, claim, test, gate, status='PENDING'|'PASS'|'FAIL'|'BLOCKED', inputs=[...], next_action='...')` | `p.tension(text, node=None)` | `p.open_item(text)` | `p.not_done(text)` | `p.set_edge(dict)`

### Finish
`p.finalize('done')` (or `'partial'`) writes `pages/pdf_NN.json` with the summary and returns the path. `python3 -I $R/tools/pagelog.py validate FILE.json ...` re-checks a record.
Record keys: pdf, label, section, agent, status, source, edge, zones, cells, chains, sum_checks, numbers, pictures, fills, fors_notes, reference_comparisons, r4_changes, tests, tensions, open, summary, not_done.

## 2. audit.py: reader agreement inside a lane

```bash
python3 -I $R/tools/audit.py select  --lane $LANE --chunk K     # 8 cell ids and ROIs from the previous chunk's pages; no reads shown
# take your own crops, read them blind, write $LANE/audit/audit_chunk_K.json as {"<cell id>": {"value": 5} | {"sign": "Ahau"}}
python3 -I $R/tools/audit.py compare --lane $LANE --chunk K     # prints agree/DISAGREE per cell, writes audit/audit_chunk_K_result.json
```
Do not open the page JSON of the previous chunk before you answer. Report the agreement count.

## 3. enhance.py: named, fixed-parameter views (reading aids, never evidence)

```bash
$PY -I $R/tools/enhance.py --page 29 --name darkness_v1 --roi 400 800 2000 2600 [--scale NUM DEN]
```
Names: `stretch_v1`, `gray_stretch_v1`, `clahe_v1`, `unsharp_v1`, `darkness_v1` (parameters are fixed in the tool and written to the sidecar with the source sha256, the ROI and the output sha256). Prints the image path and the sidecar path. A read taken from such a view carries the tier suffix, e.g. `READ(enh:darkness_v1)`. The unaltered crop (`crop.py --src slub`) is always the evidence; you may also cite the enhanced crop beside it.

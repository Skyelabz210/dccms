# Part B: node F4, white-threshold rerun

MEASURED, integers and exact fractions. Script: `R/analysis/scripts/b_f4_rerun.py` (with `tone5_v1.py`). Not the owner's CRAM path.

## 1. Result

**Node F4: PASS.** At white mn >= 190 and mn >= 210 the three long runs change side at every fold:

| white mn | F29-F45 (pdf 32-48) | F61-F74 (pdf 65-78) | F51-F60 (pdf 54-63) | product of exact chances (the three runs) |
|---|---|---|---|---|
| 180 | 16 of 16 | 13 of 13 | 9 of 9 | 1/5256210960 |
| 190 (declared) | 16 of 16 | 13 of 13 | 9 of 9 | 1/5256210960 |
| 200 (baseline = ledger) | 16 of 16 | 13 of 13 | 9 of 9 | 1/5256210960 |
| 210 (declared) | 16 of 16 | 13 of 13 | 9 of 9 | 1/5256210960 |
| 220 | 16 of 16 | 11 of 13 | 7 of 9 | 0 |
| 230 | 15 of 16 | 9 of 13 | 4 of 9 | 0 |

Sensitivity: the long runs do NOT all alternate at every threshold: mn >= 220: F61-F74 11 of 13 (stays across F68|F69, F69|F70); mn >= 220: F51-F60 7 of 9 (stays across F54|F55, F55|F56); mn >= 230: F29-F45 15 of 16 (stays across F29|F30); mn >= 230: F61-F74 9 of 13 (stays across F68|F69, F69|F70, F72|F73, F73|F74); mn >= 230: F51-F60 4 of 9 (stays across F51|F52, F54|F55, F55|F56, F57|F58, F58|F59).

Baseline check: at mn >= 200 the one-constant variant equals the verbatim classifier pixel for pixel on 78 of 78 pages, and `white_cx` equals the ledger on 78 of 78 pages.

## 2. Method

- Same 78 images, same ROI (x 12 to 88 per cent, y 6 to 94 per cent), same classifier as `tone5_v1.classify` except one constant: the white rule `mn >= 200` becomes `mn >= T` for T in 180, 190, 200, 210, 220, 230. White still requires `mx - mn <= 30`; red, blue and ink still override white; the grey bound `mn < 200` is left as it was (it cannot change the white mask, because white is assigned after grey).
- Side of a page: L if `white_cx` < 500 per mille, else R (the ledger rule, also `side` in `page_key.json`). `white_cx = -1` (no white) would be shown as `-` and left out of the fold counts: pages with no white at any threshold: none.
- A run of n pages has n - 1 folds; a fold "changes side" when the two neighbouring pages have different sides.
- Exact chance: with a pages on L and b on R there are C(n, a) arrangements; the number that change side at every fold is 2 if a = b, 1 if |a - b| = 1 and 0 otherwise (the brief's shorthand "1 if a != b" holds whenever a perfect alternation was observed, since then |a - b| <= 1; the general rule is used here so that a run that stops alternating is not mis-stated). The chance is that number over C(n, a). Formulas checked by exhaustive enumeration for every n <= 12 before use.
- Extra, not asked for: exact P(number of side changes >= the observed number) for the same counts (equal to the perfect-alternation chance whenever the run alternates perfectly); the number of arrangements with r runs is the standard 2 C(a-1, r/2-1) C(b-1, r/2-1) (r even) and C(a-1, (r-1)/2) C(b-1, (r-3)/2) + C(a-1, (r-3)/2) C(b-1, (r-1)/2) (r odd).

## 3. Side strings, fold counts and exact chances (all runs of the report)

### white mn >= 180

| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |
|---|---|---|---|---|---|---|
| F29-F45 (pdf 32-48) * | `LRLRLRLRLRLRLRLRL` | 16 of 16 | 9 / 8 | 24310 | 1/24310 | 1/24310 |
| F61-F74 (pdf 65-78) * | `RLRLRLRLRLRLRL` | 13 of 13 | 7 / 7 | 3432 | 1/1716 | 1/1716 |
| F51-F60 (pdf 54-63) * | `RLRLRLRLRL` | 9 of 9 | 5 / 5 | 252 | 1/126 | 1/126 |
| F46-F50 (pdf 49-53) | `LLLLL` | 0 of 4 | 5 / 0 | 1 | 0 | 1 |
| F1-F24 (pdf 1-24) | `RRLLLRLRLRLRLRLRRRLRLRLR` | 18 of 23 | 11 / 13 | 2496144 | 0 | 3379/416024 |
| F25-F28 (pdf 25-28) | `RLRL` | 3 of 3 | 2 / 2 | 6 | 1/3 | 1/3 |

Product over the three long runs (*): **1/5256210960** = 1 in 5256210960.

### white mn >= 190

| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |
|---|---|---|---|---|---|---|
| F29-F45 (pdf 32-48) * | `LRLRLRLRLRLRLRLRL` | 16 of 16 | 9 / 8 | 24310 | 1/24310 | 1/24310 |
| F61-F74 (pdf 65-78) * | `RLRLRLRLRLRLRL` | 13 of 13 | 7 / 7 | 3432 | 1/1716 | 1/1716 |
| F51-F60 (pdf 54-63) * | `RLRLRLRLRL` | 9 of 9 | 5 / 5 | 252 | 1/126 | 1/126 |
| F46-F50 (pdf 49-53) | `LLLLL` | 0 of 4 | 5 / 0 | 1 | 0 | 1 |
| F1-F24 (pdf 1-24) | `RRLLLRLRLRLRLRLRRRLRRRRR` | 14 of 23 | 9 / 15 | 1307504 | 0 | 52/323 |
| F25-F28 (pdf 25-28) | `RLRL` | 3 of 3 | 2 / 2 | 6 | 1/3 | 1/3 |

Product over the three long runs (*): **1/5256210960** = 1 in 5256210960.

### white mn >= 200 (baseline)

| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |
|---|---|---|---|---|---|---|
| F29-F45 (pdf 32-48) * | `LRLRLRLRLRLRLRLRL` | 16 of 16 | 9 / 8 | 24310 | 1/24310 | 1/24310 |
| F61-F74 (pdf 65-78) * | `RLRLRLRLRLRLRL` | 13 of 13 | 7 / 7 | 3432 | 1/1716 | 1/1716 |
| F51-F60 (pdf 54-63) * | `RLRLRLRLRL` | 9 of 9 | 5 / 5 | 252 | 1/126 | 1/126 |
| F46-F50 (pdf 49-53) | `LLLLL` | 0 of 4 | 5 / 0 | 1 | 0 | 1 |
| F1-F24 (pdf 1-24) | `RRRLRRLRLRLRLRLRRRRRRRRL` | 13 of 23 | 7 / 17 | 346104 | 0 | 104/1311 |
| F25-F28 (pdf 25-28) | `RLRL` | 3 of 3 | 2 / 2 | 6 | 1/3 | 1/3 |

Product over the three long runs (*): **1/5256210960** = 1 in 5256210960.

### white mn >= 210

| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |
|---|---|---|---|---|---|---|
| F29-F45 (pdf 32-48) * | `LRLRLRLRLRLRLRLRL` | 16 of 16 | 9 / 8 | 24310 | 1/24310 | 1/24310 |
| F61-F74 (pdf 65-78) * | `RLRLRLRLRLRLRL` | 13 of 13 | 7 / 7 | 3432 | 1/1716 | 1/1716 |
| F51-F60 (pdf 54-63) * | `RLRLRLRLRL` | 9 of 9 | 5 / 5 | 252 | 1/126 | 1/126 |
| F46-F50 (pdf 49-53) | `LLLRL` | 2 of 4 | 4 / 1 | 5 | 0 | 3/5 |
| F1-F24 (pdf 1-24) | `RRRLRRLRRRLRLRLRRRRLLRRL` | 13 of 23 | 8 / 16 | 735471 | 0 | 4225/22287 |
| F25-F28 (pdf 25-28) | `RLRL` | 3 of 3 | 2 / 2 | 6 | 1/3 | 1/3 |

Product over the three long runs (*): **1/5256210960** = 1 in 5256210960.

### white mn >= 220

| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |
|---|---|---|---|---|---|---|
| F29-F45 (pdf 32-48) * | `LRLRLRLRLRLRLRLRL` | 16 of 16 | 9 / 8 | 24310 | 1/24310 | 1/24310 |
| F61-F74 (pdf 65-78) * | `RLRLRLRLLLRLRL` | 11 of 13 | 8 / 6 | 3003 | 0 | 7/429 |
| F51-F60 (pdf 54-63) * | `RLRLLLRLRL` | 7 of 9 | 6 / 4 | 210 | 0 | 5/42 |
| F46-F50 (pdf 49-53) | `LLLRL` | 2 of 4 | 4 / 1 | 5 | 0 | 3/5 |
| F1-F24 (pdf 1-24) | `RRRLLRLRRRLRLLLRRRRLLRRL` | 11 of 23 | 10 / 14 | 1961256 | 0 | 10309/14858 |
| F25-F28 (pdf 25-28) | `RRRL` | 1 of 3 | 1 / 3 | 4 | 0 | 1 |

Product over the three long runs (*): **0**.

### white mn >= 230

| run | side string | folds changing | a (L) / b (R) | C(n,a) | exact chance of perfect alternation | exact P(changes >= observed) |
|---|---|---|---|---|---|---|
| F29-F45 (pdf 32-48) * | `RRLRLRLRLRLRLRLRL` | 15 of 16 | 8 / 9 | 24310 | 1/24310 | 1/1430 |
| F61-F74 (pdf 65-78) * | `RLRLRLRLLLRLLL` | 9 of 13 | 9 / 5 | 2002 | 0 | 14/143 |
| F51-F60 (pdf 54-63) * | `LLRLLLRRRL` | 4 of 9 | 6 / 4 | 210 | 0 | 17/21 |
| F46-F50 (pdf 49-53) | `LRRRL` | 2 of 4 | 2 / 3 | 10 | 1/10 | 4/5 |
| F1-F24 (pdf 1-24) | `RRRLLRLRRRLRLLLRRRRLLRRL` | 11 of 23 | 10 / 14 | 1961256 | 0 | 10309/14858 |
| F25-F28 (pdf 25-28) | `RRRL` | 1 of 3 | 1 / 3 | 4 | 0 | 1 |

Product over the three long runs (*): **0**.

## 4. Per-page white centre in the three long runs (per mille; side in brackets)

| pdf | page | mn>=180 | mn>=190 | mn>=200 | mn>=210 | mn>=220 | mn>=230 |
|---|---|---|---|---|---|---|---|
| 32 | F29 | 440 (L) | 436 (L) | 433 (L) | 435 (L) | 455 (L) | 505 (R) |
| 33 | F30 | 616 (R) | 635 (R) | 656 (R) | 698 (R) | 763 (R) | 742 (R) |
| 34 | F31 | 386 (L) | 360 (L) | 321 (L) | 274 (L) | 256 (L) | 298 (L) |
| 35 | F32 | 592 (R) | 612 (R) | 634 (R) | 663 (R) | 639 (R) | 520 (R) |
| 36 | F33 | 451 (L) | 447 (L) | 443 (L) | 434 (L) | 423 (L) | 406 (L) |
| 37 | F34 | 570 (R) | 591 (R) | 617 (R) | 633 (R) | 610 (R) | 575 (R) |
| 38 | F35 | 397 (L) | 378 (L) | 362 (L) | 347 (L) | 330 (L) | 368 (L) |
| 39 | F36 | 573 (R) | 593 (R) | 595 (R) | 574 (R) | 530 (R) | 532 (R) |
| 40 | F37 | 440 (L) | 420 (L) | 397 (L) | 364 (L) | 303 (L) | 227 (L) |
| 41 | F38 | 695 (R) | 712 (R) | 727 (R) | 751 (R) | 766 (R) | 768 (R) |
| 42 | F39 | 348 (L) | 309 (L) | 251 (L) | 181 (L) | 151 (L) | 134 (L) |
| 43 | F40 | 645 (R) | 670 (R) | 688 (R) | 731 (R) | 847 (R) | 884 (R) |
| 44 | F41 | 452 (L) | 433 (L) | 417 (L) | 407 (L) | 431 (L) | 499 (L) |
| 45 | F42 | 604 (R) | 627 (R) | 662 (R) | 700 (R) | 723 (R) | 730 (R) |
| 46 | F43 | 425 (L) | 408 (L) | 376 (L) | 319 (L) | 285 (L) | 283 (L) |
| 47 | F44 | 634 (R) | 672 (R) | 723 (R) | 781 (R) | 799 (R) | 739 (R) |
| 48 | F45 | 399 (L) | 368 (L) | 317 (L) | 261 (L) | 268 (L) | 357 (L) |
| 65 | F61 | 544 (R) | 562 (R) | 592 (R) | 646 (R) | 731 (R) | 793 (R) |
| 66 | F62 | 416 (L) | 406 (L) | 391 (L) | 377 (L) | 366 (L) | 321 (L) |
| 67 | F63 | 549 (R) | 553 (R) | 556 (R) | 551 (R) | 528 (R) | 506 (R) |
| 68 | F64 | 414 (L) | 406 (L) | 396 (L) | 384 (L) | 366 (L) | 322 (L) |
| 69 | F65 | 617 (R) | 636 (R) | 658 (R) | 682 (R) | 706 (R) | 701 (R) |
| 70 | F66 | 410 (L) | 388 (L) | 340 (L) | 247 (L) | 159 (L) | 115 (L) |
| 71 | F67 | 548 (R) | 554 (R) | 559 (R) | 555 (R) | 533 (R) | 504 (R) |
| 72 | F68 | 424 (L) | 401 (L) | 363 (L) | 312 (L) | 290 (L) | 339 (L) |
| 73 | F69 | 562 (R) | 562 (R) | 549 (R) | 510 (R) | 475 (L) | 468 (L) |
| 74 | F70 | 453 (L) | 440 (L) | 423 (L) | 411 (L) | 441 (L) | 465 (L) |
| 75 | F71 | 567 (R) | 562 (R) | 556 (R) | 598 (R) | 703 (R) | 769 (R) |
| 76 | F72 | 441 (L) | 435 (L) | 442 (L) | 452 (L) | 466 (L) | 473 (L) |
| 77 | F73 | 583 (R) | 598 (R) | 613 (R) | 605 (R) | 512 (R) | 387 (L) |
| 78 | F74 | 439 (L) | 426 (L) | 406 (L) | 370 (L) | 325 (L) | 289 (L) |
| 54 | F51 | 575 (R) | 564 (R) | 550 (R) | 547 (R) | 528 (R) | 482 (L) |
| 55 | F52 | 470 (L) | 482 (L) | 487 (L) | 482 (L) | 469 (L) | 405 (L) |
| 56 | F53 | 573 (R) | 579 (R) | 591 (R) | 614 (R) | 623 (R) | 555 (R) |
| 57 | F54 | 431 (L) | 431 (L) | 436 (L) | 448 (L) | 465 (L) | 431 (L) |
| 58 | F55 | 540 (R) | 533 (R) | 533 (R) | 528 (R) | 496 (L) | 458 (L) |
| 59 | F56 | 454 (L) | 456 (L) | 456 (L) | 443 (L) | 417 (L) | 388 (L) |
| 60 | F57 | 522 (R) | 513 (R) | 502 (R) | 513 (R) | 579 (R) | 619 (R) |
| 61 | F58 | 404 (L) | 392 (L) | 381 (L) | 380 (L) | 420 (L) | 521 (R) |
| 62 | F59 | 598 (R) | 601 (R) | 615 (R) | 653 (R) | 691 (R) | 691 (R) |
| 63 | F60 | 472 (L) | 453 (L) | 413 (L) | 350 (L) | 275 (L) | 204 (L) |

Full table for all 78 pages: `f4_white_cx_by_threshold.csv`; all numbers of section 3 in `f4_rerun.csv`.

Closest page to the 500 line in each long run (margin, page, cx):

- mn >= 180: F29-F45: 48 per mille (F41, cx 452); F61-F74: 44 per mille (F61, cx 544); F51-F60: 22 per mille (F57, cx 522)
- mn >= 190: F29-F45: 53 per mille (F33, cx 447); F61-F74: 53 per mille (F63, cx 553); F51-F60: 13 per mille (F57, cx 513)
- mn >= 200: F29-F45: 57 per mille (F33, cx 443); F61-F74: 49 per mille (F69, cx 549); F51-F60: 2 per mille (F57, cx 502)
- mn >= 210: F29-F45: 65 per mille (F29, cx 435); F61-F74: 10 per mille (F69, cx 510); F51-F60: 13 per mille (F57, cx 513)
- mn >= 220: F29-F45: 30 per mille (F36, cx 530); F61-F74: 12 per mille (F73, cx 512); F51-F60: 4 per mille (F55, cx 496)
- mn >= 230: F29-F45: 1 per mille (F41, cx 499); F61-F74: 4 per mille (F67, cx 504); F51-F60: 18 per mille (F51, cx 482)

## 5. Exact printed output (also `f4_rerun_output.txt`)

Command: `/tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I /home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts/b_f4_rerun.py`

```
self-test of the exact formulas (exhaustive enumeration, every n <= 12): True
baseline check at white mn >= 200: classify_white_T equals the verbatim classify() pixel for pixel on 78 of 78 pages; white_cx equals the ledger on 78 of 78; white share equals the ledger on 78 of 78
pages with no white at all (white_cx = -1): mn>=180: none; mn>=190: none; mn>=200: none; mn>=210: none; mn>=220: none; mn>=230: none

FOLD COUNTS AND SIDE STRINGS (L = white centre left of 500 per mille, R = right)

white mn >= 180   (extra, for sensitivity)
  F29-F45  (pdf 32-48)  LRLRLRLRLRLRLRLRL          changes side at 16 of 16 folds
  F61-F74  (pdf 65-78)  RLRLRLRLRLRLRL             changes side at 13 of 13 folds
  F51-F60  (pdf 54-63)  RLRLRLRLRL                 changes side at  9 of  9 folds
  F46-F50  (pdf 49-53)  LLLLL                      changes side at  0 of  4 folds   not at: F46|F47, F47|F48, F48|F49, F49|F50
  F1-F24   (pdf  1-24)  RRLLLRLRLRLRLRLRRRLRLRLR   changes side at 18 of 23 folds   not at: F1|F2, F3|F4, F4|F5, F16|F17, F17|F18
  F25-F28  (pdf 25-28)  RLRL                       changes side at  3 of  3 folds

white mn >= 190   (declared by node F4)
  F29-F45  (pdf 32-48)  LRLRLRLRLRLRLRLRL          changes side at 16 of 16 folds
  F61-F74  (pdf 65-78)  RLRLRLRLRLRLRL             changes side at 13 of 13 folds
  F51-F60  (pdf 54-63)  RLRLRLRLRL                 changes side at  9 of  9 folds
  F46-F50  (pdf 49-53)  LLLLL                      changes side at  0 of  4 folds   not at: F46|F47, F47|F48, F48|F49, F49|F50
  F1-F24   (pdf  1-24)  RRLLLRLRLRLRLRLRRRLRRRRR   changes side at 14 of 23 folds   not at: F1|F2, F3|F4, F4|F5, F16|F17, F17|F18, F20|F21, F21|F22, F22|F23, F23|F24
  F25-F28  (pdf 25-28)  RLRL                       changes side at  3 of  3 folds

white mn >= 200   (baseline: the ledger)
  F29-F45  (pdf 32-48)  LRLRLRLRLRLRLRLRL          changes side at 16 of 16 folds
  F61-F74  (pdf 65-78)  RLRLRLRLRLRLRL             changes side at 13 of 13 folds
  F51-F60  (pdf 54-63)  RLRLRLRLRL                 changes side at  9 of  9 folds
  F46-F50  (pdf 49-53)  LLLLL                      changes side at  0 of  4 folds   not at: F46|F47, F47|F48, F48|F49, F49|F50
  F1-F24   (pdf  1-24)  RRRLRRLRLRLRLRLRRRRRRRRL   changes side at 13 of 23 folds   not at: F1|F2, F2|F3, F5|F6, F16|F17, F17|F18, F18|F19, F19|F20, F20|F21, F21|F22, F22|F23
  F25-F28  (pdf 25-28)  RLRL                       changes side at  3 of  3 folds

white mn >= 210   (declared by node F4)
  F29-F45  (pdf 32-48)  LRLRLRLRLRLRLRLRL          changes side at 16 of 16 folds
  F61-F74  (pdf 65-78)  RLRLRLRLRLRLRL             changes side at 13 of 13 folds
  F51-F60  (pdf 54-63)  RLRLRLRLRL                 changes side at  9 of  9 folds
  F46-F50  (pdf 49-53)  LLLRL                      changes side at  2 of  4 folds   not at: F46|F47, F47|F48
  F1-F24   (pdf  1-24)  RRRLRRLRRRLRLRLRRRRLLRRL   changes side at 13 of 23 folds   not at: F1|F2, F2|F3, F5|F6, F8|F9, F9|F10, F16|F17, F17|F18, F18|F19, F20|F21, F22|F23
  F25-F28  (pdf 25-28)  RLRL                       changes side at  3 of  3 folds

white mn >= 220   (extra, for sensitivity)
  F29-F45  (pdf 32-48)  LRLRLRLRLRLRLRLRL          changes side at 16 of 16 folds
  F61-F74  (pdf 65-78)  RLRLRLRLLLRLRL             changes side at 11 of 13 folds   not at: F68|F69, F69|F70
  F51-F60  (pdf 54-63)  RLRLLLRLRL                 changes side at  7 of  9 folds   not at: F54|F55, F55|F56
  F46-F50  (pdf 49-53)  LLLRL                      changes side at  2 of  4 folds   not at: F46|F47, F47|F48
  F1-F24   (pdf  1-24)  RRRLLRLRRRLRLLLRRRRLLRRL   changes side at 11 of 23 folds   not at: F1|F2, F2|F3, F4|F5, F8|F9, F9|F10, F13|F14, F14|F15, F16|F17, F17|F18, F18|F19, F20|F21, F22|F23
  F25-F28  (pdf 25-28)  RRRL                       changes side at  1 of  3 folds   not at: F25|F26, F26|F27

white mn >= 230   (extra, for sensitivity)
  F29-F45  (pdf 32-48)  RRLRLRLRLRLRLRLRL          changes side at 15 of 16 folds   not at: F29|F30
  F61-F74  (pdf 65-78)  RLRLRLRLLLRLLL             changes side at  9 of 13 folds   not at: F68|F69, F69|F70, F72|F73, F73|F74
  F51-F60  (pdf 54-63)  LLRLLLRRRL                 changes side at  4 of  9 folds   not at: F51|F52, F54|F55, F55|F56, F57|F58, F58|F59
  F46-F50  (pdf 49-53)  LRRRL                      changes side at  2 of  4 folds   not at: F47|F48, F48|F49
  F1-F24   (pdf  1-24)  RRRLLRLRRRLRLLLRRRRLLRRL   changes side at 11 of 23 folds   not at: F1|F2, F2|F3, F4|F5, F8|F9, F9|F10, F13|F14, F14|F15, F16|F17, F17|F18, F18|F19, F20|F21, F22|F23
  F25-F28  (pdf 25-28)  RRRL                       changes side at  1 of  3 folds   not at: F25|F26, F26|F27

EXACT CHANCE OF PERFECT ALTERNATION under uniformly random arrangement of the same side counts (n pages, a on L, b on R)
  arrangements = C(n, a); perfectly alternating arrangements = 2 if a == b, 1 if |a - b| = 1, else 0

white mn >= 180
  *F29-F45  n=17 a(L)= 9 b(R)= 8  C(n,a)=24310     alternating arrangements=1  chance of perfect alternation = 1/24310   [observed: 16 of 16 folds change; perfect]   exact P(changes >= observed) = 1/24310
  *F61-F74  n=14 a(L)= 7 b(R)= 7  C(n,a)=3432      alternating arrangements=2  chance of perfect alternation = 1/1716   [observed: 13 of 13 folds change; perfect]   exact P(changes >= observed) = 1/1716
  *F51-F60  n=10 a(L)= 5 b(R)= 5  C(n,a)=252       alternating arrangements=2  chance of perfect alternation = 1/126   [observed: 9 of 9 folds change; perfect]   exact P(changes >= observed) = 1/126
   F46-F50  n= 5 a(L)= 5 b(R)= 0  C(n,a)=1         alternating arrangements=0  chance of perfect alternation = 0   [observed: 0 of 4 folds change]   exact P(changes >= observed) = 1
   F1-F24   n=24 a(L)=11 b(R)=13  C(n,a)=2496144   alternating arrangements=0  chance of perfect alternation = 0   [observed: 18 of 23 folds change]   exact P(changes >= observed) = 3379/416024
   F25-F28  n= 4 a(L)= 2 b(R)= 2  C(n,a)=6         alternating arrangements=2  chance of perfect alternation = 1/3   [observed: 3 of 3 folds change; perfect]   exact P(changes >= observed) = 1/3
  product of the three long runs (*): 1/5256210960   (perfect alternation observed in 3 of 3 long runs)
  that is 1 in 5256210960
  product of the exact tails P(changes >= observed) over the three long runs: 1/5256210960

white mn >= 190
  *F29-F45  n=17 a(L)= 9 b(R)= 8  C(n,a)=24310     alternating arrangements=1  chance of perfect alternation = 1/24310   [observed: 16 of 16 folds change; perfect]   exact P(changes >= observed) = 1/24310
  *F61-F74  n=14 a(L)= 7 b(R)= 7  C(n,a)=3432      alternating arrangements=2  chance of perfect alternation = 1/1716   [observed: 13 of 13 folds change; perfect]   exact P(changes >= observed) = 1/1716
  *F51-F60  n=10 a(L)= 5 b(R)= 5  C(n,a)=252       alternating arrangements=2  chance of perfect alternation = 1/126   [observed: 9 of 9 folds change; perfect]   exact P(changes >= observed) = 1/126
   F46-F50  n= 5 a(L)= 5 b(R)= 0  C(n,a)=1         alternating arrangements=0  chance of perfect alternation = 0   [observed: 0 of 4 folds change]   exact P(changes >= observed) = 1
   F1-F24   n=24 a(L)= 9 b(R)=15  C(n,a)=1307504   alternating arrangements=0  chance of perfect alternation = 0   [observed: 14 of 23 folds change]   exact P(changes >= observed) = 52/323
   F25-F28  n= 4 a(L)= 2 b(R)= 2  C(n,a)=6         alternating arrangements=2  chance of perfect alternation = 1/3   [observed: 3 of 3 folds change; perfect]   exact P(changes >= observed) = 1/3
  product of the three long runs (*): 1/5256210960   (perfect alternation observed in 3 of 3 long runs)
  that is 1 in 5256210960
  product of the exact tails P(changes >= observed) over the three long runs: 1/5256210960

white mn >= 200
  *F29-F45  n=17 a(L)= 9 b(R)= 8  C(n,a)=24310     alternating arrangements=1  chance of perfect alternation = 1/24310   [observed: 16 of 16 folds change; perfect]   exact P(changes >= observed) = 1/24310
  *F61-F74  n=14 a(L)= 7 b(R)= 7  C(n,a)=3432      alternating arrangements=2  chance of perfect alternation = 1/1716   [observed: 13 of 13 folds change; perfect]   exact P(changes >= observed) = 1/1716
  *F51-F60  n=10 a(L)= 5 b(R)= 5  C(n,a)=252       alternating arrangements=2  chance of perfect alternation = 1/126   [observed: 9 of 9 folds change; perfect]   exact P(changes >= observed) = 1/126
   F46-F50  n= 5 a(L)= 5 b(R)= 0  C(n,a)=1         alternating arrangements=0  chance of perfect alternation = 0   [observed: 0 of 4 folds change]   exact P(changes >= observed) = 1
   F1-F24   n=24 a(L)= 7 b(R)=17  C(n,a)=346104    alternating arrangements=0  chance of perfect alternation = 0   [observed: 13 of 23 folds change]   exact P(changes >= observed) = 104/1311
   F25-F28  n= 4 a(L)= 2 b(R)= 2  C(n,a)=6         alternating arrangements=2  chance of perfect alternation = 1/3   [observed: 3 of 3 folds change; perfect]   exact P(changes >= observed) = 1/3
  product of the three long runs (*): 1/5256210960   (perfect alternation observed in 3 of 3 long runs)
  that is 1 in 5256210960
  product of the exact tails P(changes >= observed) over the three long runs: 1/5256210960

white mn >= 210
  *F29-F45  n=17 a(L)= 9 b(R)= 8  C(n,a)=24310     alternating arrangements=1  chance of perfect alternation = 1/24310   [observed: 16 of 16 folds change; perfect]   exact P(changes >= observed) = 1/24310
  *F61-F74  n=14 a(L)= 7 b(R)= 7  C(n,a)=3432      alternating arrangements=2  chance of perfect alternation = 1/1716   [observed: 13 of 13 folds change; perfect]   exact P(changes >= observed) = 1/1716
  *F51-F60  n=10 a(L)= 5 b(R)= 5  C(n,a)=252       alternating arrangements=2  chance of perfect alternation = 1/126   [observed: 9 of 9 folds change; perfect]   exact P(changes >= observed) = 1/126
   F46-F50  n= 5 a(L)= 4 b(R)= 1  C(n,a)=5         alternating arrangements=0  chance of perfect alternation = 0   [observed: 2 of 4 folds change]   exact P(changes >= observed) = 3/5
   F1-F24   n=24 a(L)= 8 b(R)=16  C(n,a)=735471    alternating arrangements=0  chance of perfect alternation = 0   [observed: 13 of 23 folds change]   exact P(changes >= observed) = 4225/22287
   F25-F28  n= 4 a(L)= 2 b(R)= 2  C(n,a)=6         alternating arrangements=2  chance of perfect alternation = 1/3   [observed: 3 of 3 folds change; perfect]   exact P(changes >= observed) = 1/3
  product of the three long runs (*): 1/5256210960   (perfect alternation observed in 3 of 3 long runs)
  that is 1 in 5256210960
  product of the exact tails P(changes >= observed) over the three long runs: 1/5256210960

white mn >= 220
  *F29-F45  n=17 a(L)= 9 b(R)= 8  C(n,a)=24310     alternating arrangements=1  chance of perfect alternation = 1/24310   [observed: 16 of 16 folds change; perfect]   exact P(changes >= observed) = 1/24310
  *F61-F74  n=14 a(L)= 8 b(R)= 6  C(n,a)=3003      alternating arrangements=0  chance of perfect alternation = 0   [observed: 11 of 13 folds change]   exact P(changes >= observed) = 7/429
  *F51-F60  n=10 a(L)= 6 b(R)= 4  C(n,a)=210       alternating arrangements=0  chance of perfect alternation = 0   [observed: 7 of 9 folds change]   exact P(changes >= observed) = 5/42
   F46-F50  n= 5 a(L)= 4 b(R)= 1  C(n,a)=5         alternating arrangements=0  chance of perfect alternation = 0   [observed: 2 of 4 folds change]   exact P(changes >= observed) = 3/5
   F1-F24   n=24 a(L)=10 b(R)=14  C(n,a)=1961256   alternating arrangements=0  chance of perfect alternation = 0   [observed: 11 of 23 folds change]   exact P(changes >= observed) = 10309/14858
   F25-F28  n= 4 a(L)= 1 b(R)= 3  C(n,a)=4         alternating arrangements=0  chance of perfect alternation = 0   [observed: 1 of 3 folds change]   exact P(changes >= observed) = 1
  product of the three long runs (*): 0   (perfect alternation observed in 1 of 3 long runs)
  product of the exact tails P(changes >= observed) over the three long runs: 1/12514788

white mn >= 230
  *F29-F45  n=17 a(L)= 8 b(R)= 9  C(n,a)=24310     alternating arrangements=1  chance of perfect alternation = 1/24310   [observed: 15 of 16 folds change]   exact P(changes >= observed) = 1/1430
  *F61-F74  n=14 a(L)= 9 b(R)= 5  C(n,a)=2002      alternating arrangements=0  chance of perfect alternation = 0   [observed: 9 of 13 folds change]   exact P(changes >= observed) = 14/143
  *F51-F60  n=10 a(L)= 6 b(R)= 4  C(n,a)=210       alternating arrangements=0  chance of perfect alternation = 0   [observed: 4 of 9 folds change]   exact P(changes >= observed) = 17/21
   F46-F50  n= 5 a(L)= 2 b(R)= 3  C(n,a)=10        alternating arrangements=1  chance of perfect alternation = 1/10   [observed: 2 of 4 folds change]   exact P(changes >= observed) = 4/5
   F1-F24   n=24 a(L)=10 b(R)=14  C(n,a)=1961256   alternating arrangements=0  chance of perfect alternation = 0   [observed: 11 of 23 folds change]   exact P(changes >= observed) = 10309/14858
   F25-F28  n= 4 a(L)= 1 b(R)= 3  C(n,a)=4         alternating arrangements=0  chance of perfect alternation = 0   [observed: 1 of 3 folds change]   exact P(changes >= observed) = 1
  product of the three long runs (*): 0   (perfect alternation observed in 0 of 3 long runs)
  product of the exact tails P(changes >= observed) over the three long runs: 17/306735

SENSITIVITY
  mn >= 220: long run F61-F74 stops alternating: 11 of 13 folds change; the side stays across F68|F69, F69|F70
  mn >= 220: long run F51-F60 stops alternating: 7 of 9 folds change; the side stays across F54|F55, F55|F56
  mn >= 230: long run F29-F45 stops alternating: 15 of 16 folds change; the side stays across F29|F30
  mn >= 230: long run F61-F74 stops alternating: 9 of 13 folds change; the side stays across F68|F69, F69|F70, F72|F73, F73|F74
  mn >= 230: long run F51-F60 stops alternating: 4 of 9 folds change; the side stays across F51|F52, F54|F55, F55|F56, F57|F58, F58|F59
  closest page to the 500 line in each long run (margin in per mille, page, its cx):
    mn >= 180: F29-F45 48 (F41, cx 452); F61-F74 44 (F61, cx 544); F51-F60 22 (F57, cx 522)
    mn >= 190: F29-F45 53 (F33, cx 447); F61-F74 53 (F63, cx 553); F51-F60 13 (F57, cx 513)
    mn >= 200: F29-F45 57 (F33, cx 443); F61-F74 49 (F69, cx 549); F51-F60 2 (F57, cx 502)
    mn >= 210: F29-F45 65 (F29, cx 435); F61-F74 10 (F69, cx 510); F51-F60 13 (F57, cx 513)
    mn >= 220: F29-F45 30 (F36, cx 530); F61-F74 12 (F73, cx 512); F51-F60 4 (F55, cx 496)
    mn >= 230: F29-F45 1 (F41, cx 499); F61-F74 4 (F67, cx 504); F51-F60 18 (F51, cx 482)
  pages whose side label differs from the baseline (mn >= 200), by threshold:
    mn >= 180: 6 pages: F3 R->L (cx 539->451); F5 R->L (cx 508->485); F19 R->L (cx 519->479); F21 R->L (cx 507->493); F23 R->L (cx 523->498); F24 L->R (cx 488->512)
    mn >= 190: 4 pages: F3 R->L (cx 539->472); F5 R->L (cx 508->496); F19 R->L (cx 519->493); F24 L->R (cx 488->505)
    mn >= 210: 4 pages: F9 L->R (cx 467->559); F20 R->L (cx 505->471); F21 R->L (cx 507->495); F49 L->R (cx 494->518)
    mn >= 220: 9 pages: F5 R->L (cx 508->481); F9 L->R (cx 467->701); F14 R->L (cx 558->451); F20 R->L (cx 505->410); F21 R->L (cx 507->446); F26 L->R (cx 430->505); F49 L->R (cx 494->565); F55 R->L (cx 533->496); F69 R->L (cx 549->475)
    mn >= 230: 16 pages: F5 R->L (cx 508->441); F9 L->R (cx 467->639); F14 R->L (cx 558->455); F20 R->L (cx 505->357); F21 R->L (cx 507->419); F26 L->R (cx 430->571); pale-pdf29 R->L (cx 627->185); F29 L->R (cx 433->505); F47 L->R (cx 487->532); F48 L->R (cx 431->515); F49 L->R (cx 494->635); F51 R->L (cx 550->482); F55 R->L (cx 533->458); F58 L->R (cx 381->521); F69 R->L (cx 549->468); F73 R->L (cx 613->387)

NODE F4 (gate: the three runs still change side at every fold, at mn >= 190 and mn >= 210)
  mn >= 190: F29-F45 16 of 16, F61-F74 13 of 13, F51-F60 9 of 9
  mn >= 210: F29-F45 16 of 16, F61-F74 13 of 13, F51-F60 9 of 9
  F4: PASS
  over all six thresholds 180..230: NOT every long run alternates at every threshold (see SENSITIVITY)

```

## 6. Reading

READING_PLACEHOLDER

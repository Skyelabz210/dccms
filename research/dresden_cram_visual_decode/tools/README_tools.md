# README_tools: crop.py (tool 1) and the plate registration (tool 2)

`R` = `/home/user/dccms/research/dresden_cram_visual_decode`, `SP` = `/tmp/claude-0/s/781055622031/scratchpad`, `PY` = `$SP/venv/bin/python`.
Both tools read image files: always run them with `$PY -I` (the venv has cv2, numpy, scipy, skimage, PIL). The kit and pagelog need only `python3 -I`.
Both are measurement tooling: floats inside are fine, every number they write is a measured baseline. They are outside the owner's integer-only CRAM path.

## 1. crop.py: the only way you make an image to look at

Every image you look at must be traceable: crop.py writes a PNG and a sidecar JSON (source file, source sha256, source pixels, rational scale, resampling filter). **Evidence crops carry no enhancement.** Two lines are printed: the image path, then the sidecar path. View the image with the Read tool on the first path.

```bash
SP=/tmp/claude-0/s/781055622031/scratchpad; R=/home/user/dccms/research/dresden_cram_visual_decode; PY=$SP/venv/bin/python
# navigation sheet: tile grid with the SLUB roi of every tile printed (this ALTERS pixels; never evidence)
$PY -I $R/tools/crop.py --page 50 --src slub --tilesheet 4x2
# evidence crop in SLUB pixels, with coordinate ticks in a white margin (interior pixels stay identical)
$PY -I $R/tools/crop.py --page 50 --src slub --roi 300 900 1700 2300 --ticks
# a small numeral enlarged by an integer ratio (adds no information; only helps the eye)
$PY -I $R/tools/crop.py --page 50 --src slub --roi 420 1010 620 1210 --scale 4 1
# the plate registered into the SLUB frame, and photograph | plate side by side (same ROI and scale)
$PY -I $R/tools/crop.py --page 50 --src fors_reg --roi 300 900 1700 2300
$PY -I $R/tools/crop.py --page 50 --src pair --roi 300 900 1700 2300
```

Options: `--page N` (pdf 1 to 78) | `--src slub|wdl|fors|fors_reg|pair` (default slub) | one of `--roi X0 Y0 X1 Y1` (SLUB px, X1 and Y1 exclusive), `--wdl-roi X0 Y0 X1 Y1` (WDL px, 684 x 1350), `--frac X0 Y0 X1 Y1` (per mille of the page) | `--scale NUM DEN` (rational; default = largest integer shrink 1/k so that the longest side is at most 1400 px; never enlarges unless asked) | `--resample auto|lanczos|area|bicubic` | `--ticks` | `--tilesheet RxC` | `--out PATH.png` | `--reg-dir DIR`.
Default output: `$SP/work/crops/<src>_p<pdf>_<x0>_<y0>_<x1>_<y1>_<num>-<den>[_ticks].png`. Give `--out` under your own scratch directory (`$SP/work/<lane>/...`) to keep your crops apart from other agents'.

**Canonical frame = SLUB pixels**, x 0 to 3873 and y 0 to 7648. Every ROI you record in a page record is in this frame.
**Pages without a plate** (the unnumbered pale leaves pdf 29, 30, 31, 64): `fors`, `fors_reg` and `pair` stop with an error; use `slub` (or `wdl`).
**Resampling:** 1/1 none; shrink uses LANCZOS (or `--resample area`); enlarge uses BICUBIC. For reading a numeral, 1/1 to 1/2 on a tight ROI is the most faithful; a whole page at 1/6 is for orientation only.

## 2. The plate registration (Forstemann plate -> SLUB frame)

The 1880 plate is a **line-work and shape** witness; its colours are the lithographer's. The tool warps each plate (F1 to F74; 74 pages, none for pdf 29, 30, 31, 64) into the SLUB frame so that the same ROI can be cut from photograph and plate.

- Registered plates: `$SP/shared/fors_registered/fors_FNN_slub.jpg` (white outside the plate) and the sidecar `reg_FNN.json` (method, matrix, optional mesh, inliers, rms residual in SLUB px, ink overlap, status, sha256 of plate, photograph and output). `F` = Forstemann page number (F = pdf for pdf 1 to 28, pdf - 3 for pdf 32 to 63, pdf - 4 for pdf 65 to 78).
- Summary table: `$R/tools/registration_table.csv` (one row per page; columns pdf, F, status, method, inliers, putative, rms_slub_px, mesh, iou_before, iou_after, iou_control, ratio_after_control, ...). **Look up your page there before you use any `fors_reg` or `pair` crop.**
- **Status:** `OK` = at least 50 feature inliers and rms at most 15 SLUB px and ink overlap (after) at least 3 times the wrong-page control; `WEAK` = plausible but fails one of those; `MANUAL_NEEDED` = otherwise; `PENDING_SCORE` = geometry done, the independent overlap scoring not yet run for that page. Method: SIFT features + constrained RANSAC affine + a smooth mesh refinement accepted only if it lowers the residual of held-out feature matches. All of this is a measured baseline, not a reading.
- **Fill rule (PROTOCOL section 6):** an edge fill reads the registered plate in a cut leaf edge region only where (a) `edge_loss_table.csv` flags the edge, (b) the plate's status is `OK`, and (c) the plate has ink in that region. Anything else is `FORS_ONLY` shape evidence at most, never a fill. An unregistered or `PENDING_SCORE` plate is never used for a fill; write a `not_done` entry "fill pending: pdf NN, edge E, ROI".

## 3. Where the other aids are

- `R/analysis/edge_loss/edge_loss_table.csv`, `flagged_edge_regions.json`, `edge_loss_overview.jpg`: which page edges show a cut leaf outline with strokes running into the cut (photograph-only measure; `READY_edge_photo.json` says how it was made). The only place the word "missing" is used (PROTOCOL section 6).
- `R/tools/enhance.py` (named fixed-parameter views, reading aids only) and `R/tools/pagelog.py`, `audit.py`: see `README_pagelog.md`. `R/tools/dresden_kit.py`: see `README_kit.md`.
- Tests: `cd R && TOTO_REPO=/home/user/skyelabz210/theory-of-the-one $PY -I -m unittest discover -s tests` (crop, kit, pagelog, registration).

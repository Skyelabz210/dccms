# Dresden Codex: CRAM-informed page-by-page visual decode

**UNFINISHED. State of 27 December 2026.** The toolchain, the reading protocol and the
preparatory analyses are built and tested. The decode itself has **not** been run: no page
has a reading record, and nothing in this directory claims a reading of any glyph.

The owner's brief, in Claude's words (a framing of mine, not his rule): continue the visual
decode of the Dresden Codex photographs with the CRAM contract informing the reading; use
the Förstemann facsimile for shape only where a leaf edge is cut; treat pale, white and
smudged page interiors as artist intent (described by place and shape, never as damage);
follow exploratory intuition; run the six sections in tandem. The brief's phrase "guava
sense if cram" was read as "the CRAM sense" (a search of Theory-of-the-One for "guava"
found no hits).

## 0. Results first (exact output)

```
decode, 78 pages                    NOT RUN      python3 -I tools/lane_state.py status   ->   TOTAL pages done 0 of 78
local tests (venv Python)           Ran 159 tests in 33.111s   OK (skipped=1)
                                    = 13 crop + 98 kit + 17 pagelog + 25 register (1 skipped) + 6 lane_state
                                    full output: analysis/test_run_2026-12-27.txt
kit mutation battery (T3)           mutants: 65, killed: 64, not killed: 1
                                    survivor slip_20_equiv is an equivalent mutant (|D| = 20 means r = 0, caught earlier)
contract gate, four controls        {"distinct primary tuples": 30030, "T05 incompatible pair refused": true,
                                     "T08b single-tray step refused": true, "O8 foreign splice refused": true,
                                     "T03f off-by-one caught": "8486/8486", "oracle (transduction, boundary read)": "agree"}
Gate A, ledger reproduction         PASS   78 of 78 rows match in every column; 936 of 936 recomputed values;
                                           sha256 of ledger_repro.csv equals the prior white_field_ledger.csv
node F4, white alternation          PASS   white mn >= 180, 190, 200, 210: 16 of 16, 13 of 13, 9 of 9 folds change side;
                                           exact chance of all three runs together 1/5256210960
                                           at mn >= 220 it fails: 16 of 16, 11 of 13, 7 of 9   (analysis/f4_rerun/f4_rerun.md)
plate registration, 74 plates       OK 63, WEAK 11, MANUAL_NEEDED 0
                                    every WEAK plate fails only the ink-overlap ratio >= 3 (ratios 1.64 to 2.74);
                                    their geometry is sound: 167 to 1081 inliers, rms 2.4 to 4.5 SLUB px
edge loss (cut leaf edges)          25 pages flag a cut edge: 18 with an OK plate; 5 with a WEAK plate (pdf 1, 24, 49, 51, 78);
                                    2 pale leaves that have no plate (pdf 31, 64)
vision pilot                        8 of 8 synthetic bar-and-dot numerals read correctly from a rendered picture by a
                                    workflow subagent (recorded from the run; its return text was not saved as a file)
```

Page key (all numbers in this directory): pdf 1 to 28 are F1 to F28; pdf 29, 30, 31 and 64
are unnumbered pale leaves with no plate; pdf 32 to 63 are F29 to F60 (F = pdf - 3); pdf 65
to 78 are F61 to F74 (F = pdf - 4). The file is `page_key.json` / `page_key.csv`.

## 1. What is here

| Path | What it is |
|---|---|
| `PROTOCOL.md` | The binding procedure for the section agents: rules, reading steps R0 to R7, evidence tiers, the intent-versus-damage rule, budgets, output schema, the audit relay, the structured return. |
| `briefs/` | One brief per lane (S1, S2, S3, S4, S5V, S5E, S6A, S6B): register types and targets with **no** numeric expectations; the numeric hypotheses live in separate `*_expect.md` files that an agent opens only after its blind read of a page is saved. `plan.json` is the chunk plan (single source of truth). |
| `sections/` | The eight lane directories (`pages/`, `audit/`, `chunk_returns/`, `scripts/`, `lane_notes.md`), empty of readings. |
| `tools/` | `crop.py`, `enhance.py`, `pagelog.py`, `audit.py`, `dresden_kit.py` (integer-only CRAM kit that runs the contract gate), `register_facsimile.py` (Förstemann plate to SLUB photograph), `facsimile_geometry.py`, `lane_state.py`, `registration_table.csv`, the `README_*.md` files, `READY_*.json`, `requirements_venv_freeze.txt`. |
| `tests/` | The 159 tests (crop, kit, pagelog, register, lane_state). |
| `workflow/` | `relays.js`: the eight-relay decode launcher (one fresh reader per chunk, blind read first, audit of the previous chunk from chunk 2, resumes from the files on disk, stops cleanly when the platform refuses work). `mock2.mjs` is its test harness and `mock2_results.txt` the output of its six scenarios. **Not launched.** |
| `analysis/` | `ledger_repro/` (Gate A), `f4_rerun/` (node F4), `edge_loss/` (table, flagged regions, overview), `registration/` (logs and the 74 `reg_FNN.json` sidecars), `t3_mutation/`, `vision_pilot/`, `t2_exploration/`, `scripts/`, `test_run_2026-12-27.txt`. |
| `provenance/` | `acquisition/` (the scripts that fetched the photographs and the plate PDFs and built the page map) and `hashes/` (sha256 of every photograph and plate, and the WDL-to-SLUB sheet map). The images themselves are **not** in the repository. |
| `prior_session/` | Read-only copies of four files the owner supplied from the previous session (report, log, white-field ledger, image-source note). Gate A uses the ledger; agents in the blind pass are told not to open this directory. |

Floating point: `crop.py`, `enhance.py`, `register_facsimile.py` and the T2 analysis scripts
use OpenCV and NumPy floating point to measure photographs. None of them is a CRAM path.
`dresden_kit.py`, the CRAM side, is integers only, and its tests lint it for floats, Garner,
mixed radix, DynCRT and the Fermat inverse.

## 2. What is not done

1. **The decode**: 0 of 78 pages. Everything the protocol is built to produce is absent: page
   records, CRAM chain checks on reads, numerals, sign identities, pictures and counts.
2. `REPORT_T2.md`, the plate-versus-photograph concordance (PALE-1) and `tools/READY_T1.json`
   were not written (the data behind them is in `analysis/`).
3. Fills from the Förstemann plate: none made. Of the 25 flagged pages, 18 can proceed under the
   fill rule (flagged edge, plate status `OK`, ink in the plate there); pdf 1, 24, 49, 51, 78
   are blocked by their WEAK status until a manual landmark registration; pdf 31 and 64 have no
   plate.
4. Nodes from the previous session's report: F1 (read the other 31 candidates at lifts 6 and 7),
   F3 (star-tower anchors 1333 and 1,775,557), F6 (the step 21 from sigma on lane 37, no
   Bernoulli numbers) and F7 (station days from 9.9.9.16.0 against an ephemeris) are PENDING.
   F2 passed and F4 now passes (above); F5 is set aside. The 66.7 KB solo report's own nodes
   (D1 to D16) were read but not re-run here.
5. The verification and synthesis pass after the decode (blind re-read sample, cross-section
   consistency, completeness critic), and a pooled results document.

## 3. Tension and friction, as tests

| Node | What presses | Test | Gate | Status |
|---|---|---|---|---|
| N1 | The decode needs about 45 chunk agents; the platform's 5-hour usage limit stopped the preparation workflow on 26 Dec 2026 ("You've hit your 5-hour limit · resets 10:40am (UTC)"). | `workflow/relays.js` probes with a trivial agent after any failed chunk agent and stops every lane if the probe fails. `node workflow/mock2.mjs` with `SCEN=D` simulates it. | `SCEN=D`: `stopped true` after one probe, 17 agent calls in all, no new chunk launched after the stop (`workflow/mock2_results.txt`). Then a real run resumes from `lane_state.py plan`. | Mock PASS; real run PENDING |
| N2 | The owner asked for six agents; the plan has eight relays, because S5 (pdf 49 to 63) and S6 (pdf 64 to 78) hold about twice the register density of S1 to S4 (my estimate) and were split into two relays each. | After chunk 1 of every relay, compare page-record coverage per relay and the audit agreement; rerun a thinner relay with smaller chunks. `args.lanes` lets the same script run any lane set. | Equal coverage per page across relays. | OPEN: decision for the owner (six agents, eight relays, or three pairs) |
| N3 | The 11 WEAK plates fail only the ink-overlap ratio (a threshold of mine: 3 times the wrong-page control); five of them sit on flagged cut edges. | Register those five with `register_facsimile.py --manual --landmark`, or show the ratio is the wrong gate for plates with heavy colour (the Venus pages F46 to F49 are four of the eleven). | Status `OK` under the stated rule, or a written change of rule. | PENDING |
| N4 | The white-alternation result depends on the white threshold: it holds at mn 180 to 210 and fails at 220. | Already run (`analysis/f4_rerun/`). The finding is stated with its threshold range, not as threshold-free. | n/a | MEASURED |
| N5 | Many scripts and tests hard-code the session scratchpad path, so the repository does not run elsewhere unchanged. | Set `SCRATCH` in `tools/facsimile_geometry.py` and the other code, test and doc files that name the scratchpad (about 16 files; `grep -rIl /tmp/claude-0 tools tests analysis/scripts workflow PROTOCOL.md briefs` lists them; the sidecars and logs record it too, harmlessly), then run the test suite. | `Ran 159 tests ... OK` on a fresh checkout with the data tree rebuilt. | PENDING |
| N6 | Image rights and size: the photographs and plates were not committed. The SLUB script header states Public Domain Mark 1.0; the terms of the other sources were not checked. | Check each source's terms; if clear, add the images by hash against `provenance/hashes/`. | Every image file matches its manifest hash. | PENDING |

## 4. How to resume

The decode launches from the files on disk, so an interrupted run continues where the records stop.

```bash
cd research/dresden_cram_visual_decode
python3 -I tools/lane_state.py status          # per chunk: which pages are done, audit done or not
python3 -I tools/lane_state.py plan > /tmp/plan.json
# then run the Workflow tool with scriptPath = workflow/relays.js and args = the JSON in /tmp/plan.json
node workflow/mock2.mjs                        # harness; SCEN=A..F selects the scenario
```

Tests (need the Theory-of-the-One repository for the contract, and the data tree for the image
tests):

```bash
TOTO_REPO=/path/to/theory-of-the-one /path/to/venv/bin/python -I -m unittest discover -s tests
```

`tools/requirements_venv_freeze.txt` lists the venv the suite ran in (Python 3.13; OpenCV, NumPy,
SciPy, scikit-image, scikit-learn, Pillow, Matplotlib).

## 5. Data that is not in this repository

| Data | Size | Pinned by |
|---|---|---|
| SLUB original photographs, 78 JPEGs (3874 x 7649 px) | 369 MB | `provenance/hashes/slub_sha256.txt`; fetched by `provenance/acquisition/dl_slub.sh` |
| FAMSI Förstemann(-Schele) PDFs, 6 files | 96 MB | fetched by `provenance/acquisition/dl_famsi.sh` |
| Plates extracted from those PDFs, 74 JPEGs | 96 MB | `provenance/hashes/fors_raw_sha256.txt` (no extraction script is among the copied files) |
| WDL 11621 page images, 78 JPEGs (684 x 1350 px) | 21 MB | `provenance/hashes/wdl_raw_sha256.txt`; the source PDF's sha256 is in `prior_session/dresden_page_images_source.txt` |
| Registered plate images, 74 JPEGs | 435 MB | regenerate with `register_facsimile.py` from the raw plates and the committed sidecars |
| Venv, feature caches, crops, enhanced views | about 2 GB | regenerable |

## 6. Where the copied scratch files came from

The session's working folder was outside the repository. Small text, scripts, logs, hash
manifests and sidecars were copied in; images, caches and the venv were not.

| Repository path | Scratch origin | Not copied |
|---|---|---|
| `workflow/` | `work/wf/` (`relays.js`, `mock2.mjs`) | superseded drafts `lanes.js`, `lanes.mjs`, `mock.mjs`, `mock3.mjs`, `relays.mjs`, `default_chunks.json` |
| `provenance/acquisition/` | `bin/` | |
| `provenance/hashes/` | `shared/*_sha256.txt`, `shared/slub_map.json` | `shared/page_key.json` (identical to `page_key.json` here) |
| `analysis/t3_mutation/` | `t3/` top level | the 65 mutant copies in `t3/mut/` (regenerate with `mutate.py`) |
| `analysis/vision_pilot/` | `work/pilot/` | |
| `analysis/registration/` | `work/reg/`, `work/regrun/`, `shared/fors_registered/reg_F*.json` | the 74 registered plate images |
| `analysis/t2_exploration/` | `work/t2/` top-level `.py`, `.txt`, `.log` | pickles, masks, caches; `b_stdout.txt` is byte-identical to `analysis/f4_rerun/f4_rerun_output.txt` |
| `analysis/test_run_2026-12-27.txt` | the full-suite run of 27 Dec 2026 | |
| `tools/requirements_venv_freeze.txt` | `pip freeze` of the venv | |

Also left out: `work/dev/` (builder copies, identical to `tools/` and `tests/` except one
`sys.path` line in an older `test_pagelog.py`), `work/side_by_side_F47.jpg` and `work/enh/`
(viewing aids), `harness_x/` (the owner's uploaded Ramanujan harness, extracted: not session
work), the owner's uploads, the separate Theory-of-the-One checkout (unmodified), and the
session transcript.

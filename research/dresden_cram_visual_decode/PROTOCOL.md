# PROTOCOL: CRAM-informed visual decode of the Dresden Codex (26 December 2026)

Read this whole file before you touch a page. It is the shared briefing for the six section lanes (S1 to S6; the two densest, S5 and S6, each run as two parallel relays). Your lane brief (`R/briefs/<lane>.md`) says which pages are yours, the register types to look for and what to transcribe. The numeric hypotheses and earlier reads for your pages are in `R/briefs/<lane>_expect.md`, which you open **only at step R4** (section 4), after your blind read of that page is on disk. This file says how everyone reads.

`R` = `/home/user/dccms/research/dresden_cram_visual_decode`  
`SP` = `/tmp/claude-0/s/781055622031/scratchpad`  
`PY` = `$SP/venv/bin/python` (cv2, scipy, skimage, PIL, numpy; use `-I` whenever a script reads image files)

---

## 0. What this is, in plain words

The owner (Anthony Diaz, "Acid") holds that the Dresden Codex pages are registers of a state machine and that his CRAM system (the repository Theory-of-the-One) was reverse-engineered from the codex and tells us what to look for. The working model, which this pass **tests and never assumes**:

- A **state** is a pair: a red **coefficient** 1 to 13 and a **day sign** (one of 20 names). 13 and 20 are coprime, so a state is a point of the 260 count.
- A black **step** d between two states moves both lanes at once: coefficient + d (mod 13), sign + d (mod 20).
- Numbers beyond a bar-and-dot digit are written in **places** (1, 20, 360, 7200, 144000, then times 20 each), with a red shell glyph for an empty place.
- The pages also carry pictures (figures, chains, serpents, dotted streams, framed pictures on red, cream and blue grounds). Count what can be counted; interpret nothing.

You read the page **first**. The rule is then a test of your reading and a guide to where to look next. It is never a source of reads. A read that exists only because the rule asked for it is `INFERRED`, a different thing from a read (section 5).

The goal is a transcription that is *traceable* (every read points at pixels), *graded* (every read says how it is known) and *tested* (every chain says how often the rule holds against how often chance would give it). Findings are sized to the evidence: "k of n links consistent; chance per link 1/260; exact tail p" and nothing larger.

## 1. Binding rules

1. **Integers only on every CRAM path.** Use `R/tools/dresden_kit.py` (stdlib, integers) for every check. No float literals, no `float()`, no `/` true division in code you write for CRAM-facing arithmetic. Image measurement code (pixels, colours) may use floats; label any figure it produces `MEASURED (float baseline)`.
2. **Not used, and never introduced:** Garner, mixed radix, DynCRT, Fermat inverse (`pow(x, m-2, m)`), a stored K, an epoch or rollover counter, a number-line running sum followed by reduction. Where an inverse is needed use `pow(a, -1, m)`. In the 260 read the inverse is the inspection value u = 20^-1 mod 13 = 2.
3. **Controls first.** The first thing each agent does is `dresden_kit.run_gate()` and print the result. The four contract controls (T05 incompatible pair, T08b single-tray step, O8 foreign splice, T03f off-by-one defect) must pass. If any fails, stop and return `BLOCKED: contract gate` with the printed output. Never improvise around the contract. Do not change the declared configuration `Config(sisters=(34, 57, 115, 203, 341, 481, 584), extension=(17, 19))`.
4. **Vocabulary.** Say **wrong** for an incorrect technique and **off by one** for a correct application that is missing a piece. Never swap them. A misread numeral is "a misread", not "wrong".
5. **Images.** Every image claim needs the unaltered source image and its sha256. `crop.py` writes crops with sidecars that carry the sha256. Enhancement is allowed only through `enhance.py` (named transform, fixed parameters, sidecar), and a read taken from an enhanced view gets the tier suffix `(enh:NAME)`. Keep the source untouched, always.
6. **Truthful evidence.** If you cannot read a cell write `UNREADABLE` (with place and shape, not a cause) or `NO_READ(pale)`; never fill a cell so that a chain passes. A failed or skipped check is reported as failed or skipped, with the output.
7. **Fences.** Write only inside your lane directories (section 9) and `SP/work/<your lane>/`. Do not run git. Do not edit `R/tools/`, `page_key.json` or any input image; if a tool is broken, report it in `tool_issues` and work around it in your lane's own scripts. No network. Do not put the owner's name, project or any personal detail anywhere outside this repository.
8. **No remembered "standard values" as reads.** Epigraphic knowledge may be used to name a glyph shape, and to write an *expectation* before you read (label it `expected`, section 4 step R1). Do not recall the Venus table, the eclipse table or any serpent number and write it as a read. Published values are comparison material for step R4 only.
9. **Exact output.** Every page report (`pdf_NN.md`) contains the verbatim printed output of `run_gate()` (once per agent), of each `chain_check` and each shuffle control. Do not paraphrase numbers.

## 2. Tools

Authoritative syntax: `R/tools/README_tools.md` (crop, registration), `R/tools/README_pagelog.md` (PageLog, audit, enhance: **read it, it has a worked example**) and `R/tools/README_kit.md` (kit). If this section and those READMEs differ, the READMEs win.

```bash
SP=/tmp/claude-0/s/781055622031/scratchpad; R=/home/user/dccms/research/dresden_cram_visual_decode; PY=$SP/venv/bin/python
# navigation sheet (alters pixels, never evidence): 4 rows x 2 cols tile grid with the SLUB roi of every tile printed
$PY -I $R/tools/crop.py --page 50 --src slub --tilesheet 4x2
# evidence crop, SLUB pixels, unaltered, with coordinate ticks (default scale: largest integer shrink so the long side is <= 1400 px)
$PY -I $R/tools/crop.py --page 50 --src slub --roi 300 900 1700 2300 --ticks
# the same place on the Forstemann plate registered into the SLUB frame, and photo | plate side by side
$PY -I $R/tools/crop.py --page 50 --src fors_reg --roi 300 900 1700 2300
$PY -I $R/tools/crop.py --page 50 --src pair --roi 300 900 1700 2300
# enlarge a small numeral (integer ratio, bicubic; adds no information, only helps the eye)
$PY -I $R/tools/crop.py --page 50 --src slub --roi 420 1010 620 1210 --scale 4 1
```

Each crop command prints two lines: the image path and the sidecar path. You then view the image with the Read tool on the image path.

Kit (stdlib, integers):

```python
import sys; sys.path.insert(0, R + '/tools'); import dresden_kit as k
print(k.run_gate())                              # the four controls; once per agent, print verbatim
k.name260(t) -> (coef, sign_idx)                 # day 0 = 4 Ahau
k.position260(coef, sign_idx) -> t               # the K1 read: r=(g+1)%20, s=(c-4)%13, K=((s-r)*2)%13, t=r+20K
k.step_syndrome(prev, step, nxt) -> (r, s)       # r = sign residual mod 20, s = coefficient residual mod 13; states are (coef 1..13, sign_idx 0..19)
k.diagnose_step(prev, step, nxt) -> dict         # verdict: consistent / sign_lane_only / coef_lane_only / single_numeral_slip / displacement
k.chain_report(states, steps)                    # per-link diagnosis and counts
k.shuffle_control(states, steps, trials, seed)   # steps permuted among positions; counts consistent links per trial
k.binom_tail_exact(n, k, p_num, p_den)           # exact fraction
```

Sign indices (0 to 19): Imix Ik Akbal Kan Chicchan Cimi Manik Lamat Muluc Oc Chuen Eb Ben Ix Men Cib Caban Etznab Cauac Ahau. Month names (Haab): Pop Uo Zip Zotz Tzec Xul Yaxkin Mol Chen Yax Zac Ceh Mac Kankin Muan Pax Kayab Cumku Uayeb.

`R/tools/pagelog.py` is the **only** way you write page records (section 9): it enforces the schema, keeps your blind reads immutable, runs `chain_check` (state chains: coefficient lane, sign lane, joint) and `sum_check` (written totals against written steps) for you. Numbers that need more than one bar-and-dot digit are `placeval` cells or `number` records, and may be used as steps in a chain.

## 3. Pages, frames, coordinates

- Pages are named `pdf NN [Fxx]`: PDF page n of the WDL facsimile. pdf 1 to 28 = F1 to F28; pdf 29, 30, 31 and 64 are unnumbered pale leaves (no plate); pdf 32 to 63 = F29 to F60 (F = pdf - 3); pdf 65 to 78 = F61 to F74 (F = pdf - 4). Sheet n of the SLUB photographs = pdf n.
- **Canonical frame: SLUB pixels**, x 0 to 3873 right, y 0 to 7648 down. A leaf is portrait, about 3874 x 7649 px. WDL (x, y) x (5.6637, 5.6659) = SLUB. Every ROI you record is in SLUB pixels, `[x0, y0, x1, y1]`.
- The Forstemann plate is the 1880 photochromolithograph. It is a **line-work and shape** witness. Its colours are the lithographer's (green where the photograph shows blue, yellow where it shows cream). **Colour is always taken from the photograph.**
- `R/page_key.json` lists every page (paths, hashes of prior ledger, prior-reading text). The prior reading text is a hypothesis about layout, not a transcription: most almanac pages were "inventory by layout" only.

## 4. The reading procedure (every page, in this order)

**R0. Once per agent.** Run the gate. Read `R/sections/<your lane>/lane_notes.md` (carry-forward from the previous agent in your lane). If you are chunk 2 or later, run the audit (section 10) before you read any new page.

**R1. Survey (no reads yet).** Open the tilesheet, then view the page at about 1/4 scale in tiles. Look up your page in `R/analysis/edge_loss/edge_loss_table.csv` if it exists (section 6). Write the **zones**: rectangles in SLUB px with a type from `ZONE_TYPES` (`sign-numeral table`, `numeral row`, `place-value column`, `glyph text block`, `picture`, `frame`, `ornament`, `pale field`, `edge`, `other`), a plain description **by place and shape**, and the ground colour from the photograph. You may write an `expected` register **type** (not values) from your brief, in a field separate from the description. Count rows and columns of every table and every column of every strip exactly, at this step, and write the counts into the zone descriptions. Save the survey (`PageLog.zone(...)`, `save()`).

**R2. Blind read.** Zone by zone, from the **photograph only** (`--src slub`; no plate, no prior reading, no reference file open). Enlarge until each numeral is at least 150 px tall and each sign at least 250 px tall in the image you view.
- Numerals: bars (5 each), dots (1 each), the shell glyph for 0; ink colour (red or black). Count dots and bars **twice**, at two different crops, and write both counts in `note` when they differ; a disagreement caps `conf` at 3.
- Signs: write the sign name from `SIGNS`, or `?` with up to three candidates, and a **shape descriptor** in plain words so a later reader can verify the identity (for example "face in profile, curved band across the brow, three dots above").
- Order: read all numerals of a register first, then its signs. Log each cell with `PageLog.cell(...)` as soon as you have read it. The `blind` value is set at the first write and cannot change.
- `conf`: 5 unambiguous at 1:1; 4 clear with a small doubt; 3 readable with a plausible alternative (list it in `alt`); 2 a guess; 1 barely there.
- **Do not compute any rule prediction during R2.** If you notice the chain "not working", note nothing yet.

**R3. Rule run.** Build the chains the page offers: along a row of states with steps between them; down a column where the steps are implied by totals; across page joins. Use `PageLog.chain_check(...)`. It reports, **separately**, the coefficient-lane test (s = 0, chance 1/13 per link), the sign-lane test (r = 0, chance 1/20 per link) and the joint test (chance 1/260 per link), the exact binomial tail of each count against chance, and a shuffle control. Print its output verbatim into the page report. The lanes are independent witnesses: the coefficient lane tests your **numeral** reading alone; the sign lane tests your **sign** reading given the numerals; the joint count is their conjunction.

**R4. Independent re-look.** Only now may you open reference material (section 11), including your lane's `R/briefs/<lane>_expect.md`. For every failing link and every cell with `conf` <= 3 take a **new** crop at a different scale and offset (and `--src pair` for shape), write the new read into the log first (`PageLog.relook(cell, read2, crop_ref)`), and only then compare it with R2 and with the rule's suggestion. A change to `read` is accepted only through `PageLog.revise(...)`, which demands a `support` string naming the independent evidence (new crop, plate shape) and records whether the rule had suggested the new value. If the re-look reproduces your R2 read, **keep it** and mark the link `UNRESOLVED_DEVIATION`: that is a result (a written deviation, a scribal slip, or a different register type), not an error. `INFERRED` values never overwrite reads; they sit in `inferred` beside them (`k.rank_completions` may propose them).

**R5. Pictures and counts.** For each picture record its ROI, a plain description of shape and colour, and the counts of countable items (chain links, beads, discs, dots, bulges, strands, rings with dots per ring) with a `count_alt` range when unsure. Count at an enlarged crop. Interpret nothing. Note what stands next to each countable item (the nearest numeral, its value).

**R6. Edge fill (only where the edge table says so).** If your page has an EDGE_LOSS edge with a fillable region (section 6), read the region from the **registered plate** (`--src pair`) into cells with tier `READ+FORS(fill)`, listing the region ROI in `fills`.

**R7. Write up.** `PageLog.finalize()` writes `pdf_NN.json` and computes the page summary. Then write `pdf_NN.md` (section 9), append to `lane_notes.md`, and move to the next page. After **every** page you must have written both files; a page left half read is `status: partial` with `not_done` listed.

## 5. Evidence tiers

| Tier | Meaning | May be used for |
|---|---|---|
| `READ` | seen on the photograph (SLUB), independent of the rule | everything; the primary evidence set A |
| `READ+FORS` | strokes are present on the photograph but a shape needed the plate to name it | evidence set A, flagged |
| `READ+FORS(fill)` | content lies wholly in an edge region the photograph lacks; read from the registered plate | evidence set B (A plus fills), always reported separately |
| `FORS_ONLY` | the plate shows a mark where the photograph shows a pale ground, noted as an observation about the plate | never counted as support; recorded in `fors_notes` |
| `INFERRED` | only the rule supports it (a single completion that fits the chain) | listed as a proposal; never counted as support |
| `UNREADABLE` / `NO_READ(pale)` | no read | chains skip the links that touch it |

Chain statistics are reported in three sets: **A** (READ and READ+FORS only), **B** (A plus fills), **C** (B plus FORS_ONLY and INFERRED, as proposals only, never counted as support).

## 6. Intent versus damage (the owner's framing, applied)

The owner's instruction for this pass: *assume everything but the obviously completely missing edges on a select few pages is artist intent*, and use the Forstemann facsimile where necessary to fill missing edges. So:

1. **Pale, white, smudged-looking or faint areas in a page interior are register content.** Describe them by place and shape ("a white field covering the left half of the middle register, with three vertical streaks near its upper edge"). Do not call them damaged, worn, faded, lost or erased. Read what is visible. Where a cell sits in a pale field and shows nothing, write `NO_READ(pale)`.
2. **The plate in a pale field.** If the registered plate shows strokes where the photograph is pale, record it in `fors_notes` as an observation about the plate (`FORS_ONLY`), with the ROI. It does not change the premise, it is not a read, and it is not counted as support. It feeds a measurement (node PALE-1: how often the 1880 plate and today's photograph agree about what lies under white fields), not a verdict.
3. **Missing edge.** The only place the word "missing" is used: the leaf outline is cut, strokes run into the cut, and `edge_loss_table.csv` flags that edge (or, if the table does not yet exist, your own survey shows the same plainly). The fill rule applies only there, and only where the registered plate has ink in the cut region.
4. **Tension, stated once and carried as a test.** Earlier notes in this repository (the 16 December colour and shell notes) use words such as "worn" for some picture elements; and the published literature attributes some pale areas to the 1945 flood. The owner's rule governs this pass. Your reports use the owner's vocabulary, and PALE-1 (T2) measures plate versus photograph concordance without arguing either side.

## 7. What the CRAM checks mean, and how not to fool yourself

- A random link passes the joint test with chance 1/260, the coefficient lane alone 1/13, the sign lane alone 1/20. `chain_check` prints the exact tail probability of your count, and a shuffle control (steps permuted among positions with states fixed).
- Syndrome (r, s) of a link: r = (sign1 - sign0 - step) mod 20, s = (coef1 - coef0 - step) mod 13. A single numeral miscount of delta gives a displacement D = -delta. s = 0 with r != 0 points at a sign misread; r = 0 with s != 0 at a coefficient misread; a half turn of 130 shows only on the sign lane. Use this to decide **where to look again**, not what to write.
- **The rule can suggest, never decide.** A change to a read needs independent support from pixels (R4). A page whose reads all pass because you edited them to pass is worth nothing; the `blind` values are kept so that the difference between your blind pass and your final pass is itself a reported number (`r4_changes`).
- The coefficient lane is "held" when a step is 0 mod 13 (13, 26, 52, 65, 78, 130...); the sign lane is held when a step is 0 mod 20 (20, 2920...). A held lane that is rewritten after every step is a per-step check; record whether it is rewritten.
- `k.position260(coef, sign_idx)` gives the day's place in the 260 (the K1 read: one subtraction and one multiplication). Use it for dated cells and for page joins. `k.place_value(places)` for numbers in place notation (highest place first).
- Say what a result is, at its size: "9 of 11 links consistent on both lanes (chance 1/260 per link; exact tail 3.1e-18 written as the fraction the kit prints)" is a result. "The codex is a state machine" is not something one page decides.

## 8. Budgets

- Per page: aim for 20 image views, hard cap 40 (dense pages named in your brief: cap 60). One view = one crop or sheet you open with Read.
- Per agent: write results to disk after every zone (`save()`); on reaching about 80 percent of your context, finish the page you are on, write `partial` status for the rest, and return. A short honest partial beats a long invented complete.
- Image work that needs a loop (for example counting stroke pixels) goes in a script in `SP/work/<lane>/`, not by eye.

## 9. Output files and schema

Your lane directory: `R/sections/<lane dir>/` (given in your brief). Inside it:

```
pages/pdf_NN.json        full record (PageLog)          pages/pdf_NN.md   human report
lane_notes.md            carry-forward notes (append)    audit/audit_chunk_K.json   audit reads and compare output
chunk_returns/chunk_K.json   your structured return, also given as your final message
scripts/                 your own analysis scripts
```

`pdf_NN.json` top-level keys (all required, may be empty lists; `sum_checks` is added when you use it): `pdf`, `label`, `section`, `agent`, `status` (`survey` | `read` | `done` | `partial`), `source` (SLUB path and sha256, plate path and sha256 or null), `edge` (table row or your survey), `zones`, `cells`, `chains`, `numbers`, `pictures`, `fills`, `fors_notes`, `reference_comparisons`, `r4_changes`, `tests` (DAG nodes), `tensions`, `open`, `summary`, `not_done`. `PageLog` validates: ids unique, tiers and kinds in the allowed sets, ROIs inside 0..3873 x 0..7648, `blind` present for every `READ*` cell, `support` present for every revision, chain cells exist.

`pdf_NN.md` (results first):
1. **Result in five lines**: what the page is (by place and shape), how many cells read by tier, chains and links consistent (coefficient lane, sign lane, joint) with chance and exact tail, anything new.
2. **Cells table** (compact): id, ROI, kind, blind read, final read, tier, conf.
3. **Exact output block**: verbatim `chain_check` and shuffle-control output.
4. **Pictures and counts.**
5. **Reference comparison** (only what you did in R4; each difference as `corrected: ref said X, photo shows Y (evidence ...)`; never "refuted").
6. **Tensions and test nodes**: each friction point or hedge as a node (id, claim, test, inputs, gate pass/fail, status, next action).
7. **Not done.**

## 10. Relay, audit and carry-forward

Your lane is a **relay**: a chain of fresh agents, each owning 2 to 4 pages. Each agent leaves `lane_notes.md` for the next with: the scribe's numeral habits and glyph forms you learned (with ROI references), conventions you adopted, the running state of any chain that continues onto the next page (last state and step, with ROI), open questions, and what to look for next.

**Audit (chunk 2 and later, before any new page).** Reader agreement is measured, not assumed:
```bash
python3 -I $R/tools/audit.py select --lane <lane dir> --chunk K    # prints 8 cell ids and ROIs only (no reads) from the previous chunk
```
For each, take your own crop, read it blind, write your answers to `audit/audit_chunk_K.json` (`{"cell id": {...read...}}`), then run `audit.py compare --lane <lane dir> --chunk K`. Report the agreement count in `lane_notes.md` and in your return. A disagreement is not an error to hide: re-look at that cell at another scale, say which reading the crops support, and open a test node.

## 11. Reference material (open only after R2 of that page is on disk)

| Material | Use |
|---|---|
| `R/briefs/<lane>_expect.md` | numeric hypotheses, earlier reads and open items for your pages (opened at R4 only) |
| `R/prior_session/*` and `R/page_key.json` | white-field ledger, the earlier Venus rows |
| `research/dresden_theory_of_one_reading/READING.md`, `per_page_reading.csv`, `data/stations_from_his_halfcycle_zip.csv` | the owner's earlier register reading and his eclipse-station transcription |
| `research/dresden_codex_pieces/chain_items.csv`, `CHAIN_BOUNDARIES.md` | chain items (picture counts at register boundaries) |
| `research/dresden_shell_tool/notes/survey_*.md`, `sweep/pdf_NN.json`, `data/*.csv` | earlier surveys of shell objects, dot-ringed icons and red shell glyph locations |
| `research/dresden_monuments_registers/data/codex_values.csv` | published values attributed to the codex (epigraphic; comparison only) |
| `research/dresden_color_lanes/*` | colour measurements |

All of this material is earlier work or published context. Where your photograph disagrees, the entry is **corrected and noted** and the work continues; nothing is dismissed.

## 12. Hedges become test nodes

Whenever you would write "perhaps", "may", "seems": write a node instead. Template: `{id, claim, test, inputs, gate (pass and fail stated), status (PENDING | PASS | FAIL | BLOCKED), next}`. Make the test one you can run now where possible (a second crop, a count at another scale, a chain test with a stated chance), and run it before you return. A FAIL names what it failed to show and what it builds toward. Friction with a known result or practice is named once, specifically, and carried as a node, and you keep going.

## 13. The structured return (your final message, also saved as `chunk_returns/chunk_K.json`)

```json
{"lane": "S5", "chunk": 2, "pages_done": [51, 52], "pages_partial": [], "gate": "printed run_gate output (verbatim)",
 "findings": [{"page": 51, "label": "OBSERVED|MEASURED|ARITHMETIC|HYPOTHESIS_ACTIVE|SPECULATIVE", "text": "..."}],
 "cram_checks": [{"page": 51, "chain": "C1", "links": 12, "coef_ok": 12, "sign_ok": 11, "joint_ok": 11, "exact_tail_joint": "a/b"}],
 "numbers": [{"page": 51, "id": "...", "places": [9, 9, 16, 0, 0], "value": 1366560, "tier": "READ"}],
 "audit": {"asked": 8, "agreed": 7, "disagreed": ["cell ids"]},
 "conflicts": [{"page": 51, "cell": "...", "blind": "...", "reference": "...", "resolution": "..."}],
 "tensions": ["..."], "tests": ["node ids"], "files": ["paths"], "tool_issues": [], "not_done": []}
```

Everything in `findings` carries one of the six labels. No finding is larger than its evidence.

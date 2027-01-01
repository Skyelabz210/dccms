# `research/`: the reading and the investigation materials

Updated 1 January 2027. Nothing here is part of the Rust workspace build.

## Layout

```
research/
  dresden_theory_of_one_reading/     current reading, 16 Dec 2026
    READING.md                       the reading, with its tags and open items
    per_page_reading.csv             all 78 pages
    catalog_and_predictions.csv      28 function families, predictions written before the pages were opened
    checks/                          exact-integer scripts and their printed output
    data/                            eclipse stations from his half-cycle audit; Lean declaration catalog
    scripts/                         table writers
  boundary_orbit_theorem_2027-01-01/ the boundary orbit B_k = M^k - 1 projected onto a sister, 1 Jan 2027
    THEOREM.md                       star homomorphism, projection theorem with proof, 47 / 47 / 27,723 states, Codex tests
    PREREG.md                        predictions written before the scripts, hashed
    scripts/, outputs/               exact-integer checks, the contract run, the Codex tests and their printed output
    lean/                            Lean 4 statement (not compiled)
  starlift_venus_2026-12-31/         the Venus correction on the star lift, 31 Dec 2026
    PAPER.pdf, PAPER.md              the discovery, proofs, page readings, frictions with their tests
    SOURCES.md, CORRECTIONS.md       what each source says; fixes to earlier texts; matches in quarantine
    OUTPUTS.md, scripts/, logs/      exact-integer scripts and their printed output
    PREREGISTRATION*.md              predictions written before each run, hashed
    images/, inputs/                 unaltered WDL page images; the white paper and its verifier
  dresden_codex_pieces/              16 Dec 2026
    CODEX_PIECES.md                  the codex parts of his monograph, as registers, with status
    CHAIN_BOUNDARIES.md              chain items and the F27-F28 sled tested at register boundaries
    chain_items.csv                  one row per item
    checks/                          exact-integer scripts and their printed output
  dresden_monuments_registers/       monument number blocks in the codex's registers, 16 Dec 2026
    PREREGISTRATION.md               predictions written before the scripts
    REPORT.md                        results with chance levels, in exact integers
    data/                            every carved value with its source link; codex long numbers
    scripts/, checks/                the tests and their printed output
  dresden_color_lanes/               color lanes and eclipse light, 16 Dec 2026
    REPORT.md                        predictions (written first), verdict per color lane, eclipse-light model, page map
    *.csv                            per-leaf, per-numeral and per-page tables
    scripts/ checks/ data/           exact-integer and exact-fraction code, 20 checks, JSON results
    sources/                         CIE tables, eclipse and pigment sources, each with its URL
  dresden_cram_visual_decode/        page-by-page visual decode on the CRAM contract, 27 Dec 2026 (UNFINISHED: the decode itself is not run)
    README.md                        status, exact results, what is not done, how to resume
    PROTOCOL.md, briefs/             the reading procedure for the section agents; lane briefs and chunk plan
    tools/, tests/, workflow/        crop, registration, page log, integer CRAM kit, lane state; 159 tests; the relay launcher (not launched)
    analysis/, provenance/           ledger reproduction, F4 rerun, edge-loss table, plate registration, mutation battery; hashes and fetch scripts (no images)
  universal_transport_2026_11_13/    cross-repository synthesis, 13 Nov 2026
    README.md                        session synthesis and navigation
    CLAIM_LEDGER.md                  claim, evidence and status map
    QUESTION_LEDGER.md               research questions, in priority order
    MISSED_CONNECTIONS.md            structural links the session exposed
    IMPLEMENTATION_AUDIT.md          audit of the code as it stood
    FORMAL_SCOPE.md                  proof inventory
    SOURCE_MANIFEST.md               pinned sources
    experiments/, evidence/          verify_transport.py and its record; the shadow and GCD resolution
  dresden_hcrm/                      research-control packet, 16 Jun 2026
    00_project_control/SESSION_INTEGRATION_REPORT_20260616.md
    01_dag/INVESTIGATION_DAG.md      gates G0–G6
    03_skills/codex_natal_fields_checklist.md
    data/seed/period_prime_residue_seed.csv
  hcrm_app/                          natal-chart UI prototype (float JavaScript; UI only)
```

## The current reading

[`dresden_theory_of_one_reading/READING.md`](dresden_theory_of_one_reading/READING.md)
reads the codex page by page with Theory of the One as a source of insight, the
pages deciding. Its tags: **[his]** his words or files, **[pixel]** read from the
WDL facsimile, **[check]** an exact-integer script in `checks/`,
**[epigraphic]** a published codex value not re-read from the page, **[mine]**
Claude's interpretation, never his rule. Summary and status per finding:
[`../README.md`](../README.md#the-current-reading).

## The monograph's codex pieces and the chain boundaries

[`dresden_codex_pieces/`](dresden_codex_pieces/) holds the codex parts of his
monograph *The Prime Family as Forced Role Structure*, each with a status
(checked, open, superseded), and the test of the chain-link items, the F25–F28
staffs and the F27–F28 sled as operations at register boundaries. Summary:
[`../README.md`](../README.md#the-codex-pieces-of-his-monograph-and-the-chain-items-at-register-boundaries).

## The June 2026 packet

`dresden_hcrm/` was uploaded on 16 June 2026 as a research framework and
evidence-capture system. Its framing ("not a Dresden-to-CRAM bridge … CRAM and
CVM residue language are used only as diagnostic detectors") is superseded by
his 16 December statements: K-Elimination came out of the codex, and the codex
is one universal state machine (see [`../HISTORY.md`](../HISTORY.md)). The field
checklist and the period-residue seed table remain useful inputs. Its gates
G0–G5 and the tags `[USER-PROVIDED]`, `[UNRELIABLE]`, `[DIRECT-OBS]`,
`[FORMAL-VERIFIED]` are the June scheme; the current reading uses its own tags
and the statuses checked, open and superseded.

## The HCRM prototype

`hcrm_app/prototype/` computes chart positions in floating-point JavaScript.
Under A1 it is a UI concept only; integer-arcsecond input would be needed
before any of its output is used. See [`hcrm_app/README.md`](hcrm_app/README.md).

## Rules carried from the workspace

- A1: no floating point in any load-bearing path.
- A2: no Garner or mixed radix in residue space; K is derived where it is read.
- Safe Basis {2, 3, 5, 7, 11, 13} stays whole.

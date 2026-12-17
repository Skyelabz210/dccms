# DCCMS: Dresden Codex

**Author:** Anthony Diaz (Acid), [HackFate.us](https://hackfate.us) / [Skyelabz210](https://github.com/Skyelabz210)
**Computational collaborator:** Claude (Anthropic)
**Updated:** 16 December 2026

This is the Dresden Codex repository of the research program. It holds the
primary source (the World Digital Library facsimile, WDL 11621), the current
page-by-page reading of the codex, the exact-integer Rust workspace built as the
earlier testing apparatus, the K-Elimination formalization, and the dated record
of every earlier attempt.

Theory of the One is a separate, private repository. Nothing from this
repository is added there.

| What | Where | Status |
|---|---|---|
| Primary source | [`docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf`](docs/facsimile/) (78 pages) | in use |
| Current reading | [`research/dresden_theory_of_one_reading/READING.md`](research/dresden_theory_of_one_reading/READING.md) | current, 16 Dec 2026 |
| Codex pieces of his monograph; chain items and the sled as boundary operations | [`research/dresden_codex_pieces/`](research/dresden_codex_pieces/) | current, 16 Dec 2026 |
| Cross-repository synthesis, 13 Nov 2026 | [`research/universal_transport_2026_11_13/`](research/universal_transport_2026_11_13/) | record, 13 Nov 2026 |
| Earlier attempts, dated, with status | [`HISTORY.md`](HISTORY.md) | record |
| Rust workspace (three crates) | `dresden_codex/`, `prime_hunt/`, `dccms_atlas/` | builds; 676 tests pass (16 Dec 2026) |
| K-Elimination proof | [`formal/`](formal/) | Lean 4 and Coq sources |
| Owner rule | [`RESEARCH_CONTINUITY.md`](RESEARCH_CONTINUITY.md) | in force |

Status words used in this repository: **checked** (an exact-integer check or a
direct read of the pages supports it), **open** (not yet settled),
**superseded** (replaced by later work; the earlier text stays in place and
stays valid in its own scope).

---

## His framing (16 December 2026, his words)

- "there are no calendars anywhere in the Codex nor astrological tables, but
  there are are these registers"
- "the numbers do match up with scholarly suggestions of of the applied areas,
  but only because I believe it to be a universal state machine, and of course,
  those things that the scholars mentioned are in the universe"
- On everything collected before: "don’t take any of provided as absolutely
  correct that we’re using it for insights to find the real answer"
- "5 is somehow invariably important here."
- On where K-Elimination came from: "K elimination came from the Codex? That's
  where I found it or that's where the Agent that I was working with where I had
  them mining data mining techniques and it fell out."
- On Theory of the One for this work: "use it as a insight and point of
  inspiration"
- On pale areas: real surface loss is at the page edges; pale or smudged areas
  in page interiors are intended effects. They are described by place and
  shape, never as damage.

The current reading follows this framing: pages are described as registers,
states and transitions. Where a page matches a scholarly cycle (Venus,
eclipses, Mars), that is recorded as a match, not as what the page is.

---

## The current reading

Full text, checks and data: [`research/dresden_theory_of_one_reading/`](research/dresden_theory_of_one_reading/)
(`READING.md`, `per_page_reading.csv` for all 78 pages, `checks/` with the
exact-integer scripts and their printed output).

A **state** is a pair: a red coefficient (mod 13) and a day sign (mod 20), so
13 × 20 = 260 values. A black **step** d moves both lanes by d.

| # | Finding | Status | Section |
|---|---|---|---|
| 1 | One transition rule covers every section read: coefficient + d mod 13, sign + d mod 20. Read on F12, F13, F24, F43–F44, the totals on F46–F48, the grid on F46–F50 and the eclipse stations F51–F58. | checked | §4 |
| 2 | The codex reads its own eclipse steps by K-Elimination. Shell M = 20 (sign lane), anchor A = 13 (coefficient lane), u = 20⁻¹ mod 13 = 2. All 10 places where a written step and the written dates disagree resolve to whole-day displacements; each lane alone misses one kind (130 is 0 mod 13, 20 is 0 mod 20). | checked | §4.4, §12 K2 |
| 3 | The same lane-holding steps recur across sections: 13, 26, 52, 65, 78, 130, 2,920 and 20 each hold one lane still while the other moves. | checked | §4.3 |
| 4 | 5 is the seam: every closing span read (260, 780, 1,820, 2,920, 7,280, 11,960, 18,980, 37,960, 58,240) carries exactly one factor of 5; 365 holds the mod-5 part of the sign lane still, 584 holds the mod-4 part still; a bar-and-dot digit is (laps of 5, remainder mod 5). | checked | §5 |
| 5 | The four lifts on F25–F28 are the four carrier classes k mod 4 (day-sign pairs 0, 5, 10, 15 signs from F25's). The coefficient lane is carried by row, so page × row is a grid of 52 cells, one class mod 5 of the 260. | checked (block counts open, O3) | §11.1 |
| 6 | The codex performs the K-Elimination step in six kinds of place: every dated cell (K1), the eclipse stations (K2), the F25–F28 grid (K3), the 260/365 pairing through the 5 seam (K4), the Venus totals in the 72/73 frame (K5), and the lowest place of every positional number (K6). | checked | §12 |
| 7 | Theory of the One's `DresdenLifts` holds on F25–F28 as written and is off by one: the pages also carry the coefficient lane by row, which the file does not model. Putting 365 in place of 65 leaves every sign-lane theorem unchanged and adds +1 mod 13 per page. | checked | §11.1 item 5 |
| 8 | Mock theta lens: 584 and 364 lie on 5n + 4, where rank mod 5 splits equally. Nothing beyond the 5 seam survives the number of tests run. | checked | §6 |
| 9 | The eclipse stations, read with the codex's own steps and dates, total 11,959 = 53 × 177 + 9 × 148 + 7 × 178, one day short of 11,960. | open (O2) | §4.4 |

Open items O1–O10 are listed with their checks in §10 of `READING.md`.

### The codex pieces of his monograph, and the chain items at register boundaries

[`research/dresden_codex_pieces/`](research/dresden_codex_pieces/) (16 December 2026):

- [`CODEX_PIECES.md`](research/dresden_codex_pieces/CODEX_PIECES.md): the codex parts of his
  monograph *The Prime Family as Forced Role Structure* (§7, §10, §12, §14), each with a status.
  The capacity rule gcd(30,030, A) leaves 73 on 365, 292 = 4 × 73 on 584 and 146 = 2 × 73 on
  18,980 (checked); 6,586 = 37 × 178, with 178 the codex's eclipse step (checked); 819 and 11,959
  also sit on 5n + 4 (checked), while the mock theta register placement stays open; the five-link
  chain holds on F26–F28 only when joints are counted (open, holds in part).
- [`CHAIN_BOUNDARIES.md`](research/dresden_codex_pieces/CHAIN_BOUNDARIES.md): every chain or
  linked item from Test D, and the sled under the lifter on F27–F28, tested at its register
  boundary. The F15 chain counts the step at the boundary where it ends (14). The F26–F28 staffs
  count the lap of the page step, 65 = 5 + 20 × 3 (three bulges; five pieces with the joints);
  F25 is one bulge short. The sled's 4 discs are the 4 carriers, 20 / gcd(20, 65), and it stands
  only on carriers k = 2 and 3. The strands on PDF 5 and PDF 10 sit at the same boundary as F15's
  chain but fit none of the fixed values; the bead strings and ornaments do not discriminate.

### Work from 16 December 2026 held outside this repository

These are in the project's shared folder and are not yet committed here.

- **Tests A–I** (finished): inside a register's numeral row each red number is
  the previous red plus the black between them, mod 13, in 93 of 152 triples
  (29–39 under the other moduli tested, none wrapping at 20); registers chain
  sideways onto the next page's same register (24 of 71 joins), not down the
  page (5 of 51); the scan edges place the 78 faces on four mounted strips and
  39 leaves; 112 of 302 oval columns hold exactly 5 ovals.
- **Review of his collected work** (finished): the page key below, 39 exact
  checks across his exposition, transport paper, Turtle diagrams and the
  69-station half-cycle audit, 66 more across his March to December process
  artifacts, and a ledger of corrections.
- **Colour registers and the flood page as a colour key** (in progress).

---

## Page numbering

Three numberings appear across the files: WDL PDF page (1–78), Förstemann page
(F1–F74), and SLUB canvas. The key, fixed on 16 December 2026 from the
half-cycle audit's own statement and the facsimile:

| WDL PDF page | Förstemann page |
|---|---|
| 1–28 | F1–F28 |
| 29, 30, 31 | none (pale leaves) |
| 32–63 | F29–F60 (PDF = F + 3) |
| 64 | none (pale leaf) |
| 65–78 | F61–F74 (PDF = F + 4) |

Examples: the Venus pages are PDF 49–53 (F46–F50); the eclipse station pages
are PDF 54–61 (F51–F58); the flood page is PDF 78 (F74). Older documents mix
the two numberings; each carries a status note that translates its page
references.

---

## The Rust workspace (the earlier testing apparatus)

Three crates, exact integer arithmetic, `#![forbid(unsafe_code)]` and
`#![deny(clippy::float_arithmetic)]` in each crate root.

| Crate | Version | Tests (16 Dec 2026) | What it holds |
|---|---|---|---|
| `dresden_codex` | 0.1.0 | 94 | Safe Basis {2, 3, 5, 7, 11, 13}, M = 30,030; `cram_address`, active and nullified lanes, carry bits, K-Elimination divide, shadow-bond and S_R tables |
| `prime_hunt` | 0.1.0 | 22 | prime sieves, Ramanujan partition congruences ({5, 7, 11}), prime-gap statistics |
| `dccms_atlas` | 0.9.5-dev | 554 unit + 6 integration | query layer: head atlas, hypothesis instruments, `moon_goddess`, `codex_decoder`, operator-fabric engines, DPM-PRIME suite, image segmenter (feature `slub`) |

Measured on 16 December 2026 with
`cargo test --workspace --release --features dccms_atlas/slub`:
676 passed, 0 failed. The 6 integration tests in
`dccms_atlas/tests/h4_real_pixel_discharge.rs` return early when the SLUB images
are not on disk; they were not on disk for this run, so the real-pixel results
recorded in May 2026 were not reproduced here.

What the code does and does not establish, stated plainly:

- The code computes exact residue facts about numbers it is given. Its period
  constants (260, 365, 584, 11,960, …) are written into the source, not read
  from the pages. The DPM-PRIME suite T1–T10 checks those constants.
- `moon_goddess.rs` (name kept) works on a hard-coded input
  [148, 177, 148, 177, 148, 177, 148, 177, 148], total 1,448. This sequence is
  not a transcription of F16–F23; the 148 and 177 steps are read on the
  eclipse station pages F51–F58 (reading §4.4). F16–F23 are stacked state-chain
  registers still awaiting transcription (reading §9, O4). Its arithmetic
  checks: 1,448 mod 260 = 148; 1,448 = 2³ × 181, so its active lanes are
  {3, 5, 7, 11, 13} and lane 2 is nullified (the earlier README listed
  {2, 5, 7, 11, 13}; the code's own test asserts lane 2 is nullified);
  1,448 − 11³ = 117.
- The figure classifier returns a figure by page number
  (`h4_visual/iconographic.rs::from_page`), so "12/12 figure matches" holds by
  construction (found by code read, 17 June 2026).
- The segmenter's damage check uses a fixed list of Förstemann pages,
  `WWII_DAMAGED_PAGES = [2, 4, 24, 28, 34, 38, 71, 72]` (PDF 2, 4, 24, 28, 37,
  41, 75, 76). The current reading does not use it: interior pale zones are
  recorded by place (his reading above), and register counts come from the
  16 December Tests A–I measurements.
- The hypothesis table H1–H5 and "Binding" (May 2026) are statuses of the
  code's own instruments. As statements about the codex they are superseded
  by the reading; see [`HISTORY.md`](HISTORY.md).

Open repairs in the code (not changed by the 16 December documentation update):

| Where | What | Rule |
|---|---|---|
| `dccms_atlas/src/moon_goddess.rs:166, 189` | `eclipse_half_years: f64` computed by float division | A1, no floats |
| `dccms_atlas/examples/codex_decoder.rs:145` | prints a residual through `f64` division | A1 |
| `dccms_atlas/src/engines/recombinant.rs:78–166` | residue part rebuilt by Garner's mixed-radix cascade (`garner_reconstruct_residue`, line 134); the winding is carried in the state (`tuple_winding`) | A2, no Garner or mixed radix in residue space; K derived where read, not carried |
| `dccms_atlas/src/engines/vigesimal.rs:83–90` | 4 × 5 value rebuilt "by Garner / CRT" | A2 |
| `dccms_atlas/src/moon_goddess.rs` doc comment | carry class listed as {2, 5, 7, 11, 13}; the computed class is {3, 5, 7, 11, 13} | correctness of the comment |

`clippy::float_arithmetic` is a deny lint, so it fires under `cargo clippy`,
not under `cargo build` or `cargo test`.

### Build and test

```bash
cargo build --workspace --release
cargo test  --workspace --release

# with the image segmenter (pure-Rust JPEG decode)
cargo test  --workspace --release --features dccms_atlas/slub
```

16 examples live in `dccms_atlas/examples/` (for instance
`cargo run --release --example codex_decoder`). The image examples read from
`~/Agents/imports/` or from the directory named by `DCCMS_IMPORTS_ROOT`;
`scripts/download_slub_all.sh` and `scripts/download_famsi_all.sh` fetch the
SLUB photographs and the Förstemann / Schele FAMSI plates. Module-by-module
detail is in [`WORKSPACE_MANIFEST.md`](WORKSPACE_MANIFEST.md).

---

## K-Elimination

The identity, in the form the reading uses: a value is r + M·K with
K = (s − r)·u mod A, u = M⁻¹ mod A, where r is the value mod M and s the value
mod A. The lap count is read from two residues by one subtraction and one
multiplication; the value itself is never formed. Where the two moduli share a
factor g, the pair is compatible only when g divides s − r, and then
K = ((s − r)/g)·u mod (A/g) with u = (M/g)⁻¹ mod (A/g).

- Origin: his statement above; the reading's §12 records the six kinds of
  place where the codex performs the step.
- Machine-checked sources: [`formal/k-elimination-lean4/`](formal/) (see
  [`formal/README.md`](formal/README.md) for counts and scope).

---

## Rules in force

- **A1:** no floating point; exact integers and rationals only.
- **A2:** no Garner, mixed radix, or any construct that introduces synthetic
  emissions into residue space; the number is derived through K-Elimination
  and a modular subtraction, and K is derived where it is read, not carried.
- **Safe Basis** {2, 3, 5, 7, 11, 13} stays whole; extension primes (17, 19)
  ride on top of it.
- **The system is CRAM** (Configurable Residue Arithmetic Machine), with
  lanewise heterogeneous operators. Older files that say "RNS" mean this
  system.
- **Research continuity** ([`RESEARCH_CONTINUITY.md`](RESEARCH_CONTINUITY.md),
  28 November 2026): hosted CI stays retired; local tests and proof tools stay.
- Commits for the codex go to this repository; Theory of the One stays private.

---

## Repository map

```
dccms/
├── README.md                    this file
├── HISTORY.md                   every earlier direction, dated, with status
├── RESEARCH_CONTINUITY.md       owner rule, 28 Nov 2026
├── AGENTS.md
├── research/
│   ├── dresden_theory_of_one_reading/   current reading (16 Dec 2026)
│   ├── dresden_codex_pieces/    monograph codex pieces; chain boundaries (16 Dec 2026)
│   ├── dresden_hcrm/            June 2026 research-control packet
│   └── hcrm_app/                natal-chart UI prototype (floats; UI only)
├── docs/
│   ├── facsimile/               WDL 11621 facsimile (primary source)
│   ├── README.md                index of the May 2026 plans and findings
│   └── …
├── formal/                      K-Elimination Lean 4 + Coq
├── analysis/tomb-raider/        June 2026 image transforms of PDF 74 and 78
├── dresden_codex/  prime_hunt/  dccms_atlas/   Rust workspace
├── scripts/                     SLUB and FAMSI download scripts
└── earlier top-level documents, each with a status note at the top:
    EVIDENCE_AND_THESIS.md, RESEARCH_RECORD.md, FORMAL_THESIS.md,
    METHODOLOGY.md, TOMBRAIDER_ANALYSIS.md, FINAL_DRESDEN_CONCLUSION.md,
    WORKSPACE_MANIFEST.md, executioner_dag.md, CHANGELOG.md
```

---

## License

Not yet specified.

## Contact

Anthony Diaz · [skyelabz210@gmail.com](mailto:skyelabz210@gmail.com) · [HackFate.us](https://hackfate.us)

# History of directions in this repository

Every earlier attempt stays in the repository. This file gives each one its
date, where it lives, its status today, and what replaced it. Dates are the
commit dates. Status words: **checked**, **open**, **superseded** (replaced by
later work; the earlier text stays valid in its own scope). Where a correction
is a missing piece inside a correct application it is called **off by one**;
where the technique itself is incorrect it is called **wrong**.

Current reading: [`research/dresden_theory_of_one_reading/READING.md`](research/dresden_theory_of_one_reading/READING.md)
(16 December 2026). Page numbers below are given as WDL PDF page with the
Förstemann page beside it; the key is in [`README.md`](README.md#page-numbering).

Written 16 December 2026 from the full commit history (39 commits on `main`,
plus the unmerged branches listed at the end), the documents themselves, a test
run, and the 16 December review of his collected work.

---

## 1. The ledger

| Date | Direction | Where | Status today | Replaced by / what still checks |
|---|---|---|---|---|
| 18 May 2026 | DCCMS v0.6.0, "Dresden Codex Moon Goddess decoder": the nine-interval sequence [148, 177, …, 148] = 1,448 read as the content of F16–F23 | initial commit `4ce6937`; `dccms_atlas/src/moon_goddess.rs` | superseded as a reading of F16–F23 | The sequence is a hard-coded input, not a transcription of F16–F23. The 148 and 177 steps are read on the station pages F51–F58 (reading §4.4). F16–F23 are state-chain registers awaiting transcription (reading O4). Still checks: 1,448 mod 260 = 148; 1,448 = 2³ × 181 |
| 18 May 2026 | Carry-class table: "Moon Goddess (1448) activates lanes {2, 5, 7, 11, 13}" | old README; `moon_goddess.rs` doc comment | wrong as written | 1,448 is even, so lane 2 is nullified; the active lanes are {3, 5, 7, 11, 13}. The code's own test (`moon_goddess_nullification_includes_3`) asserts lane 2 is nullified |
| 18 May 2026 | Hypothesis stack H1–H5 and "Binding" (four calendars as heads of one generator; prime 11 as navigation coordinate) | `dccms_atlas` modules `h1_*`, `h3_*`, `h5_*`, `codex_decoder`; old README | superseded as statements about the codex | Replaced by one state machine read from the pages (reading §1, §4). Still checks: 11 divides none of the spans read (reading §5, T22) |
| 18 May 2026 | v0.7 "H4 closed (PARTIAL → SUPPORTED)": visual transducer over a page layout | `dccms_atlas/src/h4_visual/`, `executioner_dag.md` | superseded | The figure is looked up by page number (`from_page`); the match holds by construction (code read, 17 Jun 2026). Figure reading from pixels stays open |
| 18 May 2026 | v0.8 DPM-PRIME T1–T10, operator-fabric engines, Ramanujan alignment, DKAM tiers | `dccms_atlas/src/dpm_prime.rs`, `engines/`, `docs/v0_8_0_*` | code exists, tests pass; T1–T10 check the code's own constants | The `Recombinant` engine rebuilds residues by Garner and carries the winding: retired by A2 (22 Jul 2026); open repair. Ramanujan {5, 7, 11}: checked (Ahlgren–Ono); the reading's mock theta lens (§6) is the current use |
| 18–20 May 2026 | v0.9.0–v0.9.5 SLUB / FAMSI image pipeline: segmenter, red-barrier detection, a fixed "WWII-damaged" list F2, 4, 24, 28, 34, 38, 71, 72 (PDF 2, 4, 24, 28, 37, 41, 75, 76), "12/12 corroboration", "two modes of damage" | `dccms_atlas/src/segmenter/`, `docs/v0_9_*`, `CHANGELOG.md` | superseded | His 16 Dec reading: real loss is at page edges; interior pale zones are intended and are recorded by place (colour task, in progress). Register counts are now measured by Tests A–I (16 Dec). The May max-area numbers stand as measurements of those runs; the imagery tests return early without the images and were not reproduced on 16 Dec |
| 18 May 2026 | Vault synthesis (Opus 4.7 agent) | `docs/hackfate_dresden_synthesis.md` | superseded | Input survey of the vault; its Proven / Measured / Open tags belong to that date |
| 16 Jun 2026 | Research-control packet: "not a Dresden-to-CRAM bridge; the target is the codex-native operator grammar; CRAM as detector only"; gates G0–G5 | `research/dresden_hcrm/` | superseded in framing; the field checklist stays useful | His 16 Dec statement: K-Elimination came out of the codex, and the codex is one universal state machine. The reading finds the K-Elimination step on the pages themselves (§12) |
| 17 Jun 2026 | Session record by an earlier Claude session (commit trailers: Opus 4.8): thesis and evidence register (Class A arithmetic, Class B measurements), session scrape, "AI-penned / unreliable" tagging, methodology note | `EVIDENCE_AND_THESIS.md`, `RESEARCH_RECORD.md`, `METHODOLOGY.md` | superseded by the reading for the items since measured | Class A arithmetic: checked. B1 numerals: transcribed in part (Tests A–I, 3,259 dot/bar groups; reading on F12, F13, F24, F43–F44, F46–F50, F51–F58). B2 red/black: red holds states, black holds steps (reading §4.2; Tests A–I 93 of 152). B4 registers: measured (Tests A). B5: 11,959 against 11,960, open (O2). B6 figures from pixels: open. B7 damage: superseded by his reading. "Garner reconstruction" (RESEARCH_RECORD Part 4d, item 3): retired by A2. "RNS" wording: the system is CRAM |
| 17 Jun 2026 | His formal thesis, transcribed: generator G, winding w(l, p) = 2(p − l − 1) mod 13, role map, Venus 11-lane walk 2, 4, 6, 8, 10 | `FORMAL_THESIS.md` | arithmetic checked (290 checks); "calendar cycles" wording is June framing | 7,592 = 13 × 584 ≡ 2 mod 11; 11,960 mod 378 = 242 = 2 × 11². The reading treats the cycles as registers of one state machine |
| 17 Jun 2026 | Image scanner using floats | added `bd03c4f`, reverted `a392026` | removed (A1) | |
| 17 Jun 2026 | Extended-basis (17, 19) canvas | added `8df9800`, removed `d8fbb43` | removed at his request | It misread his reference to K-Elimination. Safe Basis {2, 3, 5, 7, 11, 13} stays whole; 17 and 19 ride on top |
| 17 Jun 2026 | K-Elimination Lean 4 + Coq import, "27 Lean theorems, 10 Coq lemmas" | `formal/` (`2422c4b`) | sources present; counts updated | A count of the sources on 16 Dec finds 39 Lean theorem declarations (36 + 3) and 11 Coq lemmas, theorems and corollaries, no `sorry`. Not compiled on 16 Dec (no Lean toolchain) |
| 25 Jun 2026 | Tomb Raider analysis: image transforms of P74 and P78, "Kautex" fiber-board substrate, Maya Blue on P16–P23, pixel medians read mod 37 | `TOMBRAIDER_ANALYSIS.md`, `analysis/tomb-raider/` | superseded in part; open in part | P74 is PDF 74 = F70, a numeral page; the flood page is P78 = PDF 78 = F74. Test B (16 Dec) finds no turquoise on PDF 16–23. Reading numbers from pixel medians is replaced by reading the written numerals. The arithmetic checks (108 = 3 × 36; 101 = 29 + 2 × 36). Substrate and eclipse-light claims: open, untested by later work |
| 29 Jun 2026 | Final conclusion: shell M = 36, anchor A = 37, ±8 displacement, red = p ≡ 3 mod 4, black = p ≡ 1 mod 4, P78 "Supercycle Terminator" | `FINAL_DRESDEN_CONCLUSION.md` | superseded as the reading; numbers check | 29, 177, 399, 584 ≡ 29 and 378 ≡ 8 mod 37; 36² ≡ 1 mod 37: checked. Its "Safe Basis" means the 12 units mod 36, not {2, 3, 5, 7, 11, 13}. Red and black are states and steps (reading §4.1). PDF 29–31 and 64 as non-blank leaves: consistent with the page key. P78: his 8:21 reading of the flood page as a sampling page and colour key (in progress). "10 bands per page" and "1 + 4 columns": open |
| 13 Nov 2026 | Universal-transport synthesis | branch `research/session-synthesis-2026-11-13` (`b00d3f0`), not merged | unmerged | His call whether to merge |
| 28 Nov 2026 | Owner research-continuity rule; hosted CI retired | `RESEARCH_CONTINUITY.md`, `AGENTS.md` (`92faa5b`) | in force | |
| 16 Dec 2026 | Reading the codex through Theory of the One, with the record of where the codex performs K-Elimination | `research/dresden_theory_of_one_reading/` (`f740df4`) | current | |
| 16 Dec 2026 | Documentation brought in line with the reading | this file, `README.md`, status notes on the older documents | current | |

---

## 2. Process artifacts outside this repository

His March to December process artifacts (the Cosmic Turtle gap scout of
9 March, the 10 June processor paper, the dual-shell poster, the Carapace
specification of 27–29 November, the Turtle CRT workbench, the December
exposition and transport papers, the 69-station half-cycle audit) were read in
full on 16 December 2026 in the review of his collected work. That review holds
the dated line from March to December and a ledger of corrections. It is in the
project's shared folder and is not committed here. Items from it that touch this
repository:

- The 10 June paper's "RNS" is CRAM; its Garner step is retired by the Carapace
  (construction C6) and by A2.
- The Cosmic Turtle's moduli (13, 20, 365) are not coprime: gcd(20, 365) = 5,
  and the Calendar Round is lcm(260, 365) = 18,980, not 13 × 20 × 365.
- The half-cycle audit's eclipse chronology takes the codex's own written 178 at
  station 23 and total 1,033 at station 6; the stations then total 11,959.

---

## 3. Unmerged branches on the remote (16 December 2026)

| Branch | Head | Based on | Content |
|---|---|---|---|
| `research/session-synthesis-2026-11-13` | `b00d3f0` | `40a7615` (29 Jun) | universal-transport session synthesis; Shadow and GCD resolution |
| `claude/project-thread-9cqzyb` | `f740df4` | `main` | the current reading |

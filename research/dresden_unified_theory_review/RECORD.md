# Review of the seven attached documents, 22 Dec 2026

Documents: (1) Unified Theory… Finite Packet Substrate and Continuum Residual; (2) …Application to the Dresden Codex; (3) …CRAM, Mock Theta Functions, and the Star Lattice; (4) synthesis "The 1-Day Delta is the Continuum Residual"; (5) "The flood page's number is a lock"; (6) "There is an eighteenth"; (7) "Own-lane blindness".
Every number below is exact and rerunnable: `checks/arith_checks.py`, `checks/mock_theta_b.py` (outputs beside them). Repo cross-checks are against dccms main at 32b09fe.

> **Scope of this whole record (27 Dec, on his direction).** Coherent math stands whether or not it is a phase-locked CRAM run. Every run in sections D to M reads the number rows of the eclipse table. The ten pictures, their dots, rings and bars, and where they stand on the page are being collected in `research/dresden_eclipse_pictures/`. A read that shows no separation says only that this read, on this row, showed none. It discounts nothing, and nothing is ruled out here: that is his call, with the unaltered picture, the reading and the reason in front of him.

## A. Checked and holding
1. Closing spans 260, 780, 1,820, 2,920, 7,280, 11,960, 18,980, 37,960, 58,240 each carry 5 exactly once.
2. 365 ≡ 5 (mod 20) visits 4 signs; 584 ≡ 4 (mod 20) visits 5 signs.
3. K-Elimination, A = M+1: K = (r − s) mod A, exhaustive for every M < 60, every X < M·A. Star anchor A = cM + e: K = ec(r − s) mod A, 0 failures over M < 40, c ≤ 4, e = ±1. Pair 20/13: u = 2, holds for all X < 260.
4. Census on total 11,960 with 69 stations: exactly two solutions, (178,177,148) = (8,52,9) and (37,22,10); lunations 405 and 404, so 405 forces (8,52,9).
5. 11,959 = 53·177 + 9·148 + 7·178 (matches dccms READING §4.4). 11,959 is prime.
6. 6,586 = 2·37·89; 6,585 ≡ 18,980 ≡ 36 ≡ −1 (mod 37).
7. 89 ≡ 5 (mod 12); a prime p ≥ 5 divides a star number iff p ≡ ±1 (mod 12), checked for every prime below 500.
8. 584, 364, 819, 11,959 are all ≡ 4 (mod 5).
9. 1,820 = 2²·5·7·13, gcd(30,030, 1,820) = 910. 1,366,560 = 2⁵·3²·5·13·73 = 2,340·584 = 5,256·260 = 3,744·365 = 72·18,980 = 36·37,960 = 9.9.16.0.0.
10. b(q) = E(q)³/E(q²)² = 2φ(−q) − f(q) = f(q) + 4ψ(−q): all three agree on every coefficient through q⁴⁰ (series built from Ramanujan's own sums for f, φ, ψ). b = 1 − 3q + 2q² − q³ + 5q⁴ − 5q⁵ + 3q⁶ − 5q⁷ …
11. Degree-4 prefix of f at q = −1: −8.
12. lcm(24, 60, 120, 168) = 840; rad 840 = 210; 30,030 = 210·11·13.

## B. Points of friction, each with its fix or test
1. **The as-written total is just as rigid.** On total 11,959 with 69 stations there are again exactly two solutions, (7,53,9) and (36,23,10), and 405 lunations forces (7,53,9), the written path. So Diophantine rigidity does not choose between 11,959 and 11,960; both are rigid. Doc 2's "confirming the table's structure" holds for both.
2. **1655-month residual.** With declared constants 29.530588853 (synodic) and 27.212220817 (draconic) as exact rationals, 1,655 synodic − 1,796 draconic = −24,035,617/10⁹ day (−0.024), not −0.030 (off by the constants chosen). 358 synodic = 388.5001… draconic (node flips), 223 = 241.9987…, so 4·388.5 + 242 = 1,796 holds as stated. Friction: no 358-month span or 4:1 restart is in the dccms reading or pages; the table is 405 months. It needs a page source before it is called the codex's correction, and doc 2 §3 links it to 11,960 with no arithmetic between 1,655 and 405.
3. **"One irreducible shadow, 23."** 23 is the shadow of the closing total 11,960. The written steps carry 177 = 3·59 and 178 = 2·89, and the written total 11,959 is itself prime; 59, 89 and 11,959 are all outside Σ = {2,3,5,7,13,37,73}. Scope the sentence to closing totals, or add 59 and 89.
4. **89 as the falsifier of universal brightness.** True, but 260 = 2²·5·13 already carries dark primes 2 and 5, so the hypothesis fails at the first span.
5. **5n + 4.** The four numbers were chosen after looking; each sits on 4 mod 5 with chance 1/5. The closing spans all sit on 0, and the steps 177, 178, 148 on 2, 3, 3. Dyson's rank concerns p(5n+4), the partition count at index 5n+4; the prefix clock T2 fails at M = (ℓ²+5)/6, which is not the 5n+4 locus. Test: fix the page set first (O6), count every written number's class mod 5, score against the 1/5 baseline.
6. **Two documents disagree on the flood page.** Docs 1, 2 and 4 say F74 absorbs the 11,959 → 11,960 day. Doc 5 computes F74's 5.1.0 = 1,820 = 7·260 as a four-lane lock with obstruction 1 and nothing to correct. Both cannot hold. Also: 5.1.0 is still a secondary description in dccms (EVIDENCE B1, checklist p.74); open item O5 has not read it from the facsimile pixels. Next step 3 (pale centres encode K) needs the F74 crop first; dccms holds no numbers read from the pale centres.
7. **"Continuum residual" names two objects.** Docs 2–4 call the winding K the continuum residual; docs 1–2 call the 1-day delta the continuum residual. K at 20/13 is the lap count (0–12) and reads exactly from two residues. Pick one name per object.
8. **What dccms already holds on the 1-day delta.** READING O2: stations 18 and 19 each lack one lane, and a sharper image of strip 55a column 4 and 56a column 0 settles the missing day. Monument PREREGISTRATION T4: under the Palenque unit 405 months is exactly 11,960; under the Copán unit it is 11,959 + 109/149. That is an exact, page-and-stone grounded place where 11,959 and 11,960 part, a concrete candidate for next step 1 in place of the FOR radial limit (−8 vs 4 differ by 12, not 1, so that map needs its own definition). Also 11,959 ≡ −1 mod 260 and mod 23: the day sign written at the table's end decides which total the scribe ran.
9. **3-SAT, Theorem 5.3, wrong as stated for ψ₁.** ∏(1 + q^{2^i}) gives 2ⁿ distinct degrees, as stated. ψ₁'s n-th term carries ∏(1 + q^i), i = 1…n, whose degrees collide from n = 3: 8 → 7, 16 → 11, 32 → 16, 64 → 22 distinct degrees. The binary product is not embedded in ψ₁.
10. **3-SAT, Theorem 5.2, the mirror.** Stage depth is 14 for any n, m; stage 14 accumulates 2ⁿ trays. An outside reviewer will count 2ⁿ trays as the work and read the result as a constant-depth, exponential-width circuit. That is where the P vs NP friction lives; the test that answers it is a readout of the count without enumerating 2ⁿ trays.

## C. Not checked here
L1–L9, T1–T3, X2–X7 register laws and the mod-p zero-shadow theorem (need the register files); FOR radial limit value 4 (cited theorem); Justeson & Lowry 2025 station model (not opened).

## D. Exploration 1: where the one day lives (his direction, 22 Dec 2:38 AM: the documents are search directions)

> **What this math shows (mark rewritten 27 Dec):** the arithmetic is exact and coherent. It reads the register on the number line, on the date-read steps, where the table ends one day under 405 × 2392/81. On his corrected upper row the same read ends two days under (section M).
Data: his half-cycle station transcription (dccms research/dresden_theory_of_one_reading/data/stations_from_his_halfcycle_zip.csv), steps read as written step + the two-lane K-Elimination displacement (the reading's own method). Script `checks/running_drift.py`, output beside it.
- Running count: after each station, days so far minus months so far × the lunar month. Under all three month values tried (Palenque 2392/81, Copán 4400/149, mean 29.530588853 as an exact rational) the running difference stays inside one day for all 69 stations: [−1.000, +0.802], [−0.732, +0.946], [−0.888, +0.862].
- 11,960 = 405 × 2392/81 exactly. 11,959 is the whole-day floor of 405 × 4400/149 (11,959 + 109/149) and of 405 × the mean month (11,959.8885). So the written path ends at the floor of the lunar count under two of the three month values.
- Where the 178s fall: under the Palenque month every one of the 7 extra days is added while the count is behind (35 of the 60 six-month steps are behind; all 7 landing there has chance C(35,7)/C(60,7) ≈ 0.017, month value chosen after looking). Copán: 5 of 7; mean: 6 of 7.
- The scribe writes 177 at stations 7, 14, 29, 37, 52 and 60, and the dates carry the extra day, read by K-Elimination (already in the reading; base for this).
Reading (mine): the fraction of a day per half-year is carried as a bounded running remainder, spent as a 178 when the count falls behind; the 1-day difference at the end is where that remainder sits when the table stops. Next test: fix the month value from a page or monument before looking, then predict every 178 position from the rule "add a day when behind" and count hits.

## E. Fixed test of the carry rule (22 Dec, 3 AM)

> **What this math shows (mark rewritten 27 Dec):** the arithmetic is exact and coherent. It scores three carry rules on the number line, on the date-read steps. The scores belong to that row and those three rules.
Framing (his): the codex is a register machine, not a calendar. The table is read as a register driven at a fixed rate, carrying a fractional remainder and spending it as a 178 (a carry) instead of a 177.
- Rate fixed before scoring from the codex's own written closing total: 11,960 over 405 → 2392/81. Three carry rules stated before scoring, applied station by station on the codex's own running total. Script `checks/fixed_carry_test.py`.
- R1, carry when it brings the total nearest the rate line: 19 carries predicted, 5 of the 7 real 178s hit (stations 7, 14, 23, 52, 60), 14 false alarms; chance of ≥ 5 hits ≈ 0.028.
- R2, never run ahead: 1 carry predicted (station 69), 0 hits.
- R3, never fall behind: 45 carries predicted, all 7 hit, 38 false alarms (chance 0.12).
- Misses under R1: stations 29 and 37, where the register is behind by only 0.06 and 0.01 day. The 14 false alarms are where R1 carries but the codex keeps 177.
Status: off by one, not wrong. The carry clusters where the register is behind, as R1 sees, but the codex carries less often than a simple nearest rule, so its trigger holds something R1 lacks. Next: test triggers that live in the register itself (a residue of the running state, e.g. the coefficient or sign lane at the station) rather than a fractional threshold.

## F. Lane-trigger test: does the carry (178) follow a residue of the register state? (22 Dec, 3:10 AM)

> **What this math shows (mark rewritten 27 Dec):** the arithmetic is exact and coherent, on the date-read steps. On that row no single read separated the 178s. On his corrected upper row two of the same reads do, station mod 23 and K on 36/37 (section M).
Directions from his pasted Hidden Carry note: hidden carry K / v37, the Sqr shadow floor(r²/p), mod 5/13/23 lane states. Scripts `checks/lane.py`, `checks/lane_behind.py`, outputs beside them.
- 24 features of the state before each of the 60 six-month steps (running total D mod 5, 13, 20, 23, 36, 37, 73, 260; months mod 5, 13, 23, 37; station mod 5, 13, 23, 37; K = ⌊D/36⌋ mod 37; v37 = (D mod 36 − K) mod 37; shadows ⌊r²/13⌋, ⌊r²/23⌋, ⌊r²/37⌋; previous written coefficient and sign; the 20/13 K of D). Score: how many non-carry steps share the carries' classes; 4,000 random 7-subsets per feature.
- Best: station mod 23 (p = 0.0077), shadow ⌊r²/23⌋ (0.033), K mod 37 (0.079). Line after 24 tests: 0.0021. None clears it. Inside the steps where the register is behind, nothing goes below 0.10.
- Reading: no single lane residue picks the carry. 23 leads twice (23 is the prime of 11,960 = 23 × 520), a direction, not a result.
- Found after these tests, from the station table's own layout: 4 of the 7 carries sit in column 0 of a leaf (stations 7, 14, 23, 37 at 54a, 55a, 57a, 52b), where 12 of the 60 six-month steps sit (p ≈ 0.025); 6 of 7 sit in columns 0–1, where 25 of 60 sit (p ≈ 0.017). Found after looking, so it needs its own test: the carry may fall at the start of a written leaf, a page-turn carry. Note station 23 is written 178 by the scribe while the dates read 177, and the other six are written 177 while the dates read 178.

## G. Correction and rerun on his architecture (22 Dec, 3:15 AM)

> **What this math shows (mark rewritten 27 Dec):** the lane wraps are counted correctly. A lane wrap is a different event from a shell carry (his note, 22 Dec 3:12 AM), so this is a record of lane wraps under a plain 177. Start at 0 and sisters {20, 23, 37} were my choices.
His question: was this run on the Safe Basis with a sister tray, the primary tray untouched? It was not. Sections D–F read residues of a running total formed on the number line, and nothing was loaded on the tray, so no lane carry was ever read.
Rerun (`checks/safe_basis_tray.py`): the running register held lanewise on the Safe Basis {2,3,5,7,11,13}, never changed, with a sister tray {20, 23, 37} beside it (my choice of sisters: the codex sign lane 20, the eclipse prime 23, the star anchor 37). Each station's step is added lane by lane; a lane carry is that lane wrapping on the add. At each six-month step, the carries the plain 177 would fire were read and compared, carries against non-carries (20,000 random 7-subsets).
- Lane 2: the plain 177 would carry lane 2 at 6 of the 7 178 stations, against 26 of 53 others (p = 0.074).
- Lane 5: 5 of 7 against 18 of 53 (p = 0.066).
- Lane 3 never carries on 177 (177 ≡ 0 mod 3). Lanes 7, 11, 13 and sisters 20, 23, 37 show nothing (p ≥ 0.26).
- Safe Basis carry signatures at the seven 178 stations: (1,0,1,0,1,1), (0,0,1,0,0,1), (1,0,1,0,0,0), (1,0,1,1,0,1), (1,0,0,0,0,0), (1,0,1,0,0,0), (1,0,0,0,0,1).
Reading: the 178 leans toward the steps where the plain step would carry lanes 2 and 5, the two primes of the 5-seam and of 10; not settled by itself. The sister-tray choice is the open piece.

## H. Rerun with his corrections (22 Dec, 3:20 AM)

> **What this math shows (mark rewritten 27 Dec):** K read from a shell and its own anchor is exact for every value inside their window, with no phase lock needed. The three pairs here are coherent reads on the date-read steps. Section M repeats them on his corrected upper row.
Script `checks/sister_tray_kelim.py`, output beside it.
- Start: the codex's own zero. Its upper row writes the running count from the table's start (157/177, 353, 502, 674, 856, 1,033, 1,211 …), so every lane starts at 0 as the codex's own zero, not mine.
- Held lanewise only (the integer is never formed); Safe Basis {2,3,5,7,11,13} untouched.
- Carry read by K-Elimination on three sister pairs: 36/37 (K = (r36 − s37) mod 37); 260/261 (K = (r260 − s261) mod 261); 520/23 for 11,960 = 520 × 23 (K = (s23 − r520) · 520⁻¹ mod 23). Plus the Sqr shadow ⌊r_p²/p⌋ on each Safe Basis lane.
- At each of the 60 six-month steps, the K jump under a plain 177 was read and compared with the jump the codex's step gives.

Results:
- **The 178 never changes a shell carry.** At all 7 stations with 178, the K jump is the same under 177 and 178 on all three shells (36/37: +5 at all 7; 260/261: +1 at 6, 0 at 1; 520/23: +1 at 3, 0 at 4).
- 36/37: a plain 177 jumps K by 5 at 54 of the 60 steps and by 4 at 6; all 7 carries are +5 steps (p = 0.46).
- 260/261 and 520/23: no separation (p = 1.0).
- Sqr shadows on lanes 2, 3, 5, 7, 11, 13: no separation (p ≥ 0.62). Line after 10 reads: 0.005.
- Seen after looking: r260 just before the carries is 253, 164, 169, 163, 251, 249, 77; six of the seven sit in two bunches, 163–169 and 249–253. Direction only.

Reading: on these three shells, the extra day of a 178 sits under the shell wrap; it moves the shell residue by one and never fires a shell carry. Whatever triggers it is not a carry on 36, 260 or 520. Next candidates: the codex schedule sisters {365, 584, 819, 242}, and the date register (day position, started from the table's first written date) in place of the count register.

## I. Everything rerun on his architecture (22 Dec, 3:25 AM)

> **What this math shows (mark rewritten 27 Dec):** the count register, the rate register and every shell read are exact and coherent, on the date-read steps. The −1 day is the rate register's final reading on that row; on his corrected upper row it is −2 (section M).
His words: "Re run everything ... PROPERLY!" Script `checks/cram_rerun.py` (one file, one run), output beside it. Sections A–B are arithmetic on the documents' own stated numbers, not register runs; they stand as written. Every register run (D, E, F, G, H) is redone here.
Rules held: register held lanewise only, no total formed on the number line, no Garner, no floats; Safe Basis {2,3,5,7,11,13} untouched; sister trays {260,365,584,819,242}, 36/37, 520/23, 73 plus each adjacent anchor; every magnitude read by K-Elimination from one shell and one anchor; start at the codex's own zero (its upper row counts from the table's start); steps = written step corrected by the K-Elimination read of the written dates on 20/13.

- **Count register:** read on 1332/1333 at the end of the table: 11,959.
- **Rate register:** 81·days − 2392·months, the codex's own rate 11,960/405 = 2392/81, held on 36/37 and read by K-Elimination. **It ends at exactly −1 day.** The one day between 11,959 and 11,960 is this register's final reading.
- **[D] Running error:** between −22/27 and +65/81 day at every six-month step. Before each 178: −47/81, −28/81, −13/27, −5/81, −1/81, −59/81, −55/81 (stations 7, 14, 23, 29, 37, 52, 60). The register is behind at 35 of 60 steps; all 7 178s fall while behind (chance 0.0174).
- **[E] Carry rules on the rate register, rate fixed from the codex's own total before scoring:** R1 nearest: 5/7 hits, 14 false alarms (chance 0.028). R2 never ahead: 0/7. R3 never behind: 7/7 with 38 false alarms (0.12).
- **[F, H] 27 reads** (lane residues, Sqr shadows, K36, K jumps on seven shell pairs). Best: shadow ⌊r²/23⌋ (p = 0.036), K36 (0.078). Line after 27 reads: 0.0019. None clears it.
- **[H] The 178 changes no shell carry** on any of 36/37, 260/261, 365/366, 584/585, 819/820, 242/243, 520/23.
- **[date] Date register** (day position started from the table's first written date, 6 Kan minus 177, read by K-Elimination on 20/13): day positions before the seven 178s are 160, 71, 76, 70, 158, 156, 244. Seen after looking: six sit in two tight bunches, 156–160 and 70–76.

Reading: the carry is not a shell carry on any tray tried. It is the rate register's remainder spent when it runs behind; that remainder ends at −1, which is the one-day difference. What picks the exact station among the behind steps is still open; the date-register bunches are the next lead, to be tested with the windows fixed first.

## J. No counter: each station read as its own source on the intact primary (22 Dec, 3:30 AM)

> **What this math shows (mark rewritten 27 Dec):** each coprime split of 30,030 reads its sheet index exactly. Shell 330 advances often because 177 is more than half of 330. His specification keeps the Safe Basis whole and uses outside anchors, so this is a record of the splits.
His words: "there is no counter". Script `checks/primary_sheets.py`, output beside it. Built from Theory-of-the-One docs/WINDING_ENGINE.md §1–4.
- Each station is its own source: the codex's written state at that station (his corrected upper row: 177, 354, 502, 679, 856, 1,034, 1,211 …, ending 11,958), loaded directly. Nothing is accumulated and no station depends on the one before.
- Primary shell M = 30,030 with its six lane views, intact. Every written state is below 30,030, so the primary holds each station whole: the winding over M is 0 at every station of the eclipse table. There is no carry on the full primary anywhere in the table.
- The primary's own sheets: for each split M = S × T into coprime divisors (60 splits), the sheet index of a station is read by K-Elimination with shell S and anchor T, both from the intact primary: K = ((x mod T) − (x mod S)) · S⁻¹ mod T. A sheet carry between two stations is a change in that derived K, each station read independently.
- Against the 6 stations where his upper row steps by 178 (6, 14, 29, 37, 52, 60): best shell 330 × anchor 91, sheet carries at all 6, but at 33 of the 59 six-month steps (chance 0.025); shell 286 × 105, all 6 with 37 carries (0.052). Line after 60 splits: 0.0008. None clears it.
Reading: in this run the 178 is not a sheet carry of the intact primary.

## K. A CRAM instance built to his specification (22 Dec, 3:35 AM)
Built step by step from his 3:23 AM specification. Script `checks/cram_instance.py`, output beside it.
- Primary S6 = {2,3,5,7,11,13}, M = 30,030, intact. Sisters: 260, 365, 584, 819, 242 (codex schedule), 11,960 (rim, gcd 130, reduced 92 = 4 × 23), 36 and 37 (signed carry), 530 = 23 × 23 + 1 (star anchor over shell 23). Coverage: all six primary lanes guarded. Joint winding capacity R = 434,612,508; target 23 readable.
- Each station's written state (his corrected upper row) ingested once as its own source; no X, no K, no counter stored; every station passes the phase lock.
- Gates passed: 30,030 distinct primary tuples; transduction to 23 (through K mod 92 from sister 11,960) and ⌊x/23⌋ (shell 23, anchor 530) match an independent big-integer oracle for every x < 12,190; an off-by-one mutant on sister 260 is refused by the lock in 1,709 of 1,709 cases.

Results:
1. **His 23 rule holds exactly.** The 178 stations are 6, 14, 29, 37, 52, 60; gaps 8, 15, 8, 15, 8 (8 + 15 = 23); station numbers mod 23 are 6, 14, 6, 14, 6, 14. Every station numbered 6 or 14 mod 23 is a 178, and no 178 sits anywhere else: 6 of 6, 0 false alarms.
2. **The table is three blocks of 23 stations, each exactly 3,986 days** (stations 1–23, 24–46, 47–69). Each block has 3 steps of 148 and 20 six-month steps: 15 + 120 = 135 months; 3 × 135 = 405.
3. **The 148s also sit by 23:** stations 3, 13, 19 | 26, 36, 42 | 49, 58, 65, i.e. 3, 13, 19 mod 23 in blocks one and two, and 3, 12, 19 in block three. Block three's middle 148 sits one station early (58 where the rule gives 59): off by one.
4. **The 36/37 signed carry separates the 178s.** K36 = (r36 − s37) mod 37 at the 178 stations is 28, 29 or 30, and no other six-month station has those values (0 of 54; p < 0.0001; line after 18 reads 0.0028). Before the station: 23, 24, 25, again 0 of 54. Why it bunches: each block is 3,986 = 3 × 1,332 − 10 days, three laps of the 36 × 37 window less 10, so the same station in the next block lands one K36 class lower.
5. Sqr shadows on 5, 7, 11, 13, 23, x mod 23, and the 11-sheet index: no separation.
6. Friction: the date-read steps (reading §4.4) put 178s at 7 and 23 where his corrected row has 6 and none; the 23 rule picks his corrected row.

## L. Section K rerun through the contract module (22 Dec, 3:50 AM)
Module: `research/cram_contract/cram_contract.py` (built from his corrected contract, sections 1–6). Run: `research/cram_contract/run_eclipse.py`, output `run_eclipse.out.txt` beside it.
- Config: sisters 260, 365, 584, 819, 242, 11,960, 36, 530 (all overlapping; union guards all six lanes); carried registers 23 and 37 (coprime, declared); adjacent anchor 30,031 for the defect check. Lane 1 held as the event tag every reading must share (my reading of "hook Lane 1").
- Controls before data: 30,030 distinct tuples; T05 refused; T08b (every tray stepped +1 except one sister) refused; O8 foreign-source splice on carried 23 refused; T03f off-by-one on carried 23 caught 2,062 of 2,062; transduction to 23, 37, 89, 260, 11,960 and the boundary read agree with an independent big-integer oracle.
- All 69 written states admitted through the fail-closed lock. Transduction to 23 through sister 11,960 equals the carried 23 register at every station.
- Same results as K: 178s exactly at stations 6, 14, 29, 37, 52, 60 (= 6 or 14 mod 23, nowhere else); three 23-station blocks of 3,986 days (boundary reads); 148s at 3, 13, 19 | 3, 13, 19 | 3, 12, 19 mod 23; K36 at the 178s 28, 30, 28, 30, 28, 29, shared by no other six-month station (0 of 54, permutation p = 0.0001).
- Note: target 178 is not readable with this configuration (it needs winding mod 89); adding a sister carrying 89 would open it.

## M. The same reads on both rows, with no phase lock (27 Dec)
Script `checks/coherent_reads.py`, output beside it. Exact integers; chances are exact counts, not samples.
Question: section K found the 178s standing apart on 36/37, and sections F and I did not. Was that the lock, or the row?
- **It was the row.** With no lock anywhere, the plain 36/37 pair on his corrected upper row reads K = 28, 30, 28, 30, 28, 29 at the six 178s, and no other six-month station shares those values. These are section K's own numbers. Classes this clean come up by chance in 3,472 of 50,063,860 ways to place six stations, under 1 in 14,419.
- **Station mod 23** on that row: 6, 14, 6, 14, 6, 14, shared by no other six-month station (190 of 50,063,860, under 1 in 263,494).
- On the date-read steps the same two reads each share values with five other stations: 6, 30, 46, 53 and 69.
- **The extra day and K:** on 260/261 and 520/23 a 178 gives the same K as a 177 at every 178 station, on both rows. On 36/37 that holds on the date-read steps; on his corrected row the extra day does change K at station 37.
- **Against 11,960 over 405 months:** the date-read steps end 1 day under, his corrected row 2 days under. The 178s fall while the count is behind on both rows (7 of 7 and 6 of 6). His row is behind at 52 of 60 steps, so on that row this read says little by itself.

The station rule and the 36/37 read were first seen after looking (section K). The two rows differ at three stations only: station 6 (date-read 177, corrected 178), station 7 (178, 177) and station 23 (178, 177; the scribe writes 178 there). Which one the scribe ran is open.

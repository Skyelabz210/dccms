# Chain items and the sled as operations at register boundaries

16 December 2026. His words (3:47 PM UTC): "Let's add the Codex's pieces and the items with the links with the chain. These are gonna be important and I know they're applicable as not in a reading order, but as an action taking place at a particular boundary and in these boundaries, I believe that these chain items, and even the one where it appears to be a mouse riding a sleigh are gonna be equivalent to our lift and similar type operations."

**Tags.** **[testsAI]** the Tests A–I transcription (shared folder, `dresden_tests_A_I/`, Test D for chains and Test M for numerals). **[pixel]** read in this task from the WDL facsimile render (1,774 × 3,500 at 140 dpi; the embedded page image is 684 × 1,350) or from his WDL-viewer photos of PDF 25–28 (16 December). **[derived]** forced by the coefficient lane and the register's own sign column. **[epigraphic]** a published scholarly identification, given as a match only. **[mine]** Claude's interpretation. Page numbers are WDL PDF pages with the Förstemann page in brackets.

All numbers are printed by `checks/chain_boundaries.py` (output `checks/chain_boundaries.out.txt`); one row per item in `chain_items.csv`.

---

## 1. Method

A state is (coefficient mod 13, sign mod 20) and a black step d moves both lanes by d (reading §4). For each item:

1. Find the register boundary it sits at: which picture holds it, and whether it sits at that picture's edge.
2. Read the steps and red coefficients on each side ([testsAI] numerals, rechecked [pixel]).
3. Write the states on each side as (coefficient, sign offset from the register's start). The sign column gives relative positions without naming the signs.
4. Read each step d across the boundary by K-Elimination with the codex's own lanes: r = d mod 20, s = d mod 13, K = (s − r) × 2 mod 13, so that d mod 260 = r + 20K (reading §12, K1). For the register total T, take the shared-anchor reductions 260 / T (lines), 20 / gcd(20, T) (signs visited) and T / gcd(20, T). The adjacent-anchor form (A = M + 1) is checked where two adjacent numbers stand at the boundary.
5. Compare the item's count with that fixed candidate set: d, r, s, K for the steps on either side, plus the three reductions of T. The same set is built the same way for every item, so the chance of a match can be counted (§5).

---

## 2. The items

| Item | Page, register | Form | Count | Where it sits | Steps across the boundary (K read) | Result |
|---|---|---|---:|---|---|---|
| D1 | PDF 5 [F5] reg 3 | hanging strand from the left figure's staff, ending in a ring [testsAI] | 11 (10–13) | right edge of picture 1, at the junction where the next register starts (red 12 over a 5-sign column) | 10 (r 10, K 0) into the junction; coefficient held 12 → 12 across it; next step 16 [derived], written 9 | **fits none**; the alternative counts 10 (own step) and 13 (the next register's T / gcd) would |
| D2 | PDF 10 [F10] reg 3 | strand of small links from the right end of the left figure's staff to a knot by the bottom rule [testsAI] | 18 (17–19) | right edge of picture 1, the boundary with picture 2 | 1 → state (1, 1); 5 → state (6, 6) | **fits none** in the fixed set; 18 = 5 + 13, the next step plus one lap of the coefficient lane [mine, after the fact] |
| D3 | PDF 12 [F12] reg 3 | band of 7 discs worn across the middle figure's torso, not held [testsAI] | 7 (6) | middle of picture 2 | 26 = 20-glyph + 6 (r 6, K 1); register 26, 26, 13, coefficient held at 13 throughout | **fits none**; the alternative 6 is r of 26 |
| D4 | PDF 15 [F15] reg 3 | chain of linked ovals from under the left figure's arm down to a dark block on the ground [testsAI] | 14 (13–16) | ends at the block at x 925–965, the right edge of picture 1, the boundary with picture 2 | 12 → state (2, 12); **14** → state (3, 6) | **fits: the chain counts the step it ends at (14)** |
| D5 | PDF 25–28 [F25–F28] upper scenes | staff of slotted bulges held by the lifter, who carries a second figure [testsAI, pixel] | 2, 3, 3, 3 (bulges); 3, 5, 5, 5 (with joints) | one lift per page, carrier classes k = 0, 1, 2, 3 (reading §11.1) | page step 65 = 5 + 20 × **3** (r 5, s 0, K 3); 365 ≡ 105 = 5 + 20 × **5** (r 5, s 1, K 5) | **F26–F28 fit: 3 bulges = K of the page step; 5 pieces = r = K(365)**. F25 is off by one (2 bulges) |
| D6 | PDF 42 [F39] reg 2 | three loops twisted round a staff-like element at the waist, attached, possibly not a chain [testsAI] | 3 (4) | middle of picture 1 | 10 → (12, 10); 1 → (13, 11) | **fits none** |
| D7 | PDF 50 [F47] middle picture | arc of 10 discs, head ornament to a masked head, not held | 10 (8–12) | picture register beside the Venus grid, not on a numeral boundary | Venus steps 236 (K 11), 90 (K 4), 250 (K 12), 8; page step 584 (r 4, K 3) | matches r of 90 and 250, **but 9 of 20 possible counts would match** |
| D8 | PDF 52 [F49] bottom picture | bead string, worn | 5 (4–6) | as D7 | as D7 | matches 5 signs visited by 584; does not discriminate |
| D9 | PDF 53 [F50] middle picture | bead pendant, worn | 4 (3–5) | as D7 | as D7 | matches r of 584; does not discriminate |
| S | PDF 27 [F27] and PDF 28 [F28] upper scenes | **the sled**: a U-shaped frame with two curled ends and 4 round discs (one on each upright, two on the bottom); the lifter stands on it [pixel] | 4 discs | the lower edge of the upper scene, where it meets the middle glyph band | page step 65: 20 / gcd(20, 65) = **4** carriers, 65 / 5 = 13 rows | **fits the reduced precision: 4 discs = the 4 carriers**. Present only on k = 2 and 3 |

### Coefficient-lane checks behind the table

| Register | Start | Steps | Reds | Total | Lane check |
|---|---:|---|---|---:|---|
| PDF 15 [F15] reg 3 | 3 (over both sign columns) | 12, 14 | 2, 3 | 26 | all agree; 260 / 26 = 10 lines, and the register draws 10 signs in two columns of 5 |
| PDF 10 [F10] reg 3 + PDF 11 [F11] reg 3 | 13 | 1, 5, 10, 13, 15, 9 | 1, 6, 3, 3, 5, 13 | 53 | the last step disagrees (5 + 9 = 14 ≡ 1, written 13); with 8 every step agrees and the total is 52 |
| PDF 5 [F5] reg 3 + PDF 6 [F6] reg 3, second register | 12 (over a 5-sign column) | 9, 11, 18, 7 as written | 2, 13, 5, 12 | 45 | the first step disagrees; with 5 signs the total is 52, and the only first step that agrees with the lane and that total is 16 (12 + 16 ≡ 2) |
| PDF 12 [F12] reg 3 | 13 | 26 (20-glyph + 6), 26, 13 | 13, 13, 13 | 65 | all agree; the coefficient lane is held still at every step |
| PDF 42 [F39] reg 2 | 2 (back-solved) | 10, 1, 12 | 12, 13, 12 | 23 on this page | all agree |
| PDF 4 reg 3 → PDF 5 reg 3, first register's end | 3 | 10 | 12 | — | off by one (3 + 10 = 13, written 12); D1's own picture rests on this pair |

The second step on PDF 10 is drawn as one bar [pixel]; Tests A–I read it as 10 with 5 possible, and the lane needs 5 (1 + 5 = 6).

---

## 3. The four lifts of F25–F28, compared with the reading

The reading (§11.1) found one lift per page, the four carrier classes k mod 4 (sign gaps 0, 5, 10, 15 from F25), the coefficient lane carried by row, and page × row = 52 cells, one class mod 5 of the 260. This test adds what the lifter holds and stands on:

1. **The staff counts the lap of one page step.** The step from page to page is 65 on the sign lane (his DresdenLifts; 365 has the same residue, 5 mod 20). Read by K-Elimination with the codex's own lanes, 65 = 5 + 20 × 3: three laps of 20. F26, F27 and F28 each draw three slotted bulges. Counting the joints between the bulges gives five pieces, which is r = 5, the residue that 65 and 365 both leave on the sign lane, and also K = 5 of 365 (365 ≡ 105 = 5 + 20 × 5 mod 260). [check, pixel]
2. **The staffs count one step, not the running total.** The cumulative strides from F25 (0, 65, 130, 195) have K = 0, 3, 6, 9; the staffs read 2, 3, 3, 3. Each staff is the same single step. [check]
3. **F25 is off by one.** It draws two bulges, one short of three; with the joint it reads 3 = K. Something is missing inside a correct application, not a wrong technique: either a bulge is hidden under the lifter's grip, or F25, the k = 0 page, is drawn differently on purpose. Open item C1 below.
4. **The sled is the four-carrier frame.** The frame under the lifter's feet on F27 and F28 carries 4 discs: 20 / gcd(20, 65) = 4, the number of carriers the 65 stride visits on the sign lane, the same reduced precision that makes four lifts. It appears on F27 and F28 and not on F25 or F26, so it marks k = 2 and 3: the two carriers whose sign gap from F25 is 10 or more, half of the 20-sign lane or past it. In base 2, k = 2 and 3 are the two values whose upper digit is 1, so the sled stands where k carries into its second binary place [mine]. A test of that reading: if the sled marks the upper digit of k, some mark should separate the odd pages (F26, F28) from the even ones (F25, F27). Open item C2.
5. **The rider.** His "mouse riding a sleigh" is the lifter of F27: a whiskered face with a dark band across the eyes, standing on the frame, staff in hand, a second figure on its back [pixel]. Scholars identify the lifters of F25–F28 as opossum figures [epigraphic]. The lifter of F28 stands on the same frame.
6. **The dated text above the lifters is a held-sign register, not the lifted state.** Read from his photos (open item O8 of the reading): F25 "9 [dotted cartouche] 7", F26 "7 [cartouche] 16", F27 "11 [cartouche]" (the page edge cuts the rest), F28 "6 [cartouche] 6". The dotted cartouche with two facing arcs is the same sign on all four pages, so any step between these dates is 0 mod 20; 65 and 365 both move the sign by 5. The coefficient changes 9 → 7 → 11 → 6, which with the sign held is a step of 20 × 9, 20 × 8, 20 × 3 (180, 160, 60 mod 260). F25's trailing 7 equals F26's leading 7. [pixel at photo resolution, check]
7. **The numerals beside each lifter** are 8 and 9 on F25 (above and below the same glyph block: an adjacent pair, the shape of the adjacent-anchor read M, M + 1), 13 on F26, 2 on F27 and 12 on F28 (7 or 2 possible) [testsAI, pixel]. Their page-to-page differences (5, 2, 10 mod 13) are neither +1 (365) nor 0 (65). What they count is open (C3).

---

## 4. Where an item does not fit, what it does instead

- **D1 and D2, the hanging strands on PDF 5 and PDF 10, sit where D4's chain sits.** All three held chains in the almanac registers hang from or run beside the left figure of the register and end at the right edge of the first picture: the boundary between the first and second segment (D4, D2) or the junction where one register hands over to the next (D1). The place is constant; the counts differ. D4's count is the step it ends at; D2's 18 is that step plus 13 (one lap of the coefficient lane), a reading found after looking and not part of the fixed test; D1's 11 matches neither the step into the junction (10) nor the step out of it (16). [pixel, testsAI, mine]
- **D1's junction holds the coefficient lane still**: the first register ends at red 12 and the next starts at red 12, so the boundary step is 0 mod 13, the lane-killing kind the reading found across sections (reading §4.3).
- **D3, the disc band on PDF 12, is worn, not held**, in a register whose every step holds the coefficient lane at 13 (26, 26, 13). The register writes the lap of 26 as its own sign, the 20-glyph beside a 6, so the carry is written out as a sign there. The band's 7 matches none of the fixed values.
- **D6 on PDF 42** may not be a chain (Test D marks it uncertain). It sits mid-picture, not at an edge, and matches nothing.
- **D7–D9 on the Venus pages** are ornaments and bead strings on figures in picture registers that do not stand on a numeral boundary. Their counts match Venus residues, but so would 9 of the 20 possible counts. They do not test the hypothesis either way.

---

## 5. Against chance

The candidate set for each item is built by the same rule (§1, step 5). If a count were drawn evenly from 1 to 20, it would match by chance with probability |set| / 20, which is 1/10 to 9/20 depending on the item. Exact Poisson-binomial tails, in fractions (`checks/chain_boundaries.out.txt` §3):

| Group | Matches | Expected by chance | Chance of at least that many |
|---|---:|---:|---|
| all 14 entries | 9 | 19/5 | 100,989,299 / 32,768,000,000, about 3 in 1,000 |
| held chains and staffs (D1, D2, D4, F25–F28) | 4 of 7 | 33/20 | 235 / 4,096, about 57 in 1,000 |
| the same, with F26–F28 as one entry (they repeat one construction) | 2 of 5 | — | 13 / 40, about 325 in 1,000 |
| worn beads and ornaments (D3, D6–D9) | 3 of 5 | 33/20 | 77,139 / 400,000, about 192 in 1,000 |

Read at the size the evidence supports: two items fit exactly and specifically. The F15 chain counts the step at the boundary where it ends (14), and the F26–F28 staffs count the lap of the page step (3) with five pieces for its residue (5). The sled's 4 discs equal the carrier count. The held strands on PDF 5 and PDF 10 share D4's place in the layout but not its count rule. The candidate sets were fixed in this task after the items had been looked at, so the next step is a test fixed in advance (C4).

---

## 6. Open items, each with its check

- **C1.** F25's staff: in a sharper image (the SLUB photograph of sheet 25), check whether a third bulge sits under the lifter's grip. Prediction from the fit: three bulges, as on F26–F28.
- **C2.** The sled as the upper binary digit of k: look for a mark shared by F26 and F28 and absent from F25 and F27 (the lower digit). If none exists, the sled marks the half of the 20-sign lane (sign gap ≥ 10) rather than a binary carry.
- **C3.** The numerals beside the lifters (8 and 9, 13, 2, 12): read the glyph blocks they stand with, then test them against the 52-cell grid (page × row, reading §11.1 item 4) and against the held-sign dates of §3 item 6.
- **C4.** A test fixed in advance: before opening any further page with a held chain, staff or frame, write its candidate set from the register's numerals, then count the links. The PDF 2–23 and 32–45 state-chain registers still awaiting transcription (reading O4) are the pool.
- **C5.** D2's strand (17–19) and D1's strand (10–13): count both on the SLUB photographs. If D2 reads 18 at full resolution and D1 reads 16 or 29, the "next step plus coefficient laps" reading (count ≡ next step mod 13) becomes a fixed candidate for C4.
- **C6.** The dotted-cartouche dates: read F27's second numeral (cut by the page edge in the WDL render; the SLUB photograph may show it) and test whether each page's trailing numeral is the next page's leading one, as F25's 7 is F26's 7.

---

## 7. Files

- `chain_items.csv`: one row per item: place, count, steps across the boundary, candidate values, result.
- `checks/chain_boundaries.py` and its output: the coefficient-lane checks, the per-item K reads, the chance tally, the staff arithmetic and the held-sign dates.
- The page crops used were made from the WDL facsimile in `docs/facsimile/` with `pdftoppm -r 140`; his photos of PDF 25–28 are not copied into the repository.

All arithmetic is in integers or exact fractions. No Garner or mixed-radix step is used, the Safe Basis stays whole, and K is read where it is needed.

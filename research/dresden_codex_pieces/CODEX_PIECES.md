# The codex pieces of his monograph, as registers

16 December 2026. Source: his monograph *The Prime Family as Forced Role Structure: A Typed-Register Theory of the Saturated Six-Prime Wheel* (Synthesis Edition, with its audit and Part III refined thesis), written in another session and sent on 16 December. Only its codex pieces come here: §7 (prime-power depth and capacity), §10 (shared-fiber count), §12 (the codex as typed register) and the §14 ledger lines that touch the codex. Its CRAM-level parts (the B8 decoder, carry flux, the GR dictionary, holographic scaling) are not codex work and stay out of this repository.

**Status words** (as in the README): **checked** means an exact-integer check in `checks/codex_pieces.py` or a direct read of the pages supports it; **open** means not settled; **superseded** means replaced by later work. His monograph uses five labels; they map as follows: *proved* and *verified* become **checked** when the check is rerun here, *proposed* and *placement* become **open**, and anything his audit corrected is listed as **superseded** with the correction.

**Names.** Cycles are named by their numbers and register roles, not as calendars (his words, 8:44 AM: "there are no calendars anywhere in the Codex nor astrological tables, but there are are these registers"). The scholarly name is given once in brackets as a match only.

All numbers below are printed by `checks/codex_pieces.py` (output in `checks/codex_pieces.out.txt`). Integers only; no Garner, no mixed radix; K is read where it is needed.

---

## 1. Register layout and the E1/E2/E3 separation (his framing)

His §12 names four kinds of physical register on the pages: red seam rows between register bands, blue-ground framed figures, bar-and-dot count columns, and day-sign cartouche columns at the margins.

| His register kind | What the 16 December measurements show | Status |
|---|---|---|
| red seam rows | Tests A–I: 3 registers on 40 pages, also 1, 2 and 4, with 9 split pages; registers chain sideways onto the next page's same register (24 of 71 joins), not down the page (5 of 51) | checked |
| blue-ground framed figures | Tests A–I Test B (turquoise boxes, `turquoise.csv`); the colour task's per-page colour registers | checked |
| bar-and-dot count columns | Tests A–I Test M: 3,259 dot-and-bar groups transcribed as integers; inside a register's numeral row, red = previous red + black mod 13 in 93 of 152 triples | checked |
| margin day-sign cartouche columns | Tests A–I Test C: 302 oval columns, 112 of them exactly 5 ovals | checked |

**E1/E2/E3** (his framing, recorded as he gives it): E1 is event occurrence (independent of any observer), E2 is degree (also independent of any observer), E3 is exposure (depends on where an observer stands). His gate G-E123: no lower layer reads a higher one. In his words the "calendar book" reading is an E3 projection through an observer. This agrees with his 8:44 AM statement: the registers are the machine, and the scholarly readings are what an observer sees of it. Status: his framing; nothing here to check by computation.

**The four cycles of his §12 as registers.**

| Register | Role on the pages | Arithmetic (checked) | Located on a page |
|---|---|---|---|
| 260 [scholars: tzolk'in] | the state count: 13 coefficients × 20 signs; every dated cell is one state | 260 = 13 × 20 | yes, every dated cell (reading §4) |
| 365 [scholars: haab'] | the stride that holds the mod-5 part of the sign lane: 365 = 18 × 20 + 5 | gcd(260, 365) = 5; lcm(260, 365) = 18,980 | epigraphic only (reading §12 K4) |
| 584 [scholars: Venus] | the stride that holds the mod-4 part of the sign lane | 5 × 584 = 8 × 365 = 2,920; lcm(260, 584) = 37,960 | yes: 1,168 = 2 × 584 and 1,752 = 3 × 584 on PDF 50–51 (reading §4.2) |
| 819 | 7 × 9 × 13 | lcm(260, 819) = 16,380 | not located on a page in this repository; **open** |

The 18,980 register [scholars: Calendar Round] is lcm(260, 365): one factor of 5, the seam the reading found in every closing span (reading §5).

---

## 2. The capacity rule: shared part gcd(30,030, A) and capacity A / gcd

His §7.3 and §10: when a register of size A sits beside the Safe Basis M = 30,030, the two share g = gcd(M, A). The pair (value mod M, value mod A) is consistent only when the two agree mod g, so g is the number of states per fiber of the pullback R_M × R_A → R_lcm(M, A), and A / g is the independent capacity A adds. His §10 writes the boundary count as ln g; under A1 this ledger stores g itself, the integer, and keeps "ln g" only as a label.

| A | A factored | g = gcd(30,030, A) | g factored | capacity A / g | A / g factored | lcm(30,030, A) |
|---:|---|---:|---|---:|---|---:|
| 260 | 2² × 5 × 13 | 130 | 2 × 5 × 13 | 2 | 2 | 60,060 |
| 365 | 5 × 73 | 5 | 5 | **73** | 73 | 2,192,190 |
| 584 | 2³ × 73 | 2 | 2 | **292** | 2² × 73 | 8,768,760 |
| 819 | 3² × 7 × 13 | 273 | 3 × 7 × 13 | 3 | 3 | 90,090 |
| 11,960 | 2³ × 5 × 13 × 23 | 130 | 2 × 5 × 13 | 92 | 2² × 23 | 2,762,760 |
| 18,980 | 2² × 5 × 13 × 73 | 130 | 2 × 5 × 13 | 146 | 2 × 73 | 4,384,380 |
| 6,585 | 3 × 5 × 439 | 15 | 3 × 5 | 439 | 439 | 13,183,170 |
| 6,586 | 2 × 37 × 89 | 2 | 2 | 3,293 | 37 × 89 | 98,888,790 |

Status: **checked**. What the table says, in plain words:
- On 365 the rule leaves exactly 73, his star anchor; on 584 it leaves 292 = 4 × 73; on 18,980 it leaves 146 = 2 × 73. The three registers that the Venus and 18,980 spans join all leave a multiple of 73.
- On 11,960 it leaves 92 = 4 × 23, his check modulus 23 (reading §8, T20).
- 260 and 819 leave almost nothing (2 and 3): they are nearly inside the Safe Basis already.
- His §10 example checks exactly: R_77 × R_143 → R_1001 has (77 × 143) / 1001 = 11 states per fiber = gcd(77, 143), and exactly 1,001 of the 11,011 pairs agree mod 11.
- His sister-tray examples (§7, R2) check: 121 = 11² has capacity 11 on 30,030 and 1,331 has capacity 121; on any 11-free modulus the 121 sister keeps capacity 121.

The same rule on the codex's own 20-sign lane is the shared-anchor form the reading uses (reading §12, K3 and K4): 65 and 365 share 5 with 20, so they visit 20 / 5 = 4 signs; 584 and 52 share 4, so they visit 5 signs; 26 shares 2 and visits 10. These numbers return in the chain test (`CHAIN_BOUNDARIES.md`): the four lifts of F25–F28 and the four discs of the sled frame are 20 / gcd(20, 65) = 4.

---

## 3. The 37 tower

His ledger: 6,585 ≡ 36 mod 37 (his SHELL), 6,586 ≡ 0 mod 37 (his SPINE) [scholars: 6,585 is the Saros]. Rechecked:

| n | n mod 37 | n factored |
|---:|---:|---|
| 6,585 | 36 | 3 × 5 × 439 |
| 6,586 | 0 | 2 × 37 × 89 |
| 18,980 | 36 | 2² × 5 × 13 × 73 |
| 260 | 1 | 2² × 5 × 13 |
| 11,960 | 9 | 2³ × 5 × 13 × 23 |

Status: **checked**. New exact facts found in the check:
- 6,586 = 37 × 178, and 178 is the eclipse step the codex writes on F51–F58 (reading §4.4). So 6,585 = 37 × 178 − 1.
- 18,980 = 37 × 513 − 1, so the 18,980 register sits at −1 on the 37 lane, the same place as 6,585.
- 260 ≡ 1 mod 37.
- 36 ≡ −1 mod 37 and 36 × 36 = 1,296 ≡ 1, so 36 is its own inverse.

His v₃₇ = (r − K) mod 37 is the adjacent-anchor form of K-Elimination with M = 36 and A = 37: u = 36⁻¹ ≡ −1, so a value N = r + 36K has N mod 37 = (r − K) mod 37. Checked for every N < 5,000 with K read by K-Elimination, zero failures; the closed shells N = 36, 72, 108, 144 give 36, 35, 34, 33. This is the same form as the Venus 72/73 frame the codex uses (reading §12, K5).

---

## 4. Mock theta placement

His §12 places mock theta objects on registers (root-of-unity seams on the margin cartouches, theta cuts on the red/blue seam boundaries, Eulerian and parity laws on the bar-and-dot columns, q → −q and q → q² on the repeated register shifts, orders 3, 5, 7 on three register contracts). His own status for this is "proposed, not decoded". Status here: **open**.

What the pages give so far:
- The reading (§6) tested 27 codex integers up to 1,168 and found 584 and 364 on Ramanujan's 5n + 4, where Dyson's rank splits partitions into 5 equal classes, and nothing beyond the 5 seam that survives the number of tests run.
- Correction folded in from this check: that list did not include 819 or 11,959. Both are also on 5n + 4 (819 = 5 × 163 + 4; 11,959 = 5 × 2,391 + 4, the total the eclipse stations' own steps and dates give, reading §4.4). And 6,585 is on 7n + 5. The partition numbers there were computed exactly: p(819) (29 digits) ≡ 0 mod 5, p(11,959) (117 digits) ≡ 0 mod 5, p(6,585) (86 digits) ≡ 0 mod 7. These congruences are Ramanujan's theorems, so the computation confirms the progression placement, not a new property of the codex.
- So on 5n + 4 the codex integers checked so far are 364, 584, 819 and 11,959. The register placement of the mock theta objects stays open: placing them needs a pre-fixed degree set read from the pages (reading O6).

---

## 5. The five-link chain

His §12: "The 5-link chain held by the top composite figure on the repeated top register is a literal five-position movement register (… verified visually across photographed leaves, not yet counted exhaustively at high resolution)."

Against Test D (Tests A–I) and a recount from his photos of PDF 25–28:

| Page | Slotted bulges | Bulges plus the joints between them |
|---|---:|---:|
| PDF 25 [F25] | 2 | 3 |
| PDF 26 [F26] | 3 | 5 |
| PDF 27 [F27] | 3 | 5 |
| PDF 28 [F28] | 3 | 5 |

Status: **open, holds in part**. Five holds on F26–F28 only when the joints are counted, and not on F25. The chain test (`CHAIN_BOUNDARIES.md` §3) finds what the counts do match: on F26–F28 the three bulges are the lap count K = 3 of the page step 65 (65 = 5 + 20 × 3), and the five pieces equal 5, the page step's residue on the 20-sign lane (and the lap count of 365, since 365 ≡ 105 = 5 + 20 × 5 mod 260). F25 is one bulge short.

His §12 also places register depth (prime-power sister trays) on bar-and-dot column depth and register multiplicity on the band count across PDF 2–9. Status: **open** (placement). Test A's per-page register counts (`dresden_tests_A_I/registers.csv` in the shared folder) are the data a test of that would start from.

---

## 6. Ledger lines that touch the codex

| His ledger line | Status here | Where |
|---|---|---|
| 11,960 = 46 × 260 = 920 × 13; 2,392/81 = 11,960/405 | checked (46 × 260 = 11,960; 920 × 13 = 11,960; 2,392 × 405 = 11,960 × 81 = 968,760) | arithmetic |
| 11,960 = 2³ × 5 × 13 × 23 | checked | §2 |
| 6,585 ≡ 36, 6,586 ≡ 0 mod 37 | checked | §3 |
| v₃₇ = (r − K) mod 37 for N < 5,000; closed shells 36, 35, 34, 33 | checked | §3 |
| 121-sister capacity 11 on M, 121 on an 11-free payload | checked | §2 |
| Codex cycles {260, 365, 584, 819} verified by transcription | arithmetic checked; 260 and 584 located on pages; 365 epigraphic; 819 open | §1 |
| Codex register placement of mock theta phase laws | open | §4 |
| Folio-level decode (his open item 6: bar-dot counts per folio, matched to coefficient residues or seam constants; distinguish a 5-link count at high resolution) | largely answered: Tests A–I transcribed 3,259 groups and found the red/black chain mod 13 (93 of 152 triples); the reading's one transition rule covers every section read; the 5-link count is §5 above | §1, §5 |
| "Depth-area / dimension-volume" for the codex | superseded by his own audit (replaced by the shared-fiber count g, §2) | §2 |


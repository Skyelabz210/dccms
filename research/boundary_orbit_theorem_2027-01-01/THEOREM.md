# The boundary orbit projection theorem

1 January 2027. Formalization of the analysis Acid sent at 13:18 UTC with the words "Formalize this". That analysis was written by another assistant; its numbers are restated here as claims and every one of them is checked below with exact integers. Readings that are mine are marked "(Claude)".

**Result.** Every number in the analysis holds; no corrections were needed. The general theorem is proved below by gcd arithmetic alone and checked on all 450,000 pairs (M, R) with M up to 300 and R up to 1,500, with 0 failures and all four wrong variants caught. The orbit was also read through Acid's contract module, each B_k its own written state on the intact Safe Basis: 640 transductions, 0 mismatches, and the winding of B_k over 30,030 reads as B_(k−1) at every k tested.

## 0. Where it sits in Acid's record

- The object B_k = M^k − 1 is the lower flank of the shell M^(k−1) · M. Acid's Ramanujan cone lift of 29 Dec 2026 (Theory-of-the-One branch `claude/updated-winding-cone-lift-2026-12-29`, WHITE_PAPER.md) already holds its first two members: B_1 = 30,029 is the lower flank at c = 1, and "the shell M²: its lower flank M² − 1 = 30029 × 30031 … its upper flank M² + 1 = 73 × 12353437 carries the quarter turn". That quarter turn is the order 4 of M at 73 used below. The same paper's composition law ("flank readings multiply") is the star law of Lemma 1.
- The "Standard Seven Sisters" of the analysis are the paper's standard seven sisters (34, 57, 115, 203, 341, 481, 584).
- The step 65 of the additive fixture X_K = r + 65K (mod 584) is the Venus lock of the StarLift and Venus pack (dccms PR 8): 4 | 584 and 65 | 585, and the correction 2,340 = 36 × 65. The fixture itself, as an orbit on 584, is stated in the analysis and not in the pack.
- The 47-state count itself is not in any repository: I searched Theory-of-the-One main and PRs 39 to 43 and dccms main and PR 8 for 873,080 with 47, 1,679, the star formula and the (3, 44) pair. It enters the record with this write-up.

## 1. Definitions

- **M**, a positive integer. In CRAM, M = 30,030, the period of the Safe Basis {2, 3, 5, 7, 11, 13}.
- **The star.** x ⋆ y = x + y + xy on the integers.
- **The boundary sequence.** B_k = M^k − 1 for k = 0, 1, 2, …
- **The projection.** For a modulus R ≥ 1 (a sister tray), the projected orbit is B_k mod R, k = 0, 1, 2, …
- **The lane part and the off-lane part of R.** R_M is the part of R built from the primes of M, and R_M′ = R / R_M is the rest. R_M is read by gcd alone, with no factoring: start with R_M = 1, and while g = gcd(R / R_M, M) is above 1, multiply R_M by g. Then R = R_M · R_M′, gcd(R_M, R_M′) = 1, R_M divides a power of M, and gcd(R_M′, M) = 1.
- **The transient.** τ = the least k ≥ 0 with R_M | M^k (so τ = 0 when R_M = 1).
- **The period.** T = the order of M modulo R_M′, the least t ≥ 1 with M^t ≡ 1 (mod R_M′), and T = 1 when R_M′ = 1.

**Notation, settled.** The analysis called the two parts R_s and R_c and advised against the radical symbol, because the radical of a number is squarefree while the lane part here holds 8 (from the sisters 584 and 11,960). This write-up uses R_M and R_M′, "the part of R on the lanes of M" and "the part off them". For L and P, R_M′ = 23 × 73 is exactly the pair of registers that the instance contract (section 1) requires to be declared, because they are coprime to 30,030 (Claude).

**Symbols lost in the paste, reconstructed from the math.** (a) "where [R_s] contains all prime-power factors of R whose primes divide M, and [R_c] is coprime to M". (b) "Use τ = 0 when R_s = 1, and T = 1 when R_c = 1." (c) "The shared components of both L and P contain 8 = 2³ … from index 3 onward every power of M is zero modulo that component." (d) "The shared component simultaneously ensures that M^k is zero for k ≥ 3." (e) "One important distinction: [M^44 ≡ 1] applies to the coprime component, not to L or P themselves. Modulo 8, M^44 ≡ 0, not 1." (f) "Once k ≥ τ, the entire shared component is fixed at −1." (g) "the exponent index [k] in [B_k] is not automatically a day count". (h) "I recommend calling the first component [R_(M)] or [R_M] rather than [rad R]". Each reconstruction is confirmed by the outputs in section 6.

## 2. The star homomorphism

**Lemma 1.** For all integers x, y: 1 + (x ⋆ y) = (1 + x)(1 + y). Hence B_(a+b) = B_a ⋆ B_b for all a, b ≥ 0, with B_0 = 0 the identity of the star.

*Proof.* 1 + x + y + xy = (1 + x)(1 + y). With x = B_a, y = B_b: 1 + (B_a ⋆ B_b) = M^a · M^b = M^(a+b) = 1 + B_(a+b). ∎

Reduction mod R respects + and ×, so k ↦ B_k mod R is a homomorphism from index addition into (ℤ/R, ⋆). The map y ↦ 1 + y carries ⋆ to ordinary multiplication, so the projected boundary orbit is the orbit of M under multiplication, moved one seat down.

**Lemma 2 (the orbit read on the Safe Basis).** For k ≥ 1, B_k = (M − 1) + M · B_(k−1) = B_(k−1) ⋆ B_1. So B_k sits at the seat M − 1 on the primary tray (every lane p reads p − 1), and its winding over 30,030 is B_(k−1).

*Proof.* M · (M^(k−1) − 1) + M − 1 = M^k − 1, and 0 ≤ M − 1 < M. ∎

Reading (Claude): every state of the orbit after the first has the same seat; the whole state is the winding, and the winding of each state is the state before it. Projected to a sister b, this is the transduction formula with q = K mod (b / gcd(M, b)): B_k mod b = ((M − 1) mod b) + (M mod b)(B_(k−1) mod b). So the projected orbit is one affine map x ↦ Mx + (M − 1) on ℤ/b, the star with B_1.

## 3. The projection theorem

**Theorem.** For every M ≥ 1 and R ≥ 1, with R_M, R_M′, τ and T as in section 1:

1. for i < j, B_i ≡ B_j (mod R) exactly when i ≥ τ and T divides j − i;
2. the first repeat is B_τ ≡ B_(τ+T), and no pair of indices below (τ, τ + T) repeats;
3. the projected orbit has exactly τ + T distinct states.

*Proof.* B_i ≡ B_j (mod R) means M^i ≡ M^j (mod R). Since R = R_M · R_M′ with the two parts coprime, a number is divisible by R exactly when it is divisible by both parts, so the congruence holds mod R exactly when it holds mod R_M and mod R_M′.

*Off the lanes.* gcd(M, R_M′) = 1, so M is a unit mod R_M′ and M^i ≡ M^j (mod R_M′) exactly when M^(j−i) ≡ 1 (mod R_M′), that is, when T divides j − i.

*On the lanes.* M^j − M^i = M^i (M^(j−i) − 1). Every prime of R_M divides M, and M^(j−i) − 1 is coprime to M, so gcd(R_M, M^(j−i) − 1) = 1. Hence R_M divides M^i (M^(j−i) − 1) exactly when R_M divides M^i, that is, when i ≥ τ (powers of M from τ on are all multiples of M^τ).

Together: B_i ≡ B_j (mod R) exactly when i ≥ τ and T | (j − i). This is (1).

For (3): the states with k = 0, …, τ + T − 1 are pairwise distinct, because a repeat i < j among them would need i ≥ τ and T | j − i with 0 < j − i < T. Every k ≥ τ + T repeats the state τ + ((k − τ) mod T), which lies in that range, by (1). So there are exactly τ + T states. For (2): the least j with a repeat is τ + T, paired with τ. ∎

On the number line k ↦ B_k is injective for every M ≥ 2, and every B_k is read directly at its own index, B_1000 with its 4,478 digits as easily as B_3 (section 6). The τ + T states are what one sister R sees of that orbit; a sister that deepens a lane or adds an off-lane register sees more (Corollary 2).

**Corollary 1 (τ by valuations).** τ = the largest, over the prime powers p^e exactly dividing R_M, of ⌈e / v_p(M)⌉, where v_p(M) is the exponent of p in M. *Proof:* R_M | M^k exactly when e ≤ k · v_p(M) for each such p^e. ∎ On the Safe Basis v_p(M) = 1 for every lane, so τ is the depth of the deepest lane in the sister moduli.

**Corollary 2 (joining sisters).** For any R and R′: τ(lcm(R, R′)) = max(τ(R), τ(R′)) and T(lcm(R, R′)) = lcm(T(R), T(R′)). *Proof:* the lane part of lcm(R, R′) is the lcm of the two lane parts, and it divides M^k exactly when both do; the off-lane part is the lcm of the two off-lane parts, and M^t ≡ 1 modulo an lcm exactly when it holds modulo each. ∎ So a sister that does not deepen any lane (τ(R′) ≤ τ(R), in particular any sister prime to M, where τ(R′) = 0) leaves the transient where it was and can only lengthen the period. The transient is carried by the lanes and the period by the declared off-lane registers.

**Corollary 4 (the upper flank).** The upper flanks M^k + 1 = B_k + 2 give the same τ + T states, each moved up two seats, with the same first repeat (τ, τ + T). *Proof:* adding 2 is a bijection of ℤ/R. ∎

**Corollary 3 (the additive fixture).** The map K ↦ r + 65K (mod 584) has period 584 / gcd(65, 584) = 584 and no transient: every state recurs. It is a translation, the image of index addition under K ↦ 65K, while the boundary orbit is the image of index addition under k ↦ M^k. The two are different operations on residue space: the first visits all 584 seats of the shell 584; the second, on 584, has 3 entry states and a 4-cycle (7 states).

## 4. The three worked cases

| Projection | R | R_M | R_M′ | τ | orders of M off the lanes | T | states | first repeat |
|---|---|---|---|---|---|---|---|---|
| Four rings | L = lcm(260, 365, 584, 11,960) = 873,080 = 2³ × 5 × 13 × 23 × 73 | 520 | 1,679 = 23 × 73 | 3 | 22 at 23, 4 at 73 | 44 | 47 | B_3 = B_47 |
| Safe Basis joined | P = lcm(L, 30,030) = 201,681,480 = 231 × L | 120,120 | 1,679 | 3 | 22, 4 | 44 | 47 | B_3 = B_47 |
| Standard seven sisters | R7 = lcm(34, 57, 115, 203, 341, 481, 584) = 2,166,855,535,364,520 = 120,120 × 17 × 19 × 23 × 29 × 31 × 37 × 73 | 120,120 | 18,039,090,371 | 3 | 8, 18, 22, 28, 30, 12, 4 | 27,720 | 27,723 | B_3 = B_27,723 |

Facts behind the table, each printed in `outputs/verify_numbers.txt`:
- M ≡ 6 (mod 8), and B_k mod 8 for k = 0…5 reads 0, 5, 3, 7, 7, 7: the depth of lane 2 in 584 and 11,960 is 3 (8 = 2³, v_2(M) = 1), so τ = 3. Mod 520 the same start reads 0, 389, 259, 519, 519, 519.
- M ≡ 15 (mod 23) with order 22 = 23 − 1, so M is a primitive root at 23. M ≡ 27 (mod 73) and 27² ≡ −1 (mod 73), the quarter turn of the Dec 29 paper, so the order at 73 is 4. T = lcm(22, 4) = 44 and M^44 ≡ 1 (mod 1,679).
- M^44 ≡ 0 (mod 8), not 1: the period belongs to the off-lane part only. M^44 is not 1 mod L.
- P = 231 × L adds lanes 3, 7 and 11 at depth 1, so τ and T are unchanged.
- R7 contains P (lcm(P, R7) = R7). Its transient is still 3 (from 584); its period is 27,720 = 2³ × 3² × 5 × 7 × 11.
- T = 27,720 is read directly as the order of M modulo 18,039,090,371, and the 27,723 states are enumerated, each index read by one modular power (a jump to index k, no stepping).

## 5. The Codex search targets as exact tests

Each target is a test in `scripts/codex_signatures.py`, run on a positive control (the boundary orbit), a negative control (the additive 65-step fixture; the orbit with two positions exchanged; a splice of the two kinds) and, where it applies, the 34 source-checked values of the Dresden suite of 1 Jan 2027. Page order is kept: every test reads the sequence in the order given.

| Target | Test (exact) | What it shows on the controls | What it needs from the Codex |
|---|---|---|---|
| S1 three-state entry before a recurring configuration | least (μ, λ) with y_(k+λ) = y_k for every k ≥ μ that the sequence holds, a second lap seen | orbit mod L and mod P: (3, 44); additive fixture mod 584: (0, 584); exchanged orbit: not (3, 44) | at least 3 + 2 × 44 = 91 ordered terms to confirm (3, 44); 48 to see the first repeat |
| S2 a 44-step relation between repeated observations | positions i with y_i = y_(i+44) | orbit mod L: every i ≥ 3; additive fixture: none | a page-ordered run of 48 or more terms |
| S3 47 states, first repeat at (3, 47) | distinct count before the first repeat, and its pair | orbit mod L and P: 47, (3, 47); additive fixture: 584, (0, 584) | as S2 |
| S4 the factor-23 extension of a closed 37,960-day system | lcm(260, 365, 584) = 37,960 and lcm with 11,960 is 23 × 37,960; in orbit terms 37,960 gives 3 + 4 = 7 states and 873,080 gives 3 + 44 = 47, the 23 multiplying the cycle by 11 and keeping the entry | as stated, exact | ran on the 34 values: those carrying 23 are 11,960; 873,080; 1,364,360; 5,482,096; 7,857,720; 12,381,728, and the two of the form 23 × (a divisor of 37,960) are 11,960 and 873,080 |
| S5 additive against multiplicative progression | "additive" if x_(i+1) − x_i is one constant mod R; "affine" if one (a, c) with a ≠ 1 fits every step of x_(i+1) = a·x_i + c mod R (a found by exhaustive check, no inverse); else "neither" | additive fixture: additive, step 65; orbit mod 584 and mod 11,960: affine with (a, c) = (M, M − 1); a splice: neither | a page-ordered run of three or more written numbers per table |
| S6 the transient survives added sister observations | τ and T along 37,960 → L → P → R7 | τ stays 3 while T goes 4, 44, 44, 27,720; adding 16, 32 moves τ to 4, 5; adding 9 or 27 leaves it at 3 | the same chain read on a Codex sequence |
| S7 (Claude) which base makes the 47 | the theorem with the Codex's own counts as the base m on L | m = 30,030: (3, 44), 47 states; m = 20: 794; 13: 793; 52: 266; 260: 200; 360: 793; 364: 24; 819: 199; 1,820: 794; 2,340: 200 (each also enumerated) | decides whether a recurrence in a Codex table is the Safe Basis base projected onto the rings or the table's own base |

Reading (Claude): S7 is the instrument the analysis asks for in its closing lines, to tell source structure from recurrence made by the projection. On L, the (3, 44) pair belongs to the base 30,030; each Codex count as a base gives its own pair. A Codex table that shows (3, 44) on these rings would be carrying the Safe Basis base. The 11 in T = 4 × 11 enters as a factor of the order 22 = 23 − 1, not as a divisor of any ring; this sits beside Acid's reading of 27 Dec (dccms `research/dresden_theory_of_one_reading/READING.md`, T22) that 11 enters the Codex through displacements and not through spans.

**Friction, as tests.**
- F1. The 4 in T is the order of M at 73 (M² ≡ −1 mod 73). The 4 of the Venus lock "4 | 65" in the StarLift pack is gcd(584, 260) = 4. They are two different 4s that both sit on 584 = 8 × 73. Test: read the Venus table's own page-ordered numbers with S5 and S7 and see which 4 the table carries.
- F2. The index k is an exponent of M. A Codex test needs a source-native sequence whose positions are fixed by the page (station order, column order), not by k. The longest page-ordered sequence in dccms is the 69 eclipse stations of leaves 53a to 58b (`research/dresden_theory_of_one_reading/data/stations_from_his_halfcycle_zip.csv`). 69 terms see a first repeat of (3, 47) but fall 22 short of confirming a 44-cycle (91 terms).

**Run on the 69 stations** (`scripts/codex_stations.py`, `outputs/codex_stations.txt`). Each station's number was read as written, in page order, with nothing added up by the script:
- The running totals, corrected and as written, show no repeat mod L, P, 37,960, 11,960 or 584 over the 69 stations, and no 44-step pairs. The boundary orbit cut to 69 terms shows its (3, 47) repeat and 22 such pairs.
- The advances are 177, 148 and 178 (S5: neither one constant step nor one affine map). The station register is a translation register of the additive kind in Corollary 3, with the step changing between 177, 148 and 178.
- Reading (Claude): this is the distinction the analysis asked to keep. The eclipse stations carry the additive traversal; the multiplicative (3, 44) traversal is to be looked for in a table that multiplies, such as the page 24 multiples or the serpent numbers. The test is N1 below.

## 6. Verification record

| Script | What it checks | Output | Result |
|---|---|---|---|
| `scripts/verify_numbers.py` | every number of the analysis (V1 to V9) | `outputs/verify_numbers.txt` | all gates ok |
| `scripts/theorem_exhaustive.py` | the theorem on every (M, R), M ≤ 120, R ≤ 400, and M ≤ 300, R ≤ 1,500; τ by gcd equals τ by valuation; four wrong variants | `outputs/theorem_exhaustive.txt`, `outputs/theorem_exhaustive_300x1500.txt` | 450,000 pairs, 0 failures; each wrong variant disagrees on thousands of pairs |
| `scripts/corollary_checks.py` | Corollary 2 on 435,600 triples (m ≤ 60, R ≤ R′ ≤ 120) and Corollary 4 on 7,200 pairs | `outputs/corollary_checks.txt` | 0 failures |
| `scripts/cram_orbit_run.py` | the orbit through Acid's contract module (AGENTS.md sha256 8d52b69b…, PR 40 preflight, four controls first), each B_k one written state, k = 0…60, 100, 500, 1,000 (B_1000 has 4,478 digits) | `outputs/cram_orbit_run.txt` | 640 transductions, 0 mismatches; every lane reads p − 1; the winding read on sisters 873,080 and 1,679 is B_(k−1) in 126 of 126 reads; L and P read (3, 47); a +1 on the L sister is refused (T05), and B_3's 1,679 reading spliced onto B_47 is refused (O8), since B_3 ≡ B_47 there and only the source tag can tell them apart |
| `scripts/codex_signatures.py` | S1 to S7 with their controls | `outputs/codex_signatures.txt` | all gates ok |
| `scripts/codex_stations.py` | S1, S2, S3, S5 on the 69 page-ordered eclipse stations | `outputs/codex_stations.txt` | no (3, 44) signature: the register is additive |

CRAM setup of the contract run, as printed: primary S6 = {2, 3, 5, 7, 11, 13}, M = 30,030, untouched. Sisters: the standard seven sisters 34, 57, 115, 203, 341, 481, 584; the rings 260, 365, 11,960; L = 873,080; P = 201,681,480; 1,679; and the contract's own covering sister for each target (13,432; 144,312,722,968; 8; 184). Extension lanes 17 and 19. Declared registers 23 and 73. Starting offset: each B_k as written, loaded once; no counter, no stored K, no stepping. Controls T05, T08b, O8 and T03f (10,582 of 10,582 caught) passed before any reading. Reads: transduce(b) for ten targets, K_overlap on two sisters.

Exact integers only throughout: no floats, no Garner or mixed radix, no Fermat inverses (the only inverse is the contract's own pow(m, −1, a)), the Safe Basis unbroken. The preregistration `PREREG.md` was hashed (sha256 dbb1acfe…) before the first script existed; every output prints that hash on its first line.

## 7. Lean

`lean/BoundaryOrbit.lean` states the star lemma, the homomorphism, Lemma 2 and the projection theorem in Mathlib terms (ZMod, orderOf, Nat.find). The three lemmas are closed by `ring`; the theorem is stated and left as `sorry`. The file is not compiled: no Lean toolchain is installed in this workspace.

## 8. Next tests

- N1. Read a table that multiplies (the page 24 Venus multiples, the serpent numbers of pages 61 to 69) from the facsimile in page order, then run S1 to S7 on it. S1 needs 91 terms to confirm (3, 44); S2 and S3 need 48.
- N2. F1 above: the Venus table's own numbers through S5 and S7.
- N3. Compile the Lean file once the toolchain is installed, and replace the `sorry` with the gcd proof of section 3.

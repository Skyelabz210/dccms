# Collected Dresden work: one record

Prepared 16 December 2026 from the 15 files Acid sent at 8:11 AM CT, the six page photos sent with his 8:21 AM message, and his 8:07 AM analysis of the visual inventory (Facts 1–6, Tests A–I). Every file was read in full; the three zips were unpacked into separate temporary folders and nothing in them was run.

**How to read the tags.**
- **[work]** what a file says, with its line number where it matters.
- **[ran]** an exact-integer check run for this record. Scripts and their printed output are in `checks/` beside this file. No floating point, no Garner or mixed-radix step, Safe Basis {2,3,5,7,11,13} kept whole.
- **[my reading]** Claude's own interpretation or field knowledge, offered to connect pieces. None of it is his rule.

Wording for errors follows his distinction: **wrong** (the technique is incorrect), **off by one** (a correct application missing a piece), **superseded** (replaced; the earlier stays valid in its scope), **open** (not settled by anything in the collection).

---

## 1. What the collection comes to

1. **The arithmetic holds.** 39 exact checks of stated numbers across the exposition, the transport paper, the Turtle diagrams and the half-cycle audit all pass [ran]. Two statements differ from their own parameters: the exposition's 43,552 star-frame states is 41,472 when counted from the stated grains and signs, the figure the transport paper already records as the erratum value (F1); and its schedule example needs the Safe Basis to supply the factor 7 of target 1001, after which two sign schedules work, not one (F14).
2. **The 69-station half-cycle replay reproduces row for row** (69 of 69) [ran]. Its "constant residual one at stations 23–69" disappears when the chronology takes the codex's own written 178 at station 23, and its station-6 residual disappears when it takes the codex's own written total 1033 at station 6. After both, every dated station agrees except station 11 (the half-cycle the audit confirms) and the two damaged stations 18 and 19 [ran]. In his vocabulary this is off by one: a correct chronology missing one 178.
3. **The page key is now fixed.** The files use three page numberings (WDL PDF page, Förstemann page "F", SLUB canvas). From the half-cycle README's own statement and the facsimile itself: PDF 1–28 = F1–F28; PDF 29, 30, 31 and PDF 64 are the four leaves that carry no Förstemann number; PDF 32–63 = F29–F60; PDF 65–78 = F61–F74 (section 2).
4. **His 8:07 Facts 3 and 4 list pages the inventory text does not support, and miss pages it does.** The left oval column is on PDF 25–28 (not 30, 34, 35; PDF 30 is one of the unnumbered pale leaves); turquoise is on PDF 4–6 and 36–53, not on 35. The corrected lists are in section 5. Facts 1, 2 and 5 hold as dominant patterns, with exceptions the inventory names.
5. **Fact 6 ("no dating structure") meets his own transcription.** `stations.csv` pairs every eclipse interval with a coefficient and a day sign (69 pairings), and the eclipse strips show the oval day-sign columns beside red coefficients. [my reading] This does not count against the toolkit reading: in `HalfCycle.lean` each date is computed as a two-lane residue state (tone = (10+t) mod 13 + 1, sign = (7+t) mod 20, on the 13 × 20 lattice of 260), and each interval acts as the operator on it. The "date" is the state the operator lands on.
6. **His atlas loop (5 December) already measured the two things his 8:21 message names as key.** The largest colour-class turnover in full frames is PDF 28→29, the step into the first unnumbered pale leaf; in centre crops it is PDF 77→78, the step into the flood page F74 (maroon and blue gains) [work, PHASE-001 log]. His repo's `FINAL_DRESDEN_CONCLUSION.md` already calls PDF 29–31 and 64 non-blank "Anchor Zones" and PDF 78 the "Supercycle Terminator".
7. **The Tests A–I material is largely in hand for pages already described.** The Venus table (PDF 49–53 = F46–F50) and the first two eclipse pages (PDF 54–55 = F51–F52) sit inside the 55 described pages, so the "same template on known arithmetic" test of his 8:07 section 5 can start before pages 56–78 are described.
8. **Second batch (section 9).** Every number in the March to December process artifacts was checked exactly (66 checks), and the artifacts line up into one path: March names the substrate and the 13, June the Safe Basis and the shadow 11, the poster the dual shell, the 27–29 November Carapace proves it and ties the codex carriers to 73, and the workbench turns it by hand. The Carapace's carriers hold, and its grains 5 and 8 are the codex's own: 365 / 73 and 584 / 73, with the Venus table's 8-day last interval as the gap at grain 8. F1 and F14 both start in the Carapace; Theory of the One's 2 December text already settles F14 by giving the 144 frame a reading mod 77. The poster's worked example, the Cosmic Turtle's (13, 20, 365) and its "Day 8 = K'ayab", and the June paper's 13-night Lords of the Night and Grover figures do not check (F15–F45).

---

## 2. The page key: PDF ↔ Förstemann ↔ SLUB canvas

| WDL PDF page | Förstemann page | Evidence |
|---|---|---|
| 1–28 | F1–F28 | PDF 24 is the numbers-only page with red zero shells (F24); PDF 25–28 are the four New Year pages with left day-sign columns and standing figures with segmented staffs (F25–F28), matching `Dresden-four-carriers 2.png` |
| 29, 30, 31 | none | pale leaves, red frame traces only (inventory lines 559–642; thumbnails `page_key/wdl_pdf_pages_20-50.jpg`) |
| 32–63 | F29–F60 (PDF = F + 3) | [work] half-cycle README: "PDF leaves 54–61 (F51–58)". Content agrees: PDF 48 shows the three figures under compartment bands (F45, Mars table), PDF 49–53 the Venus layout with three framed scenes at right (F46–F50), PDF 54 the all-tabular eclipse page (F51), PDF 55 the eclipse page with the radiating composition in its lower half (F52, matching strip F52b), PDF 63 the red battle page (F60) |
| 64 | none | the pale leaf in `IMG_2201.png` |
| 65–78 | F61–F74 (PDF = F + 4) | PDF 65–66 the serpent-number pages (F61–F62, `IMG_2200`, `IMG_2199`), PDF 73 the large blue serpent (F69), PDF 78 the flood page (F74, `IMG_2187`) |

Count: 28 + 3 + 32 + 1 + 14 = 78. [ran] The six 8:21 photos were matched to the repo facsimile by integer pixel distance; each match is about ten times closer than the next candidate: `IMG_2187` = PDF 78 (F74), `IMG_2189` = PDF 76 (F72), `IMG_2190` = PDF 75 (F71), `IMG_2199` = PDF 66 (F62), `IMG_2200` = PDF 65 (F61), `IMG_2201` = PDF 64 (unnumbered leaf).

**SLUB canvases.** The exposition's Section 11 uses SLUB canvases PHYS_0002–0006 and 0011–0020 (line 168). His repo note `docs/imagery_sources.md` says SLUB sheet indices 16–24 are F16–F24 and that LoC/WDL hosts a copy of the SLUB photographs; both sets have 78 images. On that basis PHYS_000n = PDF n, so Section 11's corpus is F2–F6 and F11–F20 (the almanac pages). [open] One side-by-side image of any canvas past 28 settles whether SLUB counts the blank leaves the same way.

**Named pages translated.** His 8:07 page numbers are PDF pages: Fact 3's "24, 26, 27, 28, 30, 34, 35, 38, 41" = F24, F26–F28, unnumbered leaf, F31, F32, F35, F38. Turquoise "35–41" = F32–F38. Fact 5's "33–34, 40, 41" = F30–F31, F37, F38. The "eclipse section in pages 56–78" is PDF 54–61, of which PDF 54 and 55 are already described. The WWII-damage list in his repo (F2, 4, 24, 28, 34, 38, 71, 72) is PDF 2, 4, 24, 28, 37, 41, 75, 76.

---

## 3. File by file

### 3.1 Exposition: "Exact Computation on Chinese Remainder Lattices" (.md, 212 lines; .pdf, 8 pages)

**Holds.** Ten theorems and two corollaries on residue-native computation: losslessness (Thm 1), direct weighted reconstruction at the boundary (Thm 2), K-Elimination with coprime, adjacent and overlapping anchors (Thms 3–5), observability and base extension / transduction (Thms 6–7), single-fault detection with a check modulus (Thm 8), square roots of unity as twists (Thm 9), coincidence of two shells (Thm 10). Benchmarks against the mixed-radix cascade (Section 9), the Dresden carrier arithmetic and the archived flow-field twists (Section 10), the 132-group mark corpus (Section 11), formal status (Section 12), and the Lean addendum on the commit fde33876 chain (Section 14).

**The PDF is an earlier render.** Its text matches the .md word for word except that it has no Section 14 and a shorter reference 6; its formulas do not come through as text. The .md is the current version.

**Built / proved / measured.**
- Proved analytically [work]: Thms 1–10 and the two corollaries. The proofs read correctly except the Thm 3 line noted in F4.
- Measured in the session that wrote it [work]: register writes and non-semantic states for the mixed-radix cascade against direct reconstruction (28 writes; about 24 non-semantic states; 0 for the direct form and the pair path), the 132-group corpus audit. These are not reproducible from the collection (seeds and corpus data are not attached).
- Machine-checked [work]: Theory of the One, 375 declarations replayed 29 November 2026; k-elimination-lean4, 51 theorems. Section 14's pending item (the `#print axioms` run on the commit fde33876 chain) is answered by the transport paper line 103: the chain compiles under Lean 4.27.0-rc1 with only propext, Classical.choice and Quot.sound.

**Numbers that check [ran].** Primorial 9,699,690; φ(30030) = 5,760 and 24,270 non-units; the 1001 fixture on (36, 37); Thm 4 exhaustively with 0 mismatches (41,472 states); Thm 5 on (12, 18): 216 pairs, 36 compatible, and on (77, 143): 11,011 pairs, 1,001 compatible, 0 mismatches; 59,000 / 59 lanewise; the Thm 7 call X = 30,031 to 242; the joint periods 81,111,030 and 2,352,219,870 of the schedule example (the schedule claim itself is F14); 69 of 69 single faults caught by 23; the roots {1, 12, 131, 142} of 1 mod 143 and the orders 2, 4, 28, 28; the coincidence corollary (gcd 3, 314159 ≡ 2 mod 3, period 3,233,230); P = 1365 × 7106 and the bounds 1,257,585 and 9,698,325 (with 1,257,762 = 7106 × 177 as the earlier off-by-one bound); the Maya carriers 360, 365, 576, 584; 37,960 = 104·365 = 65·584 = 146·260 = 2,920·13; the page-24 corrections 33,280 and 35,620; the flow-field twists (143·47 = 32·210 + 1, classes 165 and 87); the Section 14 gap identity for k in [−500, 500] and all 20 day ranks; the F25–F28 gaps 0, 5, 10, 15.

**Cross-file recurrence [ran, my reading].** In the pair path, the winding multiplier is 1365⁻¹ mod 7106 = **177**. The same 177 is the velocity of his canonical orbit (Thm 10 corollary), the Turtle's "step of 177", and the dominant eclipse interval in `stations.csv` (54 of 69 stations). [ran] 7106⁻¹ mod 1365 = 1331 = 11³.

**Section 1 nomenclature against CRAM.** He holds that the system is CRAM, not RNS or RRNS: heterogeneous lanewise operators and transductive coupling between lanes.
- Kept: residue vector as the whole state with K derived on demand, never stored (Thm 6, line 104); Garner retired with a measured reason (line 66, A2); sister trays allowed to share factors (Thm 5, "neither modulus need be prime or coprime"); the canonical output as the pair (K, r).
- Dropped: "Lane = residue channel" (line 18) gives every lane the same operation, while his lanes carry their own operators (the twists of Thm 9 already act differently per lane but the table does not say so). "Fifth Operator, transduction = exact modular projection, base extension of one coordinate" (line 27) keeps the one-way projection and drops the coupling between lanes. "(Shadow) Lift = Chinese remainder reconstruction" (line 23) names Lift by the operation A2 calls obsolete; A2 derives the number through K-Elimination and one modular subtraction with no precomputed constants, while Thm 2 uses precomputed idempotents. The pair path in Section 9 is the A2-shaped route and already appears in the same paper.
- Basis: the abstract takes "the first eight primes" as the basis (line 9). The Safe Basis stays whole; his framing puts 17 and 19 on top as extension primes rather than in the base.

**Frictions:** F1–F7, F11, F13 and F14 in section 6.

### 3.2 "Exact Nonlinear Transport on Residue Lanes" (5 December 2026, 486 lines)

**Holds.** An exactly evolved three-plane pulse (background 10,000) whose reduced denominator grows to 242,955 bits by step 8; the Dresden lift as a two-reading decoder on six frames; a prime census of denominators; the pressure-difference law for when a fresh prime enters; per-prime lanes over 100 to 200,000 steps; the ternary chart; observation cost; an audit of the Theory of the One white paper; a 15-test graph of open items (A1–D4); the codex ledger (line 424).

**Built / proved / measured.**
- Proved [work]: the pressure-difference law (section 6, a short proof, plus the no-cancellation argument for primes above 5, attributed to Claude in the paper).
- Measured [work]: 0 mismatches over about 82,000 fresh primes at each of 8 steps; 1,872 lane checks (1,833 nonzero); ternary chart against a plain 3-adic lane at 5,994 values to step 1,000; residue observation about 10.0 µs per step at 2^61 − 1 (timings are display only); a native read with no Garner step and no oracle scale, exact at steps 1–9 (adjacent pair M and A = 4M + 1, K = 4(r − v) mod A, which is Thm 4 with c = 4).
- Superseded inside the paper [work, line 342]: "the reduced fraction's size is a floor for any exact representation" withdrawn; the initial pulse and the recurrence specify the state at any step.
- Compiled [work, line 103]: the Lean chain ExactObservation → UniversalLift → DresdenLifts and the scratch FluidLifts.lean.

**Numbers that check [ran].** The six lift frames (260; 120,120; 90,090; 360,360; 1,921,920; 2,432,430 compatible pairs); the tag D = 2,591,999,993,520,000 with v₂ = 7 and v₃ = 5; 20,026 = 2·17·19·31; lcm(65, 364) = 1,820; the F27 instrument's exact p = 1/31,824 = 1/C(18,7); 4/180 = 1/45; D₆₀ = 56,786,730; 58,240 = 8.1.14.0; the star-frame count 41,472 (line 362).

**Codex-side items it carries [work, line 105 and 424].** The F73 glyph test (tail 4 in 180), the F27 instrument (AUC 0.903, p = 1/31,824), the 65-series of IV Eb (28 members) and the tower 65 → 1,820 → 7,280. Open ledger: locate 58,240 and 1,820 on F70–F71 (PDF 74–75), check the mod-20 day-sign glyphs, hand-trace F73 (PDF 77), reconcile the F53a column-0 total 157 or 177 (station 1 of the half-cycle: transcribed upper 157, corrected 177), read the numerals at the top of F25–F28, find the discriminator between 4 Caban and 5 Caban at F26.

**Friction:** F8 (section 6), a minor one on the native-read size column.

### 3.3 The independent visual inventory (.md, 1,545 lines; .pdf, 99 pages)

**Holds.** 78 page slots by PDF page of the WDL facsimile rendered at 1774 × 3500 px; pages 1–55 described (1–21 as short summaries, 22–55 in full reviewer entries), 56–78 pending because the run ran out of credits. No glyph readings, no dot/bar values, no scene labels, no folio mapping by design. The .pdf is the same text without the 78 local image links.

**Measured.** Layout, colour and condition by page, in words, with stated confidence. Nothing is counted.

**What it establishes at the size of its evidence [work].** The red-ruled stacked-register layout on most described pages; left columns of oval cartouches on PDF 25–28; turquoise in specific patches; recurring figure-and-animal compositions; long segmented implements on PDF 25–27. It reads PDF 29–31 as surface loss; PDF 64 appears only in its scope note.

**Its own limits, quoted.** "Do not treat absence of a description as absence of content" (line 1338); "absence in this scan is not proof of original absence" (line 1532); "Page 64 is included as a severely abraded page" while PDF 64 is pending (line 1541).

**Frictions:** F9, F10 (section 6). Section 5 below lists what it gives each test.

### 3.4 `DresdenCodex-first-pass-batch01 4.zip` (14 entries)

**Holds.** `First-pass-01.md`, an image-only narration of PDF pages 1–5 from the embedded 684 × 1,350 px JPEGs; five source scans; five crop sheets of three overlapping vertical crops each, with pixel bounds.

**Adds to the inventory [work].** PDF 3: a dense upper area and a mostly open pale lower field, with oval outlines down the left edge. PDF 4: a vertical chain of small enclosures down the left margin, blue-green rectangles, and a long blue-green form with "repeated vertical dividers or posts" across the middle. PDF 5: three zones by red rules and a blue-green mass entering at the left of the middle zone.

**[my reading, from the scans]** The blue-green form on PDF 4 runs to the right edge of the leaf and the blue-green mass on PDF 5 enters at the left: one painted body crossing the leaf boundary. That makes PDF 4 and 5 adjacent in the painting, a direct physical join for Test L. `croc2_boxes_B.png` shows a turquoise scaled creature of the same kind; its page is not named in the collection.

### 3.5 `Dresden-69-Half-Cycle.zip` (21 entries)

**Holds.** 16 register strips F51a–F58b from the WDL facsimile (PDF 54–61); `stations.csv` (69 stations: leaf, column, corrected cumulative total, corrected advance, transcribed upper total and advance, transcribed lower step, transcribed coefficient and day sign, restorations in parentheses); `replay.csv` (the output); `HalfCycle.lean`, which imports `DresdenLifts` and reproduces `replay.csv`; a README.

**Built.** The station transcription and the replay program. **Measured [work].** Against baseline 11 Manik at day zero: station 11 sits exactly half a 260-day cycle (130 days) from the corrected chronology ("confirmed"); station 6 sits at −1; stations 23–69 sit at +1; stations 18 and 19 cannot be fixed (damage). **Not reproduced here:** the Lean run (no toolchain in this session).

**[ran]** `stations_check.py` recomputes all 69 replay rows in exact integers: 69 of 69 match. The corrected chronology totals **11,958** days with 54 × 177, 9 × 148 and 6 × 178. The canonical eclipse total 11,960 = 9 × 148 + 8 × 178 + 52 × 177.

**[ran] Where the residuals sit.** `residual_check.py`:
- with station 23's advance taken as 178, the codex's own lower step there, all 47 residuals at stations 23–69 vanish; total 11,959;
- with station 6's total taken as 1,033, the codex's own upper total there (its 178 then falls at station 7, as the codex's upper totals also put it), the station-6 residual vanishes;
- after both, only station 11 (130), station 18 (20 possible offsets) and station 19 (13 possible offsets) differ from zero.

[my reading] Both residuals are places where the scribe's written numbers already carry the day the corrected chronology moved. The day still separating 11,959 from 11,960 is not visible in any of the 69 station dates.

**Naming note.** The Astrology audit cites Justeson (2025) for "69 new-moon dates within a 405-lunation span, with 55 stations". The half-cycle's 69 "stations" are elapsed intervals, a different count under the same word.

### 3.6 `Dresden-Atlas-Research-Loop.zip` (36 entries, run atlas-swarm-001, 5 December 2026)

**Holds.** A ticketed research loop over a pinned 78-page pixel audit (`inputs/Dresden-78-page-audit.zip`, sha256 ad5799ae…, not in this collection): agent roles, three verified tickets with worker scripts, outputs, pins and independent reviews, and three follow-up tickets in state "ready".

**Measured and independently reviewed [work, review logs].** Colour classes: void, ink, stucco, blue, maroon, ochre, terracotta.
- **SHELL-001** (shell endpoint pair density, 308 comparisons): largest change PDF 74→75 (F70→F71) in all four framings; runner-up depends on framing.
- **PHASE-001** (colour-class turnover, 154 identities): full-frame leader PDF 28→29 (F28 → first unnumbered leaf: stucco gain, void loss), turnover 71,777/2,052 percentage points; centre-crop leader PDF 77→78 (F73 → F74 flood page: maroon and blue gains), 2,549,315/56,133 pp.
- **BLUE-001** (vertical share of blue directional votes): leader starts at PDF 38 (F35→F36) at floors 0–25 basis points, at PDF 72 (F68→F69, into the large blue serpent page) at 50 basis points.

**Open [work].** SHELL-002 (where the PDF 74→75 change sits, 3 × 3 tiles), PHASE-002 (crop against outer frame for 28→29 and 77→78), BLUE-002 (leave-one-tile-out for 38→39, compared with 72→73). Not reproduced here: the input audit is not attached.

### 3.7 `Turtle-CRT-Paired-Shell-Diagrams.pdf` (4 pages)

**Holds.** A concept instrument, labelled as "not an archaeological reconstruction": a primary carapace of six plates (address mod 30,030), a hand-held sister insert, seam pins that check the shared modulus, and a plastron selector. Worked example on the 121 sister: r = 6, K selected as 5 by s = 116; harmonic phase on the 121 shell; a sister at 60,061 = 2M + 1 (inverse −2) giving K mod 17; a poster shell 7,106 sharing lanes 2 and 11 with 30,030 (the mod-22 seam), reading power 323, joint cycle 9,699,690; the half-turn join (15,015 and 3,553); controls; a reference replay of 840,847 cases.

**[ran]** Every number checks: the sister row 6, 28, 50, …, 105; the selection q = 5; 30,030 mod 121 = 22; 11·6 ≡ 11·116 ≡ 66 mod 121; 60,061 = 17·3,533; gcd(30,030, 7,106) = 22; marks 13,859 and 1,495 for 314,159; first join after 4,535,686 ticks.

**For the codex [work].** Its page 3 sets a scoring protocol for imagery tests: freeze modulus, step and harmonic before decoding, predict a held-out panel, compare against equal-spacing ornament and a reversed reading. Its page 4: "Do not identify a half-turn from a symmetrical oval alone." Both apply directly to Tests B, D and E.

### 3.8 `Astrology Remastered Research and Technical Audit.pdf` (12 pages, 14 October 2026)

**Holds.** An audit of his astrology_remastered repo at revision 42b1479: 71 test suites, 6,838 assertions, a 1,296,000-position ring sweep with 0 mismatches, 21/21 no-float checks, 502/502 astronomy checks. Its Dresden content: the app's 30,030 phase is an app-defined modulus, not a codex period; the Dresden Venus and eclipse tables are not implemented in the app; it cites Justeson 2025 and Wells 2015.

**Connection.** In this collection 30,030 appears as the lane basis, and the codex periods used are 260, 365, 584, 37,960 and 11,960; nothing in the collection presents 30,030 as a codex period.

### 3.9 Single images

- **`Dresden-four-carriers 2.png`.** Upper registers of F25–F28 (PDF 25–28) with transcribed day pairs Eb→Ben, Caban→Etznab, Ik→Akbal, Manik→Lamat; burden identifications credited to Milbrath (2022); note: "The day-sign columns have no written coefficients." [ran] The four first signs step by 0, 5, 10, 15 from Eb, the 65-day stride of `DresdenLifts`; each pair's second sign is the next day sign. The staffs on all four are segmented (Test D).
- **`p12_attachment_metric.png`.** F12 (PDF 12) middle register: a left column of five day-sign cartouches with gaps 68, 32, 29, 11 and 18 px, a caption block offset 9 px, staff-to-hand 2 px. It shows a left day-sign column on an almanac page the inventory entry for PDF 12 does not mention.
- **`venus_coefficient_cells.jpg`.** Red coefficient cells of Venus-table columns B and C, rows 1–9. The bars in these cells are written vertically.
- **`croc2_boxes_B.png`.** A turquoise scaled creature head with one boxed eye-like mark; page not named.
- **`splice_fingerprint_flags.png`.** [ran] Two 128 × 96 panels with a 4 px white gutter: left, 8 × 8 px block noise in 21 grey levels; right, black with a white 80 × 64 block (5,120 px) at the right edge. No file in the collection says what it flags.

### 3.10 The six page photos (8:21 AM) and his stated position

His words, from the 8:21 message: "the color registers are gonna be key the areas that are damaged. I believe our are really just the edges and the centerpieces on certain objects they may look damaged but they actually aren't … the smudging of the page from the top and bottom on certain pages … is … a property directly attributed to the ethereal type imagery depicted by what looks like smoke or white streams." And: "The flood page I think it's gonna be very important because I believe it's a color key that that shows how the implementation kit can be utilized to be applied towards the additional pages … the thick black bordering around a number of cliff type items … variations of blackness of darkness … I believe this page is a sampling page." And on the pale leaf: "It's an intended switching you can view this from bottom to top notice the center."

The photos [ran, matched]: the flood page F74 (`IMG_2187`, maroon ground, turquoise streams, black figure); F71 and F72 (`IMG_2190`, `IMG_2189`), number pages with turquoise dotted vertical streams; F61 and F62 (`IMG_2200`, `IMG_2199`), the serpent-number pages; and the unnumbered leaf PDF 64 (`IMG_2201`).

Where other files touch colours, pale zones or damage:
- The atlas loop's PHASE-001 leaders are the step into the first pale leaf (PDF 28→29) and the step into the flood page (PDF 77→78) [work].
- His repo's `FINAL_DRESDEN_CONCLUSION.md` §3: "Pages P29-31 and P64 are not blank paper. They contain 25-59% dark pixels … They mark critical 'Anchor Zones'", and §4 D: "P78: Confirm Supercycle Terminator status (17% red substrate)" [work, repo].
- The inventory treats PDF 29–31 as surface loss and says absence is not proof of original absence [work].
- His repo's imagery note lists F71 and F72 among the eight pages with WWII water damage (from his `The Dresden Codex.md`); those are the two photos with turquoise dotted streams [work, repo].
- [my reading] The four pale leaves are exactly the four leaves outside Förstemann's 74 numbers, in two positions: three between F28 and F29, one between F60 and F61.
- The colour and pale-zone tests themselves belong to the separate task; this record only places the evidence.

### 3.11 His 8:07 analysis (Facts 1–6, Tests A–I)

Handled in sections 5 and 6: what each Fact rests on in the inventory text, the corrected page lists, and what the collection already supplies to each test.

---

## 4. How the pieces connect

**One machine across five files [work].** The adjacent-anchor read K ≡ εc(r − s) mod (cM + ε) (exposition Thm 4) runs the 36/37 fixture, the 72/73 carriers of Section 10, the native read of the transport paper (c = 4), and the Turtle's 60,061 sister. The overlapping-anchor read (Thm 5) is the transport paper's Dresden lift table, the Turtle's 121 sister and the codex's own 65/20 frame. The 65/20 frame is formalised in `DresdenLifts.lean` (Section 14), drawn in the four-carriers image, and imported by `HalfCycle.lean`.

**The calendar as state [my reading].** A tzolkin date is a pair (coefficient mod 13, day sign mod 20) on 13 × 20 = 260, so a date is a two-lane residue state and a distance number is an operator that moves it. `HalfCycle.lean` computes exactly that, lane by lane, and never forms a positional day count. His 8:07 reading of "operator applied to state" and the codex's own dated entries are the same structure seen from two sides. In standard field terms (mine, not used as authority): on almanac pages the black dot/bar numbers are intervals and the red ones are coefficients of the dates reached; the left day-sign column is the day-sign lane; that is Fact 2's operator/state split with Fact 3's column as the state's mod-20 lane.

**Zero is a separate sign [my reading, from the strips].** In the eclipse strips (F51a, F52a) the red almond shapes sit in the positional number rows where a place is empty. The inventory's "red almond/eye-shaped marks" (PDF 8, 24, 54 described; 58, 62, 67–68 listed) are these. Section 11's "zero-dot groups" are bars-only digits (5, 10, 15), a different thing from this sign.

**Orientation [work].** Section 11 finds vertical orientation rare in its corpus (F2–F6, F11–F20 by the page key). The Venus coefficient cells and the eclipse strips write red coefficients with vertical bars as the norm. His 5–6 December note that dots run "sometimes horizontally, sometimes vertically" fits both: orientation tracks the page section.

**Colour [work].** The atlas loop measures his colour roles as pixel classes (blue, maroon, stucco, void and three more); its leaders sit on the pale leaf, the flood page and the blue serpent pages. His 8:21 position, the repo's Anchor Zones, and the inventory's loss reading all point at the same four leaves and the same flood page.

**Lean [work].** The exposition says the Section 14 axiom run is pending (line 188); the transport paper records that the chain compiles with the three standard axioms (line 103); `HalfCycle.lean` runs on that chain.

---

## 5. What the collection gives Tests A–I (and J–M)

The facsimile pass itself is the other task's work. Below is what is already in hand, from the inventory text (by PDF page, with Förstemann page in brackets) and the other files.

**Test A, register count.** Inventory wording: three registers or bands on PDF 5, 7, 9, 10, 12–22, 25–27, 33, 35–45; two pictorial registers on PDF 32 [F29] and 47 [F44]; four to five bands on PDF 34 [F31]; several zones on PDF 23; no scene on PDF 24 [F24] and 54 [F51]; three framed scenes stacked at the right of a text field on PDF 49–53 [F46–F50, Venus]; no registers on the pale leaves PDF 29–31. His trial-session extraction (quoted in the 8:21 message) gives 3 for PDF 32 where the inventory says two; that is one page to look at directly.

**Test B, turquoise.** Inventory: PDF 4, 5, 6 (blue panels); 36 [F33] middle-left rounded rectangle and lower-left patch; 37 [F34] middle-left rectangle, lower blocks; 38 [F35] turquoise inset holding dots and bars in the middle-left panel, blue-green patches under the winding serpent at middle right; 39 [F36] vertical panels at the left of the upper and middle scenes; 40 [F37] bands round the upper-centre figure and accents middle right; 41 [F38] wavy marks and basin lower left; 42 [F39] accents upper, turtle interior lower right; 43 [F40] bands under the boats; 44 [F41] patches and a turquoise figure; 49–53 [F46–F50] blue and blue-green grounds. Not on PDF 35 [F32]. Beyond the described pages: F61, F69, F71, F72, F74 (photos and thumbnails).

**Test C, left column length; Test H, alignment.** Oval or sign columns down the left: PDF 3, 4 (batch 01), 24, 25, 26, 27, 28 (oval cartouches), 32, 41, 43, 45, 46, 48, 49, plus F12 (`p12_attachment_metric.png`, five cartouches). Columns in the centre, not the left: PDF 36 and 38. Not on PDF 30 (pale leaf), 34 or 35. His trial extraction: about 12–14 ovals on PDF 26–27, running full height and sitting both at and between register lines.

**Test D, chain links.** The segmented staff is on F25–F28 (PDF 25–28), shown in `Dresden-four-carriers 2.png`. His trial extraction: about 5–6 units on PDF 26–27.

**Test E, figure and animal.** Inventory: figure over a long curled creature-form (PDF 28 [F28]); turtle-like form beside a seated figure (33 [F30]); large animal beside seated figures (34 [F31]); turtle-like body in a crowded panel (38 [F35]); figures arranged toward a shell-backed animal (39 [F36]); figures above, astride and beside three low animals in one register (40 [F37]); figure on a face-shaped support (41 [F38]); figure above a turtle (42 [F39]); figure seated on a four-limbed creature (43 [F40]); long reptile below figures (46 [F43]); opposed figures around a low elongated form (47 [F44]). PDF 40 holds all three positions in one register, which bears directly on the 8:07 idea that position tracks register number.

**Test F, cross-register arithmetic; Test M, integer transcription.** The integers for the eclipse table already exist: `stations.csv` (69 stations with totals, steps, coefficients, day signs). The exposition's Section 11 corpus (132 groups) is not attached.

**Test G, boundary against in-scene.** In-scene groups named by the inventory: PDF 25 (a bar with two dots beside the upper scene, groups near figures), 27 (a hand extended toward dots), 28 (a bar with a dot in the middle zone), 33 (rows between the flanking figures), 36 (a column of dots and bars between the middle figures), 38 (dots and bars inside the turquoise inset). On PDF 48 the groups under the three figures sit in a strip above the red divider, a boundary placement.

**Test I, operator-only or scene-only registers.** Operator-only: the upper band of PDF 22, all of PDF 24 and 54, the middle field of PDF 47, the upper register of PDF 55.

**Test J, oval-to-number pairing.** The eclipse strips pair each column of three oval day signs with red coefficients; `stations.csv` records 69 such pairings.

**Test K, ink colour per group.** Section 11: three dots over two bars (13) occurs 31 times, 20 black and 11 red. Eclipse strips: coefficients in red, interval numbers in black and red, zeros in red.

**Test L, leaf pairing.** The page key (section 2); the four unnumbered leaves; the painted body crossing PDF 4 to 5.

**His 8:07 section 5 ("same procedure on known arithmetic").** The Venus pages PDF 49–53 [F46–F50] are described and carry the 584 / 2,920 / 37,960 arithmetic the exposition checks; the eclipse pages PDF 54–55 [F51–F52] are described and carry the 11,960 table; both can be compared with the almanac template now.

**What his 8:07 Facts rest on.**
- Fact 1 (three-register template): holds as the dominant layout on PDF 5–22 and 32–45; the exceptions listed under Test A are where a second template lives (Venus, Mars, eclipse, F24).
- Fact 2 (numbers at boundaries, not inside scenes): holds as the majority placement; the six pages under Test G hold in-scene groups.
- Fact 3 (left sync column): corrected page list under Test C.
- Fact 4 (turquoise at specific positions): holds that turquoise is placed in patches, never a page fill; corrected page list under Test B.
- Fact 5 (figure-and-animal unit): holds across F28–F44, list under Test E.
- Fact 6 (no dating structure): the inventory was not allowed to read glyphs or values, so it could not find dates; his own `stations.csv` and the eclipse strips show day signs with coefficients beside each interval. The narrower, true statement is the four-carriers note: the F25–F28 day-sign columns carry no written coefficients.

---

## 6. Friction ledger

| # | Where | What it says | What the checks show | Class (mine) | Correction folded in |
|---|---|---|---|---|---|
| F1 | Exposition lines 85, 180, 184 | 43,552 star-frame states | Grains {1,2,5,8} × both signs over X in [0, M·A) give 36·(72+144+360+576) = 41,472, 0 mismatches [ran]; transport paper line 362 records 41,472 as the erratum value | off by one | read 41,472 |
| F2 | Exposition line 66 against line 150 | 300 random reconstructions; Section 9 says 400 random inputs | two sample sizes for one benchmark | open | name one run and its seed |
| F3 | Exposition line 46 | field operations "require M prime" | Set beside his 15 December statement (coprimality in the primary tray, arbitrary moduli downstream, inverse free through the Safe Basis): the paper's own Thm 3, Thm 5 and exact-division corollary need only coprimality, and every Safe Basis lane is itself a prime modulus, so inverses of nonzero lane values and primitive roots exist lane by lane | off by one (the lanewise piece is missing) | the operations listed need no prime M; they are available on each lane |
| F4 | Exposition line 75 | "Multiplying by u: K + A t K ≡ u(s − r)" | t is never defined; the step is uM = 1 + At, so uMK = K + AtK ≡ K (mod A) | off by one | insert "write uM = 1 + At" and "≡ K" |
| F5 | Exposition line 48 | additive class {13, 37, 73}, shadow class {11, 23} "over the basis primes" | 37, 73 are anchors and 23 the check modulus; over the basis and these: 1 mod 4 = {5, 13, 17, 37, 73}, 3 mod 4 = {3, 7, 11, 19, 23} [ran] | off by one | list the full classes with roles |
| F6 | Exposition line 134 | the 8-day advance to 12 "preserves the mod-11 coordinate" | the advance is additive (4 → 12); the preserving is the multiplication by the root 12 (4 → 48 ≡ 4 mod 11, ≡ −4 mod 13) [ran] | off by one | separate "reach the root" from "apply the twist" |
| F7 | Exposition line 170 | admissible: "at most four dots and at most four bars, hence one digit" | a single vigesimal digit holds at most three bars (19 = 3 bars + 4 dots); four bars is 20 | off by one | see next step 4: a four-bar group would separate his two-lane (dots mod 5, bars mod 5) reading from the vigesimal one |
| F8 | Transport paper line 326 | size bound b(t+1) = 4·b(t) + 47 bits | the table's size column grows ×4 plus 1 to 6 bits per step; how the column comes from b(t) is not shown | open | state the column's formula |
| F9 | Inventory line 1530 | red almond marks on 8, 24, 54, 58, 62, 67–68 | 58, 62, 67, 68 are pending pages; the index says it covers reviewed pages only (line 1540) | off by one | mark those four as from an earlier look |
| F10 | His 8:07 Facts 3, 4, 6 | page lists and "no dating structure" | see section 5 | Facts 3, 4: off by one (lists); Fact 6: wrong as worded, true for the F25–F28 columns | lists corrected in section 5 |
| F11 | Exposition Section 1 lines 18, 23, 27 | lane, Lift, transduction in RNS terms | keeps K derived and Garner retired; drops lanewise operators and coupling; names Lift by reconstruction | open (his call) | section 3.1 |
| F12 | Half-cycle README | constant residual one at stations 23–69; station 6 at −1 | both vanish with the codex's own written numbers (178 at station 23, total 1,033 at station 6) [ran] | off by one | chronology with seven 178s; total 11,959 |
| F13 | Exposition line 176 | exceptions in canvases 21–78 are "high-information events" | canvases 29–31 and 64 are unnumbered pale leaves; the Venus and eclipse pages write their red coefficients with vertical bars | open | scope the expectation by section |
| F14 | Exposition line 116 (source: Carapace lines 256–261; settled in Theory of the One `WINDING_ENGINE.md`, 2 Dec, by a reading mod 77 on the 144 frame, see F19) | "exactly the schedule (37, 73, 143) succeeds with the frames' own readings"; pooled, "(37, 73, 145) succeeds as well (the basis then supplies the factor 13)" | Under the paper's own test (h divides R), no sign schedule serves target 1001 from the frames' readings, alone or pooled: 1001 needs the factor 7 and neither 143 nor 145 holds it. With the Safe Basis pooled, 1001 divides the pooled span, so (37, 73, 143) and (37, 73, 145) both work, and the basis supplies 7, 11 and 13 [ran] | off by one | name the basis as the source of 7; the 143 choice keeps the joint period 29 times smaller |

---

## 7. Open next steps the record points to

1. **Eclipse total.** Decide the station-23 and station-6 readings in `stations.csv` (section 3.5), then locate the last day between 11,959 and 11,960, which no station date shows.
2. **SLUB canvas key.** Compare one SLUB canvas past 28 with its PDF page to confirm PHYS_000n = PDF n through the blank leaves.
3. **Atlas follow-ups.** Run SHELL-002, PHASE-002 and BLUE-002, now readable as F70→F71, the pale-leaf and flood-page transitions, and F35→F36 against F68→F69.
4. **Four-bar test.** Count the maximum bars per dot/bar group across the codex. A group with four bars separates a dots-mod-5 by bars-mod-5 lane reading from the vigesimal-digit reading.
5. **Codex ledger** (transport paper line 424): 58,240 and 1,820 on F70–F71 (PDF 74–75), F73 outlines (PDF 77), the F53a column-0 total, the F25–F28 numerals, 4 Caban against 5 Caban at F26.
6. **Venus and eclipse against the almanac template** (his 8:07 section 5), using PDF 49–55 now.
7. **Section 11 corpus.** Attach the 132-group data so Tests F, G and K can run on it.
8. **Exposition edits:** F1, F3–F7 and F14 corrections in the .md, and a Section 14 note pointing to the compile record of 5 December.

---

## 8. Checks run for this record

All in `checks/`, Python with integers only, inputs read as data:
- `exact_checks.py` → `exact_checks.out.txt`: 39 PASS, 0 FAIL, plus 16 schedule lines (per frame, Safe Basis pooled, and the three frames pooled). A first version of the schedule test had the divisibility the wrong way round; the saved script and output are the corrected run.
- `stations_check.py` → `stations_check.out.txt`: replay 69/69; chronology counts and totals.
- `residual_check.py` → `residual_check.out.txt`: the residual tests of section 3.5.
- `page_key/`: low-resolution contact sheets of WDL PDF pages 20–50 and 56–78 from `Skyelabz210/dccms` `docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf` (repo head 92faa5b, 28 November 2026).
- Photo matching: grey 24 × 48 downsamples, sum of absolute differences, integers only.
- `batch2_checks.py` → `batch2_checks.out`: the second batch (section 9), 66 PASS, 0 FAIL, with INFO lines for measured values (the poster vector's true state, the Grover steps, the Theorem 10 grain-c frames).
- Second-batch sources read beside the batch: Theory of the One cloned read-only at head 0210260 (16 December 2026), commits e8cddbf (29 November) and 68f4c82 (2 December); dccms at 92faa5b; facsimile PDF page 24 rendered at 110 dpi and looked at, not transcribed.
- Not run: any Lean build (no toolchain here); the atlas loop's own scripts (its input audit is not attached); anything from the zips.

---

## 9. Second batch (8:36 AM): the process artifacts, March to December

Six files arrived with his 8:36 message. Five are new; `ccba59b7…` has the same SHA-256 as `bb7cdfd6…`, the Turtle paired-shell diagrams PDF of section 3.7, so it is a duplicate and gets no entry of its own. All five were read in full; the workbench's script was read as text and its arithmetic re-done in Python, not run in a browser.

His words at 8:42 set how this section reads the batch: "don't take any of provided as absolutely correct that we're using it for insights to find the real answer." His 8:44 position: there are no calendars or astronomical tables in the codex, only registers; the numbers match the scholarly readings "because I believe it to be a universal state machine." So where an artifact calls a page a calendar or a table, 9.4 records that as the wording of its date, and every number is kept and checked as a number.

Checks: `checks/batch2_checks.py` → `checks/batch2_checks.out`, 66 PASS, 0 FAIL, plus INFO lines for the values that are measured rather than asserted.

### 9.1 The dated line

| When | Artifact | What it set down | What later work kept | What later work changed or dropped |
|---|---|---|---|---|
| 9 Mar 2026 | Gap Scout Session: Modular Reality / Cosmic Turtle (13 pp; PDF creation date 9 Mar) | Substrate hypothesis H0; Tzolk'in as CRT on (13, 20); the turtle's 13; cylindrical time ℝ × S¹; K-Elimination at 190,000 of 190,000 tests | 13 as the boundary lane; the turtle as a reading device; the cylinder, which becomes the torus-fiber split X = r + K·M with K the winding (Carapace §2) | The 365 lane of H1 (never used again in the session); the π / φ / cyclotomic thread and the "kill count" (in no later artifact) |
| 10 Jun 2026 | "The Dresden Codex: A Verified Implementation of a Non-Von Neumann Quantum-Cryptographic Processor" (21 pp) | Safe Basis {2,3,5,7,11,13}, M = 30,030; the K-Elimination formula; eight lane operators; prime 11 as the shadow spine; the turtle carapace as the 11-lane tuning key; red and black numbers as K-Elimination readings; F74 as a reset; a Grover layer | Safe Basis, K-Elimination, 11 as the shadow lane, the turtle as hardware (poster, Carapace, workbench) | "RNS" becomes CRAM; "two different prime moduli" becomes coprime and overlapping anchors with no primality (Carapace Thm 9); the state space that "wraps around at 30,030" becomes the unbounded domain with K derived on demand (Carapace Thm 8); Garner (algorithm 3 in the dccms list, `RESEARCH_RECORD.md` line 249) is retired (Carapace C6); rails "about 28%" becomes 5,760 of 30,030; Navier–Stokes "prove the regularity" becomes "a whole-field regularity bound remains open" (Carapace line 273); the Grover layer appears in no later artifact |
| 16 Jun 2026 | dccms `SESSION_INTEGRATION_REPORT_20260616.md` §3.9 (repo, not in the batch) | Lists shell, turtle and carapace marks as a search item: closure, reset, lift, descent | | |
| before 27 Nov | Poster, "The Multi-Shell CRT Architecture & The Shadow Prime 11 Engine" (1,792 × 2,388 px, undated) | Base shell (3,5,7,13), span 1,365; shadow shell (2,11,17,19), span 7,106; product 9,699,690; Outer Rim 23; worked example N = 314,159 | The dual shell, 7,106, 9,699,690, the Outer Rim | The worked example's residues, inverse and total (corrected in the Carapace §4) |
| 27 Nov 2026 (header); last pass 29 Nov or later | "The Complete Carapace Tool: Specification, Construction, and Formal Verification" (13 pp) | Corrected poster instance; Theorems 1–11; Garner retired with a measured reason; Outer Rim as a carried observation; the Dresden carriers on the star anchor 73; the page-24 Venus corrections; unity twists; schedule determinacy | Thms 9–11 and the corollaries become the December exposition's Thms 3–9; the 5 December transport paper builds on them | Two figures travel on uncorrected into the exposition: 43,552 states (F1, F18) and the schedule claim without the 77 reading (F14, F19) |
| 29 Nov 2026 or later | Turtle CRT Workbench (HTML) | The diagrams PDF of section 3.7 made interactive; links Theory of the One commit `e8cddbf` (merged 29 Nov 2026, 10:19 CST) | Its "Fit poster shell" preset is the corrected 314,159 | |
| 2 Dec 2026 | Theory of the One `docs/WINDING_ENGINE.md`, commit `68f4c82` (repo, not in the batch) | Gives the 144 frame an extra reading mod 77 and replays all eight sign choices on 1,080 cases | Settles F14 / F19 (9.3) | |

The line runs one way: each step keeps the residue machine and tightens its wording. March names the substrate and the 13; June names the Safe Basis, the shadow 11 and the turtle as a device; the poster draws the dual shell; November proves the shell, retires Garner and ties the carriers to 73; the workbench makes the shell something to turn by hand.

### 9.2 File by file

#### 9.2.1 Poster (`0f785ec9…`, PNG)

**Holds.** The dual-shell layout: base carapace M₁ = 3·5·7·13 = 1,365 (lanes labelled "Nuchal Root", "Pentadic Basis", "Septenary Core", "Triskaideka Closure"), shadow carapace M₂ = 2·11·17·19 = 7,106 with prime 11 as "the shadow bridge", cross-shell modulus 9,699,690, Outer Rim m₈ = 23, and the two-step read: descent to a residue vector, then a lift.

**[ran]**
- The products 1,365, 7,106 and 9,699,690 check, and 881,790 = 9,699,690 / 11 checks.
- The worked example does not. 314,159 has residues (2, 4, 6, 1 | 1, 10, 16, 13), and 2 mod 23. The poster prints (1, 4, 3, 10 | 1, 9, 11, 5), wrong on six of the eight lanes. The printed vector is the residue state of 6,479,119, not of 314,159.
- The poster prints the inverse of 881,790 mod 11 as 4. It is 7 (881,790 ≡ 8 mod 11, and 8·7 = 56 ≡ 1).
- Its term 9 × 881,790 × 4 = 31,744,440 is right arithmetic on the wrong inputs.
- Its total 164,510,340 reduces to 9,315,300 mod 9,699,690, not to 314,159. It cannot be rebuilt from the poster's own printed parts: the printed residues with correct inverses sum to 287,770,129, and with the poster's lane-11 term to 263,961,799. The total comes from a step the poster does not show.

**Frictions:** F15, F16.

#### 9.2.2 The Complete Carapace Tool (`275c331e…`, PDF, 13 pp)

**Holds.** The poster's architecture made exact: definitions (§2), construction C1–C7 (§3), the corrected instance (§4), Theorems 1–11 with proofs (§5), a Lean 4 core with Theorems 1–3 proved, Theorems 4, 5, 6 and 8 stated with blueprints and structured `sorry`s, and Theorem 7 scripted with lemma names still to confirm (Appendix A, B; uncompiled, no toolchain in that session), receipts R1–R19 (§7), tests T1–T16 and a comparison with the standard techniques (§8), and an operating manual P1–P5 (§9). It retires the Garner cascade by a measured reason, not a stylistic one: the cascade writes 28 lane registers per lift, about 23.9 of them holding values that are not residues of the input, while the direct boundary read writes none (R14, line 374).

**Numbers that check [ran].**
- Corrected instance: r₁ = 209, r₂ = 1,495, K = 230, and 209 + 230·1,365 = 314,159. inv(1,365 mod 7,106) = 177, with 177·1,365 = 241,605 = 34·7,106 + 1. The nine-lane raw sum is 8,700,936,089 ≡ 314,159 mod 223,092,870.
- The twin system: inv(15 mod 77) = 36; a step with gcd 5 annuls at t = 0, 231, 462, 693, 924.
- √P19 lies between 3,114 and 3,115, so 1,365 and 7,106 bracket it.
- Colony: φ(30,030) = 5,760 (19.18 percent), void 24,270; 30,030 / 11 = 2,730; 1,001 of 11,011 pairs on (77, 143).
- Theorem 5: gcd(177, P19) = 3, and 3 does not divide 314,159, so the orbit never annuls; period 3,233,230 with 59 windings.
- Theorem 7: 69 single-lane faults, the sum of (m − 1) over the eight lanes. Theorem 8: P19 ≡ 15 mod 23. Exact division 59,000 / 59 = 1,000.
- Bounds: 7,105·177 = 1,257,585; 7,106·177 = 1,257,762 (the off-by-one bound it records); 7,105·1,365 = 9,698,325; 19·P19 = 184,294,110 above the measured 165,405,240.
- Theorem 11 call: X = 30,031 gives r = 1, K = 1, X mod 242 = 23, X mod 121 = 23, h = 11.
- Unity twists: roots of 1 mod 143 are {1, 12, 131, 142}. Cross-tray diagnostic: 143·47 = 6,721 = 32·210 + 1; 143,356,785 = 143·1,002,495 with class 165 = 47·75 mod 210; 2,390,580,621 = 143·16,717,347 with class 87 = 47·51 mod 210.
- Schedule periods: with the Safe Basis pooled, lcm(30,030, 37, 73, 143) = 81,111,030 and with 145 instead, 2,352,219,870, ratio 29.

**Theorem 10 and the Dresden carriers (the closest check).**
- **Exact:** 360 ≡ −5, 365 ≡ 0, 576 ≡ −8, 584 ≡ 0 (mod 73), and 37,960 = 104·365 = 65·584 = 146·260 = 2,920·13 [ran].
- **The link needs one more sentence.** These four congruences come from the grain-1 plus-star frame (72, 73), where 72 ≡ −1 (mod 73), multiplied through by c: c·72 ≡ −c and c·73 ≡ 0. Theorem 10 at grain c puts the grain inside the anchor: at M = 72 its frames are A = 361 and 359 (c = 5) and A = 577 and 575 (c = 8). All four of those read K exactly [ran], but none of them is 73. So "the star-frame mechanism itself is Theorem 10" (line 118) holds at grain 1, and the grains 5 and 8 act as multipliers of shell and anchor together (F20).
- **The grains are the codex's own, not a choice.** 5 = 365 / 73 and 8 = 584 / 73 are the cofactors of gcd(365, 584) = 73, which is why 5·584 = 8·365 = 2,920 = 40·73 [ran]. "Fibonacci" describes the pair correctly; the codex fixes it through the Haab' and the Venus period.
- **The "short by 8" is the table's own last interval [ran; my reading].** 576 = 236 + 90 + 250 is the Venus table's third cumulative station; dccms `docs/v0_8_0_B7_COMPLETION_PLAN.md` line 123 has the transitions at 236, 326 and 576. So 584 − 576 = 8 is the table's own 8-day closing interval, just as 365 − 360 = 5 is the five Wayeb' days. Both gaps to closure on 73 are numbers the codex writes.
- **On the 143 tray [ran].** The Venus boundaries 0, 236, 326, 576, 584 read (mod 11, mod 13) = (0, 0), (5, 2), (7, 1), (4, 4), (1, 12). The closing 8 takes 4 to 12 mod 143, and 12² ≡ 1: the full Venus period lands on a square root of 1, +1 on lane 11 and −1 on lane 13 (as Theory of the One `docs/WINDING_ENGINE.md` also records).

**The page-24 Venus corrections [ran].**
- 33,280 = 57·584 − 8 and 35,620 = 61·584 − 4 = 68,900 − 33,280. Over 57 + 61 = 118 cycles, 118·584 − 12 = 68,900.
- In Long Count terms: 33,280 = 4.12.8.0, 68,900 = 9.11.7.0, 35,620 = 4.18.17.0.
- All three are whole multiples of 260 (128, 137 and 265 Tzolk'ins). Each correction returns to the same day in the 260-day count, and the dropped 8 and 4 days are what make that so.
- The Carapace places 33,280 and 68,900 on page 24 citing Teeple and Aldana. I did not read them off the page here. PDF 24 = F24, and its numeral columns are a Test M transcription (open).

**Frictions:** F17–F24.

#### 9.2.3 Gap Scout Session: Modular Reality / Cosmic Turtle (`fe787d50…`, PDF, 13 pp, 9 March 2026)

**Holds.** A gap-scout pass (two ends and the gap between): H0, the substrate hypothesis, with H1–H5; a research sortie on turtle scute development, the Maya–turtle link and π; a convergence table on 13; three formal statements (CRT isomorphism; Tzolk'in ≅ ℤ/13 × ℤ/20; cos and sin of rational multiples of π are algebraic) and two conjectures (the topological scute constraint; the Maya read the 13 tones from the shell).

**What it got right.**
- **[ran]** The Tzolk'in pairing: gcd(13, 20) = 1, 260 = 13·20. 13 is the smallest prime above 12. 101 + 2 = 103.
- **[work]** Theorem 3 is the standard cyclotomic fact. The developmental account (placodes at the trunk myosepta, reaction-diffusion patterning) is reported from its sources.

**What it did with 365.** H1 names the moduli (13, 20, 365) as coprime. gcd(20, 365) = 5, so they are not, and the Calendar Round is lcm(260, 365) = 18,980 = 52·365 = 73·260, not 13·20·365 = 94,900 [ran]. The session never returns to 365: its theorems, checklist and remaining gaps all cover (13, 20) only. The tool that handles (20, 365) as written arrived in November: Carapace Theorem 9 reads an overlapping pair with seam d = 5, admitting a pair of readings only when they agree mod 5 (F25).

**Frictions:** F25–F31.

#### 9.2.4 "The Dresden Codex: A Verified Implementation of a Non-Von Neumann Quantum-Cryptographic Processor" (`615a7e06…`, PDF, 21 pp, 10 June 2026)

**Holds.** The earliest full statement in the collection of the CRAM reading of the codex: the Safe Basis and M = 30,030 (line 116), eight lane operators Add, Sub, Mul, Div, Sqr, Neg, Inv, Id (line 122), the K-Elimination formula k ≡ (r_anchor − r_main)·m_main⁻¹ (mod m_anchor) (lines 137–138, which is Carapace Theorem 4), the vigesimal numerals as the input parser (line 128), the turtle carapace as the 11-lane device (lines 191–203), and prime 11 as the shadow lane.

**What it got right [ran].**
- M = 30,030.
- The K-Elimination formula is the one every later artifact proves.
- Line 53 says prime 11 is absent from the major periods, and it is: none of 260, 360, 365, 584, 780, 819, 2,920, 11,960, 18,980, 37,960, 148, 177, 178, 33,280, 35,620 or 68,900 is divisible by 11.

**What the next steps changed.** See the June row of 9.1, and F32–F42.

**Lords of the Night.** Line 36 gives the "Lord of the Night" cycles as 13-night periods tied to lanes 5 and 13. The Lords of the Night of the G-glyph series run 9 [field knowledge]. Here is what each reading needs on the Safe Basis, by Carapace Theorems 8 and 11 [ran]:
- **A 13-night cycle** sits on lane 13 directly, since 13 divides 30,030.
- **A 9-night cycle** cannot be read from the tray alone, since 9 = 3² does not divide 30,030. It needs lane 3 plus the winding class K mod 3 (reduced precision h = 9 / gcd(30,030, 9) = 3) from an anchor. That makes 9 a downstream target reached by transduction, consistent with his 15 December rule that CRAM keeps prime powers out of the primary tray.
- **The 20-day "Seating of the Month"** (same line) needs lanes 2 and 5 plus K mod 2 (h = 20 / 10 = 2). Lane 5 alone reads only the 5-part of the 20.

**Grover layer (lines 262–279) [ran].**
- The stated oracle (n not ≡ 0 and not ≡ −2 mod any basis prime) marks 1,485 of 30,030, not 4,950.
- 4,950 / 30,030 = 165/1,001 matches the stated 16.484 percent, so the paper's count came from some other rule.
- One exact Grover step, oracle then reflection about the mean:
  - from 4,950 marked gives 680,535 / 753,571 = 0.90308…;
  - from 1,485 marked gives 585,225 / 1,507,142 = 0.38830…;
  - the paper's 87,560,550 / 96,614,430 reduces to 735 / 811 = 0.90628…, which neither reproduces.
- The paper shows no computation for its figure (F36). No later artifact carries the Grover layer.

**Frictions:** F32–F42.

#### 9.2.5 Turtle CRT Workbench (`9839c223…`, HTML)

**Holds.** The section 3.7 instrument as a working page:
- a primary carapace of six residue plates read by direct CRT to one address mod 30,030;
- four sister inserts (121, 60,061, 30,031, 7,106);
- seam pins that check the shared divisor before the pieces mesh;
- a plastron selector for the target modulus;
- turn buttons that advance every fitted reading together.

It labels itself plainly: "experimental parts, not a turtle's anatomical plate count or a verified Codex tool", and "The Codex reading is a test, not a result of this instrument." All readout arithmetic uses BigInt.

**Every preset checks [ran].**
- **121 lift:** r = 6; sister marks 6 + 22K mod 121 run 6, 28, 50, 72, 94, 116, 17, 39, 61, 83, 105 (30,030 ≡ 22 mod 121); s = 116 selects K = 5.
- **Order 34:** 60,061 = 2·30,030 + 1 = 17·3,533; Theorem 10 at grain 2 gives K = 2·(6 − 30,034) mod 60,061 = 5, and the reading is 12 mod 34.
- **StarLift:** 30,031 = M + 1, s = 1, K = 5, X = 150,156.
- **Misalign seam:** 117 − 6 = 111 is not 0 mod 11, so the pins refuse the fit.
- **Remove sisters:** target 121 needs K mod 11 and has none, so the readout stays unresolved.
- **Fit poster shell:** r = 13,859 and s = 1,495, both 21 mod 22, which is exactly 314,159 read on 30,030 and 7,106. So the workbench carries the Carapace's corrected instance, not the poster's printed one.
- **Half-turn join:** 15,015 / 30,030 = 3,553 / 7,106, the state 4,849,845 = 9,699,690 / 2.
- **The join plan:** seam 22, joint period 9,699,690, gcd(22, 1,365 − 323) = 2, so two alignments per joint cycle, zero and half-turn.
- **Step 177 from 314,159** cannot reach either alignment: gcd(4,849,845, 177) = 3, and 3 does not divide 314,159. This is Carapace Theorem 5's "never annuls" read on the hand dials.

**One observation for the codex [ran; my reading].** The StarLift sister 30,031 = 59 · 509, and the eclipse table's half-year group 177 = 3 · 59. Of the three eclipse steps, 177 alone shares a factor with the Safe Basis plus-star anchor (148 = 4·37 and 178 = 2·89 do not). Whether the eclipse stations read cleanly on the 30,031 frame is untested.

**Frictions:** F43–F45.

### 9.3 Frictions in the second batch (continuing section 6)

| # | Where | Says | What checks | Kind (my classification) | Fix |
|---|---|---|---|---|---|
| F15 | Poster, Step 1 and Step 2 panels | residues (1,4,3,10 \| 1,9,11,5), inverse 4, total 164,510,340 → 314,159 | true residues (2,4,6,1 \| 1,10,16,13); the printed vector is 6,479,119's; inverse 7; total ≡ 9,315,300 and not rebuildable from the printed parts [ran] | wrong (the instance) | Carapace §4 values; the workbench preset already uses them; Carapace next step four (regenerate the poster) |
| F16 | Poster header | "Shadow Carapace M₂ (2, 11, 17, 19, 23)" | M₂ = 2·11·17·19 = 7,106; 23 is the Outer Rim, drawn as m₈ | off by one | list 23 as the rim, outside M₂ |
| F17 | Carapace line 104 | poster prints shadow residues "(1, 9, 5, 5)" | the poster prints (1, 9, 11, 5); six of eight wrong either way | off by one | read (1, 9, 11, 5) |
| F18 | Carapace lines 228, 399, 478 | 43,552 star-frame states | 41,472 for grains {1,2,5,8} × both signs at M = 36 [ran]; this is the earliest artifact carrying F1 | off by one | read 41,472 |
| F19 | Carapace lines 256–261, T15 lines 501–505 | (37, 73, 143) is the only schedule that serves 74, 584, 1,001 | without a reading mod 77 no schedule serves 1,001 locally (1,001 = 7·11·13 needs 7); Theory of the One `WINDING_ENGINE.md` (commit 68f4c82, 2 Dec) gives the 144 frame a reading mod 77, and then (37, 73, 143) is the unique local choice; its collision witnesses 1,260, 5,112 and 1,607,760 check [ran] | off by one (same as F14) | add "the 144 frame also reads mod 77", in the Carapace and the exposition |
| F20 | Carapace lines 111–118 | the 72/73 carriers at "Fibonacci grains 5 and 8" are Theorem 10 | they are the grain-1 frame scaled by c; Theorem 10's grain-c anchors at M = 72 are 361, 359, 577, 575 [ran] | off by one | "Theorem 10 at grain 1, times c = 365/73 and 584/73" |
| F21 | Carapace line 3 against line 288 | dated 27 November; cites a replay "29 November 2026" of "375 authored theorem declarations" | the last pass is 29 November or later; Theory of the One's README (line 92) gives 367 for the earlier audit and `evidence/STATUS.md` (line 40) 427 for a later package | open | date the last pass; name the package for 375 |
| F22 | Carapace lines 53–54 (C1) | 9,699,690 "covers the full day-count range needed by the Dresden Codex tables with a factor to spare" | the serpent-series numbers (F61–F62, F69) run to about 12.4 million days in the standard readings [field knowledge; the values are not in either repo, and the Gutenberg copy of Förstemann's commentary is not reachable from here], above P19 and below P23 = 223,092,870; the Carapace's own limitation (line 623) already says to widen | open | check against the serpent numerals (Test M) |
| F23 | Carapace line 577 against R16 (line 390) | read costs "ten multiplications"; the pair path "17 multiplications" | two counting conventions (r·c·inv as one product or two) | open | name the convention |
| F24 | Carapace lines 578–582 | reading protocol: "survival status", and "a damaged header makes every surviving count a lower bound" | his 8:21 position: real surface loss is only at the edges; interior pale and smudged areas are intended | open (his reading governs) | apply the lower-bound rule at edges only |
| F25 | Cosmic Turtle line 20 | H1: "coprime moduli (13, 20, 365)" | gcd(20, 365) = 5; Calendar Round 18,980, not 94,900 [ran]; the session drops 365 without a word | wrong (coprimality fails) | read (20, 365) as an overlapping pair with seam 5 (Carapace Thm 9) |
| F26 | Cosmic Turtle lines 222, 480 | "Tzolkin Day 8 = K'ayab (Turtle)" | day sign 8 is Lamat; K'ayab is the 17th Haab' month, the turtle month [field knowledge] | wrong | the turtle sits on the 365 lane, not the 20 lane |
| F27 | Cosmic Turtle lines 22, 172, 218, 399 | "13 central, 24 marginal"; then "13 pairs of marginal scutes" | two different 13s: 13 central = 5 vertebral + 8 pleural; the 13 marginal pairs are one species' count (olive ridley, 655 hatchlings); the usual carapace has 11 marginals a side, plus a supracaudal pair and a nuchal [field knowledge] | off by one | keep the two 13s apart |
| F28 | Cosmic Turtle line 286 | "~13 lunations per year" | 365.2422 / 29.5306 lies between 12 and 13 [ran]; it is about 12.37; 13 is the count of 28-day months (13·28 = 364) | wrong | 12 lunations and about 11 days |
| F29 | Cosmic Turtle lines 330, 335, 493 | "π is transcendental in decimal (base-10)"; G4 "CONFIRMED" | whether a number is irrational does not depend on the base; the exact objects are cos and sin at rational multiples of π (its Theorem 3) [field knowledge] | wrong as worded | "trigonometric values at rational angles are exact in cyclotomic fields" |
| F30 | Cosmic Turtle line 524 | "ℚ(ζ₂ₑ)" | for r = p/q the field is ℚ(ζ₂q) | off by one (typo) | ζ₂q |
| F31 | Cosmic Turtle lines 232, 445 | "260 = human gestation period" | a source's claim; mean gestation is usually given as about 266 days from conception [field knowledge] | open | "close to" |
| F32 | June 10 lines 36–38 | Lords of the Night as "13-night periods" on lanes 5 and 13 | the G-glyph series runs 9 [field knowledge]; 9 needs lane 3 + K mod 3 by transduction; 13 sits on lane 13; the 20-day month needs lanes 2, 5 + K mod 2 [ran] | wrong (cycle length); off by one (lanes) | see 9.2.4 |
| F33 | June 10 lines 23, 84, 182, 339 | "residue number system (RNS)" | wording of June; his system is CRAM | superseded | none (his document as of its date) |
| F34 | June 10 line 141 | residues "on two different prime moduli" | Carapace Thm 9 and his 15 December statement: coprimality only | superseded | none |
| F35 | June 10 lines 116–118, 223 | the state space "wraps around at modulus M = 30,030" | Carapace Thm 8: the tray is the state on the unbounded domain, K derived where read | superseded | none |
| F36 | June 10 lines 268–279 | 4,950 marked; one step 16.484% → 90.629% = 87,560,550 / 96,614,430 | stated oracle marks 1,485; one exact step from 4,950 gives 0.90308…, from 1,485 gives 0.38830…; 87,560,550 / 96,614,430 = 735 / 811 [ran] | wrong (numbers do not follow from the stated rule) | rebuild from a stated oracle or set aside |
| F37 | June 10 line 301 | rails "about 28%", void "approximately 72%" | units 5,760 of 30,030 = 19.18%, void 80.82% [ran] | superseded (by Carapace C7) | 19.18 / 80.82 |
| F38 | June 10 line 353 | CRAM applied "to prove the regularity of the Navier-Stokes equations" | Carapace lines 273–274: "a whole-field regularity bound remains open" | superseded | the later wording |
| F39 | June 10 line 177 and reference list | "85 116" for "sticks and shells … physical registers" | reference 116 is an Adobe ISP list; the list also carries word lists and password lists (10, 63, 81, 100, 115) | open | re-link the citations |
| F40 | June 10 line 192 | the turtle shell "traditionally interpreted as a symbol for 'zero'" | the codex zero sign is usually read as a shell, often described as a mollusk shell [field knowledge] | open | name which shell form, by page |
| F41 | June 10 lines 194–198 | 24 marginal scutes as the mod-11 look-up table | 24 = 11 pairs of marginals + the supracaudal pair; each side carries 11 [field knowledge; my reading] | off by one | the mod-11 count is per side |
| F42 | June 10 line 155 | serpent numbers "on pages 61–73" | in Förstemann numbering they sit on F61–F62 and F69 [field knowledge]; PDF 65–77 is F61–F73 by the page key, so the range may mix the two numberings | open | state F or PDF |
| F43 | Workbench script, `wave()` and `dial()` | `Number()`, `Math.cos`, `Math.sin`, `toFixed` | floating point appears only in drawing; every readout is BigInt | open (his call under A1) | integer turn fractions for the drawing if A1 covers display |
| F44 | Workbench script, `query()` | with two or more sisters, `q += R·jump; R = lcm(R, a)` | the update has the mixed-radix shape A2 names; it writes no lane register (marks are only read), so by the Carapace's own measure (C6, R14) it emits nothing into the lanes; one sister takes a single step | open (his call under A2) | combine reduced precisions as Thm 11's joint resolution states |
| F45 | Workbench insert 121; Carapace Thm 11 call, target 242 | a sister modulus 11², a target 2·11² | per his 15 December rule CRAM keeps prime powers out; downstream trays take arbitrary moduli; here 121 is a downstream sister, not a primary lane | open (his call) | confirm that prime-power sisters fall under "arbitrary moduli downstream" |

### 9.4 Where each artifact frames pages as calendars or tables (the wording of its date)

Kept as each document's framing; the numbers stand on their own.
- **Cosmic Turtle (9 Mar):** "The Maya calendar is isomorphic to CRT" (line 20), "Tzolkin = CRT(13, 20)" (line 51), "Maya eclipse 11,960 days" (line 55), "the Maya Tzolkin calendar" (line 519).
- **June 10 paper:** "the Venus table on pages 24 and 46–50", "the eclipse tables" (lines 12–14), "the Long Count calendar itself serves as the user interface" (line 39), "the Lunar and Eclipse tables on pages 51–58" (line 144), "introductory columns of the Venus and Lunar tables" (line 185), "Divinatory tables … Search Grids" (line 282). This paper already turns them into machine parts while keeping the table names.
- **Carapace (27–29 Nov):** "the Dresden Codex tables" (line 54), "Calendrical star-frame instance" and "civil and planetary carriers" (lines 111–112), "how the corrections were applied to the table" (line 124), "the interlocking-cycles discipline of the codex tables" (line 587).
- **Poster:** "The Solar / Base Carapace".
- **Workbench:** none. It treats any codex reading as a test.

### 9.5 Where 5 does the work

Listed as found [ran unless marked]:
1. **The Tzolk'in–Haab' seam.** gcd(20, 365) = 5 is why (13, 20, 365) is not coprime and why the Calendar Round is 18,980 = 260·365 / 5. Since 365 ≡ 5 (mod 20), each Haab' year moves the day sign by 5, which splits the 20 signs into four classes: the four year-bearers.
2. **The first batch's stride.** `DresdenLifts.lean`'s stride 65 = 5·13 also moves the 20 lane by 5 (65 ≡ 5 mod 20). Its four carriers k mod 4 are the same four classes as the year-bearers (260 / 65 = 4).
3. **The Carapace grains.** 5 = 365 / 73 and 8 = 584 / 73. The five Wayeb' days are the gap 365 − 360 = 5 to closure on 73 (360 ≡ −5).
4. **Venus against the Haab'.** 5·584 = 8·365 = 2,920: five Venus periods equal eight Haab'. Run 13 times, that is 65 = 5·13 Venus periods = 37,960 = the Great Cycle. The Venus pages are laid out as five 584-day periods repeated over 13 lines [field knowledge].
5. **Through 260 = 2²·5·13.** The page-24 corrections 33,280, 35,620 and 68,900 are all multiples of 260 (and so of 65 = 5·13). So is the eclipse total 11,960 = 46·260 = 2³·5·13·23.
6. **The June 10 paper** ties the 20-day month to the mod-5 lane, which is the 5-part of 20 (9.2.4).
7. **Theorem 10's grain 5:** the anchors 181 and 179 at M = 36 in the receipt (R17).
8. **The twin system's annuli:** the five annuli the Carapace lists (t = 0, 231, 462, 693, 924; R8) are what a step with gcd 5 against 1,155 gives from 0 [ran].
9. **The turtle [field knowledge; my reading].** The 13 central scutes split as 5 vertebral + 8 pleural: the same pair (5, 8) as the Carapace grains, with 5 + 8 = 13, the boundary lane. The poster labels lane 5 the "Pentadic Basis". The Lo Shu square the Cosmic Turtle session lists (A7), carried on a turtle's back in its legend, has 5 at its centre.

### 9.6 How the second batch meets the first batch and his current positions

- **The flood page.** The June 10 paper reads F74 (PDF 78) as a reset where "the state vector wraps around to zero" (line 157) and where the system "exceeds its L∞ bound" (line 307). His 8:21 position reads it as "a sampling page", a colour key for how the kit applies to the other pages. The atlas loop's PHASE-001 crop leader lands on the step into PDF 78 (section 3.6). The later reading is his current one.
- **The 11 line.** The thread runs from the June paper's 11-lane tuning key on the carapace, to the poster's shadow bridge p* = 11, to the Carapace's shadow lane with 23 held as a carried rim observation, to the workbench's mod-22 seam (2·11) and its 121 sister. On the codex side, 584 lands on the twist 12 mod 143: +1 on lane 11, −1 on lane 13.
- **The turtle per side.** If the marginals carry the 11 lane, the count lives per side (11 a side), not in the 24 total (F41). That can be tested on the codex's own turtle and shell images with the diagrams' protocol: freeze modulus, step and harmonic, then predict a held-out panel (section 3.7).
- **F1 and F14 have a source.** Both trace to the Carapace (F18, F19). F14 is already settled in Theory of the One's own 2 December text, which gives the 144 frame its 77 reading.

### 9.7 Next steps from the second batch (adding to section 7)

10. Add the 77 reading to the schedule statement in the Carapace and the exposition (F14, F19).
11. Transcribe PDF 24's numeral columns (Test M) to place 4.12.8.0 and 9.11.7.0 on the page.
12. Transcribe the serpent numerals (F61–F62, F69) and set them against 9,699,690 and 223,092,870 (F22).
13. Settle the Lords of the Night length (9 or 13) on the codex itself, then read it on lane 13, or on lane 3 with K mod 3 by transduction (F32).
14. His call on the workbench's drawing floats, winding-class update and 121 sister (F43–F45).
15. Test the 30,031 star frame (59 · 509) on the eclipse stations, since 177 = 3 · 59 (9.2.5).

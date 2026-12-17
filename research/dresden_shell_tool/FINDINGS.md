# The shell tool in the Dresden Codex: catalog and tests as a CRT fixture

16 December 2026. Asked by Anthony Diaz (Acid): find the tool he believes the codex shows being built, whose parts
include one or more turtle shells used as a CRT fixture, like an abacus; and (15:54 CT) treat icons framed by a ring of
dots with a hollow centre as stitching, with the enclosed glyph giving the order of attachment.

**Tags.** **[pixel]** read in this task from the WDL facsimile in this repo (`docs/facsimile`, 78 pages, native
684 × 1350 px; the hosts with sharper photographs are not reachable from this session). **[check]** printed by
`checks/shell_lane_checks.py` (run: `python3 -I checks/shell_lane_checks.py data/stations_from_his_halfcycle_zip.csv <Tests A–I dotbar_groups.csv> out.txt`; output in `checks/shell_lane_checks.out.txt`). **[his]** his words or files.
**[mine]** Claude's framing. Page numbers are WDL PDF pages with the Förstemann page in brackets (PDF 1–28 = F1–F28;
PDF 29–31 and 64 carry no F number; PDF 32–63 = F + 3; PDF 65–78 = F + 4). Coordinates are native pixels.
Integers only: no floats, no Garner or mixed-radix step, K derived only where it is read.

## What came out

1. **No turtle is drawn on any of the 78 pages** at this resolution [pixel]. The codex does draw shell-like and
   plated objects; twelve were cropped and counted (`data/shell_objects.csv`, 73 rows with the sweep and survey
   entries). The strongest are a banded oval with a turquoise core under a seated figure (PDF 42 [F39], register 3),
   a long seat with a hooked top edge and ribs (PDF 73 [F69], lower left), a plated body cut into compartments that
   each hold a face (PDF 4 [F4], register 2), and the round discs worn by the chain-staff figures (PDF 27–28 [F27–F28]).
2. **The shell sign is a lane-closing mark, and it lives in the place-value numbers, not in the red/black chains.**
   0 of the 75 recorded shell signs sit in a red/black chain row (pages 2–48) [check]. 67 of them are the lowest
   recorded place of their column (`data/shell_columns_proposed.csv`, a proposal from the recorded groups). A shell in the lowest place means the number is 0 mod 20: the day-sign lane has closed
   (his "closed shell", r = 0, from the Carapace monograph §9). The codex writes that closure twice, once as the shell
   and once as the date under it:
   - eclipse stations (his `stations.csv`): the totals with a shell in the lowest place are stations 25, 29 and 54,
     and the stations dated with the base day sign are exactly 25, 29 and 54 [check];
   - F24 right-hand table: twelve numbers, each 2,920 × k for k = 1…12, every one with a shell in the lowest place,
     every date under them on one face sign [pixel, check];
   - F59 (PDF 62): three rows of shells, each above a row of one red coefficient repeated along the row (13 in 32 of 36 cells) and one repeated sign.
3. **The coefficient lane closes with a different mark: the same red number repeated along the row.** On F63–F64
   (PDF 67–68) the lower tables are 91, 182, 273, 364, 455, 546, 637 and 728, all multiples of 91 = 7 × 13, and one
   red coefficient repeats beneath them [pixel, check]. Both lanes close together only where both marks stand: the F59
   rows, and eclipse station 54, 9,360 = 36 × 260 = 26 × 360, the one total with two shells. On F24 the shells
   close the sign lane but the coefficients change (8k mod 13), so both lanes first close at 2,920 × 13 = 37,960,
   which the table does not write.
4. **The codex has a second zero: a red curled sign** standing in a middle place: the 360 place of 14,600 = 2.0.10.0
   on F24, and the 20s place of 364 = 1.0.4 and 728 = 2.0.8 on F63–F64 [pixel, check]. The shell and the curl both
   stand for an empty place, in different places of different numbers. No operation in hand tells them apart.
5. **39 shell signs were missed by the earlier count** (114 in all, `data/shell_signs_census.csv`): on F24 (at least
   13 on the right-hand table alone), F31, F43, F44, F45, F47, F48, F59, F69, F70, F71 and F73. The detector misses shells that touch
   other red ink, so 114 is a floor.

## Test 1: the shell objects as a fixture (division counts)

| Object | Counts | Distinct counts pairwise coprime? | Span (lcm) |
|---|---|---|---|
| PDF 42 [F39] banded oval | discs 3, upper bands 2, lower bands 3 | 2, 3: yes | 6 |
| PDF 73 [F69] hooked seat | top hooks 4, under-strokes 6 | no (gcd 2) | 12 |
| PDF 4 [F4] plated body | compartments about 4, neck discs 6 | no | 12 |
| PDF 27 [F27] waist disc (half visible) | rim knobs 6, ring marks 7 | yes | 42 |
| PDF 55, 57 [F52, F54] rimmed disc | marked sides 4, rims 2, centre ring 1 | no | 4 |
| PDF 73 [F69] banded legs | turquoise bands 5, red bands 7 | yes | 35 |

- Every count is between 1 and 7. Of his poster's moduli (base 3, 5, 7, 13; shadow 2, 11, 17, 19; rim 23), only
  2, 3, 5 and 7 appear; 11, 13, 17, 19 and 23 do not [check].
- Seams between objects (gcd of spans): 1, 2, 4, 6, 7 and 12. The waist disc and the banded legs share 7; the oval
  and the legs share nothing (joint span 210 = 2 · 3 · 5 · 7) [check].
- Capacity A / gcd(30,030, A) is 1 for every count except 4 (capacity 2), because every count up to 7 except 4
  divides 30,030 [check].
- **What the counts do instead [mine]:** none of these objects sits beside a number it could be read against, and
  their counts are small and drawn freehand. They read as the parts of objects (rims, bands, knobs, compartments),
  not as moduli. The two marks that do behave as lanes are the shell sign and the repeated red coefficient above.

## Test 2: dot-ringed icons (his stitching reading)

- 56 dot-ringed icons logged, 15 closed rings (`data/dot_rings.csv`). Most are dotted outlines inside glyph blocks.
- **The strongest set is the dotted cartouche in the top text of F25–F28**, one per page, each after a black numeral.

| Page | Numeral before | Dots on the ring | Ring box | Dots per 10 px of width + height |
|---|---|---|---|---|
| PDF 25 [F25] | 9 | 30–35 | 57 × 53, round | 2–3 |
| PDF 26 [F26] | 7 | 42–44 | 73 × 49, rounded rectangle | 3 |
| PDF 27 [F27] | 11 | 31–35 | 64 × 53, rounded square | 2 |
| PDF 28 [F28] | 6 | 37–42 | 67 × 52, rounded rectangle | 3 |

  Counted with an integer dot detector and checked dot by dot on the crops (`crops/ring_PDF2*_cartouche_dots.png`);
  F26 also on his own screenshot (42–46). The centre of all four holds the same sign: two facing crescents joined by
  a short double bar. Otherwise the centre is empty [pixel].
- **As plate counts or moduli:** at this resolution each count is a range of 3–6 values. Of the 900 ways to pick one
  value per page, 103 are pairwise coprime, so the test cannot separate a designed set from chance. The two larger
  rounded rectangles hold the most dots, and 12 of the 15 closed rings carry 2–3 dots per 10 px of width + height
  (the two long ovals on PDF 15 carry 5, the PDF 66 ring 1), so the count mostly follows the size of the outline [pixel]. A sharper photograph of the four page tops would fix
  the counts.
- **As an attachment order:** the enclosed sign is the same on all four pages, so it gives no order. The numerals
  give 6 (F28), 7 (F26), 9 (F25), 11 (F27); the dot counts give F25, F27, F28, F26; the pages run F25–F28; and the
  mount puts F25–F27 on one strip and F28 on another. No two of these orders agree. Page to page the numeral moves
  by 11, 4 and 8 mod 13, not by the +1 of a 365-day year or the 0 of the 65-day stride [check].
- **Against the shell signs:** no shell sign stands on F25–F28, so there is nothing for an attachment order there to
  match.
- **The usual scholarly reading, recorded neutrally:** a dotted outline in Maya painting is commonly read as a
  drawing convention, a beaded or jade edge or a dotted variant of the cartouche, not as a count. I did not look up
  a reading for this particular sign. His reading is that the dots are stitching and the inner glyph orders the
  attachment [his].

## Test 3: where the shell signs fall in the two-lane state

With r = the day-sign lane (mod 20), s = the coefficient lane (mod 13) and K = (s − r) · 2 mod 13 (the codex's own
K-Elimination step, READING §12):

| Where | Shell place | r | s | K | Lanes closed |
|---|---|---|---|---|---|
| F24 right table, 2,920 × k, k = 1…12 | lowest | 0 | 8k mod 13 | 3k mod 13 | day sign only |
| F24, 26,280 = 3.13.0.0 | lowest and 20s | 0 | 7 | 1 | day sign, and 0 mod 360 |
| eclipse station 25, 4,340 = 12.1.0 | lowest | 0 | 11 | 9 | day sign |
| eclipse station 29, 5,020 = 13.17.0 | lowest | 0 | 2 | 4 | day sign |
| eclipse station 54, 9,360 = 1.6.0.0 | lowest and 20s | 0 | 0 | 0 | both, and 0 mod 360 |
| eclipse stations 42, 43 (7,264; 7,441) | 360 place | 4, 1 | 10, 5 | | none: the number has just passed 7,200 |
| eclipse stations 50, 52 (8,651; 9,006) | 20s place | 11, 6 | 6, 10 | | none: the number is under 20 past a multiple of 360 |
| F59 three shell rows | lowest | 0 | one repeated value | | both, across each row |

Result: **every shell in the lowest place sits exactly where the day-sign lane closes**, and the codex shows the
return of the sign in the date beneath. A shell in a higher place marks an empty higher wheel (the 18-step 20s
place or the 20-step 360 place), not a lane closure. The coefficient lane's closure is shown by repetition, not by
a shell. So the shell is the zero of the 20-wheel, the "closed shell" of the 20 lane, as the field connection in the
brief suggested [check, mine].

## What the pages show that we have no working operation for yet

1. **The red curl zero** (F24 360 place; F63–F64 20s place; a red framed curl on PDF 61 [F58] is not read yet). It is a
   second empty-place mark beside the shell, and nothing yet says when the scribe uses which.
2. **The dotted cartouche on F25–F28**: same enclosed sign on four pages, numerals 9, 7, 11, 6, rings of about 30–44
   dots. Reading its date (open item O8 of the Theory of the One reading) needs the sign identified and sharper counts.
3. **The repeated-coefficient row as a closure mark** (F59, F63–F64). The reading used the held lane as a per-step
   check; as an operation that closes the 13-lane alongside the shell's 20-lane, it is not built.
4. **The plated body with faces in compartments** (F4 register 2): a long body divided into about four compartments
   by red posts, a face in each. It looks like a register drawn as a body [mine]; no operation reads it.
5. **The banded oval with a turquoise core and three discs** (F39 register 3) and **the hooked, ribbed seat**
   (F69 lower left): the two most shell-like drawings, both under seated figures. Their counts (3, 2, 3; 4, 6) have no
   number beside them to test against.
6. **The quartered rimmed disc on crossed arms** (F52, F54): four marked sides and a centre ring, hung on the frames in
   the eclipse pictures.
7. **The waist disc of the chain-staff figures** (F27–F28): a ring of marks with knobs on the rim, half hidden.
8. **The rayed disc with a dotted red rim** (F50 register 3).
9. **The frame on four discs that the chain-staff figure stands on** (F27–F28), which the chain-boundary task counts
   as 4 = 20 / gcd(20, 65), the number of carriers.

## How his own shell artifacts compare (insight only)

- His poster and workbench build the fixture from prime moduli (3, 5, 7, 13 | 2, 11, 17, 19 | 23; primary 30,030
  with a hand-held 7,106 on a mod-22 seam, gcd 22, joint 9,699,690) [his, check]. The codex's own wheels, as written,
  are the 13-lane and the 20-lane (no shared factor, joint 260), and the place-value wheels 20, 18, 20, 20, where the
  18-wheel and the 20-wheel share a seam of 2 (one 360 place = 18 × 20). The shell sign marks the zero of whichever
  wheel it sits in [check, mine].
- The paired-shell idea fits the pages as two closure marks for two lanes: the shell for the 20-lane, the repeated
  red coefficient for the 13-lane, both together at 260 [mine]. That is where the pages agree with his workbench
  idea of shells meeting on a seam; the drawn objects themselves do not carry the moduli.

## Method and limits

- All 78 pages were looked at whole on the native image. 22 pages (PDF 1–4, 14–17, 27–28, 40–42, 53–57, 66–69) were
  swept in tiles by parallel readers before the session's usage limit stopped them; the rest have the first survey's
  locations, and every item in the findings above was cropped and checked by Claude.
- Red shell signs were found by an integer colour-and-shape detector (`scripts/find_red_shells.py`) and accepted by
  eye on contact sheets (`scripts/shell_census.py` lists the accepted rows).
- Counts on drawings carry ranges because the facsimile's native resolution is 684 × 1350. The SLUB photographs
  (digital.slub-dresden.de), the Förstemann PDFs (famsi.org) and Wikimedia Commons are blocked from this session.

## Files

- `data/shell_objects.csv`, `data/dot_rings.csv`, `data/shell_signs_census.csv`, `data/red_shell_candidates_checked.csv`.
- `checks/shell_lane_checks.py` and `.out.txt`: every number in the tables above.
- `scripts/`: crop, dot detector (`ringdots.py`, integer only), red shell detector, census and catalog builders.
- `crops/`: the objects, the four cartouches with every counted dot numbered, the F24 and F59 tables, the two curls.
- `sweep/`: the tile readers' per-page JSON and protocol.

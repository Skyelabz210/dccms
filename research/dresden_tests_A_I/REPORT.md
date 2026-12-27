# Tests A–I on the Dresden Codex facsimile, with added checks J–M

Run 16 December 2026 on the 78-page WDL facsimile in the dccms repo (`docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf`), every page rendered at 140 dpi so all coordinates sit in the inventory's 1774 × 3500 frame. Pages are named by PDF number, with the Förstemann key beside it where it helps (PDF 1–28 = F1–F28; PDF 29, 30, 31, 64 carry no F number; PDF 32–63 = F29–F60; PDF 65–78 = F61–F74). No glyph readings, names or scholarly section labels are used. All counts are integers; ratios are written as fractions.

## The answer in five lines

1. **The numbers compute.** Inside a register's numeral row, each red number equals the red number before it plus the black number between them, wrapping at 13. That holds in 93 of 152 red–black–red triples; under any other modulus tested (4, 5, 7, 9, 11, 20) it holds in 29–39, and those are almost all the 29 triples that add up with no wrap at all. 64 triples wrap at 13; none wrap at 20.
2. **The registers are independent procedures that run across pages.** The chain does not pass from register 1 to 2 to 3 on a page (5 of 51 joins, which is chance). It does pass sideways from one page to the next in the same register (24 of 71 adjacent-page joins against 274 of 3,206 for all other page pairs). Procedures compose across folios, left to right, inside a register band.
3. **The template is a family, not one fixed form.** Three registers on 40 pages, but also 1, 2 and 4 registers and nine split pages. In his section 5 terms this is the "library of procedures" branch together with "registers are independent procedures", plus the sideways composition in line 2.
4. **The object gives its own reading order.** The scan edges show which faces physically touch. They put the 78 faces on four mounted strips of 20, 20, 19 and 19 faces, and the mirrored losses pair the strips into 39 leaves: two pieces of 20 and 19 leaves.
5. **Five shows up as the oval column.** 112 of 302 oval columns hold exactly 5 ovals (64 of 111 on the three-register pages), and 5 is the only multiple of 5 that occurs as a column length. Chain counts, register counts and group counts do not gather on multiples of 5.

## How the measurements were made

- **Machine pass (measured):** page width from the gutters, red horizontal and vertical rules, turquoise pixels by integer colour thresholds (G − R ≥ 20, B − R ≥ 12, G ≥ 70), turquoise pixel mass per register in a 3 × 3 grid, scan-edge matching, mirrored-loss maps.
- **Reading pass (observed):** every page read from full-scale ruler tiles by 16 parallel readers working to one written protocol (`PROTOCOL.md` in the scripts folder): registers, every dot/bar group (dots, bars, value = 5·bars + dots, ink, orientation, position), oval columns with each oval's height, turquoise areas, chains, figure–animal cases, and the inventory's text for each test. Worn groups carry a working count plus the other counts the pixels allow (653 of 3,259 groups).
- **Claude's checks:** pages 2, 3 and the staffs on 25–28 were re-read by eye, and nine groups where the mod-13 chain disagreed with the reading were checked against the pixels (section F).
- Pale areas in page centres are recorded as pale zones with their place, never as damage, and no register or count is skipped for sitting in one. The colour task covers the pale zones themselves.

---

## Test A — register count

| Registers (by red rules) | Pages |
|---|---|
| 3 | 3, 4–23, 32–48, 63, 76 (40 pages) |
| 4 | 2 |
| 2 | 54–60, 69–72 (11 pages) |
| 1 | 1, 24, 25, 26, 27, 28, 62, 65–68, 74, 78 (13 pages) |
| 0 (pale leaf, no rule or numeral visible in this scan) | 29, 30, 31, 64 |
| Split into side-by-side sections with their own rules | 49, 50, 51, 52, 53, 61, 73, 75, 77 |

- **PDF 2** has four glyph-over-picture units separated by three faded rules (y 957, 1805, 2553).
- **PDF 3** reads 3 (rules near y 1746 and 2658); a faint partial line at y 1835 would make it 4. Its lower half is a pale zone holding only the left-margin oval columns.
- **PDF 25–28** have no red rule across the page, so by the rule definition they are one register. Each is stacked in three zones divided by glyph rows instead of rules, which is why other passes count three there.
- **PDF 77** has three registers plus a right-hand column section with no rule.
- **What it settles:** three registers is the dominant template (40 of the 65 unsplit pages that carry rules or numerals), and the count changes by page family: 3 on the picture-and-number pages, 2 on the long number pages, 1 on the full-page tables, split sections where tables sit beside framed pictures.

## Test B — turquoise position

Turquoise is on 33 pages: 4, 5, 6, 7, 9, 11, 33, 36–44, 49–53, 61, 63, 65, 69–73, 75, 76, 77, 78. PDF 35 has none; PDF 33 has one pale blue-green wash that the pixel threshold misses.

On the three-register pages (53 painted areas):

| Measure | Count |
|---|---|
| Register 1 / 2 / 3 | 16 / 18 / 19 |
| Top / middle / bottom third of its register | 2 / 19 / 32 |
| Left / centre / right third of the page | 17 / 18 / 18 |

Measured turquoise pixels on those pages, by register: 483,522 / 212,311 / 171,532 (register 1 carries the large painted panels of PDF 4–9).

- **What it settles:** turquoise holds a fixed vertical place (the lower two-thirds of a register, the picture zone, almost never the glyph and number band at the top) and moves freely between registers and across the page. In his terms the seam marker sits at a fixed stage of the template (inside the scene, under the operator band) while the operation it marks moves.
- Shapes recur: vertical rectangles behind a figure (PDF 5, 6, 39, 40), a rounded rectangle holding numbers (PDF 36, 38), a basin-shaped fill (PDF 41), wavy strips under a form (PDF 38, 41).

## Test C — left-margin oval column length

- 302 oval columns on the codex, 1,387 ovals in all. 76 columns stand at the left margin, on 46 pages.
- Left-margin column lengths: 5 ovals (31 columns), 3 (16), 2 (11), 4 (5), 6 (3), 12 (3), and single columns of 8, 9, 11, 19, 23, 24, 26.
- On the three-register pages each register has its own column, usually of 5 (64 of 111 columns there have exactly 5). The page-tall columns are only on PDF 25 (19), 26 (26), 27 (23) and 28 (24).
- The table pages carry short columns of 2 or 3 (PDF 54–61, 67, 74, 75) or grids of 11–13 (PDF 50–53).
- **What it settles:** the lane is fixed within a page family, not across the codex: one 5-oval column per register on the picture-and-number pages, one full-height column on 25–28, short repeated columns on the tables.

## Test D — chain or linked-implement count

| PDF | Register | Count | Form |
|---|---|---|---|
| 5 | 3 | 11 (10–13) | hanging strand |
| 10 | 3 | 18 (17–19) | strand of small links hanging from a staff |
| 12 | 3 | 7 | worn bead string |
| 15 | 3 | 14 (13–16) | chain of linked ovals from under the arm to a block |
| 25 | 1 | 2 | staff with slotted bulges |
| 26, 27, 28 | 1 | 3 each | staff with slotted bulges |
| 42 | 2 | 3 (or 4) | short linked form |
| 50 | R4 | 10 | arc of discs, probably an ornament |
| 52 | R3 | 5 (4–6) | bead string |
| 53 | R2 | 4 (3–5) | bead pendant |

- On the staffs of PDF 25–28, counting slotted bulges gives 2, 3, 3, 3. Counting the joints between bulges as well gives 3, 5, 5, 5, which is where the trial session's "about 5–6 on 26–27" comes from (crop `D_staffs_pages_25_28.png`).
- **What it settles:** the count is not fixed at 5. Strands in register 3 of the early pages run 7 to 18; the staffs on 26–28 repeat one construction exactly.

## Test E — figure and animal position

91 figure–animal cases in all. On the three-register pages:

| Register | above | beside | holding | under |
|---|---|---|---|---|
| 1 | 8 | 4 | 2 | 2 |
| 2 | 5 | 2 | 1 | 4 |
| 3 | 7 | 12 | 1 | 7 |

- Facing, where readable: left 54, right 16, up 6 (unclear 15). One "astride" case (PDF 50 R6).
- Many forms the inventory called animal bodies are headdress creatures standing on a figure's head (recorded as figure "under"), seats, or crossed legs. PDF 40 has no animal form: its "three low bodies" are seated figures' legs.
- **What it settles:** the configuration recurs, but its position does not follow the register number (no above / astride / beside sequence by register). Animals face left in 54 of 76 readable cases.

## Test F — numbers across registers 1 → 2 → 3, and within them

- **Across registers on a page:** the last red of register r continues into register r + 1 in 5 of 51 cases, the chance level. Group counts form an even step on 2 of 40 three-register pages (PDF 33, 44); register sums do on 2 (PDF 9, 16); no doubling anywhere. The three registers are independent procedures.
- **Within a register:** red (a) – black (d) – red (b) runs left to right with b = a + d (mod 13) in 93 of 152 triples.

| Modulus | Triples that close | Of which wrap past the modulus |
|---|---|---|
| 13 | 93 / 152 | 64 |
| 20 | 29 / 152 | 0 |
| 11 | 32 / 152 | 3 |
| 9 | 33 / 152 | 4 |
| 7 | 37 / 152 | 8 |
| 5 | 37 / 152 | 8 |
| 4 | 39 / 152 | 10 |

- **Worked example, PDF 10 register 3** (crop `F_page10_register3_mod13_chain.png`): the red 13 above the oval column starts the row; 13 + 1 = 14 ≡ 1; 1 + 5 = 6; 6 + 10 = 16 ≡ 3. The reader first counted the 5 as two bars; the chain asked for 5 and the pixels show one bar.
- **Readings the chain prefers:** 25 of the 59 open triples close when one group takes a count its reader already listed as possible; 17 of those resolve to one reading. Pixel rechecks confirm five (PDF 10 3-06 = 5, PDF 11 1-07 = 12, PDF 14 2-03 = 3, PDF 43 3-04 = 11, PDF 72 2-06 = 11). In each case a faint dot or a single bar had been missed. All 25 are in `chain_preferred_readings.csv`, with the measured values kept as measured. Of the 59 open triples, 18 are off by exactly one dot and 7 by exactly one bar.
- **Across pages in the same register:** a page's opening black–red pair continues the previous page's last red in 24 of 71 cases, against 274 of 3,206 for every other pair of pages (about 1 in 12). The runs are PDF 5 → 6 → 7 → 8, 33 → 34 → 35 → 36 (register 3), 42 → 43 → 44 (all three registers) and 69 → 70 → 71 → 72.
- **What it settles:** the cross-register test of his section 5 lands on "independent procedures". The computation is sideways: a red state lane, wrapping at 13, advanced by black steps, carried from folio to folio along a register band.

## Test G — numbers at register boundaries against numbers in the scene

| Position | All pages | Three-register pages |
|---|---|---|
| Top band (glyph and number rows above the pictures) | 851 | 631 |
| Bottom band | 97 | 36 |
| In the scene | 137 | 66 |
| Beside an oval column | 807 | 171 |
| In a picture-less table | 1,367 | 253 |

- **What it settles:** on the three-register pages numbers sit at the register boundaries 667 times and inside the picture 66 times, so his Fact 2 holds as the rule. The in-scene groups are real and page-specific (labelled `in_scene` in `dotbar_groups.csv`).

## Test H — do the ovals align to register lines?

- All 302 oval columns sit inside a single register; none crosses a rule.
- Only 66 of 1,387 oval centres lie within 60 px of a register boundary. The ovals take sub-register positions: a column of 5 spans the picture height of its register.
- **What it settles:** the column is a per-register lane with five sub-positions, not a per-stage marker on the rules.

## Test I — number-only and scene-only registers

- **Number-only:** 43 registers or sections, on PDF 22 (register 1), 24, 48 (register 1), the left sections and some glyph bands of 49–53, 54, 55, 57, 58, 61, 62, 63 (register 2), 67, 68, 73 (middle sections), 74, 75, 76, 77.
- **Scene-only:** 10, nearly all the framed picture panels on the right of PDF 49–53, plus the thin band on PDF 3.
- On the three-register picture pages every register carries both numbers and a picture.
- **What it settles:** the instruction / data split he predicted appears at section level on the split pages, where a number-only table stands beside scene-only panels.

---

## Added checks (Claude's additions)

### J — does each oval carry its own number?

- 840 of 1,387 ovals have a dot/bar group directly beside or above them.
- **Five-oval columns (112):** 41 have one number, 36 two, 4 three or four, 20 all five, and 11 none. On the three-register pages the usual case is one red number above the top oval, the red that starts that register's chain. So the column holds one starting state, not a label per oval.
- **Table pages:** nearly every oval has its own number: PDF 54, 55, 56, 57, 58, 60, 61, 62 all paired; 52 has 51 of 51; 53 has 46 of 47. Here the oval and its number do work as a pair per entry.
- **PDF 25–28:** 1 of 19, 1 of 26, 1 of 23, 1 of 24, each single one a borderline call by distance. This agrees with his figure "Dresden-four-carriers 2.png": those day-sign columns carry no written coefficients.
- **For Facts 3 and 6:** on the picture pages the column reads as a phase lane with one starting state. On the tables each oval is paired with its own number.

### K — ink colour

- 1,459 red, 1,793 black, 7 mixed.
- Red holds the place beside ovals (698 red, 108 black); black holds the tables (1,034 black, 331 red).
- In the chain rows the colours alternate black, red, black, red: the black step comes before the red state. Across all rows, neighbouring groups share a colour in 1,671 of 2,219 pairs, so colour runs in blocks rather than at random.
- **Mixed groups, flagged as he asks:** PDF 4 2-05, 34 1-33 (black 4 dots + 2 bars over one red bar), 42 3-04 (one red bar over two black bars), 53 L2-16 (an outlined oval with a blue-green interior), 53 R3-02 (two black dots with a red X between), 61 M2-01 (red and black dots over bars), 78 1-01 (black dot over an orange bar on the turquoise column). Crop: `K_M_mixed_ink_groups.jpg`.

### L — leaves and reading order from the object itself

- **Scan edges:** each photograph shows a sliver of the neighbouring faces. The right sliver matches the next PDF page best on 62 of 78 pages, and the left sliver matches the previous one on 62 of 77. The other joints match, both ways, a different page: 17 → 22, 21 → 63, 63 → 50, 62 → 78, 27 → 32, 49 → 65, 77 → 64 and 64 → 28. Mount frames show at the strip ends (crop `L_scan_edge_neighbours.png`).
- **Four mounted strips, as photographed:**

| Strip | Faces, left to right (PDF) | Count |
|---|---|---|
| P1 | 1–17, 22, 23, 24 | 20 |
| P2 | 25, 26, 27, 32–48 | 20 |
| P3 | 49, 65–77, 64, 28, 29, 30, 31 | 19 |
| P4 | 18, 19, 20, 21, 63, 50–62, 78 | 19 |

- **Leaf pairs:** a face and its back share the leaf's outline and losses, mirrored left to right. P1 backs P2 in reverse order and P3 backs P4 in reverse order, giving 39 leaves in two pieces of 20 and 19. Against all 77 other faces, the proposed back ranks first for 16 faces, in the top 3 for 27, median rank 7. The other arrangements score median ranks of 19 to 41.
- **Clearest pairs:** PDF 1 | 48 (the cut corner), 18 | 31, 19 | 30, 63 | 64, 54 | 73, 53 | 74, 51 | 76, 62 | 65, 59 | 68, 56 | 71, 15 | 34, 8 | 41, 22 | 27 (crop `L_leaf_faces_mirrored_pairs.jpg`; all 39 in `leaf_pairs.csv`).
- **The four pale faces** (PDF 29, 30, 31, 64) are all on strip P3. Their backs are PDF 20, 19, 18 and 63.
- **For his reading-order point:** this is the order the leaves are mounted in now, read off the photographs. Within it, the chain composes across 24 adjacent page joins (Test F). Where the mount and the PDF order part (17 → 22, 21 → 63 and the others above), no register chain row spans the joint, so those joints are open for the arithmetic to test once the rows there are transcribed in full.

### M — every dot/bar group as an integer

- 3,259 groups: 75 shell signs (kept as their own symbol "S", with no number given) and 3,184 valued groups from 1 to 19.
- No group has more than 4 dots or more than 3 bars, so nothing needs flagging for five or more dots.
- Orientation: 2,316 upright, 943 sideways.
- **Against his Section 11 corpus** (14 canvases, which the page key places at PDF 2–6 and 11–20):

| Measure | His corpus | This pass, same pages |
|---|---|---|
| Groups | 132 fully specified | 321 |
| At most 4 dots, at most 4 bars | all | all (largest: 4 dots, 3 bars) |
| Bars alone | 15 | 47 |
| Three dots over two bars | 31 (20 black, 11 red) | 45 (28 black, 17 red) |
| Sideways (vertical) | 2 | 51 |
| Mixed ink | 0 | 1 (PDF 4 2-05, worn) |

- The extra sideways groups are the small numerals written on end between glyph blocks in the glyph rows (for example PDF 10 1-02). The dominant shape splits black to red in the same proportion in both passes, about two to one; this pass counts more groups on those pages, the sideways ones among them.

### Multiples of 5 (his note on 5)

| Count | Multiples of 5 |
|---|---|
| Oval column lengths | 112 of 302, every one of them exactly 5 |
| Chain / segment counts | 10 (PDF 50) and 5 (PDF 52) of 12; the staffs on 26–28 read 5 only when the joints are counted |
| Groups per register | 37 of 195, about what chance gives |
| Values | 431 of 3,184 (all bars-only groups) |
| Registers per page | 0 |

The repeated 5 is the five-oval column (and the bar itself), not a general preference in the counts.

### Exact check

46 · 260 = 11,960 = 920 · 13.

---

## Comparison with the inventory, the trial session and the 8:07 Facts

**The inventory's text, test by test (pages 1–55)**

| Test | agrees | differs | silent |
|---|---|---|---|
| A registers | 43 | 9 | 3 |
| B turquoise | 17 | 4 | 34 |
| C ovals | 24 | 4 | 27 |
| D chains | 10 | 3 | 42 |
| E figure–animal | 25 | 29 | 1 |
| I empty registers | 25 | 2 | 28 |
| J pairing | 7 | 1 | 47 |

Each page's verdict is in `pages.csv` (columns `inv_A` … `inv_J`), with the inventory's words and what the pixels show in the page records.
- **A:** the inventory names fewer rules than the page has on PDF 6, 8, 32, 34, 48, 49 and 50.
- **E:** most differences are forms the inventory read as separate animals that are headdresses, seats or legs (PDF 25, 28, 40, 42, 43, 45), or real forms it missed (PDF 12, 14, 17, 32).

**The trial session's first batch**

| Item | Trial | This pass |
|---|---|---|
| Registers on 2 | 3 | 4 |
| Registers on 26–28 | 3 | 1 by red rules (three zones split by glyph rows) |
| Registers on 30 | unreadable | pale leaf: no rule, numeral or oval visible in this scan |
| Registers on 32–41 | 3 | 3, agrees |
| Left ovals on 26 / 27 / 28 | about 12–14 / 12–14 / 10–13 | 26 / 23 / 24 (and 19 on 25) |
| Implement on 26–27 | about 5–6 segments | 3 slotted bulges, 5 with the joints |
| Turquoise on 5 | top-right and bottom-right | registers 1 and 3 on the right, plus a body colour in register 2 |
| Turquoise on 36–38 | mid-register, left | registers 2 and 3, bottom or middle, left and right |
| Figure–animal on 36–38 | mid register | 36 registers 1 and 3; 37 register 1; 38 none |
| Figure–animal on 33 | upper and lower registers | register 3 only |

**The 8:07 Facts**
- **Fact 1** (three registers on 2–42): holds on 3–23 and 32–42. Exceptions: PDF 2 (four), 1 (one, faded), 24–28 (one by rules), 29–31 (pale leaves).
- **Fact 2** (numbers at boundaries): holds, 667 against 66 on the three-register pages.
- **Fact 3** (left column on 24, 26, 27, 28, 30, 34, 35, 38, 41): left-margin columns are on 46 pages. Of the listed pages, PDF 26, 27, 28, 35 and 41 have one; 24 has 2-oval table columns; 30 is a pale leaf; 34 and 38 have their columns inside the page, not at the margin. PDF 25 belongs with 26–28.
- **Fact 4** (turquoise on 35–41): turquoise runs 36–44; 35 has none.
- **Fact 5** (figure over animal on 33–34, 40, 41): 33 register 3 above; 34 register 3, figure under a headdress form; 40 none; 41 register 3 above, twice.
- **Fact 6** (no dating structure): the numbers are tied to each other, not to dated entries. Each red is the previous red plus the black step, mod 13. Per-oval numbers appear on the table pages (Test J).

---

## Which branch of section 5

| Pages | Branch |
|---|---|
| 2–23, 32–48, 63, 76 (picture-and-number registers) | registers independent, each a mod-13 chain that continues sideways onto the next page |
| 24, 62, 65–68, 74 (one register, tables) | single-procedure tables, ovals paired with numbers |
| 25–28 | one register by rules in three glyph-row zones, a full-height oval column with no numbers beside it, the same staff construction on 26–28 |
| 49–53, 61, 73, 75, 77 | split pages: number-only tables beside scene-only panels |
| 54–60, 69–72 | two registers |
| 29, 30, 31, 64 | pale leaves (left to the colour task) |

**Overall:** the library-of-procedures branch, with independent registers, joined by a sideways mod-13 state chain that runs folio to folio inside each register band. The toolkit reading passes at the structural level. The calendar layout he described (numbers attached to dated entries) is not what the rows show: they chain to each other.

## Files

- `pages.csv`: one row per PDF page with every test's counts, the leaf and strip, the inventory verdicts and the trial-session values.
- `dotbar_groups.csv`: all 3,259 groups with position, ink, orientation, dots, bars, value, possible counts and reasons.
- `registers.csv`, `oval_columns.csv` (with each oval's height and the pairing detail), `turquoise.csv`, `turquoise_pixels_by_register.csv`, `figure_animal.csv`, `chains.csv`.
- `chain_preferred_readings.csv`, `leaf_pairs.csv`.
- `crops/`: the exception pages and the checks named above.
- `work/`: the 78 page records (`visual/`), the machine geometry (`geom/`), the reading protocol, the scripts, and the sliver, mirror and results files. The reading tiles are not copied (144 MB); `work/scripts/tiles.py` rebuilds them from the PDF.

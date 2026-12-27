# Color lanes and eclipse light on the Dresden Codex

Thread task "Test the color lanes and how the pages read in eclipse light", 16 December 2026.

## 0. Predictions, written before the values they test were computed (19:25 UTC)

Every test below scores against a baseline computed the same way on shuffled or neighboring data. Integer and rational arithmetic only.

**Red (state lane).**
- R1. In red–black–red triples, b = a + d closes most often at modulus 13 among all moduli 2–30, and 13 has the largest excess over the step-shuffle baseline (black steps permuted among triples, 10,000 shuffles).
- R2. The roles do not swap: black–red–black triples with "black = previous black + red mod 13" close at about the shuffle baseline. Red is the state, black the step.

**Black (step lane).**
- K1. Black numerals split into two measured levels (fill black and line black). If the two levels are two lanes, then within one mark type (dots only, groups with bars) the level split separates the chain-step blacks from the table blacks beyond a label-shuffle baseline. If the split only follows mark width, it does not.

**White (fill-and-wrap lane).**
- W1. Along the leaf order, the per-leaf white shows rises over consecutive leaves that end in a sharp drop (peak to at most 1/4 of the peak, as F47 to F48), and the rise lengths gather on one of the codex's moduli (4, 5, 13, 20) more than in shuffled orders.
- W2. Moving front: the white's centroid on the leaf shifts in a consistent direction from leaf to leaf (same-sign steps follow each other) more than in shuffled orders, in the mounted strip order and in PDF order.

**Blue (dot lane).**
- B1. Turquoise dot counts on a register equal a dot/bar value written in that register more often than values drawn from other registers.
- B2. The four turquoise strokes on F71 (PDF 75) cross numeral groups that differ from the uncrossed groups on the same rows (by value, ink, or mod-13 wrap), beyond random vertical lines of the same widths.

**Eclipse light.**
- E1. From photopic to scotopic vision, red ink and maroon lose more luminance against the ground than turquoise does. Under scotopic vision red ink falls inside the span between the two blacks, so the red and black lanes read as one, while turquoise stays apart from both.
- E2. The eclipse-table pages (PDF 54–61, F51–F58) and the F46–F50 pictures change their readable content differently from the rest of the codex as the light drops.

**The eclipse table's pictures** (added 17 December, 00:12 UTC, before any of their values were computed):
- E3. In each of the seven pictures drawn as a band over a frame with one heavy black side, at least three quarters of the frame's heavy black lies on one side of its vertical midline, except F55, where the black runs around the frame.
- E4. The light side of those frames is bare page, not white paint: its median lightness sits below the page ground + 24, the threshold used for painted white in section 3.

Predictions R1–E2 above were written at 19:25 UTC, before any of the values below were computed. Every number below is an integer or an exact fraction. Each section keeps **Measured**, **His reading** and **My interpretation (Claude)** apart.

---

## The answer in six lines

1. **Red is a state lane at modulus 13, and only 13.** Red = previous red + black step closes in 93 of 152 triples at 13; across moduli 2–30 nothing else comes near, and no step shuffle out of 10,000 reaches more than 27. With the roles swapped (black as the state, red as the step) the rule closes at chance. R1 and R2 pass.
2. **Black is one step lane.** The two flood-page blacks (fill and line) live inside each mark (dark core, lighter outline), not in separate numerals. Chain-step blacks and table blacks on the same page carry the same ink level. K1: the split follows mark width and page, not lane.
3. **White does not fill and wrap codex-wide, and it moves with the red pictures.** No more fill-and-drop runs than shuffled orders give. Its left-right swing from leaf to leaf follows the alternating light on the folded strip; its up-down drift along the mounted strips (33 of 70 same-direction steps, 26 of 10,000 shuffles as high) follows the red pictures it sits on. W1 fails as stated; W2 holds for the white touching red, carried by the red.
4. **Blue dots do not give a fixed count at the resolution available.** The count on the flood page's left water column runs from 27 to 80 as the dot-size floor moves, with no plateau. B1 and B2 wait on a by-eye transcription at full resolution.
5. **In eclipse light, red sinks and blue rises.** As vision moves from cones to rods, red ink falls from 314 to 248 per mille of the ground's lightness and dark turquoise rises from 208 to 276; dark turquoise passes red ink between m = 1/10 and 1/5. Red numerals end one step above the glyph-outline black, black numerals stay at the darkest level, maroon slides down to the heavy-form black, and the card's red and blue grounds close from 184 to 40 per mille apart while its white holds. E1 holds.
6. **The eclipse-table pages keep their red apart longest.** Their red ink sits higher above the black lane than random sets of 8 pages, and the margin over chance grows as the light drops (593, 299, 85 of 10,000 shuffles as high in daylight, totality and moonlight). Maya blue's own light emission sits at 720–740 nm, where the eye's response is 520 millionths (cones) and 2 millionths (rods) of its peak, so it adds under 20 parts per million to the blue's reflected light.

---

## 1. Red: the state lane

### Measured
Red–black–red triples in one numeral row (Tests A–I rows, `dotbar_groups.csv`, same row rule, 152 triples). For each modulus 2–30: closures of b = a + d, against 10,000 shuffles of the black steps among the triples (`red_lane_moduli.csv`, `scripts/red_lane.py`).

| modulus | closes | shuffle mean (per thousand triples' worth) | shuffles at or above | shuffle max |
|---|---|---|---|---|
| 13 | **93 / 152** | 12.861 | **0 / 10,000** | 27 |
| 12 | 33 | 11.254 | 0 | 27 |
| 14 | 34 | 9.965 | 0 | 24 |
| 26 | 30 | 4.108 | 0 | 13 |
| 20 | 29 | 6.314 | 0 | 17 |
| 5 | 37 | 29.362 | 721 | 48 |
| 4 | 39 | 37.094 | 3,863 | 58 |

- Every modulus from 6 up closes 29–41 triples, above its shuffle mean. Those are the 29 triples that add exactly with no wrap (a + d = b), which every modulus larger than the sum accepts. 13 alone adds the 64 wrapped triples. Its excess over the shuffle mean is 80.1 triples; the next largest is 26.6 (modulus 24), which is the no-wrap floor.
- 26 = 2 · 13 closes 30, not 93: the wrap is at 13 itself.
- **Roles swapped** (black–red–black, black = previous black + red): 158 triples, 18 close at 13 against a shuffle mean of 13.16 (1,053 of 10,000 shuffles as high). No modulus 2–30 stands out (best excess 6.6 at modulus 8, 687 of 10,000).

### My interpretation (Claude)
The red numerals carry a state that wraps at 13; the black numerals are the steps added to it. The direction is one way: red is never the step of a black state. That is the two-lane state the reading thread found, with the roles fixed.

---

## 2. Black: the step lane, and the two blacks

### Measured
Every valued black numeral (1,772 of 1,792) measured on the facsimile (684 × 1350 px, no resampling): the dark neutral pixels in a window of 45 px around the group, their 10th-percentile luminance (the core), and the share nearer the flood fill black (55 54 56) than the flood line black (88 84 83). File `black_groups_levels.csv`.

- **One level per numeral, not two.** Core luminance per group is a single hump: dots-only groups peak at Y 48–59, dots-and-bars at 54–65, bars-only at 54–65. No numeral population sits at the line level as a separate cluster. The two flood-page blacks are present inside every mark: the core at the fill level, the outline at the line level.
- **Lane test across the codex** (chain steps against table numerals, same mark type, 5,000 label shuffles): dots only, steps median core Y 51 against tables 57 (9 of 5,000 shuffles as far apart); dots and bars 54 against 60 (164 of 5,000); bars only 63 against 62 (4,887 of 5,000).
- **Same test inside each page** (each step compared with the other black numerals on its own page, shuffled within the page): dots only, mean difference 0 (2,584 of 5,000 shuffles as low); all types 1.19 luminance units (4,425 of 5,000). `data/black_lane_within_page.json`.
- So the codex-wide difference is a page difference: the three-register picture pages, where the chains run, are inked darker than the table pages.

### My interpretation (Claude)
Black is one lane. The fill and line blacks are two levels inside each black mark (its body and its edge), the same width rule the color report measured on the photos (black darkens as the mark widens). The darker ink of the chain pages against the table pages is a page-family property, worth keeping as one: the pages that compute in mod 13 were written with a heavier black.

---

## 3. White: amount, place and the moving front

### Measured
Per leaf (`white_per_leaf.csv`, `scripts/white_measure.py`): white against the leaf's own ground (low-saturation pixels at least 24 luminance units above the ground mode, interior only), plain white (saturation under 48, Y 200 and up), white touching red (white within 2 px of red pigment), and the centroid and 10th–90th percentile extent of the white in per mille of the leaf. Two orders: PDF order, and the four mounted strips from Tests A–I check L (faces that physically touch).

**W1, fill and drop.** A drop is a leaf whose white is at most a quarter of the leaf before it, after at least two rises in a row (the F46 → F47 → F48 shape).

| series | order | drops | rise lengths | shuffled orders with as many or more (of 10,000) |
|---|---|---|---|---|
| white above ground | PDF | 2 | 2, 2 | 9,786 |
| white above ground | strips | 1 | 2 | 9,952 |
| white touching red | PDF | 1 | 2 | 8,338 |
| white touching red | strips | 0 | – | 10,000 |
| plain white | either | 0 | – | 10,000 |

The two drops are PDF 26 → 27 → 28 → 29 (F26–F28 into the first pale leaf; 16, 20, 59, then 0) and PDF 74 → 75 → 76 → 77 (F70–F72 into F73; 3, 38, 49, then 4). Codex-wide, the white shows fewer fill-and-drop runs than shuffled orders.

Periodicity, lags 2–30, 300 shuffles each: the white above ground correlates with itself 13 leaves on in PDF order (2 of 300 shuffles as high); it is one result among 174 lag tests and does not repeat in the strip order. The white touching red correlates at every short lag (2–14), which is smoothness from page families, not a period.

**W2, the moving front.**

| series | order | same-direction step pairs | shuffles as high (of 10,000) | shuffles as low |
|---|---|---|---|---|
| white centroid, left-right | PDF | 10 of 74 | 10,000 | – |
| white centroid, left-right, against a local ground | PDF | 17 of 76 | 9,922 | 168 |
| white centroid, up-down | PDF | 29 of 74 | 1,451 | – |
| white touching red, up-down | strips | **33 of 70** | **26** (36 in a second run with another seed) | – |
| red centroid, up-down | strips | 28 of 70 | 1,078 | – |
| white touching red minus red, up-down | strips | 26 of 70 | 2,627 | – |

- **Left-right:** the white zigzags from leaf to leaf, far more than chance (10 same-direction pairs against about a third of pairs in shuffles). The ground itself does the same: its brighter side alternates from face to face in long runs (PDF 37–48 alternate on every face; across the codex, even PDF pages have the brighter ground on the left 26 times and on the right 13, odd pages on the right 26 and the left 12, the parity flipping between sections), and the white centroid sits on the brighter-ground side on 59 of 76 leaves. Recomputed against a ground taken per tenth of the leaf width, the zigzag weakens to 17 of 76. `white_ground_gradient.csv`.
- **Up-down along the strips:** the white touching red drifts in one direction over runs of five leaves: PDF 6–10 (547, 545, 526, 439, 421 per mille, moving up the leaf), PDF 39–43 (316, 346, 474, 520, 571, moving down), PDF 49, 65–68 (622, 603, 556, 531, 486, up), PDF 18–21, 63 (496, 478, 462, 458, 429, up). The white's offset from the red centroid does not drift (26 of 70, chance).

### His reading
"we can see the white move through it—it is obvious that the white fixtures or white artifacts are illustrative and cross pages. It is like a gust of wind."

### My interpretation (Claude)
- The white does not fill to a fixed size and wrap across the codex. The F46 → F47 → F48 build and drop measured in the color report is local to those pictures.
- The side-to-side swing is the strip's folds: alternate faces tilt toward their valley folds and catch the light on alternate sides. Part of the swing survives a local ground (17 of 76), so a smaller share of the alternation may be the painting itself; full-resolution scans with flat lighting settle that.
- The front that does move is vertical and travels with the red pictures: the white touching red moves up or down the leaf in runs of five leaves along the physical strips, and it moves exactly as the red moves. In his terms, the white rides the red register across the strip like wind across a surface; it does not move on its own track.
- On the flood page the left water column carries white patches on the blue (crop `crops/B_F74_left_water_column_photo.png`), unlike the blue picture grounds of F46–F50, where the white stays inside the figures.

---

## 4. Blue: the dot lane

### Measured
- **Dot counts.** Dark turquoise dots (round, filled components inside the flood-page turquoise hue band) on the flood page's left water column: at facsimile resolution 80, 66, 52, 42, 36, 32 as the minimum dot size goes 10, 14, 18, 22, 26, 30 px; at photo resolution (2534 × 5000) 43 with a size floor of 150 px and 27 with 250 px (the color report's 57 used no roundness test). The size distribution has no gap that would fix a count. `data/blue_dots_photo.json`, `turquoise_dots_per_leaf.csv`.
- Seen at full resolution, the column's dots run in rows along its wavy dark lines and touch each other along the rows, so a pixel count splits and joins them.
- **B1 at facsimile resolution** (for the record, with the unstable counts): 192 clusters of two or more dots; 66 equal a value written in their own register, against 102.9 expected from the value sets of other registers.
- **B2, the F71 strokes** (photo positions moved into the Tests A–I frame): the four strokes run down beside the left column of the two right-hand tables (three just left of it, one between its two columns), beside the numerals 2 and 13 (upper table, R1) and 10 and 1 (lower table, R2). The right columns hold 5, 9 and 18, 15. The four numerals beside the strokes sum to 26 = 2 · 13; the right columns sum to 47.

### My interpretation (Claude)
The blue writes in dots, but the dots are joined into rows, and their count is not an integer the pixels can fix at this resolution. That is a missing input, not a wrong method: a by-eye count, row by row, on the SLUB scans gives the integers B1 needs. The F71 strokes mark a column, not single numerals; whether that column is a place-value stack (the R1 column read top down as 2, 13) is a question for the full row transcription of F69–F73.

---

## 5. Eclipse light: how each pigment reads as the light changes

### Method
- **Pigment spectra.** Each measured class color was given a reflectance spectrum from its pigment family, then fitted exactly to its facsimile color (linear sRGB, least squares in fractions): neutral (calcium carbonate ground, carbon black: a straight line in wavelength), hematite (red earth: a step whose edge position was searched 540–645 nm and lands at 560–605 nm; Madrid Codex red edge inflection 570 nm, Buti et al. 2014; pure hematite at or above 580 nm, Buff et al.), and Maya blue (maximum at 430 nm, absorption band to a peak at 656 nm, Grazia et al. 2020). All fits reproduce the measured color to within 31 thousandths in linear RGB; the hematite fits to within 1. The scan's white balance is taken as daylight (D65).
- **Vision.** CIE 1924 photopic V(λ), CIE 1951 scotopic V'(λ), mixed as m · V + (1 − m) · V' (CIE 191:2010, MES2). The adaptation coefficient m is iterated from the page's own luminance (ground reflectance × illuminance / π, π bracketed by 333/106 and 355/113; log10 taken by exact integer powers to 1/10,000).
- **Lights.** Daylight D65 at 32,000 lux; the crescent at 99% (limb light at μ = 1/2, Neckel & Labs 1994 limb darkening) at 1,000 lux; the last sliver (μ = 1/10) at 10 lux; the totality zenith sky as CIE daylight at 11,100 K (Dandekar 1968's effective temperature at totality) at 5 lux (AAS); the totality horizon glow as a stand-in, D65 × (λ/560)^4; full moon at 0.3 and 0.05 lux; the totally eclipsed Moon as a stand-in, D65 × (λ/560)^8, dimmed by a factor of 20,000 (10.75 magnitudes, Strassmeier et al. 2020). The two stand-ins replace published spectra that exist only as paywalled figures; they carry the published direction (reddened) and nothing more.
- **Reading criterion.** Each page sets its own unit: the luminance gap between its fill black and its line black. A class "reads with the blacks" when it lies within one such gap above the line black, "reads with the ground" within one gap below the ground, and otherwise keeps its own tone. This is the luminance a rod sees; under daylight, hue keeps the colors apart as well.

### Measured: the key classes (luminance in per mille of the ground)

| light | m (per 10,000) | fill black | maroon | line black | red ink | card red F47 | dark turquoise | card blue F47 | light turquoise | light red | bright white |
|---|---|---|---|---|---|---|---|---|---|---|---|
| daylight | 10,000 | 65 | 124 | 158 | 314 | 344 | 208 | 160 | 444 | 516 | 1,165 |
| crescent 99% | 10,000 | 65 | 125 | 158 | 314 | 345 | 208 | 160 | 443 | 517 | 1,165 |
| last sliver | 8,647 | 66 | 124 | 158 | 310 | 340 | 213 | 164 | 452 | 512 | 1,165 |
| totality, zenith sky | 7,782 | 67 | 115 | 160 | 292 | 315 | 230 | 179 | 485 | 487 | 1,165 |
| totality, horizon glow | 7,650 | 65 | 131 | 158 | 319 | 355 | 205 | 158 | 439 | 526 | 1,164 |
| full moon 0.3 lux | 4,047 | 68 | 110 | 161 | 276 | 294 | 247 | 193 | 516 | 465 | 1,166 |
| full moon 0.05 lux | 1,771 | 70 | 104 | 163 | 260 | 274 | 263 | 206 | 545 | 444 | 1,166 |
| total lunar eclipse | 0 | 69 | 101 | 161 | 265 | 274 | 249 | 194 | 519 | 448 | 1,166 |

The same under daylight-colored light with m stepped from 1 to 0 is in `vision_ladder_D65.csv`. At m = 0: red ink 248, dark turquoise 276, light turquoise 569, light red 428, card red 257, card blue 217.

- **Red sinks, blue rises.** Red ink loses 66 per mille of the ground between cone and rod vision; dark turquoise gains 68; light turquoise gains 125.
- **Order changes.** Light turquoise passes light red between m = 7/10 and 6/10 (the totality-to-moonlight range). Dark turquoise passes red ink between m = 1/5 and 1/10.
- **Red numerals and the black lane.** Under daylight-colored light, red ink comes within one black gap of the line black once m falls below 1,168/10,000 (about 0.12): dim moonlight to rod vision.
- **The three blacks part.** Maroon sits between the fill black and the line black under every light. Its place inside that gap moves from 634 per thousand of the way toward the line black (daylight) to 365 (full moon 0.05 lux) and 311 (rod vision): under dim light maroon joins the fill black of the heavy forms and the numeral cores, while the line black of the glyph outlines stays apart.
- **The attribute card (F47).** Its red and blue grounds are 184 per mille apart in daylight and 40 apart in rod vision; the white stays at 1,166.
- **Illuminant color.** The crescent's redder limb light changes the classes by at most 1 per mille at 99% (photopic). The totality zenith sky and the full moon act mostly through m. The reddened horizon glow holds red up (red ink 319, maroon 131).

### Measured: page by page
`eclipse_light_by_page.csv` gives, for every page and eight lights, each class's luminance and how it reads; `data/red_margin_to_black_lane.json` the red ink's margin above the black lane.

Red ink margin above the black lane, per mille of the ground (median, range):

| light | eclipse table PDF 54–61 (8 pages) | F46–F50, PDF 49–53 (5) | all other pages (64) |
|---|---|---|---|
| daylight | +11 (+4 to +11) | +9 (−4 to +26) | +3 (−23 to +37) |
| last sliver | +10 (+3 to +11) | +6 | +2 |
| totality, zenith | **+1 (−5 to +2)** | −7 | −6 (−31 to +17) |
| totality, horizon glow | +15 | +14 | +7 |
| full moon 0.3 lux | −7 | −19 | −13 |
| full moon 0.05 lux | −13 | −26 | −22 |
| rod vision | −20 | −34 | −27 |

- Under the totality sky the eclipse table's red ink sits on the edge of the black lane on all eight pages (−5 to +2), and keeps its own tone on F55, F56, F57 and F58.
- Its red holds above random sets of 8 pages: 593 of 10,000 shuffles as high in daylight, 299 at totality, 85 at the bright full moon, 122 in rod vision (`data/eclipse_table_margin_test.json`).
- F46–F50 lose their red into the black lane sooner than the rest.
- Dark turquoise moves from reading with the blacks (daylight, all 23 pages that carry it) to its own tone at the dim full moon on 18 of 23.
- Light red (the off-key pink) keeps its own tone on 60 of the 61 pages that carry it in daylight and on 58 in rod vision.

### Measured: Maya blue's own light
- Published: on the Madrid Codex blue, a weak broad emission shoulder at 720–740 nm under 532 nm laser light, attributed to indigo with "very low emission quantum yield" (Buti et al. 2014). Indigo in solution emits at 653 nm with quantum yield 23/10,000 (Seixas de Melo et al. 2004). No yield is published for Maya blue itself, and no luminescence or pigment analysis is published for the Dresden Codex.
- The eye at 730 nm: V = 13/25,000 (520 millionths of peak), V' = 1,273/500,000,000 (2.5 millionths). At 655 nm: V = 51/625, V' = 459/1,000,000.
- Modeled emission against the blue's own reflected light (dark turquoise; emission placed at 730 nm and at 655 nm; every absorbed photon below the emission wavelength counted):

| light | 730 nm, yield 23/10,000 (parts per million) | 655 nm, yield 23/10,000 (ppm) | 730 nm, yield 1 (per mille) | 655 nm, yield 1 (per mille) |
|---|---|---|---|---|
| daylight | 19 | 2,638 | 8 | 1,147 |
| totality, zenith | 14 | 2,100 | 6 | 913 |
| full moon 0.3 lux | 7 | 950 | 3 | 413 |
| total lunar eclipse | 0 | 27 | 0 | 11 |

### Measured: the eclipse table's own pictures (17 December, step 1)
Cut from the WDL facsimile with no scaling or color change: `crops/eclipse_pictures/`, boxes in `eclipse_pictures.csv`. The eclipse table (PDF 54–61, F51–F58) carries ten pictures: seven drawn as a band over a frame with one heavy black side, and three figures (seated on F53, hanging from a band on F53, seated with limbs spread on F58). PDF 54 [F51] has none. F58 also has a turquoise panel of glyphs at its foot.

In each of the seven frames (box in `eclipse_sign_halves.csv`, band above and tails below left out), black = Y ≤ 100 and saturation < 64; heavy black = black that survives a 5 × 5 opening, so outlines drop out. The light side is the half with less heavy black; painted white = saturation < 48 and Y ≥ the page ground + 24 (section 3's rule).

| crop | page | heavy black, left / right (px) | share on the heavy side (‰) | light side: median Y / page ground | light-side px at painted-white level |
|---|---|---|---|---|---|
| PDF55_F52_lower_left | F52 | 0 / 2,961 | 1,000 right | 188 / 211 | 0 of 15,170 |
| PDF57_F54_lower_right | F54 | 6,200 / 0 | 1,000 left | 186 / 218 | 0 of 18,957 |
| PDF58_F55_upper_left | F55 | 1,658 / 1,914 | 535 (around the frame) | 186 / 216 | 8 of 13,332 |
| PDF59_F56_upper_left | F56 | 3,726 / 0 | 1,000 left | 217 / 224 | 75 of 18,050 |
| PDF59_F56_lower_left | F56 | 10 / 3,227 | 996 right | 191 / 224 | 0 of 8,625 |
| PDF60_F57_upper_right | F57 | 60 / 9,050 | 993 right | 192 / 211 | 39 of 17,290 |
| PDF60_F57_lower_mid | F57 | 119 / 2,948 | 961 right | 204 / 211 | 0 of 7,420 |

- Six frames put 961‰ or more of their heavy black on one side: right on F52, F56 lower, F57 upper and F57 lower; left on F54 and F56 upper. F55's black runs around the frame (535‰ right). E3 holds.
- Every light side sits at or below its page ground (median Y 186–217 against ground 211–224), and at most 75 of its pixels (5‰) reach the painted-white level. The light side is bare page, not white paint. E4 holds.
- Scholars call this picture the eclipse sign (a sky band over a dark and a light panel) [epigraphic]; that label is kept in its own column of `eclipse_sign_halves.csv` and steers nothing here.
- Under the eight lights of this section, black fill stays at 65–70‰ and the bare page at 1,000‰ (both are neutral paints), so the black and light sides keep the same contrast in every light, while the red ink around them falls from 314‰ in daylight to 260‰ at 0.05-lux full-moon light (248‰ in pure night vision).

### His reading
The codex was meant to be used, at least in one application, "during the changing light of solar or lunar eclipses", "amplified by their knowledge of color indices", with Maya blue's "distinct, phosphorus-type blue"; "it does glow especially during eclipse lighting"; the black variations matter under eclipse light. The paint is flat; light color and level are the variables.

### My interpretation (Claude)
- **The glow is real as a change in lightness, and it comes from the eye.** As the light falls from totality toward moonlight, the eye hands over from cones to rods, whose peak (507 nm) sits on Maya blue's reflectance; red's reflectance sits where rods barely respond. So the blue lightens against everything else while the reds darken. That is the phenomenon under his "glow": the blue gains about a third against the ground and passes the reds in lightness. It does not come from the pigment's own emission: Maya blue's emission sits at 720–740 nm, where both cone and rod response are near zero, and adds at most 19 parts per million at the measured band.
- **The two number lanes stay two, as shades instead of hues.** In dim light the red numerals become a lighter black, one step above the glyph-outline black; the black numerals stay at the darkest level. A reader in moonlight still has two lanes, read by lightness.
- **The blacks regroup.** Maroon fields slide down to the heavy-form black, while the glyph outlines keep their own lighter black. Three blacks become two tiers: the filled forms and fields, and the line work.
- **The eclipse table holds its red longest.** Its red ink is the one ink that stays on the edge of the black lane under the totality sky, on every one of its eight pages, and it keeps more separation than other pages as the light drops. The card's red and blue registers, by contrast, converge in dim light while its white holds.

---

## 6. Pigment findings (published sources)
- **Dresden Codex:** no instrumental pigment analysis is published (Buti et al. 2014 note that only the Grolier Codex had then been analysed non-invasively). The Hamburg manuscript-cultures page (CSMC) describes the Dresden black as soot and the red as hematite, on a calcium carbonate (or gypsum) coating. Leaves about 91 × 205 mm; 39 leaves, 78 pages, 356 cm in two pieces (182.5 and 174.3 cm).
- **Maya blue in the codices:** indigo held in palygorskite clay. Reflectance maximum 430 nm (460 to 420 nm as the indigo share rises), absorption 500–730 nm with its peak at 656–657 nm dilute and about 635 nm concentrated; in the codices 664 nm (Grazia et al. 2020, npj Heritage Science, doi 10.1186/s40494-019-0345-z). Grazia et al. place palygorskite Maya blue in the Madrid Codex blue areas; the Dresden is not in their set.
- **Luminescence:** laser-induced photoluminescence identifies Maya blue (IAEA abstract; numbers not given); on the Madrid Codex blue, a weak shoulder at 720–740 nm under 532 nm excitation (Buti et al. 2014).
- **Reds and blacks:** Madrid Codex red = red earth (hematite), red edge inflection 570 nm, slope 650 nm, minimum 860 nm; black = vegetal carbon (no bone-black band) (Buti et al. 2014).
- Full citations, URLs and the verbatim excerpts are in `sources/SOURCES.md`.

---

## 7. Verdicts against the predictions

| prediction | verdict | baseline |
|---|---|---|
| R1 red closes best at 13 | holds | 93 of 152; shuffle max 27 in 10,000; next excess 26.6 |
| R2 roles do not swap | holds | 18 of 158 at 13; 1,053 of 10,000 shuffles as high |
| K1 two black lanes | does not hold; one step lane with two levels inside each mark | within-page gap 0 (dots only), 2,584 of 5,000 |
| W1 fill and wrap codex-wide | does not hold | 2 drops; 9,786 of 10,000 shuffles have as many |
| W2 moving front | holds vertically for the white touching red along the strips, carried by the red | 33 of 70; 26 of 10,000; offset from red 2,627 of 10,000 |
| B1 dot counts equal register values | not tested: counts are not stable integers at this resolution | – |
| B2 F71 strokes mark numerals | they run beside one table column each (2, 13 / 10, 1); too few to score | – |
| E1 red sinks into the black lane, turquoise stays apart | holds (red enters the black lane below m = 1,168/10,000; dark turquoise rises 208 → 276) | – |
| E2 eclipse table and F46–F50 change differently | holds: eclipse-table red holds longest; F46–F50 red merges soonest | 299 of 10,000 at totality; 85 at full moon |
| E3 each eclipse-sign frame has one heavy black side | holds: 6 of 6 at 961‰ or more on one side; F55 around the frame (535‰) | – |
| E4 the light side is bare page | holds: median Y at or below the page ground on all 7; painted-white pixels 0–75 (≤ 5‰) | – |

---

## 8. Open, as gates
1. **Blue dot integers.** Current: counts move with the size floor (27–80). Test: by-eye count, row by row, of every turquoise dot run on the SLUB full-resolution scans (needs digital.slub-dresden.de). Pass: each run's count matches a value or a modulus in its register more often than other registers' values do.
2. **Pigment spectra of the Dresden itself.** Current: family shapes from the Madrid Codex and reference studies, fitted to the facsimile. Test: fibre-optic reflectance spectra on the Dresden (none published). Pass: the red edge and the blue's absorption peak fall within 10 nm of the fitted 560–605 nm and 656 nm.
3. **Eclipse spectra.** Current: totality horizon glow and eclipsed Moon are stand-ins. Test: replace them with the tabulated spectra of Shaw 1975 and Shaw et al. 2026 (totality) and Pallé et al. 2009 (eclipsed Moon). Pass: the page map's red margins move by less than one black gap.
4. **The lag-13 white lead.** Test: the same autocorrelation on the full-resolution scans with flat lighting. Pass: lag 13 stays in the top 1% of shuffles in PDF order and appears in the strip order.
5. **The F71/F72 table columns.** Test: full transcription of the F69–F73 tables into the register ledger, then read the stroke-marked column as a place-value stack.

## Files
- `red_lane_moduli.csv`, `black_groups_levels.csv`, `white_per_leaf.csv`, `white_ground_gradient.csv`, `turquoise_dots_per_leaf.csv`, `turquoise_dot_clusters.csv`, `eclipse_light_by_class.csv`, `vision_ladder_D65.csv`, `eclipse_light_by_page.csv`, `eclipse_pictures.csv` (crop boxes of the eclipse table's ten pictures and its turquoise panel), `eclipse_sign_halves.csv` (step 1 measurements)
- `data/` (JSON results), `scripts/` (all code; integers and fractions only), `checks/checks.py` with `checks/checks.out.txt` (20 PASS), `sources/` (every published number with its URL), `crops/`.

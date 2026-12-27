# Color registers and the flood page as a color key

Test report, 16 December 2026. Every measurement below was computed with integer arithmetic only (no float variables). Scripts are in `scripts/`, data in `data/`, the per-page table in `per_page_color_registers.csv`, pictures in `crops/`.

Each section keeps three things apart: **Measured** (what the pixels give), **His reading** (his own words or his stated hypotheses), and **My interpretation** (mine, Claude's, labeled as such).

---

## 0. Sources, page key and method

**Images used.**
- The WDL facsimile in his repo (`docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf`): the 78 embedded page images were extracted without resampling, 684 × 1350 px each. All codex-wide numbers come from these.
- His six photos (2534 × 5000 px) for the high-resolution checks. Each was matched to a facsimile page by integer sum of absolute pixel differences; each match was about ten times closer than the next candidate:

| photo | PDF page | Förstemann page |
|---|---|---|
| IMG_2187 (the flood page) | 78 | F74 |
| IMG_2189 | 76 | F72 |
| IMG_2190 | 75 | F71 |
| IMG_2199 | 66 | F62 |
| IMG_2200 | 65 | F61 |
| IMG_2201 | 64 | unnumbered pale leaf |

- The photos are the same photography as the WDL images at a higher resolution: on the flood page, photo minus WDL averages −1 per channel with a mean absolute difference of 6, and every color class share agrees within 7 per mille. So the codex-wide numbers (WDL) and the high-resolution numbers (photos) are on one footing.

**Page key** (same as the collection review): PDF 1–28 = F1–F28; PDF 29, 30, 31 and 64 are the four leaves with no Förstemann number; PDF 32–63 = F29–F60; PDF 65–78 = F61–F74.

**Integer channels.** Luminance Y = (299R + 587G + 114B) // 1000. Saturation S = (max − min) · 255 // max. Hue is an integer 0–359. "Per mille" (pm) means parts per thousand of the leaf.

**Leaf and edge band.** Each leaf was cut out between the shadow valleys that separate it from its neighbors and from the frame. The **edge band** is every leaf pixel within 6% of the leaf width of the leaf outline (chessboard distance). It covers 15–18% of the leaf area on every page, so any class with more than about 17% of its pixels in the band is concentrated at the edges, and any class with less sits mostly in the interior.

**Register and place.** Places are given as fractions of the leaf (per mille of width and height, or fifths/tenths). Register counts belong to the Tests A–I task; this report gives vertical place instead.

---

## C1. The flood page palette (PDF 78, F74)

### Measured

**Density peaks.** In an integer opponent color space (L = Y, A = R − G, B = (R + G)//2 − B; 6-unit bins; integer 3 × 3 × 3 box smoothing), the flood-page leaf (9,594,180 photo pixels) has **5 density peaks**: maroon (rgb about 106 61 62), white/cream (213 198 184), light turquoise (117 150 154), dark turquoise (77 98 108) and a neutral black (58 55 59).

**Hue by luminance**, among saturated pixels, adds a sixth chromatic class: orange (hue 15–19, Y 112–127). **Neutral luminance peaks** (S < 64) sit at Y 52, 84, 144 and 196.

**The flood key.** These classes, measured on the photo:

| class | mean RGB | share of leaf (pm) | where it sits | what form it takes |
|---|---|---|---|---|
| maroon | 106 64 64 | 293 | the ground of the painted field below the top glyph band | large fills (71% of its WDL pixels lie in shapes at least 5 px thick) |
| orange | 148 113 97 (saturated core 148 102 81) | 36 | stripes in the sky band, the collar and garment of the upper figure; 60% of it in the two central fifths of the width | stripes and fills |
| turquoise light | 112 149 158 | 24 | the water columns and the sky band; 62% in the left fifth of the width | fills |
| turquoise dark | 76 105 116 | 43 | the dots inside the water columns and the column borders; 47% in the left fifth | dots and borders |
| black, fill level | 55 54 57 | 19 | 72% in the bottom fifth of the height (the black seated figure); 48% and 41% in the third and fourth fifths of the width | 53% in shapes at least 16 px thick |
| black, line level | 88 84 84 | 63 | evenly over the whole page (17–23% in each fifth of the width); every glyph stroke in the text band and every outline in the field, including the dark line that borders the water columns | 39% thin lines, 51% strokes 6–15 px wide |
| gray mid | 137 135 128 | 231 | the fibrous band above the glyph row at the top of the leaf, and transitions between colors | patches |
| white / pale | 207 197 184 | 286 | the ground of the top glyph band (36% of it in the top fifth), the white figures and objects | fills |

No saturated yellow class exists on this page: only 4,913 photo pixels (under 1 per mille) are yellow at S ≥ 64; the yellowish tones are a low-saturation tan.

**Two blacks.** Measured at stroke centers (the medial pixels, interior only, so the ink is not mixed with the ground):

| mark width | text band (top 2/10) | painted field (lower 8/10) |
|---|---|---|
| strokes 6–9 px | Y median 83 | Y median 82 |
| strokes 10–15 px | 79 | 79 |
| fills 16 px and wider | 79 (few) | 60 (10th percentile 47) |

In the painted field, the stroke-center luminance histogram has two peaks, one at Y 52–67 and one at Y 80–87. The glyph strokes in the text band and the outlines in the field share the same line black.

**Count for the "5" question.** The pixels give 5 density peaks. They come to 5 color families (maroon-red, orange, turquoise, black, white) and 7 tones when turquoise and black are each split into their two levels. The count is not forced to any number; these are the three counts the measurement supports, with what each one includes.

**Where the turquoise sits.** The turquoise is not at the center of the page. It holds the left water column, the sky band across the top, and the two upper right columns (centroid at 251/1000 of the width for the light tone, 338/1000 for the dark). The two central fifths carry the orange-garmented upper figure and the black seated figure.

Crops: `crops/C1_flood_palette_swatches.png` (each class: its mean color and an interior example), `crops/C1_flood_class_map.png` (the page beside its class map), `crops/C1_black_fill_level_godL.png`, `crops/C1_black_line_level_text_band.png`.

### His reading
The flood page is a sampling page, a color key for applying the kit's colors to the other pages, including "variations of blackness of darkness" and "the thick black bordering around a number of cliff type items."

### My interpretation
The flood page does hold a compact, separable palette, and it carries the two blacks as two distinct peaks: a fill black and a line black. Section C2 shows how far the rest of the codex stays inside this palette.

---

## C2. Where each flood-page class recurs, and what it marks

### Measured

**Key tolerance.** Each flood class was given the radius that holds 90% of its own flood-page pixels (RGB units: maroon 32, orange 63, turquoise light 31, turquoise dark 32, fill black 20, line black 26, gray 50, white 60). On every page, each pixel was assigned to the nearest flood class inside that radius, or left off-key.

**How much of each page the flood key covers.** Pigment means saturated or dark pixels (S ≥ 64 or Y < 100).

- Numbered pages: 66–94% of each page's pigment falls inside the flood key (median 79%; lowest F29 and F30 at 66%, highest F74 at 94%).
- Unnumbered leaves: PDF 29, 30, 31 at 29%, 39%, 54%; PDF 64 at 88%. Their pigment is tiny (14–24 pm).
- **What stays outside the key** is mostly a light red / pink: on the 61 numbered pages where it reaches 3 pm or more, its mean RGB runs from 129 90 81 to 193 150 135 (most pages near 180 140 125). It is present at 1–15 pm on 70 of the 74 numbered pages (absent on F1, F2, F3, F28). The flood page has 5 pm of a darker off-key red (129 90 81) and none of the light pink.

**Each class across the codex** (all 78 pages; full numbers in the CSV):

| class | pages with at least 5 pm | strongest pages (pm) | form elsewhere |
|---|---|---|---|
| maroon | 70 | F74 268, F60 110, F49 70, F50 56, F51 55, F52 51 | a filled ground only on F74 (71% thick) and F60 (PDF 63, 41% thick); on other pages it is rules and frames |
| orange | 77 | F47 102, F48 93, F50 92, F49 91, F60 90, F52 84 | line-shaped (62–90% thin lines). At facsimile resolution the red numerals and red strokes of the other pages fall inside the flood orange class (mean RGB 131–141, 96–105, 89–93). On the flood page orange fills stripes; elsewhere it writes lines |
| turquoise light | 10 | F74 49, F69 11, F34 9, F60 9, F9 8, F11 8 | fills and strokes |
| turquoise dark | 15 | F74 53, F69 40, F6 39, F48 34, F47 28, F49 22 | fills, dots and strokes |
| black, fill level | 65 | F70 51, F45 37, F69 32, F44 31, F43 29, F27 27 | large fills only on a few pages (share in thick shapes: F74 31%, F54 26%, F70 14%, F62 14%, F56 13%); elsewhere it is the center of bars and heavy strokes |
| black, line level | 76 | F56 70, F58 67, F73 67, F57 66, F51 64, F70 63 | thin lines on every page (64–97% line-shaped) |

**Does the same black level always mark the same kind of form?** At photo resolution, stroke-center luminance by mark width:

| page | strokes 6–9 px | strokes 10–15 px | marks 16 px and wider |
|---|---|---|---|
| PDF 78, F74 | 82 | 79 | 61 |
| PDF 75, F71 | 77 | 68 | 61 |
| PDF 76, F72 | 81 | 74 | 70 |
| PDF 66, F62 | 77 | 69 | 62 |
| PDF 65, F61 | 75 | 68 | 62 |

On every page the black darkens as the mark widens. The line level marks lines on every page; the fill level marks the broadest marks on every page. The flood page is where the broad marks are large enough to form their own peak.

**Thick black forms** (black strokes at least 5 facsimile px wide, inside forms that span at least 10% of the leaf width or height): PDF 60 (F57) 14 pm, PDF 74 (F70) 10, PDF 57 (F54) 9, PDF 78 (F74) 8, PDF 11 (F11) 6, PDF 54 (F51) 5. On F57 it is a heavy black-filled hanging form inside a framed picture. Crops with red boxes: `crops/C2_thick_black_forms_PDF*.png`.

Crops per class (six strongest pages each, densest window): `crops/C2_recurrence_*.png`.

### His reading
The flood page shows how the kit's colors are applied across the other pages, including distinct shades of black around stepped or cliff-like forms.

### My interpretation
The flood key covers most of every page's pigment, and its line black is on every page. The one color the rest of the codex uses widely that the flood page does not sample is the light red / pink. The thick-black-form crops are the candidates for his cliff-type items; he can say which of them he means, and I can then measure those forms alone.

---

## C3. Pale zones, mapped by place, shape and direction

### Measured

**Two kinds of pale pixel behave in opposite ways.**
- **Gray mid** (neutral, Y 100–163: the class that holds exposed fiber): on numbered pages 17–44% of it lies in the edge band, up to 2.7 times the band's area share. On PDF 29–31 it is 41–63%, on PDF 64 44%.
- **White / pale** (neutral, Y ≥ 164): on numbered pages only 8–15% of it lies in the edge band, below the band's area share. The white sits in the interior.

**Bright-white zones.** Defined per page as low-saturation pixels at least 24 luminance units above that page's own ground level, grouped where they fill at least half of a 15 × 15 window.
- 775 zones over 78 pages. 87% of their area (714,785 of 821,130 facsimile px) lies in zones that are mostly interior.
- Area by shape: horizontal 313,551 px; compact 282,171; vertical 189,803; oblique 35,605.
- Texture inside the zones: horizontal streaks 121,204 px; vertical streaks 17,649 px; no dominant streak on the rest.
- Direction of density inside each zone (top third vs bottom third): denser toward the top 205,866 px; denser toward the bottom 174,472; even 440,792.
- Pages with the most bright-white zone area (pm): F24 170, F34 128, F36 125, F37 104, F3 67, F28 67, F62 51, F1 45, F49 45, F8 44, F2 43, F74 31.
- These zones concentrate on the eight pages listed as hit hardest by the 1945 flooding (F2, F4, F24, F28, F34, F38, F71, F72; the list in his notes and in Zimmerman as Wikipedia cites it). Those pages average 56 pm of bright-white zone area against 11 pm on the other 66 numbered pages, and the listed page is higher in 408 of 528 page pairs. F4 reads 0 because its whole ground is bright (ground peak at Y 234), so the method cannot separate a zone there.
- F36 and F37 are high (125, 104 pm) and are not on that list.

**Faint marks** (gray, Y 110–165, not on dark ink) relative to dark ink, per page: the median page has 298 faint pixels per 100 dark-ink pixels. The eight listed pages: F71 205, F72 436, F2 568, F4 458, F24 535, F28 404, F34 1,118, F38 564.

**PDF 64 (his IMG_2201), read bottom to top and center to sides** (interior only):

| tenth of height, top → bottom | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| mean luminance | 166 | 180 | 188 | 187 | 189 | 186 | 186 | 185 | 193 | 197 |
| bright-white density (pm) | 13 | 45 | 86 | 73 | 72 | 71 | 40 | 54 | 93 | 167 |
| red residue R − (G+B)//2 | 17 | 19 | 21 | 20 | 19 | 20 | 21 | 20 | 22 | 22 |
| dark particles (per 10,000) | 132 | 0 | 1 | 1 | 2 | 12 | 1 | 9 | 0 | 7 |

Across the width the luminance is flat (183–189 by fifths). The white is densest at the bottom and thins going up, with a plateau through the central rows; the dark particles sit at the top edge.

**Ghost marks on F61, F62, F71, F72** (photo resolution). The faint marks show only a mild, broad preference for an offset from the ink (best on F71 about 68 px right and 20 px up, scoring 1,489 per mille of the median offset; F72 about 60 px right and 40 px up, 1,242). Against the left-right mirror of the facing page's ink, the mirrored and unmirrored scores match (1,416 vs 1,355; 1,433 vs 1,351; 1,503 vs 1,459; 1,363 vs 1,464). At this scale there is no sign that the faint layer is a mirrored contact copy from the facing page.

Crops: `crops/C3_bright_zones_PDF*.png` (each page as photographed beside its zone outlines), `crops/C3_PDF64_red_residue_stretch_0to40.png` (red residue, fixed stretch 0–40 → 0–255).

### His reading
True surface loss sits only at the edges. The pale or smudged areas through page centers and on certain objects are intended: a white stream or smoke effect, read from bottom to top, tied to the ethereal imagery. Smudging from top and bottom on certain pages is part of it. The white effect is applied at several levels, as are maroon and the other colors.

### My interpretation
Two parts of his reading show directly in the measurement: the gray, fiber-like exposure concentrates at the edges, and the white lies in the interior as mostly horizontal bands and patches. What color alone cannot settle is when each interior white zone formed. The zones concentrate on the pages listed for the 1945 flooding, which fits either an original white layer that is strongest on those pages, or a top film that lifted to the white stucco in 1945. The copies made before 1945 decide this (C4).

---

## C4. Comparison with the copies made before 1945

### Status
Not run. This session's network settings refuse both hosts that serve the copies: www.famsi.org (Aglio's 1831 Kingsborough copy, `kings.pdf`, and the Förstemann–Schele color copy) and digital.slub-dresden.de (the full-resolution SLUB photographs). Nothing was fetched from either.

### His question (16 December)
Were the pre-damage copies made like for like, and were the places where the numbers fade into each other (the transitional state) already there when the codex was first copied?

### The test, ready to run
One row per place where numerals or registers fade into each other, the eight 1945 pages first (F71 and F72 first of those), with three columns: Aglio 1831, Förstemann 1880/1892, and the facsimile. Each cell: present or not, same place and shape or not, with a side-by-side crop. Present in Förstemann at the same place and shape means it was there before 1945; present in Aglio too means it was there by 1826; present only now means it formed after 1880. Pale interior areas are recorded by place and shape, never as damage. Förstemann's line work comes from photographs and its color from printing plates, so the line work carries more weight than soft color gradients.

The facsimile column, measured now:

| page | faint marks per 100 ink px | faint marks by fifth of height, top → bottom (pm) | largest bright-white zones (pm, place in per mille of width and height, shape) | Aglio 1831 | Förstemann 1880/1892 |
|---|---|---|---|---|---|
| F71 (PDF 75) | 205 | 151 / 146 / 80 / 185 / 136 | 3 at x507 y423 horizontal; 2 at x811 y801 oblique | waiting | waiting |
| F72 (PDF 76) | 436 | 241 / 180 / 162 / 239 / 189 | 2 at x68 y518 horizontal; 1 at x931 y497 vertical | waiting | waiting |
| F2 (PDF 2) | 568 | 138 / 158 / 191 / 212 / 255 | 5 at x392 y82 horizontal; 3 at x171 y67 | waiting | waiting |
| F4 (PDF 4) | 458 | 83 / 92 / 126 / 146 / 487 | ground reads bright overall | waiting | waiting |
| F24 (PDF 24) | 535 | 181 / 120 / 86 / 110 / 145 | 48 at x436 y484 horizontal; 47 at x666 y260 vertical; 46 at x409 y687 | waiting | waiting |
| F28 (PDF 28) | 404 | 259 / 206 / 157 / 198 / 204 | 19 at x78 y664 vertical; 7 at x782 y256 horizontal | waiting | waiting |
| F34 (PDF 37) | 1,118 | 124 / 167 / 206 / 261 / 402 | 63 at x644 y148 horizontal; 17 at x778 y427 horizontal | waiting | waiting |
| F38 (PDF 41) | 564 | 336 / 197 / 144 / 186 / 265 | 2 at x757 y465; 1 at x735 y566 vertical | waiting | waiting |
| F25 (PDF 25), chain-holder page | 296 | 264 / 160 / 151 / 164 / 316 | 3 at x934 y388 compact; 1 at x141 y65 horizontal | waiting | waiting |
| F26 (PDF 26), chain-holder page | 190 | 139 / 116 / 103 / 192 / 264 | none of 1 pm or more | waiting | waiting |
| F27 (PDF 27), chain-holder page | 184 | 110 / 103 / 77 / 160 / 326 | none of 1 pm or more | waiting | waiting |
| F46 (PDF 49) | 559 | 284 / 99 / 108 / 139 / 153 | none above its ground (its ground reads bright, Y 222) | waiting | waiting |
| F47 (PDF 50), attribute card | 454 | 128 / 149 / 182 / 160 / 188 | 6 at x158 y162 vertical; 1 at x959 y100 vertical | waiting | waiting |
| F48 (PDF 51) | 405 | 181 / 142 / 196 / 193 / 219 | 3 at x102 y83 horizontal; 3 at x400 y142 horizontal | waiting | waiting |
| F49 (PDF 52) | 366 | 125 / 208 / 179 / 162 / 308 | 7 at x838 y40 horizontal; 6 at x64 y179 vertical | waiting | waiting |
| F50 (PDF 53) | 316 | 142 / 163 / 215 / 186 / 231 | 10 at x271 y176 compact; 2 at x245 y45 horizontal | waiting | waiting |

F28, the fourth chain-holder page, is already in the table as a 1945 page. The white on the framed pictures of F46–F50 has its own old-copy table in section C7.

The same columns for every page are in `data/faint_per_page.csv`.

**What would run it:** allowing www.famsi.org for this session, or sending the two PDFs (or the pages for the eight listed leaves) to this channel.

---

## C5. The turquoise streams

### Measured
- **F71 (PDF 75, IMG_2190):** four thin vertical turquoise stroke-lines, each 40–57 pm of the leaf height, 10–23 px wide (4–10 pm of the leaf width), broken into 2–4 segments, running through the numeral rows. Mean RGB from 83 99 105 to 103 134 138.
- **F72 (PDF 76, IMG_2189):** the same color in the marked area (mean 83 105 110 at S ≥ 48), but the marks are fainter and more broken than the stream detector's settings; no stream was measured there.
- **F74 (PDF 78):** two water columns at least 15% of the leaf height: 100 and 145 px wide (48 and 69 pm of the leaf width), light turquoise fill (112–115, 149–150, 158–160) with dark turquoise dots (74–76, 101–106, 113–118); the long left column carries 57 dots. Shorter streams hang from the sky band.
- **Color:** three of the four F71 strokes fall inside the flood page's dark turquoise class (RGB distance 13, 14 and 28 from its center; tolerance 32). The fourth, the widest (103 134 138), falls inside the flood light turquoise class (distance 26; tolerance 31). The F72 marked area sits 9 units from the dark turquoise center.
- **Form:** different. The flood page has wide filled columns with rows of dots; F71 has thin dashed vertical lines without the light fill.
- **Pages with vertical turquoise marks** (facsimile detector, candidates): PDF 4, 5, 6, 9, 11, 36, 37, 38, 39, 40, 42, 44, 50, 51, 52, 69, 70, 71, 72, 77, 78.

Crop: `crops/C5_turquoise_streams_PDF75_vs_PDF78.png`. Data: `data/streams_photo.json`, `data/streams.json`.

### My interpretation
The streams on F71 and F72 are written mostly in the flood page's dark turquoise, its dot color; only the widest F71 stroke reaches the light fill color.

---

## C6. How many pigment classes the whole codex supports

### Measured
Peaks were found page by page (neutral luminance peaks, and hue-by-luminance peaks among saturated pixels), then counted across pages:

| class | pages where it forms its own peak |
|---|---|
| white ground (Y 174–226) | all 78 |
| red ink (red-family hue, Y below 128; the flood maroon at its dark end) | 72 |
| light red / pink (red-family hue, Y 128–167) | 22 |
| turquoise (hue 182–202; a dark blue peak at Y 60 on F69) | 16 |
| black, fill level (Y 54–66) | 11 (PDF 7, 11, 35, 46, 47, 48, 67, 68, 69, 74, 78) |
| second dark level (Y 74–114) | 9 (PDF 48, 54, 55, 57, 59, 61, 62, 67, 77) |
| bright white above the ground (Y 234–242) | 3 (PDF 3, 4, 24) |
| ochre (hue 30–69) | 2 (PDF 1, 24) |

Pooled over the whole codex, the mass of the white ground and red ink swamps the small classes, which is why the count has to be made page by page. The red family is one ridge that runs from the flood maroon (hue about 0, Y about 75) through the red ink (hue 5–15, Y 85–100) to the light red (hue 15–25, Y 130–165); within one page it splits into at most two peaks.

So the pixels support these classes across the codex: white ground, bright white, red ink (maroon at its dark end), light red, turquoise (light and dark), black at a fill level, black at a line level, and the gray substrate, with ochre as a minor class on two pages.

His atlas loop of 5 December used seven classes (void, ink, stucco, blue, maroon, ochre, terracotta). This measurement splits ink into two black levels and adds light red and bright white.

### His reading
A white effect, maroon, and "the other four primary colors."

### My interpretation
Read against the classes above, white and maroon are both present as their own classes. He can name which four of the rest (red ink, light red, turquoise, the two blacks, ochre) he means, and I will rerun the recurrence for those six alone.

---

## C7. The attribute card (F47) and the white along F46–F50

Asked 16 December, from his six screenshots: identify the pages, measure the card's three register colors against the flood key, and trace the white on the red-framed top picture back along the pages before it.

### Pages
| screenshot | page | what it shows |
|---|---|---|
| IMG_1971 | PDF 50 = F47 | the attribute card: three framed pictures, red ground on top, white in the middle, blue at the bottom |
| IMG_1953 (landscape) | PDF 25, 26, 27 = F25, F26, F27 side by side | three chain-holder figures; difference scores 39, 40 and 47 against 49–52 for the next pages. The red-and-blue strip at its left edge matches, by color alone, only the flood page's edge (F74) among the pages tested |
| IMG_1957, IMG_1956, IMG_1955, IMG_1954 | F25, F26, F27, F28 | one chain-holder figure per page, four in all. F28 is one of the eight 1945 pages |

### Measured: the card's three colors against the flood key
Each picture's ground color is the mean of its red-family pixels (S ≥ 64, hue 340–29, Y < 190), its blue-green pixels (S ≥ 40, hue 160–239) or its white pixels (S < 48, Y ≥ 200), compared with the flood-page classes of section C1 (integer Euclidean distance against the class's 90% radius).

| picture | ground | mean RGB | nearest flood class | distance / radius |
|---|---|---|---|---|
| **F47 top** | red | 162 111 98 | orange | 23 / 63 |
| **F47 middle** | white | 223 207 192 | pale white | 16 / 60 |
| **F47 bottom** | blue | 65 91 105 | dark turquoise | 20 / 32 |
| F46 top | white | 225 217 206 | pale white | 30 / 60 |
| F46 middle | red | 159 113 97 | orange | 22 / 63 |
| F46 bottom | red | 153 113 96 | orange | 19 / 63 |
| F48 top | blue | 75 100 116 | dark turquoise | 4 / 32 |
| F48 middle | white | 223 205 192 | pale white | 16 / 60 |
| F48 bottom | red | 136 93 85 | orange | 15 / 63 |
| F49 top | white | 226 213 199 | pale white | 25 / 60 |
| F49 middle | red | 121 76 71 | maroon | 19 / 32 |
| F49 bottom | blue | 71 94 106 | dark turquoise | 15 / 32 |
| F50 top | blue | 87 116 124 | dark turquoise | 18 / 32 |
| F50 middle | white | 221 203 189 | pale white | 12 / 60 |
| F50 bottom | white | 220 205 193 | pale white | 13 / 60 |

All fifteen grounds fall inside a flood-page class. The card's red is the flood **orange**, its white the flood **pale white**, its blue the flood **dark turquoise**. Of the five red grounds, four are flood orange and one (F49 middle) is flood maroon. No ground is the flood light turquoise.

### Measured: which ground sits where
| position | F46 | F47 | F48 | F49 | F50 |
|---|---|---|---|---|---|
| top | white | **red** | blue | white | blue |
| middle | red | **white** | white | red | white |
| bottom | red | **blue** | red | blue | white |

F47, F48 and F49 each carry one red, one white and one blue picture, each in a different order (red-white-blue, blue-white-red, white-red-blue). F46 carries two red and no blue; F50 two white and no red. Across the fifteen pictures: 5 red, 6 white, 4 blue. (Ground read by eye on each picture and checked against the family counts in `data/panels_families.json`; F50's top picture reads 190 pm blue-green against 231 pm red because of its red frame and figure, and its ground is blue.)

### Measured: the white on the red pictures, in page order
White = S < 48 and Y ≥ 200. "Against page white" divides the picture's white by the white on the same page outside the three pictures and outside the 6% edge band (F46 522 pm, F47 320, F48 365, F49 286, F50 321), so a page that is whiter as a whole does not count as more white on its pictures.

| step | picture | white (pm) | against page white (‰) | white touching red (pm) | white by third, top / middle / bottom | left / middle / right | center of the white (x, y per mille) | main shape | pieces, largest (px) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | F46 middle | 212 | 406 | 37 | 228 / 287 / 124 | 111 / 188 / 339 | 625, 447 | horizontal bands, 57% | 108, 1,565 |
| 2 | F46 bottom | 195 | 373 | 36 | 98 / 237 / 250 | 206 / 133 / 246 | 519, 599 | compact, 50% | 93, 876 |
| 3 | **F47 top** | 178 | **556** | **39** | 201 / 154 / 183 | 153 / 222 / 162 | **503, 496** | compact flecks, 47%; horizontal 24%; oblique 21% | **146**, 986 |
| 4 | F48 bottom | 24 | 65 | 9 | 38 / 22 / 12 | 10 / 29 / 33 | 618, 345 | compact, 85% | 11, 241 |
| 5 | F49 middle | 19 | 66 | 11 | 17 / 23 / 17 | 6 / 19 / 32 | 657, 482 | compact 46%, horizontal 44% | 18, 72 |

The top picture of each page (the card's position), in the same terms: F46 485 pm (929‰ of page white), F47 178 (556‰), F48 136 (372‰), F49 156 (545‰), F50 58 (180‰).

Crops, one per step, with the white painted magenta underneath: `crops/C7_white_trace_red_pictures_F46_to_F49.png` and `crops/C7_white_trace_top_pictures_F46_to_F50.png`. All five pages side by side with the fifteen pictures: `crops/C7_F46_F50_pictures_by_register.png`.

**Red grounds carry white across them; blue grounds do not.** White touching a red ground: 37, 36 and 39 pm on F46 and the card, 9 and 11 on F48 and F49. White touching a blue ground: 4, 6, 1 and 4 pm on the four blue pictures (F47 bottom, F48 top, F49 bottom, F50 top); on those the white stays inside the figures. On the card's top picture 39 of its 178 pm of white touch the red ground and the rest lies inside the figure.

**Tone of the white.** The white inside the F47 top picture has the same color as the page's own white outside the pictures: mean RGB 223 214 200 against 226 213 198, median Y 213 against 214, and 255‰ against 264‰ of it brighter than the page's ground mode by 24 or more. On all fifteen pictures the white's median Y is within 10 of the page's white outside the pictures, and within 4 on every top picture.

**Top half and bottom half of the page.** Outside the pictures, the page's white is heavier in the top half on F47–F50 (417 / 204, 435 / 272, 416 / 131, 409 / 218 pm, top / bottom) and about even on F46 (492 / 557).

### His reading
His words (16 December): the card has "three registers being blue red and white"; on the top picture framed by red "you'll notice that there are white streaks. These are an effect that are applied. If we track this item back… the smoke actually builds on it it ends up culminating into this"; earlier pictures are where "the icon is constructed as it's composite". The second screenshot shows four "lifts", each with a figure holding a chain.

### My interpretation (Claude)
- **Area builds toward the card, then stops.** Measured against each page's own white, the white on the red pictures rises from F46 (406, 373‰) to the card's top picture (556‰), its highest value among the five, and falls about eightfold on the next two red pictures (65, 66‰). In raw area F46 carries slightly more (212 and 195 pm against 178), because F46 is the whitest page of the five as a whole.
- **Place moves to the center.** On F46 the white sits to the right of the middle picture and low in the bottom picture; on the card it spreads evenly and its center falls on the picture's center (503, 496).
- **Shape does not join into longer streaks.** On F46 the middle picture's white is mostly horizontal bands; on the card it is broken into more, smaller flecks (146 pieces, largest 986 px). So area and place build in page order toward the card; streak length does not.
- **White crosses red, not blue.** The red grounds of F46 and the card carry white across them; no blue ground does. That separates the two colored registers by how they take the white.
- **The white is the page's own white in color.** In this facsimile the flecks on the card's red ground and the page surface around the pictures are one color, so the scan alone cannot say whether white was laid over the red or the red stops where the white surface shows. The 1880 color copy settles it for each fleck: solid red there in 1880 means the white came later; the same flecks in 1880 mean they were there when the codex was first copied.
- **Register order.** Three of the five pages carry red, white and blue once each in three different orders. Whether F46's second red picture and F50's second white picture had other grounds when first copied is a check for the Förstemann plates.

### Old-copy table for the white on the pictures
| picture | white today (pm, against page white ‰) | Aglio 1831 | Förstemann 1880/1892 |
|---|---|---|---|
| F46 middle (red) | 212, 406 | waiting | waiting |
| F46 bottom (red) | 195, 373 | waiting | waiting |
| F47 top (red, the card) | 178, 556 | waiting | waiting |
| F48 bottom (red) | 24, 65 | waiting | waiting |
| F49 middle (red) | 19, 66 | waiting | waiting |
| F46 bottom ground | red | waiting | waiting |
| F50 bottom ground | white | waiting | waiting |

Data: `data/white_trace.json`, `data/white_tone.json`, `data/panel_key_match.json`, `data/panels_families.json`, `data/panels_manual.json`. Scripts: `scripts/panels2.py`, `panels3.py`, `white_trace.py`, `white_tone.py`.

---

## Corrections folded in

- `FINAL_DRESDEN_CONCLUSION.md` says PDF 29–31 and 64 hold 25–59% dark pixels. Measured here: black at either level is 0–15 pm on those leaves, and gray mid (Y 100–163) is 46, 81, 81 and 171 pm. The dark share depends on where the threshold sits; with Y < 100 it is under 2%.
- `TOMBRAIDER_ANALYSIS.md` labels a "P74 (Flood)" and a "P78 (Terminal)". In the page key the flood page is PDF 78 = F74; PDF 74 is F70.

---

## Next tests, in order

1. **C4 and the transition table** against Aglio 1831 and Förstemann 1880/1892, including the C7 table for the white on the F46–F50 pictures: pass if each faint or white place is found in the older copy at the same place and shape; record each place as present before 1826, present before 1945, or formed after 1880. Needs www.famsi.org or the PDFs.
2. **Full-resolution scans for all 78 pages** (SLUB) to repeat C1–C3 at photo resolution codex-wide. Needs digital.slub-dresden.de.
3. **Mark-by-mark ghost test on F71 and F72**: pair each faint dot or bar with its nearest ink mark and record the offset vector for every pair; a single repeated vector means a shifted copy, scattered vectors mean independent marks.
4. **His cliff-type forms**: once he points at the forms he means among the thick-black crops, measure their border width and black level alone.
5. **His six named colors**: rerun the recurrence for exactly the six classes he names.

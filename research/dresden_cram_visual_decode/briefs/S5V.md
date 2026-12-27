# Brief S5V: the Venus pages, pdf 49 to 53 [F46 to F50]

Lane directory: `R/sections/s5_pdf49-63/streamV/` (page records go to `.../pages/`). Agents: S5V-c1 ... S5V-c5, **one page per chunk**, dense pages (cap 60 views each).
Chunk plan: **c1** pdf 49; **c2** pdf 50; **c3** pdf 51; **c4** pdf 52; **c5** pdf 53.
Your numeric hypotheses, earlier reads and open items are in `R/briefs/S5V_expect.md`: open it **only at R4**, after the blind read of that page is on disk.

## What to look for (register types; structure only)

My first look at pdf 49 and pdf 50 (1/6 scale): the **left part** of each page is a table: a block of round-cornered **day-sign cartouches** arranged in rows and columns (about a dozen rows) with red marks (bars and dots) beside them, under it rows of **glyph blocks**, rows of **black bar-and-dot numerals**, red shell zeros and numeric **totals** at the foot; the **right part** is **three framed pictures** one under another (figures on red, cream or blue grounds), each with glyph text above or below it. A leaf-wide fibrous band lies along the top edge.
The working model to test: the cartouche table is a grid of states; the black numerals under the table are steps and running totals (place-value numbers).

## Transcription targets (all blind first)

1. **The cartouche grid.** Count its rows and its columns exactly (state both counts in the zone description). For every cell: the red coefficient beside it (a numeral, ink colour) and the sign. Say how coefficient and sign are arranged in each cell. Down a column, record whether the sign form repeats (this is a result of your reading, to be reported either way; do not force it). Read every cell you can; for the others `UNREADABLE` or `NO_READ(pale)`.
2. **Numeral rows and totals.** Every row of black and red numerals under the table: read each numeral, then each multi-place number as a `number()` or `placeval` cell; red shells for empty places; ink colour of each. Then run `sum_check` on every sequence of totals against the steps written between them, and `chain_check` where states and steps form chains.
3. **Pairs of numerals and glyphs above the totals** (if present): read each numeral and each glyph (a `month` read if the glyph is a month sign, else a `sign` or `glyph-block` with a shape descriptor). Record which numeral stands with which glyph.
4. **Glyph text blocks** around the pictures: count blocks per row; read any numeral or day-sign-like cartouche inside them.
5. **Pictures (R5).** For each of the three framed pictures: ROI, ground colour **from the photograph** (red, cream, blue; also measure it: a small script in `SP/work/S5V/` giving integer per-mille shares of red, cream and blue pixels inside the frame is welcome), countable items (discs, beads, chain links, dot rings, strands) counted blind with `count_alt`, and the nearest numeral. Describe white streaks crossing a ground by place and shape (which picture, where, how many, direction), without interpreting them.
6. **Plate use (R6 only):** the right and top edges of these leaves are fibrous; read the edge table; fill only a flagged edge with plate ink.

## Cross-page notes for the relay
Each chunk finishes with `lane_notes.md` entries: the grid size you counted, which sign forms the scribe uses in which column, any column that repeats a sign form, the totals you read page by page (so the next chunk can test the run across pages), and the ground colours of the three pictures.

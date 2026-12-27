# Brief S5E: the eclipse pages and the two pages after them, pdf 54 to 63 [F51 to F60]

Lane directory: `R/sections/s5_pdf49-63/streamE/`. Agents: S5E-c1 ... S5E-c5, **two pages per chunk**, dense pages (cap 50 views each).
Chunk plan: **c1** pdf 54, 55; **c2** pdf 56, 57; **c3** pdf 58, 59; **c4** pdf 60, 61; **c5** pdf 62, 63.
Your numeric hypotheses, earlier reads and open items are in `R/briefs/S5E_expect.md`: open it **only at R4**, after the blind read of that page is on disk.

## What to look for (register types; structure only)

- **pdf 54 to 61 [F51 to F58]** (my first look at pdf 54 and 57, 1/6 scale): each page has **two horizontal strips**, an **upper strip** and a **lower strip**, each a table of **columns** (about five per strip). A column holds, from the top: glyph text (one or two glyph blocks); stacked numerals in black bars and dots (some columns also red numerals and red shell zeros); and further down several rows of **round-cornered day-sign cartouches each beside a red numeral**; a numeral row at the foot of the strip. Parts of some pages carry pictures at the side. The strips run on from page to page.
- **pdf 62, 63 [F59, F60]** (my first look at pdf 62): **horizontal bands** across the page, each band about eight columns wide, made of rows of black bar-and-dot numerals, rows of red shell zeros, rows of red numerals and rows of **round cartouches with a single mark inside**; several bands one under another. Never transcribed.
The working model to test: a column of an eclipse strip is a **station**: a written running number, a written step, and a date (red coefficient plus day sign); stations chain by the steps. For pdf 62 and 63: the columns are multi-place numbers read top to bottom (highest place first; check this on the page), and the rows of round cartouches carry signs.

## Transcription targets (all blind first)

1. **Survey first and exactly**: for each strip count its columns, and for each column list its items from top to bottom (numeral stacks, cartouche rows, glyph blocks) in the zone descriptions.
2. For each column: every numeral (value, ink colour, bars and dots), each multi-place number (`number()` or `placeval`), each cartouche's coefficient and sign, each glyph block (shape descriptor; sign or month names where you can read them).
3. **Station chains.** Build `chain_check` chains along each strip and across strips and pages (state = coefficient and sign of the date; step = the written step). Run `sum_check` on the written running numbers against the written steps. Keep the lanes separate; say for each failing link which lane fails (the kit's diagnosis does this).
4. Where a column lacks an item (nothing written, or a lane not legible), record it as such: `UNREADABLE` with place and shape, `NO_READ(pale)` only inside a pale field. Do not complete a column from its neighbours.
5. Pictures and counts: the framed pictures and creatures at the page sides; count countable items blind; red shell glyphs and dot-ringed icons with their neighbours.
6. For pdf 62 and 63: transcribe every band: its column count, its rows, each column as a number (list of place values from the top), the round cartouches and the mark in each.
7. **Joins:** a strip continues on the next page's strip. Record the last column's state and step (with ROI) of every strip in `lane_notes.md`; the first column of the next strip is tested against it.

## Cross-page notes for the relay
Each chunk finishes with: the column counts per strip, the running totals you read at the end of each strip, the scribe's forms for the numerals 8, 13, 17 and 18 (with ROI references), anything that would help the next chunk resolve a column.

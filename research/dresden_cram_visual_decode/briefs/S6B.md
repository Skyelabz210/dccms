# Brief S6B: pdf 74 to 78 [F70 to F74]

Lane directory: `R/sections/s6_pdf64-78/streamB/`. Agents: S6B-c1 ... S6B-c5, **one page per chunk**, dense pages (cap 60 views each; pdf 78 cap 40).
Chunk plan: **c1** pdf 74; **c2** pdf 75; **c3** pdf 76; **c4** pdf 77; **c5** pdf 78.
Your numeric hypotheses, earlier reads and open items are in `R/briefs/S6B_expect.md`: open it **only at R4**, after the blind read of that page is on disk.

## What to look for (register types; structure only)

- **pdf 74 to 77 [F70 to F73]** (my first look at pdf 75, 1/6 scale): **dense horizontal bands** of numerals across most of the page: rows of black bar-and-dot numerals, rows of red shell zeros, rows of red bars and dots, and rows of **round or square cartouches** (some containing a mark), repeated in several bands one under another; **two columns of glyph blocks** (several rows each) at the upper right; **turquoise dotted streams** running vertically near the right, also marks in red and teal; **ring marks** around some numerals. The earlier inventory calls these registers of positional numbers (columns of places with red shells).
- **pdf 78 [F74]** (my first look): a large **picture on a deep red ground** with turquoise tree-like or stream-like forms, figures (a seated black figure, a bird-headed figure, others), a framing band at the top with architectural or sky-band elements, and two rows of glyph blocks above the picture. The earlier reading calls this the flood page and the colour key or sampling page.

## Transcription targets (all blind first)

1. **Bands.** Survey each band exactly: its rows from the top, the column count of each row. Then read column by column: each column of a band is probably a number in place notation (a stack of numerals, highest place at the top; check this on the page: a red shell marks an empty place). For each column: every numeral (value, ink colour), the place values in order, the number (`number()` or `placeval`), and what stands beside it (ring, cartouche, glyph). Record the cartouche rows (shape, mark inside, count per row).
2. **Rings.** Every ring mark: ROI, the numeral or place it encloses, ink colour, and whether it is knotted. List each ringed place with its neighbours.
3. For every number read: value, and its residues mod 20, mod 13, mod 260 and mod 365 (kit); also whether the value is divisible by 260, 364, 1,820 (reported figures only; never edit a read to make a number fit).
4. **Glyph columns** (upper right): count rows and columns, read numerals and sign names where you can, shape descriptors otherwise.
5. **Turquoise dotted streams:** follow each from its start to its end by ROI list, count dots per stream segment blind twice, say what the stream passes and where its dots line up with numerals (adjacent cell ids). Interpret nothing.
6. **pdf 78:** record every ground and element colour **from the photograph** by place and shape (a small script in `SP/work/S6B/` giving integer per-mille shares of red, turquoise, black and white pixels per picture zone is welcome, labelled `MEASURED (float baseline)` if it uses floats), count the figures, the stream-like forms, the glyph blocks in the two rows, the dots on each turquoise form, blind; read any numeral.
7. Pale fields: describe by place and shape; `NO_READ(pale)` where nothing shows.

## Cross-page notes for the relay
Each chunk finishes with: the numbers read (cell ids, places, values, residues), ringed places, the column count of every band, and the scribe's forms for the numerals of this page family (with ROI references).

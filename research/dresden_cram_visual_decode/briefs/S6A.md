# Brief S6A: pdf 64 to 73 [one pale leaf, F61 to F69]

Lane directory: `R/sections/s6_pdf64-78/streamA/` (page records go to `.../pages/`). Agents: S6A-c1 ... S6A-c5.
Chunk plan: **c1** pdf 64, 65; **c2** pdf 66, 67; **c3** pdf 68, 69; **c4** pdf 70, 71; **c5** pdf 72, 73. Pages with serpents and long numbers (pdf 65, 66, 73): cap 60 views each; others cap 40.
Your numeric hypotheses, earlier reads and open items are in `R/briefs/S6A_expect.md`: open it **only at R4**, after the blind read of that page is on disk.

## What to look for (register types; structure only)

- **pdf 64**: an unnumbered pale leaf (no Forstemann plate). Describe by place and shape, zone by zone; read any visible numeral, glyph or line; `NO_READ(pale)` elsewhere. You may use `enhance.py` (named transforms, sidecars) to look for faint structure; a read from such a view carries the tier suffix `(enh:NAME)`. Keep it short (cap 12 views).
- **pdf 65, 66 [F61, F62]** (my first look at pdf 65, 1/6 scale): a **left column** of dense glyph blocks (two parallel columns, many rows) with bar-and-dot numerals beside them; a **picture part** with a figure and a creature in line drawing; **large serpent bodies in coils** carrying dots along the body, with bar-and-dot numerals (black and red) set in or beside the coils and red shell glyphs near them; rows of glyph cartouches at the foot; a turquoise patch near the top.
- **pdf 67 to 72 [F63 to F68]**: never transcribed. Survey first; type each register (almanac register with states and steps, numeral table, serpent, picture) from what the page shows.
- **pdf 73 [F69]** (my first look): a left figure with striped legs, a **vertical turquoise band carrying a column of glyph blocks**, a column of glyph blocks and numerals beside it, a figure with a spear and a **serpent with numerals in its coils** at the right; lower left a second figure.

## Transcription targets (all blind first)

1. Every glyph block column: count blocks per column and per row, read numerals beside them, name signs where you can (names or shape descriptors); read every numeral (value, ink colour).
2. **Serpents (pdf 65, 66, 73 and any other):** follow each serpent body from head to tail and list every numeral set in or beside the coils **in order along the body** (cell ids in that order); count the dots along each coil and between numerals (count blind, twice); red shell glyphs: location and neighbours. Multi-place numbers: `number()` records with places listed highest first, as the page orders them (state the reading direction you used and why).
3. For every long number: its value (`number()`), and what the kit says about it: value mod 20, mod 13, mod 260, mod 365 (`k.position260` where it is read as a day count; otherwise report the residues only). Also record whether it is divisible by 260, 364, 1,820: these are reported figures, not tests of the page.
4. Pictures: describe, count countable items (dots, links, discs, bands, scales) blind, name what you count; turquoise parts: describe by place and shape.
5. Chains: where rows of states and steps exist (an almanac-like register), `chain_check` with lanes separate; where only numbers exist, `sum_check` on any totals.
6. Pale fields: describe by place and shape; `NO_READ(pale)` where nothing shows.

## Cross-page notes for the relay
Each chunk finishes with: the serpent numbers read (cell ids, places, values), the scribe's numeral forms, any number that continues across a page join, and questions for the next chunk.

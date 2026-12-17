# Monument number blocks in the codex's registers

Task: test whether the number blocks carved on Maya monuments (stelae, panels, altars, zoomorphs) run on the same registers as the Dresden Codex, and what they add to the codex reading. Written 2026-12-16.

The carved numbers are the primary data. Every value in `data/` has its monument, its block position where the source gives one, and a source link. The scholarly reading of each record sits in its own column (`scholarly_reading_context_only`) and was not used to choose a value or score a result. All arithmetic is exact integers or exact fractions; there are no floats anywhere. Residues are taken lane by lane from the carved place values and checked against the same residue of the day count n; the two agree for every record and every modulus used (2, 3, 5, 7, 9, 11, 13, 20, 37, 73, 260, 365, 819, 18,980, 30,030). Calendar Rounds are read back to their place in the 18,980-day round by K-Elimination only (K1: M = 20, A = 13, u = 2; K4: shared anchor 5, M/g = 52, A/g = 73, u = 66).

The predictions were written in `PREREGISTRATION.md` at 16:05 UTC, before any script existed. Where I had already worked a number out by hand while reading, the prediction says "seen", and its result here is an observation, not a confirmed prediction. Checks I ran afterwards, on questions the results raised, are in their own section and are labeled exploratory.

Evidence classes follow the archeoastronomy-codex convention: EPIGRAPHIC (a carved value as a published source transcribes it), ARITHMETIC (exact computation on those values), MEASURED (colour measurements from `dresden_color_registers`), HYPOTHESIS_ACTIVE (a framing of mine, testable), SPECULATIVE.

## Short answer

1. **The stones run the codex's transition rule.** One rule (coefficient = 4 + n mod 13, sign = n mod 20, haab = 348 + n mod 365) gives the carved Calendar Round from the carved magnitude for 83 of 91 records on all three lanes. Scored the same way, a record's magnitude against another record's Calendar Round agrees in 29 of 8,190 pairs. All 91 agree on the sign lane and 89 on the coefficient lane; the 8 that miss are, but for two, the haab lane alone. The same rule holds from a few thousand days up to Quiriguá's 10^11-day counts. ARITHMETIC on EPIGRAPHIC.
2. **The monuments carve a night lane of 9, not 13.** Glyph G at Coba (G9 at the creation date) and Tortuguero (G7 twice, 20,502 days apart) all fit n mod 9. The spacing 20,502 = 2 · 3² · 17 · 67 lets the two dates share a night only for cycles of 2, 3, 6, 9, 17, 18 or 34 days, never 13. The 819-day count is 7 · 9 · 13 and needs that 9.
3. **The eclipse total: 11,958, 11,959 and 11,960 differ only in how many six-month steps are 178 days.** All three have 69 steps and 405 months, with nine 148s. Six 178s give 11,958 (his corrected transcription), seven give 11,959 (the date reading), eight give 11,960. The Palenque lunar rule carved on the monuments (2,392 days in 81 months) makes 405 months exactly 11,960, and with every five-month step written 148 it needs exactly eight 178s.
4. **The codex's Venus number and Xultun's Number A are consecutive multiples of one closing period.** 1,366,560 = 8 × 170,820 and 1,195,740 = 7 × 170,820, where 170,820 = lcm(9, 18,980) is where the night lane and the Calendar Round close together. Exploratory, found after the tests.
5. **What did not show up:** no excess of codex dates on 819 stations, on G9, or at 0 or 36 mod 37 beyond what construction explains; the monuments' four 819 colours include yellow, which the codex has no colour class for.

## The data

- 82 monument records (Quiriguá, Coba, Tortuguero, Palenque, Copán, Tikal, Yaxchilan, Naranjo, La Corona, Xultun, El Palmar, Piedras Negras, Chiapa de Corzo, Tres Zapotes, La Mojarra and portable objects), 12 carved distance numbers, 23 codex long numbers (serpent, ring, Venus, eclipse entry, Mars bases, the thirteen 13s of p. 52), 4 integers sources give in days, and 15 periods. `scripts/records.py` lists each with its source key; `SOURCES` maps the key to the link.
- Excluded because the source gives an incomplete or unread place: the Stone of Chiapa distance number (one place unread), the Naranjo Altar 1 distance number (one place unread). No value was filled in to complete them.
- Where a source prints a carved value and also a corrected reading, both are kept as separate records with the status written out, so the stone and the reading can be compared.

## The nine pre-registered tests

| Test | What was predicted | What came out | Chance level | Class |
|---|---|---|---|---|
| Two-lane state | carved magnitude gives carved Calendar Round on all lanes, except records the source marks as miscarved | 83 of 91 on all three lanes; coefficient 89, sign 91, haab 83 | 29 of 8,190 mismatched pairs (all three); 885, 2,484, 59 lane by lane | ARITHMETIC |
| Lane held by closing periods | more of the 15 periods are 0 mod 13 than 0 mod 11, 17 and 19 together | 9 against 1 (mod 11: 1, mod 17: 0, mod 19: 0) | neighbours mod 12: 6, mod 14: 4, mod 15: 5 | ARITHMETIC |
| The 5 seam | periods closing on the 260 carry exactly one 5; 819, 2,392, 4 × 819 carry none | 6 of 6 with exactly one 5; 819, 3,276, 2,392 with none | rescored below: (4/5)^6 = 4,096/15,625 for all six | ARITHMETIC |
| Eclipse total | 405 months under each monument lunar unit; Glyph C ends at 3 mod 6 | Palenque 2,392/81: exactly 11,960 (seen). 4,400/149: 11,959 + 109/149 (seen). Glyph C ends at 3 mod 6 | the Glyph C result is forced (405 mod 6 = 3), so it is not evidence | ARITHMETIC |
| Glyph G, 9 against 13 | G = n mod 9 fits both Tortuguero G7 dates; 13 cannot | both fit (seen); 13 cannot | 1/81 for both | ARITHMETIC on EPIGRAPHIC |
| 819 stations | carved stations sit at n ≡ −3 mod 819 with coefficient 1; 4 × 819 holds the coefficient, 4 × 365 holds the sign, and their joint closure is Xultun Number A | both carved stations (n = −3 and n = −72,075) at −3 mod 819 with coefficient 1; lcm(3,276, 1,460) = 1,195,740 = Xultun A | 1/819 for the Palenque station | ARITHMETIC on EPIGRAPHIC |
| 819 colours against codex classes | red, white, black present as codex classes, yellow not; F25–F28 not set apart by dominant colour | held: no yellow class (ochre reaches 5 per mille on 1 page of 78); F25–F28 all white-dominated, none led by a different colour | none set; descriptive | MEASURED |
| Codex long numbers against monument dates | codex era date and monument era dates are one station; codex Calendar Rounds agree | era dates one station on the 260 (haab off, see the 13s below); 17 of 21 codex records with a carved Calendar Round agree on all lanes | shared-station counts, below | ARITHMETIC |
| Quiriguá deep time | carved haab positions of Stelae F and D follow from the magnitudes | both agree on all three lanes | 1/73 each | ARITHMETIC on EPIGRAPHIC |
| Strings of 13s | 0 mod 13 and 0 mod 20, so they hold both lanes of the 260 | held for Coba (twenty 13s), Yaxchilan (eight) and Dresden p. 52 (thirteen); haab lane does not close | forced by the place values | ARITHMETIC |

### Two-lane state, in detail

The 8 records where stone and rule part ways:

- Three strings of 13s (Coba Stela 1, Yaxchilan Stairway 2, Dresden p. 52): coefficient and sign lanes agree, haab lane does not (off by 200, 205 and 40 days). See "Strings of 13s".
- Copán Stela N base, carved 1 Ajaw 8 Sip: the magnitude gives 1 Ajaw 3 Sip, 5 days apart on the haab lane. The source marks the carved 8 as [sic].
- Copán Stela N target, Calendar Round as Gronemeyer and MacLeod give it (8 Ch'en) against the magnitude from Thompson's corrected distance (8 Sak): 325 days apart on the haab lane.
- Dresden Venus base written beside 1 Ajaw 18 Wo: the magnitude gives 18 K'ayab, 65 days apart on the haab lane. The 18 K'ayab version agrees on all lanes.
- Dresden serpent base in the prior-era frame Wikipedia gives (5,482,096 days before the creation date): coefficient and haab both off. In Thompson's frame (1.12.16.3.16.14.11.4 in the 1.13.0.0.0.0.0.0 frame, n = −10,967,536) all three lanes agree. That is a frame choice: wrong for this number, not an off-by-one.
- The Dresden Venus distance 9.9.16.0.0 read as if it were a date: it is a distance (Fuls), so its "Calendar Round" is the creation state, not the one written beside it. Expected.

### Distance numbers

14 of 16 distance equations close exactly. The two that do not are the as-carved versions where the source itself names a correction:

- Palenque, Temple of the Inscriptions, deep distance: as carved it lands 360 days off. Reading the tun place as 2 instead of the carved 1 (Long 1923) closes it to n = −454,032,153. An off-by-one in a single place.
- Copán Stela N: as carved (k'atun 19) it lands 86,400 days off; Thompson's reading (k'atun 7) closes it to n = −41,407,200. A different digit, 12 k'atuns, not an off-by-one.

Tikal Stela 10's long distance is kept two ways: with the carved k'in 0 it is 1,841,641,600 days, which matches Grofe's integer; Thompson's reading (11 read as 12, k'in 13 supplied) gives 1,899,241,613 and closes his equation.

### Lane held by closing periods, and the 5 seam

Nine of the fifteen periods sources give are 0 mod 13; one is 0 mod 11 and none are 0 mod 17 or 19. Most of these periods were made to close with the 260, so the 13 is expected; the result says the monuments' closing periods hold the coefficient lane still, not more than that.

Every period that closes on the 260 already carries one 5, because 260 = 2² · 5 · 13. I set the chance of "exactly one 5" at 4/25 in the pre-registration; the fair chance, given that one 5 is already there, is 4/5 per period, so 6 of 6 has chance 4,096/15,625. The result holds but is not strong. What is cleaner: the three periods with no 5 (819, 4 × 819, 2,392) each gain exactly one 5 at the point where they meet the 20-day sign lane: lcm(819, 20) = 16,380 = 20 × 819 (Linden and Bricker's 819 calendar), and lcm(2,392, 260) = 11,960 = 5 × 2,392, the codex eclipse total.

### Strings of 13s

A 13 in any place above the k'in adds 0 mod 13 and 0 mod 20, so a string of 13s never moves the two-lane state. That is why Coba Stela 1's twenty 13s, Yaxchilan's eight and the codex's thirteen all keep the coefficient and sign lanes of the date written with them. The haab lane does not close: of strings of 1 to 24 thirteens (lower places 0), only the single 13 lands on 8 Kumk'u. Every such string is 0 mod 9, and every string of an odd number of 13s is 0 mod 819. The full numbers are in `checks/monument_registers.out.txt`; Coba's is 10,331,233,010,526,315,789,473,682,240,000 days.

HYPOTHESIS_ACTIVE (mine): on the 260-day state the 13s act as a step that changes nothing, which is what a completion marker does in a state machine; the haab lane is carried apart from them.

## Lunar Series and the eclipse table

- Under the Palenque rule (2,392 days in 81 months), 405 months is exactly 11,960 days. Under 149 months in 4,400 days it is 11,959 + 109/149. The modern mean month (Wikipedia's 29.5305877 days, taken as an exact decimal) gives 11,959 + 1,776,037/2,000,000, nearer 11,960.
- The three totals in play differ only in the count of 178-day steps among the sixty six-month steps:
  - 54 × 177 + 9 × 148 + 6 × 178 = 11,958, his corrected transcription, with the 178s at stations 6, 14, 29, 37, 52 and 60;
  - 53 × 177 + 9 × 148 + 7 × 178 = 11,959, the date reading;
  - 52 × 177 + 9 × 148 + 8 × 178 = 11,960, the written total.
- Under the Palenque rule a six-month step is 177 + 5/27 days and a five-month step 147 + 53/81. Writing every five-month step as 148 and asking for 11,960 leaves exactly 8 days for the 178s. So the monuments' lunar rule picks 11,960 and eight 178s; his transcription is two 178s short of that, which is a missing piece in a correct application, not a wrong technique. Which two six-month steps carry the missing 178s is a question for the pages, and stays open.
- Glyph C (the month counter in sixes): six-month steps hold it still, each 148 moves it back by one, and the nine of them move it by 3. After the full 405 months it stands at 3 mod 6. That is forced by 405 mod 6 = 3; I list it because I pre-registered it, not as evidence.

## The 819-day count

- Both carved station records sit at n ≡ −3 mod 819 with coefficient 1 (819 ≡ 0 mod 13, so the coefficient lane never moves from station to station). The Palenque Temple XIX station is 88 stations before the base, a whole number of four-station turns.
- From station to station the sign lane moves by 819 mod 20 = 19, that is back one day name. Four stations (3,276 days) hold the coefficient and move the sign back 4; four years (1,460 days) hold the sign and move the coefficient forward 4. The two close together at 1,195,740 days, which is Xultun Number A, = lcm(18,980, 819) = 2² · 3² · 5 · 7 · 13 · 73.
- HYPOTHESIS_ACTIVE (mine): the 819 stations hold the coefficient lane and walk the sign lane in fours, the same walk the F25–F28 carriers make (k mod 4 in READING.md). In that sense the 819 count is the carrier grid seen from the other lane.
- Colours: the Wikipedia 819 article ties the four station groups to black (west), red (east), white (north) and yellow (south). The codex's measured classes include red ink (5 per mille or more on 77 of 78 pages), white (78), black line (76) and fill (65), maroon (70), turquoise light (10) and dark (15), and ochre, the nearest thing to yellow, on 1 page. So three of the four 819 colours are codex classes and yellow is not; the codex's fourth colour is turquoise. On F25–F28 every page is white-dominated (600 to 647 per mille), with red ink 29 to 44, black line 38 to 50, turquoise 0 and ochre 0 to 2; no page is set apart by a different leading colour. The colour figures are at facsimile resolution (MEASURED, `dresden_color_registers`).

## Codex long numbers against monument dates

- 17 of the 21 codex records that carry a Calendar Round agree on all three lanes in the frame their source gives: the serpent base, target and number 3a; the ring base and target; the Venus base and its 6.2.0 ring; and all ten Mars bases. The four that do not are listed under "Two-lane state". ARITHMETIC.
- Shared stations between codex and monument records (1,886 pairs): 48 on the same 260-day position (7 + 33/130 expected), 10 on the same 365-day position (5 + 61/365), 6 on the same 819 position (2 + 248/819), 3 on the same Calendar Round (943/9,490). The 260 and 365 excesses come from period endings (Ajaw days) and the 13s. On the 819 and the Calendar Round, nothing is left once construction is set aside: the codex eclipse entry 9.16.4.10.8 and the Palenque Temple of the Sun lunar record are the same Long Count because the source says so; the p. 52 thirteens share the creation station by the arithmetic above; and the Venus distance sits on the creation Calendar Round because it is a whole number of Calendar Rounds.
- G9 among codex records: 3 of 23 (23/9 = 2 + 5/9 expected). At 0 or 36 mod 37: 2 of 23 (46/37 = 1 + 9/37). No excess on either.
- Monument records at 0 or 36 mod 37: 4 of 82 (164/37 = 4 + 16/37 expected); shifting every record by 0 to 36 days, the unshifted count ranks 16th of 37. No excess.

## Quiriguá deep time

Stela F's 13 kinchiltuns land on 1 Ajaw 13 Yaxk'in and Stela D's on 7 Ajaw 3 Pop, the Calendar Rounds carved with them, on all three lanes (Thompson's distance numbers). Both are 0 mod 360 and 0 mod the kinchiltun counted from the creation frame. The gap between them is 115,200,000,000 days, which is exactly 5 alautuns.

## Checks run after the tests (exploratory)

These were not predicted. Output: `checks/after_the_tests.out.txt`.

- **Moon age carried from Coba.** Starting from Coba Stela 1's creation record (moon age 23 at n = 0), the Palenque rule carries the moon age to within the allowed one-day window for Coba's 9.12.0.0.0 (carved 25) and Palenque's 9.16.4.10.8 (carved 26), and misses Tikal Temple 6's 5.0.0.0.0 (carved 5, carried 1 + 38/81). The 149-in-4,400 rule fits 1 of 3 and the Coba 29½-day rule 0 of 3. Chance is 1/15 per record. Only four Lunar Series moon ages are sourced in this set, so this is a lead, not a result.
- **Venus number and Xultun A.** As in the short answer: 8 × and 7 × lcm(9, 18,980). The Venus number is 36 times the Venus–Calendar Round closure lcm(260, 365, 584) = 37,960, and 4 times that closure with the night lane added. The chance that a multiple of 37,960 is also 0 mod 9 is 1/9.
- **Palenque interval.** Lounsbury's 1,359,540 days is 0 mod 819 and leaves 11,960 mod 18,980, the eclipse total. I noticed this while reading residues across many numbers, so its 1-in-18,980 chance overstates it.

## The 9 nights against the June document's 13

The monuments carve the night lane as G1 to G9 (Wikipedia, Lords of the Night). The 13 belongs to a different lane: it is the coefficient lane's modulus, and the 13 Lords of the Day of the Aztec count (Wikipedia, Lords of the Day) are a separate set. Counting nights in 13s puts the night lane on the coefficient lane's modulus, so the two lanes close together at 260 and the night lane carries nothing the coefficient doesn't. That is the wrong modulus for that lane rather than an off-by-one. Carrying a 9 lane beside the 13 lane is what the monuments do: it closes with the 260 at 2,340 days (the length of the codex's Venus–Mercury almanac on pp. 30c–33c), with the Calendar Round at 170,820, and with the 7 at 819.

## What the monuments add to the codex reading

- A night lane of 9, carved and dated, that the codex's 260 and 365 registers do not show on their own.
- A 7 lane through the 819 count, and a sourced station base (n = −3) to test codex numbers against.
- A carved lunar rule (2,392 days in 81 months) that fixes the eclipse total at 11,960 and the count of 178-day steps at eight.
- Deep-time integers (Quiriguá F and D, the Tikal 10 distance, the strings of 13s) that run the same lane arithmetic at scales the codex barely writes, from 10^3 to 10^31 days.
- Integers sources give in days (Xultun Number A, the Palenque interval) that close the 9, 7, 13, 20 and 73 lanes together.

On the reading of the monuments as a knowledge base: the number blocks on these stones run the same register arithmetic as the codex, at every scale, and carry lanes the codex leaves implicit. That fits his reading for the numbers (SPECULATIVE as a claim about purpose). The friction: the same stones carry syllabic signs that scholars read as names, titles and events (for example the title on Quiriguá Stela J); this test reads only the number blocks and says nothing either way about those signs. The "Test the captions" idea in the main channel is the test that would.

## Open

- Which two of the sixty six-month steps carry the 178s that his transcription lacks, read from the pages.
- Which 819 colour belongs to which station: no source here lists colours station by station, so the colour test stayed at the level of classes.
- Linden and Bricker 2023 (the 819 calendar) was reachable only as an abstract.
- Codex long numbers on F61–F69 beyond those sourced here; the codex almanac with Chaaks of four colours that Wikipedia calls "almanac 59" was not located on a page.
- Quiriguá Stela F's second count (1 Ajaw 13 Mol), which Thompson leaves unresolved.
- More Lunar Series moon ages, to test the Palenque rule's carry from Coba on more than three records.
- No monument photographs were viewed; every value comes from a published transcription. Shell, turtle and rope monuments are noted in `notes/objects_on_monuments.md`.

## Sources, and what loaded

Read through the scraper or the web reader: en.wikipedia.org (Long Count, Maya calendar, Maya astronomy, Quiriguá, Tortuguero, Dresden Codex, Lords of the Night, Lords of the Day), cambridge.org (Grofe 2011 PDF; Fuls 2007; Linden and Bricker 2023 abstract), mayadecipherment.com (MacLeod and Kinsman 2012), mesoweb.com (Stuart's Coba notes), sacred-texts.com (Thompson 1950, Appendix IV), en.wikisource.org (Morley 1915, ch. 5), wayeb.org (Gronemeyer and MacLeod 2010), user.tu-berlin.de (Fuls, Venus page), pmc.ncbi.nlm.nih.gov (Bricker, Aveni and Bricker 2001). Not reachable: direct downloads from every host (refused by the network proxy), core-prod.cambridgecore.org (no address), famsi.org and Wikimedia Commons (not used, by instruction). Full links are in `scripts/records.py`. Source texts were read but are not copied into this folder.

## Files

- `PREREGISTRATION.md`: the predictions, written before the scripts.
- `scripts/records.py`: every value, with source keys and links. `scripts/monument_registers.py`: the nine tests. `scripts/after_the_tests.py`: the exploratory checks.
- `checks/monument_registers.out.txt`, `checks/after_the_tests.out.txt`: full output.
- `data/monument_values.csv`, `data/codex_values.csv`, `data/integers_and_periods.csv`: each record with its integer, residues, lane check, source and the scholarly reading as context.
- `notes/objects_on_monuments.md`: turtle-shell, rope and rider monuments, for the shell and chain threads.

To rerun from this folder in the dccms repository (both commands print the same output as `checks/`):

```
python3 -I scripts/monument_registers.py . ../dresden_theory_of_one_reading/data/stations_from_his_halfcycle_zip.csv data/inputs/per_page_color_registers.csv
python3 -I scripts/after_the_tests.py ../dresden_theory_of_one_reading/data/stations_from_his_halfcycle_zip.csv
```

`data/inputs/per_page_color_registers.csv` is a copy of the colour task's per-page table (`dresden_color_registers`), included so the colour test can be rerun here.

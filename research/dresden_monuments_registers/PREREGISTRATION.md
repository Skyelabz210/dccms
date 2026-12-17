# Predictions written before the scripts were run

Written 2026-12-16 16:05 UTC, after the sources were read and before any script in `scripts/` existed. Each test names the modulus, the lane or station, the values it runs on, the predicted outcome and the baseline it is scored against. Where I had already worked a number out by hand while reading a source, the test says so (marked **seen**), and its result is reported as an observation, not as a confirmed prediction.

Values tested: only those in `data/monument_values.csv`, each with its monument, block position where the source gives it, and source URL. The scholarly reading of each monument sits in its own column and is not used to choose values or to score results.

Integer convention: n = days counted from the creation date 13.0.0.0.0 4 Ajaw 8 Kumk'u (n = 0), on the number line. Residues are computed lanewise straight from the carved place values (digit × place value mod m, summed mod m) and, separately, from n; the two must agree. No Garner or mixed-radix step is used in residue space. K is derived only where a lane is read.

---

## T1. Do the stones run the codex's two-lane state?

- Values: every record that carves a magnitude (a Long Count, or a Long Count reached by a carved distance number) and a Calendar Round.
- Rule (the codex's, READING.md §4.1): coefficient = 4 + n mod 13, sign = n mod 20 (Ajaw = 0), haab position = 348 + n mod 365.
- Read back: the carved Calendar Round is turned into n mod 18,980 by K-Elimination only (K1: M = 20, A = 13, u = 2; then K4: shared anchor 5, M/g = 52, A/g = 73, u = 66), and compared with the carved magnitude mod 18,980.
- Prediction: every record agrees on all lanes, except records a source marks as miscarved or corrected ([sic], "corrected", "incorrect as it stands").
- Baseline: each record's magnitude scored against every other record's Calendar Round (all ordered pairs i ≠ j); the match rate of mismatched pairs is the chance level.

## T2. Which lane do the monuments' closing periods hold still?

- Values: every period or interval a source gives as a closure or commensuration: 819, 4 × 819, 20 × 819, Xultun Number A 1,195,740, the Palenque interval 1,359,540, the Palenque lunar unit 2,392, the Copán lunar unit 4,400, the Coba six-month group 177, the Tortuguero distance 490,862, the Venus–Mercury almanac 2,340 (codex), 18,980, 11,960.
- Prediction: the count of these that are 0 mod 13 (coefficient lane held) exceeds the count that are 0 mod 11, 0 mod 17 and 0 mod 19 together.
- Baseline: the same values mod 11, 12, 14, 15, 17, 19.

## T3. The 5 seam on monument periods

- Values: as T2.
- Prediction (from READING.md §5): periods that close against the 260 carry exactly one factor of 5. Periods that do not close against the 260 (819, 2,392, 4 × 819) carry none, and reach a span the codex writes by exactly one more factor of 5. **Seen** for 2,392 × 5 = 11,960.
- Baseline: among all integers, one factor of 5 exactly occurs at rate 4/25.

## T4. The eclipse total 11,959 against 11,960

- Values: the monuments' lunar units, Palenque 2,392 days = 81 months (Teeple via Fuls 2007), Copán 4,400 days = 149 months (Wikipedia), Coba six months = 177 days (Fuls 2007); the codex table length 405 months (Wikipedia, Maya astronomy).
- Computation: 405 months under each unit, as an exact rational.
- **Seen**: under the Palenque unit 405 months is exactly 11,960, and under the Copán unit it is 11,959 and 109/149. Reported as an observation.
- Further prediction (not seen): the six-month counter (Glyph C, mod 6) ends the 405-month table at a half turn, 3 mod 6, and the Palenque unit of 81 months also ends at 3 mod 6.

## T5. Glyph G, the night lane, and the 9 against 13 question

- Rule: G = n mod 9, with G9 written where n ≡ 0 mod 9 (anchored by Coba Stela 1, G9 at the creation date).
- Values: Tortuguero, G7 explicitly written for 9.11.16.8.18 (Monument 6) and computed by the source for 9.8.19.9.16.
- Prediction: both are 7 mod 9 under the 9-night rule; a 13-night rule (the June 10 document) cannot give both the same night. **Seen** for both (hand arithmetic while reading).
- Baseline: 1/9 for each date, so 1/81 for both by chance.
- Further prediction (not seen): 819 = 9 × 7 × 13 needs the 9; with 13 nights the night lane and the coefficient lane close together at 13 × 7 = 91, not 819.

## T6. The 819-day stations

- Values: the station base 12.19.19.17.17 1 Kaban 5 Kumk'u; Palenque Temple XIX bench 12.9.19.14.5 1 Chikchan 18 Ch'en; Xultun Number A (column top 1 Kaban).
- Prediction: each carved station is n ≡ −3 mod 819 and carries coefficient 1, because 819 ≡ 0 mod 13. **Seen** for the base (the source states it).
- Baseline: 1/819 per date.
- Further prediction (not seen): the four-station closure 4 × 819 holds the coefficient lane and moves the sign lane by 16 (−4); the four-year closure 4 × 365 holds the sign lane and moves the coefficient lane by 4; their joint closure is Xultun Number A.
- Colour test (not seen): the four 819 colours (red east, white north, black west, yellow south; Wikipedia) against the codex's measured classes. Prediction: red, white and black are present as codex classes on most pages and yellow is not; F25–F28 (the four carrier pages, which Berlin and Kelley 1961 tie to the 819 scheme) do not differ from one another by dominant colour.

## T7. Codex long numbers that share stations with monument dates

- Values: the codex's era date with a string of 13s (Dresden p. 52, Callaway via Gronemeyer and MacLeod 2010); the serpent base 9 K'an 12 K'ayab and the serpent distance 4.6.11.10.7.2 (Thompson 1950, App. IV); serpent number 3a 10.4.6.15.14 3 Ix 7 Pax (Grofe 2011); the ring number 7.2.14.19, ring base 12.12.17.3.1 13 Imix 9 Wo, distance 10.13.13.3.2 and target 10.6.10.6.3 13 Ak'bal 1 K'ank'in (Wikipedia); the eclipse entry 9.16.4.10.8 (Wikipedia); 10.19.6.1.8 (Wikipedia).
- Predictions: (a) the codex era date and the monument era dates (Coba St. 1, Quiriguá St. C) are one station on every lane; (b) the codex's carved Calendar Rounds agree with their magnitudes as in T1; (c) exploratory, no prediction of excess: count codex dates on an 819 station, on G9, and at 0 or 36 mod 37.
- Baseline for (c): 1/819, 1/9, 2/37 per value.

## T8. The 73 lane on the deep-time stelae (Quiriguá D and F)

- Values: Quiriguá Stela F (13 kinchiltuns at 1 Ahau 13 Yaxkin) and Stela D (13 kinchiltuns at 7 Ahau 3 Pop), with Thompson's distance numbers.
- Prediction: the carved haab position of each target is the one the magnitude gives (Thompson's "1 in 73" each).
- Baseline: 1/73 each.

## T9. Strings of 13s

- Values: Coba Stela 1 (twenty 13s, then 0.0.0.0), Yaxchilan Hieroglyphic Stairway 2 Step VII (eight 13s above 9.15.13.6.9), Dresden p. 52 (thirteen 13s).
- Prediction: any string of 13s is 0 mod 13, so it never moves the coefficient lane; with the lowest places 0 it is also 0 mod 20, so it holds both lanes. Exploratory: its residues mod 365, 73, 9, 819 and 37.

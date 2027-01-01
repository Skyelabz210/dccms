# Two Shells, Four Rounds: the Venus Correction on the Star Lift

Prepared for Anthony "Acid" Diaz (Skyelabz210), 31 December 2026. The discovery and the star lift are his. The proofs, page readings and tests written here are Claude's, for him to rule on.

## 1. The discovery

The Venus table of the Dresden Codex keeps itself on the day 1 Ahau with a correction of 2,340 days. The discovery is that **2,340 is a whole number of turns of the shell 36: 2,340 = 36 x 65**. The correction moves the winding and leaves the seat where it was.

Working it through on the current star lift, with both neighbours of the shell, shows why, and shows more:

- **The correction is a law, not a choice.** On the Venus shell 584, dropping one Venus round and one day is a step of 585, the shell's upper neighbour. That step leaves the neighbour's reading still and moves the seat by one. The 260-day count comes home on every fourth step, and 4 x 585 = 2,340.
- **The Calendar Round is the same law on the shell 364.** There the step is 365, the year. The 260 comes home on the fifty-second step, and 52 x 365 = 18,980.
- **Three day counts pick both shells.** Put in only 260, 360 and 365. Look for the least shell that carries them between itself and its upper neighbour. For 260 and 365 it is 364. For 260 and 360 it is 584, and 365 then fits with nothing left over: 584 x 585 = 341,640 is exactly the least common round of all three. No Venus number goes in.

So 260, 360 and 365 give the shells 364 and 584, and those two shells give four rounds: **1,820, 18,980, 37,960 and 2,340**. All four are working numbers of the Codex.

| shell | step on the shell | 260 comes home | step on its neighbour | 260 comes home |
|---|---|---|---|---|
| 364 | 364 days | 5 steps, 1,820 | 365 days | 52 steps, 18,980 |
| 584 | 584 days | 65 steps, 37,960 | 585 days | 4 steps, 2,340 |

## 2. The read

A number X on a shell P has a seat and a winding: X = g + P K. The two neighbours of the shell read K by one subtraction each. Write u for X read on P - 1 and v for X read on P + 1. Then

- upper neighbour: K = g - v, read mod P + 1
- lower neighbour: K = u - g, read mod P - 1

K is read where it is asked for and is never stored. The two readings check each other.

**The null step.** Add or drop P + 1 days. Since P + 1 = 1 + P and P + 1 = 2 + (P - 1), the reading v stays exactly where it is, the seat g moves by 1, and u moves by 2. This is the step that the correction is made of. In the record these reads are theorems `lower_flank_read`, `upper_flank_read` and `null_coordinates` of `FlankSpacetime.lean`, on the 29 December branch of Theory-of-the-One.

## 3. The law

Let T be a day count, here 260. Let P be a period with T | P(P + 1). Write s for the part of T that divides P, and f for the part that divides P + 1. Neighbours share no factor, so T = s f.

**Split.** Drop a rounds of P and b more days. The count T is kept exactly when s divides b and a = b mod f.

*Proof.* The days dropped are Pa + b. Modulo s, P reads 0, which leaves b = 0. Modulo f, P reads -1, which leaves a = b. Since s and f share no factor, both together are the same as T | Pa + b.

**What follows.**

1. The least day correction is s, and it is taken with s rounds. Rounds and days are equal, so the correction is s null steps, s(P + 1) days.
2. s(P + 1) = lcm(T, P + 1). *Proof.* P + 1 = f v, and v shares no factor with s because s divides P. The least common round of s f and f v is s f v.
3. The two rounds of a shell, lcm(T, P) and lcm(T, P + 1), multiply to T P(P + 1), and their own least common round is P(P + 1), one rung of the star tower.

**Venus.** P = 584 and T = 260. Then 4 divides 584 and 65 divides 585, so s = 4 and f = 65. One, two or three days can never keep 1 Ahau. Four can, and only with 4 rounds dropped (or 4 + 65, and so on). From the great cycle of 65 rounds, 37,960 days, that leaves 61 rounds less 4 days, 35,620. Twice gives 57 rounds less 8 days, 33,280.

**The year.** P = 364 and T = 260. Then 52 divides 364 and 5 divides 365, so s = 52 and f = 5, and the correction is 52 x 365 = 18,980. With the 20 day signs alone in place of 260, the same shell gives 4 | 5 and four steps of 365: the four year bearers.

The first list of predictions had 364 on the wrong side, as a period without the lock. The run said otherwise, and the Calendar Round came out of that miss. The first list and its log are in the pack as they fell.

## 4. Why these shells

lcm(260, 360) = 4,680 = 8 x 585. The number 585 is one more than a multiple of 8, so a shell with 8 on itself and 585 on its neighbour is 585 - 1 = 584. And 584 = 8 x 73. The 73 that the year 365 = 5 x 73 needs is already there.

| count | part on 584 | part on 585 |
|---|---|---|
| 260 | 4 | 65 |
| 360 | 8 | 45 |
| 365 | 73 | 5 |

The shell 584 has this kind of lock with 20, 260, 360, 365 and 780 all at once. No other period under 1,000 does it for 260, 360 and 365 together.

In the same way 365 is one more than a multiple of 52, so 260 and 365 give 365 - 1 = 364.

**How often would that happen by chance?** Take every pair with the first count from 240 to 280 and the second from 340 to 380. Of 1,681 pairs, one gives a least shell of 583, 584 or 585: the pair 260 and 360. Take every triple with the third count from 361 to 369. Of 7,749 triples, one fills such a rung exactly: 260, 360, 365.

**A second look, from the other side.** Take every shell from 100 to 1,000 and ask whether both of its rounds are on a list of twelve day periods named in the sources. Of 901 shells, two pass: 364 and 584.

## 5. Where 36 comes from

The correction is s(P + 1) = 4 x 585. Of the 585, the part 65 already belongs to the 260. What is left is 4 x 9 = 36.

- 36 = lcm(260, 585) / gcd(260, 585).
- 65 = 5 x 13 is the lock, on lanes 5 and 13. 36 is the rest, on lanes 2 and 3. They share no factor.
- 36 is the only divisor of 2,340 that leaves exactly the lock behind.

One great cycle and one correction then read on two shells in opposite ways. Write X = n x 37,960 - j x 2,340, for n great cycles and j corrections.

| shell | seat reads | neighbour or winding reads |
|---|---|---|
| 584 | j: the seat is -4j | n: the 585 reading is 65 x (8n mod 9) |
| 36 | n: the seat is 16n mod 36 | j: the winding moves -65 for each |

On 36 a correction is pure winding, which is the discovery as first seen. On 584 a correction is pure seat. All 1,314 combinations of n mod 9 and j mod 146 give 1,314 different numbers, and both reads return every one.

## 6. On the pages

**Page 24.** The second row from the top holds four numbers, right to left. Each stands over a red zero and 1 Ahau.

![F24, the row of four numbers. Crop x 305 to 625, y 320 to 620 of the unaltered page image, sha256 58654a8d...](images/crop_F24_x305-625_y320-620.png)

| written | days | great cycles n | corrections j | Venus rounds and days |
|---|---|---|---|---|
| 1.5.5.0 | 9,100 | see section 7 | | |
| 4.12.8.0 | 33,280 | 1 | 2 | 57 less 8 |
| 9.11.7.0 | 68,900 | 2 | 3 | 118 less 12 |
| 1.5.14.4.0 | 185,120 | 5 | 2 | 317 less 8 |

The three offsets from whole great cycles are 4,680, 7,020 and 4,680. Their greatest common part is 2,340, so the page gives the unit by itself. Three of four multiples of 260 landing on j from 0 to 3 has a chance of 1 in 12,411, and 1 in 1,118 if j may run from -4 to 4.

**Page 50.** The three month rows of the last column read 13 Mac, 18 Kayab and 3 Xul. With 18 Uo on page 24 they are the four starting places of the table. A great cycle is a whole number of years, so the year count sees only j, and each correction moves it by 215 places.

| start | place in the year | corrections j | step from the one before |
|---|---|---|---|
| 18 Kayab | 338 | 0 | |
| 18 Uo | 38 | 2 | 33,280 days |
| 13 Mac | 253 | 3 | 35,620 days |
| 3 Xul | 103 | 4 | 35,620 days |

This is where 35,620 lives. It is not written as a numeral on page 24. It is the step between the last three starting places, twice. The chance that three other places of the 73 all fall in j = 1 to 4 is 1 in 14,910.

![F50. Unaltered page image, sha256 97f93a32...](images/F50_wdl11621_pdf53.jpg)

**Pages 30 to 33, bottom register.** Here the null step is laid out as a table. Page 30 has four columns of five day signs under a red 11. Nine rain gods follow, each with a black 13 and a red 11.

![F30. Unaltered page image, sha256 3d3a62de...](images/F30_wdl11621_pdf33.jpg)

- Nine stations of 13 days are one row, 117 days.
- Five rows are one column, 585 days: one null step of Venus.
- Four columns are the whole table, 2,340 days: the four steps that bring the 260 home.

At the head of column c the seat on 584 is c, the reading on 585 is unmoved, and the 260 reads 0, 65, 130, 195 and then 0. In each row of signs, read across the four columns, the 36 stops visit all 36 seats of the shell 36 once. So 36 = 9 stations x 4 columns and 65 = 5 rows x 13 days are the table's own factors. Tables with 7, 8, 10 or 11 stations were run as controls, and none of them gives columns of 585 days with all twenty signs.

The row is a null step too: 117 = 116 + 1, on the shell of 116 days, which the literature connects with Mercury.

Lounsbury had the arithmetic of this table as 13 x 9 x 5 x 4, and he noted that 585, one day more than the Venus round, was apparently a reckoning number of its own. What the lift adds is what the four columns do.

**Page 24, lower left.** The long number 9.9.16.0.0 = 1,366,560 is four rungs, 4 x 584 x 585. On the shell 584 its winding is 2,340.

**Page 32, top.** The 364-day shell has its own table here. The numbers climb by 91, and 5.1 stands over Akbal for 1,820, with the last zero left out, then 10.2 for 3,640. The page image is in the pack.

## 7. The first number in the row

1.5.5.0 = 9,100 has had more than one reading. As written it is 35 x 260, and it decodes as four great cycles less 61 corrections, which is also Aldana's reading after Lounsbury. Thompson amended it to 1.6.0.0 = 9,360 in 1935. The lift gives that amendment a reason:

- 9,360 is exactly four corrections, 4 x 2,340: the whole way between 18 Kayab and 3 Xul, the first and last starting places. Forstemann had already given 9,360 days for that interval in 1906.
- 9,360 is 16 Venus rounds and 16 days, sixteen null steps.
- 9,360 is also Lounsbury's short eclipse round, 317 moons less 1.1967 days.
- 72 numbers lie within two brush strokes of 1.5.5.0. Of the 78 numbers made from up to five great cycles and up to six corrections either way, one is among them: 9,360.

One dot or one bar too many always disturbs the 1 Ahau, because 13 divides none of the stroke values. So a single slip is ruled out, and the test in section 10 looks for two.

## 8. On the Safe Basis

All of this was run on the shell 30,030 with its lanes 2, 3, 5, 7, 11 and 13 and the corrected lift's two seated trays, 5 x 30,029 and 13 x 30,031. Every number was loaded once as its own source.

- Both seated trays read the same winding for every number, for instance 45 for 1,366,560.
- Lanes 5 and 13, the two seats, read 0 on every number of the row. They are the 260's lock.
- A correction moves lanes 7 and 11 and no others.
- The four controls of the instance contract refuse what they should, and so do five mutants made on the page's own readings, such as a tray stepped alone or a reading taken from another number.

## 9. With the cylindrical prime spectrum

The white paper has 36 x 37 = 11 x 11 x 11 + 1 and 73 = 2 x 36 + 1. The Venus work meets it at these points:

- **36** is the correction with the lock taken out. It is not brought in from outside.
- **73** sits on the shell 584 = 8 x 73 and on the neighbour of 364, 365 = 5 x 73. It changes sides between the two shells, and that is why the year fits on both.
- **5 and 13** are the lock, and they are also the seats of the corrected lift.
- **7 and 11** are the lanes where a correction can be seen.
- **8** is the seat on 36 shared by 584, 11,960 and 18,980. 73 reads 1 on 36 and 260 reads 8, so 8 x 73 and 260 x 73 read 8, and so does 46 x 260 because 46 reads 1 on 9.
- **37** marks the seam of the Calendar Round and the Saros: 18,981 = 37 x 513 and 6,586 = 37 x 178, and 37 is their greatest common part.

The white paper reads the winding from the upper neighbour, 37. The lower neighbour, 35, was run here over all 46,620 numbers of 35 x 36 x 37 and gives the same winding.

## 10. Friction, each with its test

| point | test | passes when |
|---|---|---|
| The first number is written 9,100 | F1: look at 1.5.5.0 on the library's largest scan, in single colour channels | a second dot, or a painted-out bar, shows in the 360 or the 20 place |
| 9,100 is also 25 x 364, and one multiple of 260 in seven is a multiple of 364 | F2: collect every distance number of the Codex and count those that fit 364 and those that fit j up to 6 | one reading beats the other at 1 in 100 |
| The 1 in 1,681 was counted after the shell was known | F3: have someone who has not seen this pack list the Maya day periods from Thompson 1972, then rerun the scan | 364 and 584 are again the only shells with both rounds on the list |
| The sky's Venus round averages 583.9214, not 583.92 | F4: run the 4 to 1 schedule on first morning visibility, not on conjunctions | the mean drift over 301 rounds stays under one day |
| Teeple said 4 to 1 fits, and that this does not tell us the Maya used it | F5: date the four starting places and read the ratio they give | the steps 2, 1, 1 fall where Venus needs them |
| Forstemann read the last sign of page 48 as 7 x 18,980 = 132,860, the rung 364 x 365 | F6: check that sign and its prefix against a current catalogue | the sign still reads as the Calendar Round |
| Mercury 116, Mars 780, Jupiter 399 and Saturn 378 show no such lock with any of eleven counts tried | F7: run the whole multiples of those rounds that the Codex tables use | a multiple locks with the count written on its own page |
| The 819-day count has the lock, 13 on itself and 20 on its neighbour | F8: test the dated 819-day stations for steps of 820 | steps of 13 x 820 = 10,660 appear above chance |

The order is F1 and F3 first, since each stands alone. F4 leads to F5. F2 waits for F1. F6, F7 and F8 carry the law to other pages.

**The schedule on the sky.** Four rounds of 35,620 and one of 33,280 make 301 Venus rounds in 175,760 days. At a mean of 583.92 the sky is 0.08 day short of that. At 583.9214 it is 0.34 day over. On 387 conjunctions from the DE441 ephemeris, 618 to 1237 CE, the 86 spans of 301 rounds average 0.36 day over, with single spans from 2.59 short to 2.25 over. With no correction the table slips 5.1 days in every 65 rounds. The exact 43 to 11 schedule belongs to the mean 583.92. At 583.9214 the balance is 4.43 to 1.

**The Moon.** The restart that has a page behind it is Lounsbury's: ten rounds of 11,960 and one of 9,360, which is 4,367 moons to within 0.0815 day. The Saros and Inex restart is sound arithmetic, with 0.024036 day left at the node, and no page was found for it.

## 11. What holds

| statement | how it stands |
|---|---|
| The split, the null step, s(P + 1) = lcm(T, P + 1), the rung | proved here, and run on 10,535 pairs of T and P with no miss |
| 260, 360 and 365 give the shells 364 and 584, and 584 x 585 exactly | proved here for the split, and run from 1 upward for "least" |
| The numbers of page 24 and the months of page 50 | read on the page images, and the same in Teeple, Thompson, Lounsbury and Aldana |
| The columns of pages 30 to 33 are four null steps | the arithmetic is exact and the layout is read on the images; that the scribe meant it so is Claude's reading, and Anthony's to rule on |
| 1.5.5.0 stands for 1.6.0.0 | working hypothesis, test F1 |

**Known before, and new here.** 2,340 as the correction, 4 x 585, 341,640 = 584 x 585 and the 364-day tables are in the literature named in SOURCES. The read through the two neighbours of a shell is the star lift's. It turns those separate numbers into one law with two shells.

## 12. What comes next

1. F1 on the large scan, then F3.
2. The same law for the other counts: 117 with 116, 819 with 820, and 2,392 of the Moon table.
3. The law in Lean beside the existing two-neighbour proofs. The split and the least common round need only the core library.
4. The corrected lift at page level: the red and black rows of pages 46 to 50 read as seat and neighbour on 584.

The exact output of every run is in OUTPUTS.md. The sources, with what each one says, are in SOURCES.md. The changes to earlier text are in CORRECTIONS.md.

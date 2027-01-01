# Exact outputs

Every line below is as the scripts printed it.

## s1_machine.py

```
trays: (260, 365, 584, 819, 242, 583, 585, 35, 36, 2340, 150145, 390403) with 37 declared, lanes 17 and 19 on top, one tower rung
  control distinct_primary_tuples : 30030
  control T05_incompatible_pair : REJECTED by T05 (all gates fired: ['T03f', 'T05'])
  control T08b_single_tray_step : REJECTED by T05 (all gates fired: ['T03f', 'T05'])
  control O8_foreign_coprime_splice : REJECTED by O8 (all gates fired: ['O8', 'Tower'])
  control T03f_off_by_one_defect : 4414/4414 REJECTED BY T03f over rails [37, 30031]
  control oracle_tested_targets : [2, 3, 6, 11, 22, 33, 35, 36, 37, 53, 66, 73, 74, 106, 111, 146, 159, 219, 222, 242, 260, 292, 318, 365, 407, 438, 583, 584, 585, 803, 819, 876, 1961, ...
  control oracle_samples : 1707 (854 negative)
  control oracle_unreadable_refused : [16, 17, 19, 23, 25]
  control oracle_skipped_unreadable : []
  static check of the machine module: True
  static check of this script: True

WRITTEN NUMBERS, READ THROUGH THE TRAYS
number     | on 584: seat -> j | 585: value -> n | winding 584 (up/low) | on 36: seat -> n | winding 36 mod 37 | shell 30,030: g, K (low tray/high tray) | lanes 2 3 5 7 11 13
    33,280 |  576 ->   2 |  520 -> 1 |   56/56   | 16 -> 1 | 36 |   3250, 1/1 | (0, 1, 0, 2, 5, 0)  [page F24]
PASS 33,280 decodes  n = 1 mod 9, j = 2 mod 146, K = 1 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
    68,900 |  572 ->   3 |  455 -> 2 |  117/117  | 32 -> 2 | 26 |   8840, 2/2 | (0, 2, 0, 6, 7, 0)  [page F24]
PASS 68,900 decodes  n = 2 mod 9, j = 3 mod 146, K = 2 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
   185,120 |  576 ->   2 |  260 -> 5 |  316/316  |  8 -> 5 | 36 |   4940, 6/6 | (0, 2, 0, 5, 1, 0)  [page F24]
PASS 185,120 decodes  n = 5 mod 9, j = 2 mod 146, K = 6 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
     9,100 |  340 ->  61 |  325 -> 4 |   15/15   | 28 -> 4 | 30 |   9100, 0/0 | (0, 1, 0, 0, 3, 0)  [page F24]
PASS 9,100 decodes  n = 4 mod 9, j = 61 mod 146, K = 0 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
    37,960 |    0 ->   0 |  520 -> 1 |   65/65   | 16 -> 1 | 18 |   7930, 1/1 | (0, 1, 0, 6, 10, 0)  [page F24]
PASS 37,960 decodes  n = 1 mod 9, j = 0 mod 146, K = 1 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
 1,366,560 |    0 ->   0 |    0 -> 0 |    0/8    |  0 -> 0 | 35 |  15210, 45/45 | (0, 0, 0, 6, 8, 0)  [page F24]
PASS 1,366,560 decodes  n = 0 mod 9, j = 0 mod 146, K = 45 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
    35,620 |  580 ->   1 |  520 -> 1 |   60/60   | 16 -> 1 | 27 |   5590, 1/1 | (0, 1, 0, 4, 2, 0)  [derived, not on the page]
PASS 35,620 decodes  n = 1 mod 9, j = 1 mod 146, K = 1 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
     9,360 |   16 -> 142 |    0 -> 0 |   16/16   |  0 -> 0 |  1 |   9360, 0/0 | (0, 0, 0, 1, 10, 0)  [Thompson's amendment of 9,100]
PASS 9,360 decodes  n = 0 mod 9, j = 142 mod 146, K = 0 on both seated trays, 260 reads 0, lanes 5 and 13 read 0
     2,340 |    4 -> 145 |    0 -> 0 |    4/4    |  0 -> 0 | 28 |   2340, 0/0 | (0, 0, 0, 2, 8, 0)  [one correction]
PASS 2,340 decodes  n = 0 mod 9, j = 145 mod 146, K = 0 on both seated trays, 260 reads 0, lanes 5 and 13 read 0

ONE CORRECTION, FOUR NULL STEPS OF 585, ON THE LIVE TRAYS (from one great cycle, 37,960)
  after 1 steps: seat584 583, 585 reads 520, 260 reads 195, seat36  7, winding36  2, lanes (1, 1, 0, 2, 8, 0)
PASS step 1  seat -1, upper neighbour still, lower neighbour -2
  after 2 steps: seat584 582, 585 reads 520, 260 reads 130, seat36 34, winding36 22, lanes (0, 1, 0, 5, 6, 0)
PASS step 2  seat -1, upper neighbour still, lower neighbour -2
  after 3 steps: seat584 581, 585 reads 520, 260 reads  65, seat36 25, winding36  6, lanes (1, 1, 0, 1, 4, 0)
PASS step 3  seat -1, upper neighbour still, lower neighbour -2
  after 4 steps: seat584 580, 585 reads 520, 260 reads   0, seat36 16, winding36 27, lanes (0, 1, 0, 4, 2, 0)   <- 1 Ahau again
PASS step 4  seat -1, upper neighbour still, lower neighbour -2
  after 5 steps: seat584 579, 585 reads 520, 260 reads 195, seat36  7, winding36 11, lanes (1, 1, 0, 0, 0, 0)
PASS step 5  seat -1, upper neighbour still, lower neighbour -2
  after 6 steps: seat584 578, 585 reads 520, 260 reads 130, seat36 34, winding36 31, lanes (0, 1, 0, 3, 9, 0)
PASS step 6  seat -1, upper neighbour still, lower neighbour -2
  after 7 steps: seat584 577, 585 reads 520, 260 reads  65, seat36 25, winding36 15, lanes (1, 1, 0, 6, 7, 0)
PASS step 7  seat -1, upper neighbour still, lower neighbour -2
  after 8 steps: seat584 576, 585 reads 520, 260 reads   0, seat36 16, winding36 36, lanes (0, 1, 0, 2, 5, 0)   <- 1 Ahau again
PASS step 8  seat -1, upper neighbour still, lower neighbour -2
PASS one correction moves lanes 7 and 11 only  (0, 1, 0, 6, 10, 0) -> (0, 1, 0, 4, 2, 0)

MONTH POSITIONS (365 tray). Place = 20 x month + day, 0 Pop = 0; the table's base is 18 Kayab = 338
  j = 0: place 338 = 18 Kayab
PASS j = 0
  j = 1: place 188 = 8 Yax
PASS j = 1
  j = 2: place  38 = 18 Uo
PASS j = 2
  j = 3: place 253 = 13 Mac
PASS j = 3
  j = 4: place 103 = 3 Xul
PASS j = 4
  j = 5: place 318 = 18 Pax
  j = 6: place 168 = 8 Chen
PASS j = 6

MUTANTS ON THESE READINGS (each must be refused)
PASS tray 584 stepped alone by one correction day  refused: gate 4 (T05): sisters 365 and 584 out of lock mod 73 [also fired: T03f]
PASS tray 585 stepped alone by one null step on 584  refused: gate 4 (T05): sister 585 out of lock mod 195 [also fired: T03f]
PASS lane 13 off by one  refused: gate 4 (T05): lane 13 disagrees with shell reading
PASS low seated tray from 35,620  refused: gate 4 (O8): SameSource / event (Lane 1) binding failed [also fired: T03f]
PASS low seated tray from 35,620 with the page's label  refused: gate 4 (T03f): defect D_150145 != 0 (no common winding E in (0, -1))

RESULT: ALL PASS
```

## s2_route.py

```
seed 13295870867349

Q1  split theorem, every count T from 2 to 200, every period P from 2 to 700 with T | P(P + 1)
PASS Q1  10535 pairs (T, P), 538999 solutions (a, b), set equality in every one
PASS Q1 mutant a = -b  fails in 6189 of 6189
PASS Q1 addition (found while writing this run): equal counts  139101 pairs: dropping gcd(P,T) rounds and gcd(P,T) days closes T exactly when T | P(P + 1)

Q2  Venus against 260
PASS Q2  67600 pairs tried, 260 close the 260; days used [0, 4, 8, 12, 16, 20] ...
  drop  1 days with a = [] rounds
  drop  2 days with a = [] rounds
  drop  3 days with a = [] rounds
  drop  4 days with a = [4, 69, 134, 199] rounds
  drop  8 days with a = [8, 73, 138, 203] rounds
  drop 12 days with a = [12, 77, 142, 207] rounds

Q3  null step 585 over the whole rung 584 x 585
PASS Q3  341640 of 341640
PASS Q3 mutants 584 and 583  0 and 0 of 341640 keep the upper neighbour

Q4  where 36 comes from
PASS Q4  36 = lcm(260,585)/gcd(260,585) = 4 x 585/65; 36 divisors of 2,340 searched

Q5  two readings of n GC - j CF
PASS Q5  1314 classes, 1314 different numbers = every multiple of 260 below 341640
PASS Q5 far out  20,000 random n and j up to a thousand million each way: both neighbours give the winding, on 584 and on 36

Q6  the page's three offsets
PASS Q6 the page alone gives the unit  offsets [4680, 7020, 4680], greatest common part 2340
  control, j in 0..3: 36 of 1314 multiples of 260 = 2/73; three or more of four by chance = 2288/28398241 = 1 in 12411
  control, j in -4..4: 81 of 1314 multiples of 260 = 9/146; three or more of four by chance = 406053/454371856 = 1 in 1118
  nearest reading of 9,100: n, j = (4, 61) ; 9,100/260 = 35 ; 9,360/260 = 36 ; 9,360 = 4 corrections

Q7  month places
PASS Q7  places of 18 Kayab, 18 Uo, 13 Mac, 3 Xul read j = 0, 2, 3, 4; the 73 places are all different
  control: three of the other 72 places all inside j = 1..4: 4 of 59640 = 1 in 14910

Q8  closing rung
PASS Q8  the 260, 360 and 365 counts alone pick the shell 584; no Venus number goes in
  split: {260: (4, 65), 360: (8, 45), 365: (73, 5), 780: (4, 195), 2340: (4, 585), 2920: (584, 5)} (part on 584, part on 585)
  least shell closing each set, with what is left over (rung / lcm):
    (260,): 39, left over 6
    (365,): 145, left over 58
    (360,): 80, left over 18
    (260, 365): 364, left over 7
    (260, 360): 584, left over 73
    (360, 365): 584, left over 13
    (260, 360, 365): 584, left over 1
    (260, 364): 104, left over 6
    (260, 819): 819, left over 41
    (260, 360, 365, 780): 584, left over 1
    (260, 360, 365, 364): 53144, left over 1181
    (260, 360, 365, 819): 53144, left over 1181
    (260, 365, 584): 584, left over 9
  control, each period moved by up to 5: 10 of 1331 triples close on a product of two neighbours = 1 in 133
  control, each period moved by up to 10: 42 of 9261 triples close on a product of two neighbours = 1 in 220
  control, each period moved by up to 20: 291 of 68921 triples close on a product of two neighbours = 1 in 236
  control, each period moved by up to 40: 2058 of 531441 triples close on a product of two neighbours = 1 in 258

Q9  layout of F30c to F33c: 4 columns, 5 rows, 9 stations 13 days apart
  day-sign steps from Ahau at the head of each row: [[0, 17, 14, 11, 8], [5, 2, 19, 16, 13], [10, 7, 4, 1, 18], [15, 12, 9, 6, 3]]
PASS Q9  180 steps; all 20 day signs once; in each row the 36 stops visit all 36 seats once
PASS Q9 each column is one null step  column c sits at seat c of 584 with the 585 reading still; 260 comes home after the fourth column
PASS Q9 control, 7 stations  total 1820, signs met 20, column 455
PASS Q9 control, 8 stations  total 2080, signs met 5, column 520
PASS Q9 control, 10 stations  total 2600, signs met 2, column 650
PASS Q9 control, 11 stations  total 2860, signs met 20, column 715

Q11  the older 36/37 table repeats, and the lower neighbour 35 agrees
PASS Q11 table
PASS Q11 lower neighbour  every X below 46620: 37 and 35 each give the winding
PASS Q11 seam
  why three periods share seat 8 on 36: 73 mod 36 = 1 , 260 mod 36 = 8 , 46 mod 9 = 1 ; so 8 x 73, 260 x 73 and 46 x 260 all read 8: [8, 8, 8]

Q12  every divisor of 2,340 keeps its seat under a correction; which ones still tell the nine great cycles apart
PASS Q12  12 of 36: [9, 18, 36, 45, 90, 117, 180, 234, 468, 585, 1170, 2340]
  of these, coprime to the lock 65: [9, 18, 36] ; the largest is 36

Q13  other table periods against the 260
PASS Q13 classes  P mod 260 in [0, 39, 64, 104, 155, 195, 220, 259]
     584 Venus              least day step   4, rounds dropped   4, STAR LOCK 4 | 65, correction 2340
     585 null step          least day step  65, rounds dropped   3, no star lock
     819 819-day count      least day step  13, rounds dropped  13, STAR LOCK 13 | 20, correction 10660
     364 52 weeks           least day step  52, rounds dropped   2, STAR LOCK 52 | 5, correction 18980
     365 year               least day step   5, rounds dropped  47, no star lock
     360 tun                least day step  20, rounds dropped   5, no star lock
     177 eclipse half-year  least day step   1, rounds dropped  47, no star lock
     178                    least day step   2, rounds dropped 111, no star lock
     148                    least day step   4, rounds dropped   7, no star lock
    6585 Saros              least day step   5, rounds dropped   3, no star lock
   11960 eclipse table      least day step 260, rounds dropped   1, STAR LOCK 260 | 1, correction 3109860
     116 Mercury            least day step   4, rounds dropped  56, no star lock
     780 Mars               least day step 260, rounds dropped   1, STAR LOCK 260 | 1, correction 203060
     399 Jupiter            least day step   1, rounds dropped 101, no star lock
     378 Saturn             least day step   2, rounds dropped  11, no star lock
     117 9 x 13             least day step  13, rounds dropped  11, no star lock
    2920 8 years            least day step  20, rounds dropped   4, no star lock
   18980 Calendar Round     least day step 260, rounds dropped   1, STAR LOCK 260 | 1, correction 4935060
FAIL Q13 prediction
  periods up to 100,000 whose correction is 65-type shell 36, s x s x (P + 1) = 9,360: [584, 9359]
  control: 27 of 900 periods from 100 to 999 have the star lock at all

Q15  a slip of the brush against the 1 Ahau under the number
PASS Q15  one dot or one bar too many or too few in any place moves the 260 count
  whole-place changes that the 260 count cannot see: [260, 4680, 93600, 1872000] = 13 units in one place
  9,100 = [0, 1, 5, 5, 0]  9,360 = [0, 1, 6, 0, 0]  difference 260 = one 260

RESULT: 1 FAILED
```

## s3_followup.py

```
PASS R1  10535 of 10535; mutant s(P - 1) agrees in 0
  shell 364: 52 x 365 = 18980  lcm(260, 365) = 18980 = the Calendar Round
  shell 584:  4 x 585 = 2340   lcm(260, 585) = 2340 = the Venus correction
PASS R2  132860 of 132860 places; the 260 comes home after [52, 104] years
R3 pairs: 1 of 1681 give a least shell of 583, 584 or 585 = 1 in 1681: [(260, 360, 584)]
R3 triples closing exactly: 1 of 7749 = 1 in 7749: [(260, 360, 365)]
PASS R3 repeats
PASS R4  {9: 584, 13: 584, 20: 584, 117: 584, 819: 53144}
PASS R5  one multiple of 260 in 7 is also a multiple of 364
R6 one stroke, 1 Ahau kept: []
   within two strokes: 1.6.0.0 = 9360  n, j = (0, -4)
   within two strokes: 1.10.6.0 = 10920  n, j = (3, 44)
PASS R6  the one near number with a small j
RESULT: ALL PASS
```

## s4_closures.py

```
V1  the two closures of a shell
PASS V1  10535 of 10535 with the lock; without the lock the law fails in 128566 of 128566
  shell 364: seat closure 1820 = 5 x 364 = 7 x 260; neighbour closure 18980 = 52 x 365 = 73 x 260; rung 132860 = 364 x 365
  shell 584: seat closure 37960 = 65 x 584 = 146 x 260; neighbour closure 2340 = 4 x 585 = 9 x 260; rung 341640 = 584 x 585
PASS V1 values
  both rungs together: 1,820 and 2,340 meet at 16380 = 20 x 819 = 16380 ; 18,980 and 37,960 at 37960

V2  scan of 901 shells against the fixed list
PASS V2  both closures on the list: [364, 584]; at least one: 56 of 901

V3  the first number of the row
PASS V3 base row  18 Kayab less 9,360 days = 3 Xul; four corrections; sixteen null steps; 36 rounds of 260; the short eclipse cycle
PASS V3 brush  72 numbers within two strokes of 1.5.5.0, 78 small combinations, common: [(9360, (0, -4))]

V4  four of 35,620 and one of 33,280, 301 rounds (sky minus schedule, days)
  mean 583.92: 301 rounds -0.080000; one 61-round step -0.880000; one 57-round step +3.440000; balance 43/11 = +3.9091 long to one short; 65 plain rounds -5.200000
  mean 583.9214: 301 rounds +0.341400; one 61-round step -0.794600; one 57-round step +3.519800; balance 17599/3973 = +4.4297 long to one short; 65 plain rounds -5.109000
PASS V4 pasted figures
  DE441 inferior conjunctions, 65 rounds against 37960 days: least -6.055, mean -5.112, greatest -3.677 over 322 windows
  DE441 inferior conjunctions, 61 rounds against 35620 days: least -5.174, mean -0.790, greatest +3.708 over 326 windows
  DE441 inferior conjunctions, 57 rounds against 33280 days: least +1.551, mean +3.523, greatest +4.845 over 330 windows
  DE441 inferior conjunctions, 301 rounds against 175760 days: least -2.586, mean +0.360, greatest +2.254 over 86 windows
  mean round over all 387 conjunctions: +583.923136; balance +5.2542 long to one short
  best small schedules at that mean (long, short, days left per round x 1,000,000): [(21, 4, 7), (37, 7, 57), (26, 5, 99)] ; 4 to 1 gives 2869 ; no correction gives 76864

V5  the Moon
PASS V5 Lounsbury  4,367 moons less 128,960 days = +0.0815; 317 moons less 9,360 = +1.1967; 405 moons less 11,960 = -0.1115
PASS V5 Saros and Inex  node -0.024036 days over 1,655 moons; whole-day count 48,873: +0.124552; one Inex +0.003022, one Saros -0.036123
  16 Venus rounds of 584 less 9,360: -16 ; so 1.6.0.0 is 16 rounds and 16 days, and 317 moons less a day and a fifth

RESULT: ALL PASS
```

## s5_extra.py

```
S1  the row of F30c to F33c is itself a null step, one shell down
  shell 116: step 117, 260 comes home after 20 steps = 2340 days; one turn of the page has 20 rows of 117
  shell 584: step 585, 260 comes home after 4 steps = 2340 days; one turn of the page has 4 columns of 585
  117 x 5 = 585 ; seat on 116 after each row: [0, 1, 2, 3, 4, 5] with 117 reading {0}
  260 | 116 x 117 ? False  (4 | 116, 13 | 117, the 5 is missing: the five rows supply it, 585 = 5 x 117)

S2  the base row of the table as steps
  1 Ahau 18 Kayab -> 1 Ahau 18 Uo: 33280 days = 37,960 - 2 x 2,340
  1 Ahau 18 Uo -> 1 Ahau 13 Mac: 35620 days = 37,960 - 1 x 2,340
  1 Ahau 13 Mac -> 1 Ahau 3 Xul: 35620 days = 37,960 - 1 x 2,340

S3  the companion numbers of Lounsbury 1976, Table 1, on the two shells
  whole rounds of 260: ['24', '31aB', '43b', '45a', '51a', '58F up', '58F low', '63A', '70A up']
  whole rounds of 364: ['31aA', '31aB', '43b', '70A up']
  whole rounds of 365: ['24']
  whole rounds of 584: ['24']
  whole rounds of 585: ['24']
  whole rounds of 1820: ['31aB', '43b', '70A up']
  whole rounds of 2340: ['24']
  whole rounds of 18980: ['24']
  thirteen numbers of the table's first pages; chance gives 1 in m for each, so 13/364 of one for 364

S4  lane 11 on the shells
  mod 11: {36: 3, 116: 6, 364: 1, 365: 2, 584: 1, 585: 2, 260: 7, 360: 8, 2340: 8, 1820: 5}  363 = 3 x 11 x 11, 583 = 11 x 53
  shells with the 260 star lock up to 1,000 and their lane 11 reading: [(39, 6), (64, 9), (104, 5), (155, 1), (195, 8), (220, 0), (299, 2), (324, 5), (364, 1), (415, 8), (455, 4), (480, 7), (559, 9), (584, 1), (624, 8), (675, 4), (715, 0), (740, 3), (819, 5), (844, 8), (884, 4), (935, 0), (975, 7), (1000, 10)]
```

## s6_other_counts.py

```
period              counts with a true split lock (s and f both above 1): count: s on P | f on P + 1, step rounds s, days s(P + 1)
   116 Mercury        none
   117 9 x 13         none
   148 five moons     none
   177 six moons      none
   178 six moons      none
   260 day count      117: 13|9, 3393; 780: 260|3, 67860
   360 tun            none
   364 year of 364    20: 4|5, 1460; 260: 52|5, 18980
   365 year           none
   378 Saturn         none
   399 Jupiter        none
   584 Venus          20: 4|5, 2340; 260: 4|65, 2340; 360: 8|45, 4680; 365: 73|5, 42705; 780: 4|195, 2340
   780 Mars           none
   819 819 days       260: 13|20, 10660; 364: 91|4, 74620; 780: 39|20, 31980
  2392 81 moons       none
  2920 8 years        none
  6585 Saros          none
 11960 eclipse round  117: 13|9, 155493; 360: 40|9, 478440; 780: 260|3, 3109860
how many periods from 100 to 999 have a split lock with each count: {9: 0, 13: 0, 20: 90, 117: 15, 260: 21, 360: 17, 364: 16, 365: 6, 584: 2, 780: 17, 819: 6}
```

# Preregistration: the Venus correction on the star lift

Written 31 December 2026 before the scripts in `scripts/` were run. Readings and predictions are Claude's unless marked.
Marked [seen] where the number had already been worked out by hand or in the first look, so the run repeats it and is not a prediction.

Notation. T = 260, the day count. P = 584, the Venus shell. GC = 37,960 = 65 x 584. CF = 2,340.
A written interval is X = n GC - j CF. K is read by one subtraction on a neighbour of the shell, never stored.

Q1. Split theorem. Let s = gcd(P, T), f = gcd(P + 1, T), and T | P(P + 1). Then P a + b = 0 mod T exactly when s | b and a = b mod f.
    Proof. gcd(P, P + 1) = 1, so T = s f with s, f coprime. Mod s, P = 0, leaving b = 0. Mod f, P = -1, leaving a = b. CRT joins them.
    Check: every (P, T) with 2 <= T <= 200, 2 <= P <= 700 meeting the condition, every residue pair (a, b). Mutant: a = -b mod f must fail somewhere for every f > 2.
Q2. At Venus: s = 4, f = 65. The least day correction that keeps the 260 count is 4, and it is taken after 65 - 4 = 61 rounds. [seen]
    Check: all 67,600 pairs (a, b) mod 260 by brute force; the days 1, 2, 3 must have no a at all.
Q3. Null step. X -> X - 585 leaves X mod 585 fixed, moves X mod 584 by -1 and X mod 583 by -2.
    Proof: 585 = 584 + 1 = 583 + 2. Check: every X of one rung, 0 <= X < 584 x 585. Mutants: steps of 583 and 584 must not fix the upper neighbour.
Q4. Shell 36. CF = s (P + 1) = 36 x 65 with 36 = s (P + 1)/f = lcm(260, 585)/gcd(260, 585).
    36 is the only divisor H of 2,340 with gcd(H, 65) = 1 and 2,340/H = 65; it is the lanes-2-and-3 part, and 65 the lanes-5-and-13 part. [seen]
Q5. Two readings. For X = n GC - j CF:
    shell 584: X mod 584 = -4 j, X mod 585 = 65 (8 n mod 9). Shell 36: X mod 36 = 4 (4 n mod 9), and j moves only the winding, by -65 each.
    So the seat on 584 is the corrections and its upper neighbour the great cycles; on 36 it is the other way round.
    Check: all 1,314 classes (n mod 9, j mod 146) give 1,314 different multiples of 260 below 584 x 585, and both reads return them.
Q6. The four intervals read on page F24 decode as (n, j) = (1, 2), (2, 3), (5, 2), (4, 61). [seen; also Lounsbury and Aldana]
    Control: every multiple of 260 has some (n, j), so membership proves nothing by itself. What counts is small j. Chance of j in 0..3 for a multiple of 260 is 4/146; report the chance of 3 or more of 4.
Q7. The month positions read j by themselves. CF = 150 mod 365, so one correction moves the 365 count by 215.
    18 Kayab, 18 Uo, 13 Mac, 3 Xul must read j = 0, 2, 3, 4. [seen] Control: chance that three of the 72 other places fall in j = 1..4.
Q8. Closing rung. lcm(260, 360, 365) = 341,640 = 584 x 585. So 584 is the least M with 260, 360 and 365 all dividing M(M + 1), and nothing is left over. 1,366,560 = 4 rungs. [seen]
    Control: how often the lcm of three neighbouring periods is a product of two neighbours.
Q9. Page layout F30c to F33c. Counts read on the image: 4 columns x 5 rows of day signs, 9 black 13s. Prediction: each column is 585 days (the signs step by -3 down a column and the next head is 5 on),
    the 180 steps of 13 visit each of the 36 seats of shell 36 exactly 5 times, once per row, and 36 = 9 x 4, 65 = 5 x 13 are the page's own factors.
    Control: the same counts with 8 or 10 stations must not close on the 260 with 20 signs in 4 columns of 585.
Q10. The current lift. Shell cM at M = 30,030, trays 5(cM - 1) and 13(cM + 1), under the instance contract with its four controls.
    Every written number reads K the same from both trays; the lane parts mod 5 and mod 13 read 0 on every one; a correction moves lanes 7 and 11 only.
    Mutants: a tray stepped alone, a wrong lane, a foreign reading must be refused.
Q11. Comparison. The one-neighbour 36/37 table of the pasted analysis repeats exactly; the lower neighbour 35 gives the same winding wherever the two can be compared. [seen for 37]
Q12. Other shells. Of the divisors of 2,340, exactly those with 9 | H keep the seat under a correction and still tell the nine great cycles apart. Report the list, and where 36 stands in it.
Q13. Other table numbers. A period P carries the 260 across itself and its upper neighbour exactly when P is one of 8 classes mod 260. Prediction: 584 (4 | 65) and 819 (13 | 20) do; 364, 365, 177, 178, 148, 223 do not.
    The shell s(P + 1)/f equals 36 for how many P up to 100,000? Prediction: P = 584 is the only one in its own class.
Q14. Schedules. Under a declared mean m, four 61s and one 57 leave 301 m - 175,760. Report for 583.92, 583.9214 and the mean of the repository's DE441 run. [seen for 583.92]
Q15. One-stroke errors. The 1 Ahau under each number catches every slip of one dot or one bar in one place. The amendment 9,100 -> 9,360 needs two places.
Q16. The pasted Saros and Inex figures repeat exactly, with the one residual corrected.

KILL: one pair, class, read or control on the wrong side of any line above. A miss is recorded as it fell, with the reason and the next test.

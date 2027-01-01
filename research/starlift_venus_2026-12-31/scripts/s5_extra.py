"""Follow-up looks made after the third run. Not predictions: each line reports what is there and how often chance gives it."""
from math import gcd, lcm
print("S1  the row of F30c to F33c is itself a null step, one shell down")
for p, r in ((116, 5), (584, 4)):
    st = p + 1; k = lcm(260, st) // st
    print(f"  shell {p}: step {st}, 260 comes home after {k} steps = {k * st} days; one turn of the page has {'20 rows of 117' if p == 116 else '4 columns of 585'}")
print("  117 x 5 =", 117 * 5, "; seat on 116 after each row:", [117 * i % 116 for i in range(6)], "with 117 reading", {117 * i % 117 for i in range(6)})
print("  260 | 116 x 117 ?", 116 * 117 % 260 == 0, " (4 | 116, 13 | 117, the 5 is missing: the five rows supply it, 585 = 5 x 117)")
print("\nS2  the base row of the table as steps")
pl = {"18 Kayab": 338, "18 Uo": 38, "13 Mac": 253, "3 Xul": 103}; o = list(pl)
for a, b in zip(o, o[1:]):
    d = next(x for x in range(260, 37961, 260) if x % 365 == (pl[b] - pl[a]) % 365 and x % 260 == 0 and any(x == 37960 - 2340 * j for j in range(1, 17)))
    print(f"  1 Ahau {a} -> 1 Ahau {b}: {d} days = 37,960 - {(37960 - d) // 2340} x 2,340")
print("\nS3  the companion numbers of Lounsbury 1976, Table 1, on the two shells")
CN = {"24": 1366560, "31aA": 1272544, "31aB": 1268540, "31aC": 1538342, "43b": 1435980, "45a": 1278420, "51a": 1412840, "58F up": 1426360, "58F low": 1386580, "62E": 1272921, "63A": 1234220, "63C": 1535004, "70A up": 1394120}
for m in (260, 364, 365, 584, 585, 1820, 2340, 18980):
    h = [k for k, x in CN.items() if x % m == 0]; print(f"  whole rounds of {m}: {h}")
print("  thirteen numbers of the table's first pages; chance gives 1 in m for each, so 13/364 of one for 364")
print("\nS4  lane 11 on the shells"); print("  mod 11:", {x: x % 11 for x in (36, 116, 364, 365, 584, 585, 260, 360, 2340, 1820)}, " 363 = 3 x 11 x 11, 583 = 11 x 53")
print("  shells with the 260 star lock up to 1,000 and their lane 11 reading:", [(p, p % 11) for p in range(1, 1001) if p * (p + 1) % 260 == 0 and p % 260 not in (0, 259)])

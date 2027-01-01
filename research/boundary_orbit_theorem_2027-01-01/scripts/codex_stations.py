"""S1 to S5 on the one page-ordered Codex sequence in dccms: the 69 eclipse stations of leaves 53a to 58b
(research/dresden_theory_of_one_reading/data/stations_from_his_halfcycle_zip.csv). Each station's number is its own
written state, read as written, in page order; nothing is added up here.
Run: python3 -I codex_stations.py <path to stations_from_his_halfcycle_zip.csv>"""
import sys, os, hashlib, csv
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from bo_lib import M, B, lcm, rho, lag_pairs, kind
path = sys.argv[1]
print("stations file sha256", hashlib.sha256(open(path, 'rb').read()).hexdigest())
rows = list(csv.DictReader(open(path, newline='')))
print("stations:", len(rows), " first", rows[0]['leaf'], "col", rows[0]['column_0based'], " last", rows[-1]['leaf'], "col", rows[-1]['column_0based'])
def ints(col):
    out = []
    for r in rows:
        v = r[col].strip().strip('()')
        out.append(int(v) if v.lstrip('-').isdigit() else None)
    return out
L = lcm(260, 365, 584, 11960); P = lcm(L, M)
seqs = {"corrected_upper (running total, corrected)": ints('corrected_upper'),
        "transcribed_upper (running total as written)": ints('transcribed_upper'),
        "corrected_advance (177 / 148 / 178)": ints('corrected_advance'),
        "transcribed_coefficient (day number)": ints('transcribed_coefficient')}
for name, s in seqs.items():
    miss = sum(v is None for v in s)
    s2 = [v for v in s if v is not None]
    print(f"\n{name}: {len(s2)} numbers ({miss} blank or unread, left out)")
    for Rn, R in (("L = 873,080", L), ("P", P), ("1,679", 1679), ("37,960", 37960), ("11,960", 11960), ("584", 584), ("260", 260), ("13", 13)):
        n, first, conf = rho(s2, R)
        print(f"  mod {Rn:12s} distinct before first repeat {n:>3}  first repeat {str(first):10s}  confirmed (mu, lam) {conf}  "
              f"lag-44 pairs {len(lag_pairs(s2, R, 44))}  kind {kind(s2, R)[0] if R <= 20000 else 'n/a (R too large for the exhaustive a-search)'}")
orbit = [B(k) for k in range(69)]
print("\ncontrol: the boundary orbit cut to the same length, 69 terms, mod L:", rho(orbit, L), " lag-44 pairs", len(lag_pairs(orbit, L, 44)))
print("minimum lengths: S1 confirmation of (3, 44) needs 91 terms; S2 and S3 need 48")

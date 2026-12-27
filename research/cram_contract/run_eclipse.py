"""Section K rerun through the contract module. Usage: python3 -I run_eclipse.py <stations.csv>"""
import csv, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cram_contract import Config, State, run_controls, M, S6
from math import gcd

cfg = Config(sisters=(260, 365, 584, 819, 242, 11960, 36, 530), carried=(23, 37))
print("config: sisters", cfg.sisters, "carried", cfg.carried)
for a in cfg.sisters: print(f"  sister {a:>5}: d = {gcd(M, a):>4}  guards {[p for p in S6 if gcd(M, a) % p == 0]}")
print("  guarded lanes", cfg.guarded, " R =", cfg.R, " 23 readable:", cfg.readable(23), " 178 readable:", cfg.readable(178))
print("controls:", run_controls(cfg))

rows = list(csv.DictReader(open(sys.argv[1])))
# written states from his corrected upper row; the codex's own zero is the table start (the row counts from it)
st = [State.ingest(cfg, int(r['corrected_upper']), "dresden-eclipse", int(r['station'])) for r in rows]
adv = [int(r['corrected_advance']) for r in rows]          # his written advance per station
print("\nall", len(st), "stations admitted through the fail-closed lock")
x23 = [s.transduce(23) for s in st]
assert all(x23[i] == st[i].car[23].val for i in range(len(st))), "transduced 23 disagrees with the carried 23 register"
print("transduction to 23 (via sister 11,960) agrees with the carried 23 register at every station")
K36 = [(s.sis[36].val - s.car[37].val) % 37 for s in st]
six = [i for i in range(len(st)) if adv[i] in (177, 178)]; car = [i for i in six if adv[i] == 178]
num = [int(r['station']) for r in rows]
print("\n178 stations:", [num[i] for i in car], " station number mod 23:", [num[i] % 23 for i in car])
print("stations numbered 6 or 14 mod 23:", [num[i] for i in range(len(st)) if num[i] % 23 in (6, 14)])
blk = [st[22].boundary_X()] + [st[k + 22].boundary_X() - st[k - 1].boundary_X() for k in (23, 46)]
print("23-station blocks (boundary reads):", blk)
print("148 stations mod 23:", [num[i] % 23 for i in range(len(st)) if adv[i] == 148])
print("K36 at the 178s:", [K36[i] for i in car], "; other six-month stations with those values:",
      sum(1 for i in six if i not in car and K36[i] in {K36[j] for j in car}), "of", len(six) - len(car))
random.seed(11); obs = 0; cls = {K36[j] for j in car}
perm = []
for _ in range(20000):
    C = random.sample(six, len(car)); cc = {K36[j] for j in C}
    perm.append(sum(1 for i in six if i not in C and K36[i] in cc))
print("  permutation p:", sum(v <= obs for v in perm) / 20000)

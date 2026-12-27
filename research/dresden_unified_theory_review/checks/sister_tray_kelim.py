# Section H: rerun with his corrections. Register = the codex's own count register (its upper row writes the
# running total from its own zero: 177/157, 353, 502, 674, 856, 1033, 1211 ...), so every lane starts at 0 = the codex's zero.
# Held lanewise only; the integer is never formed. Primary tray {2,3,5,7,11,13} untouched.
# Sister trays, each used to READ the carry by K-Elimination:
#   S1 shell 36 / anchor 37 (36 = -1 mod 37):        K36  = (r36 - s37) mod 37
#   S2 shell 260 / anchor 261 (adjacent star pair):  K260 = (r260 - s261) mod 261
#   S3 shell 520 / anchor 23 (11,960 = 520 x 23):    K520 = (s23 - r520) * 520^-1 mod 23
# plus the Sqr shadow floor(r_p^2/p) on each Safe Basis lane.
import csv,sys,random
exec(open(__file__.rsplit('/',1)[0]+'/running_drift.py').read().split("consts=")[0])
MODS=(2,3,5,7,11,13,36,37,260,261,520,23)
L={m:0 for m in MODS}
u520=pow(520,-1,23)
K36=lambda L:(L[36]-L[37])%37
K260=lambda L:(L[260]-L[261])%261
K520=lambda L:((L[23]-L[520])*u520)%23
recs=[]
for k,s in enumerate(steps):
    before=dict(L)
    after={m:(L[m]+s%m)%m for m in MODS}          # lanewise step
    if s in(177,178):
        plain={m:(L[m]+177%m)%m for m in MODS}       # what a plain 177 would leave
        recs.append(dict(k=k+1,carry=s==178,
          dK36_177=(K36(plain)-K36(before))%37, dK260_177=(K260(plain)-K260(before))%261, dK520_177=(K520(plain)-K520(before))%23,
          dK36=(K36(after)-K36(before))%37, dK260=(K260(after)-K260(before))%261, dK520=(K520(after)-K520(before))%23,
          r36=before[36], r260=before[260], r520=before[520],
          **{f'sh{p}':(before[p]**2)//p for p in (2,3,5,7,11,13)}))
    L=after
# check K reads against the codex's own count (self-test only, not used in scoring)
idx=list(range(len(recs)));car=[i for i in idx if recs[i]['carry']]
feats=['dK36_177','dK260_177','dK520_177','r36','sh2','sh3','sh5','sh7','sh11','sh13']
random.seed(3)
print(f"{'read':10s} | classes at the 7 carries | non-carries sharing them /53 | perm p")
for f in feats:
    g=lambda i:recs[i][f]; cls={g(i) for i in car}
    obs=sum(1 for i in idx if i not in car and g(i) in cls)
    perms=[]
    for _ in range(20000):
        C=random.sample(idx,7);cc={g(i) for i in C};perms.append(sum(1 for i in idx if i not in C and g(i) in cc))
    print(f"{f:10s} | {sorted(cls)} | {obs} | {sum(x<=obs for x in perms)/2e4:.4f}")
print("per carry station: k, r36 before, dK36 under 177 vs actual, r260 before, dK260 177/actual, dK520 177/actual")
for i in car:
    r=recs[i];print(r['k'],r['r36'],(r['dK36_177'],r['dK36']),r['r260'],(r['dK260_177'],r['dK260']),(r['dK520_177'],r['dK520']))
from collections import Counter
print("dK36 under plain 177, all 60 steps:",Counter(r['dK36_177'] for r in recs),"  at carries:",Counter(recs[i]['dK36_177'] for i in car))
print("dK260 under plain 177, all 60:",Counter(r['dK260_177'] for r in recs),"  at carries:",Counter(recs[i]['dK260_177'] for i in car))
print("Bonferroni line for",len(feats),"reads:",0.05/len(feats))

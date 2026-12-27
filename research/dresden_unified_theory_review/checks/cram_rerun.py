"""Section I: everything rerun on his architecture.
Rules held throughout:
 - The register is held lanewise only. No total is formed on the number line; no Garner, no mixed radix, no floats.
 - Primary tray: the Safe Basis {2,3,5,7,11,13}, untouched.
 - Sister trays beside it (arbitrary moduli, phase-locked because every tray is stepped by the same station steps):
   codex schedule {260,365,584,819,242}, 36/37, 520/23 (11,960 = 520 x 23), and each adjacent anchor needed for a read.
 - Any magnitude is read by K-Elimination from one shell and one anchor: K = (s - r) * M^-1 mod A, value = r + M*K.
 - Start: the codex's own zero (its upper row writes the running count from the table's start).
 - Steps: his half-cycle transcription, each written step corrected by the two-lane K-Elimination read of the written
   dates (day-sign lane 20, coefficient lane 13, u = 2), as in the reading.
Usage: python3 -I cram_rerun.py <stations.csv> <eclipse_lanes.py>"""
import csv,sys,random
from fractions import Fraction as F
from math import comb
from collections import Counter
src=open(sys.argv[2]).read()
exec(src.split("rows = list")[0].split('"""',2)[2])          # SIGNS, rank(), coef() from the reading's own script
rows=list(csv.DictReader(open(sys.argv[1])))

class Tray:
    def __init__(s,mods,start=None): s.L={m:(start or {}).get(m,0)%m for m in mods}
    def add(s,v): s.L={m:(r+v%m)%m for m,r in s.L.items()}
    def copy(s): t=Tray([]); t.L=dict(s.L); return t
    def K(s,M,A): return ((s.L[A]-s.L[M])*pow(M,-1,A))%A          # K-Elimination
    def read(s,M,A): return s.L[M]+M*s.K(M,A)                     # magnitude in window [0, M*A)

# ---- steps from the written steps and the date lanes, by K-Elimination on (20,13) -------------------------
steps=[]
for i,cur in enumerate(rows):
    st=int(cur['transcribed_lower_step']) if cur['transcribed_lower_step'].lstrip('-').isdigit() else None
    if i==0: steps.append(st); continue
    p=rows[i-1]; c0,c1=coef(p['transcribed_coefficient']),coef(cur['transcribed_coefficient'])
    s0,s1=rank(p['transcribed_day']),rank(cur['transcribed_day'])
    if None in (c0,c1,s0,s1): steps.append(st); continue
    d=Tray([20,13]); d.L={20:(s1-s0-st)%20,13:(c1-c0-st)%13}
    disp=d.read(20,13); sg=disp-260 if disp>130 else disp
    steps.append(st if sg in (130,-130) else st+sg)
months=[5 if s==148 else 6 for s in steps]
print("steps:",dict(Counter(steps)),"stations:",len(steps))

SAFE=(2,3,5,7,11,13)
SIS=(260,261,365,366,584,585,819,820,242,243,36,37,520,23,73,1332,1333)
MODS=SAFE+SIS
# rate register: E = 81*Days - 2392*Months, the codex's own rate 11,960/405 = 2392/81, held with an offset 81*666
# so it stays inside the 36*37 = 1332 window; read by K-Elimination on 36/37. Error in days = (E-offset)/81.
OFF=81*8
cnt=Tray(MODS); rate=Tray((36,37)); rate.add(OFF)
recs=[]
for k,(s,m) in enumerate(zip(steps,months)):
    if s in (177,178):
        E=rate.read(36,37)-OFF
        p177=cnt.copy(); p177.add(177); act=cnt.copy(); act.add(s)
        r=dict(k=k+1,carry=s==178,E=E)
        for (M,A) in ((36,37),(260,261),(365,366),(584,585),(819,820),(242,243),(520,23)):
            r[f'dK{M}_177']=(p177.K(M,A)-cnt.K(M,A))%A; r[f'dK{M}_act']=(act.K(M,A)-cnt.K(M,A))%A
        for q in SAFE+(23,36,37,73,260): r[f'lane{q}']=cnt.L[q]
        for q in SAFE+(23,37): r[f'sh{q}']=(cnt.L[q]**2)//q
        r['K36']=cnt.K(36,37)
        recs.append(r)
    cnt.add(s); rate.add(81*s-2392*m)
print("end of table: count read on 1332/1333 =",cnt.read(1332,1333)," rate register error =",F(rate.read(36,37)-OFF,81),"day")

idx=list(range(len(recs))); car=[i for i in idx if recs[i]['carry']]
print("\n[D] running error (days) read by K-Elimination, at every six-month step: min",F(min(r['E'] for r in recs),81),"max",F(max(r['E'] for r in recs),81))
print("    error before each 178:",[(recs[i]['k'],str(F(recs[i]['E'],81))) for i in car])
beh=[i for i in idx if recs[i]['E']<0]
print(f"    steps behind: {len(beh)}/60; 178s while behind: {sum(1 for i in car if i in beh)}/7; chance all 7 behind = {comb(len(beh),7)/comb(60,7):.4f}")

print("\n[E] carry rules on the rate register (rate fixed from the codex's own 11,960/405 before scoring)")
for name,rule in (('R1 nearest',lambda E:abs(E+81*178-2392*6)<abs(E+81*177-2392*6)),
                  ('R2 never ahead',lambda E:E+81*178-2392*6<=0),
                  ('R3 never behind',lambda E:E+81*177-2392*6<0)):
    pred=[i for i in idx if rule(recs[i]['E'])]; h=len(set(pred)&set(car)); n=len(pred)
    P=sum(comb(7,j)*comb(53,n-j) for j in range(h,min(7,n)+1))/comb(60,n) if n else 1
    print(f"    {name}: predicted {n}, hits {h}/7, false alarms {n-h}, chance >= hits {P:.4f}")

print("\n[F,H] carry reads and lane states before each six-month step (20,000 random 7-subsets each)")
feats=[f for f in recs[0] if f not in('k','carry','E') and not f.endswith('_act')]
random.seed(5); out=[]
for f in feats:
    g=lambda i:recs[i][f]; cls={g(i) for i in car}
    obs=sum(1 for i in idx if i not in car and g(i) in cls)
    pr=[]
    for _ in range(20000):
        C=random.sample(idx,7); cc={g(i) for i in C}; pr.append(sum(1 for i in idx if i not in C and g(i) in cc))
    out.append((sum(x<=obs for x in pr)/2e4,f,sorted(cls),obs))
for p,f,cls,obs in sorted(out): print(f"    p={p:.4f} {f:12s} classes at the 178s {cls}  others sharing {obs}/53")
print("    reads tested:",len(feats)," line 0.05/n =",round(0.05/len(feats),5))
print("\n[H] does the 178 itself change any shell carry? (K jump under 177 vs the codex's step, at the 7 stations)")
for (M,A) in ((36,37),(260,261),(365,366),(584,585),(819,820),(242,243),(520,23)):
    diff=[recs[i]['k'] for i in car if recs[i][f'dK{M}_177']!=recs[i][f'dK{M}_act']]
    print(f"    {M}/{A}: stations where 178 changes K: {diff}")

# ---- date register: the day position, started from the table's first written date ---------------------
# station 1 writes 6 Kan after its step of 177; the start is read back lanewise: lanes 13 and 20 minus 177.
d0={13:(coef(rows[0]['transcribed_coefficient'])-177)%13, 20:(rank(rows[0]['transcribed_day'])-177)%20}
dt=Tray((13,20),d0); dpos=[]
for s in steps:
    dpos.append(dt.read(20,13)); dt.add(s)
six=[k for k,s in enumerate(steps) if s in(177,178)]
dp=[dpos[k] for k in six]
print("\n[date] day position (0-259, read by K-Elimination 20/13) before each 178:",[dp[i] for i in car])
g=lambda i:dp[i]; cls={g(i) for i in car}; obs=sum(1 for i in idx if i not in car and g(i) in cls)
pr=[]
for _ in range(20000):
    C=random.sample(idx,7); cc={g(i) for i in C}; pr.append(sum(1 for i in idx if i not in C and g(i) in cc))
print(f"    exact-class p = {sum(x<=obs for x in pr)/2e4:.4f}; date lanes at the 178s: coef {[ (dp[i]%13) for i in car]} sign {[dp[i]%20 for i in car]}")
for m in (4,5,13,20):
    c=Counter(dp[i]%m for i in car); n=Counter(dp[i]%m for i in idx if i not in car); print(f"    date mod {m}: 178s {dict(c)}  others {dict(n)}")

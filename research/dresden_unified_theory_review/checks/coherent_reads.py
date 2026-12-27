"""Section M. The reads of sections D to I, repeated on his corrected upper row, with no phase lock anywhere.
Question: is the difference between K's result (the 178s separate on 36/37) and F/I's result (they do not) the lock,
or the row the reads were applied to? Exact integers only. Same scoring for both rows; exact counts, no sampling:
the chance is that a random set of the same size has classes shared by no other six-month station.
Usage (from the repo root): python3 -I <this file> <stations csv> <eclipse_lanes.py>"""
import csv,sys
from fractions import Fraction as F
from math import comb
from collections import Counter
src=open(sys.argv[2]).read(); exec(src.split("rows = list")[0].split('"""',2)[2])
rows=list(csv.DictReader(open(sys.argv[1])))
corr=[int(r['corrected_advance']) for r in rows]
date=[]                                   # written step + the 20/13 displacement of the written dates (sections D to I)
for i,c in enumerate(rows):
    st=int(c['transcribed_lower_step'])
    if i==0: date.append(st); continue
    p=rows[i-1]; c0,c1=coef(p['transcribed_coefficient']),coef(c['transcribed_coefficient']); s0,s1=rank(p['transcribed_day']),rank(c['transcribed_day'])
    if None in (c0,c1,s0,s1): date.append(st); continue
    r=(s1-s0-st)%20; s=(c1-c0-st)%13; d=r+20*(((s-r)*2)%13); sg=d-260 if d>130 else d
    date.append(st if sg in (130,-130) else st+sg)
def run(name,steps):
    D=M=0; rec=[]
    for k,s in enumerate(steps,1):
        E=81*D-2392*M; b36=(D%36-D%37)%37; D0=D; D+=s; M+=5 if s==148 else 6; a36=(D%36-D%37)%37
        assert b36==(D0//36)%37 and a36==(D//36)%37          # the unlocked pair read equals the quotient, exactly
        if s in (177,178): rec.append((k,s==178,E,b36,a36,D0%23,k%23))
    car=[r for r in rec if r[1]]; oth=[r for r in rec if not r[1]]; n,c=len(rec),len(car)
    print(f"\n== {name}: 178s at {[r[0] for r in car]}, {n} six-month steps, end {D}, end against 11,960/405: {F(81*D-2392*M,81)} day")
    print("   error before each 178 (days):",[str(F(r[2],81)) for r in car])
    beh=[r for r in rec if r[2]<0]; h=sum(r[1] for r in beh); b=len(beh)
    print(f"   behind at {b} of {n}; 178s while behind {h} of {c}; chance >= that:",F(sum(comb(b,j)*comb(n-b,c-j) for j in range(h,c+1)),comb(n,c)))
    for S,A in ((36,37),(260,261),(520,23)):          # does the extra day change K? K = floor(x/S) mod A, read from the pair
        K=lambda x:((x%A-x%S)*pow(S,-1,A))%A
        X=0; ch=[]
        for k,s in enumerate(steps,1):
            if s==178 and K(X+177)!=K(X+178): ch.append(k)
            X+=s
        print(f"   {S}/{A}: stations where 178 gives a different K than 177: {ch}")
    for lab,j in (("K36 before",3),("K36 after",4),("x mod 23 before",5),("station mod 23",6)):
        cl={r[j] for r in car}; sh=[r[0] for r in oth if r[j] in cl]; cnt=Counter(r[j] for r in rec)
        poly=[1]                          # subsets made of whole classes only: coefficient of t^c
        for v in cnt.values():
            q=[0]*(len(poly)+v)
            for a,w in enumerate(poly): q[a]+=w; q[a+v]+=w
            poly=q
        whole=poly[c] if c<len(poly) else 0
        extra=f"; chance of 0 shared {whole} / {comb(n,c)}, under 1 in {comb(n,c)//whole:,}" if not sh else ""
        print(f"   {lab:16s} at the 178s {[r[j] for r in car]}; other stations sharing a value {len(sh)} {sh}{extra}")
run("date-read steps (the row sections D to I used)",date)
run("his corrected upper row (the row section K used)",corr)

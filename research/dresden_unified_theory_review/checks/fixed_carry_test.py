# Fixed test. Rate fixed BEFORE scoring from the codex's own written closing total: 11960 days over 405 months -> 2392/81.
# Rules stated before scoring (greedy, applied station by station to the codex's own running total):
#  R1 nearest: choose 178 if it leaves the running total nearer M*c than 177 does
#  R2 never-ahead: choose 178 only if the running total stays <= M*c
#  R3 never-behind: choose 178 if 177 would leave the total below M*c
import csv,sys
from fractions import Fraction as F
from math import comb
exec(open(__file__.rsplit('/',1)[0]+'/running_drift.py').read().split("consts=")[0])
c=F(11960,405)
actual=[k for k,s in enumerate(steps) if s==178]
six=[k for k,s in enumerate(steps) if s in(177,178)]
def run(rule):
    D=M=0;pred=[]
    for k,s in enumerate(steps):
        if s==148: D+=148;M+=5;continue
        M+=6;t=M*c
        if rule=='R1': pick=178 if abs(D+178-t)<abs(D+177-t) else 177
        if rule=='R2': pick=178 if D+178<=t else 177
        if rule=='R3': pick=178 if D+177<t else 177
        if pick==178: pred.append(k)
        D+=s   # the register continues on the codex's own step, so each prediction is local
    return pred
for r in('R1','R2','R3'):
    p=run(r);h=len(set(p)&set(actual))
    # chance: hypergeometric P(>=h hits) drawing len(p) from 60 with 7 marked
    n=len(p);P=sum(comb(7,i)*comb(53,n-i) for i in range(h,min(7,n)+1))/comb(60,n)
    print(f"{r}: predicted 178 at stations {[k+1 for k in p]} ({n}); actual {[k+1 for k in actual]}; hits {h}/7; false alarms {n-h}; chance of >= {h} hits = {P:.2e}")

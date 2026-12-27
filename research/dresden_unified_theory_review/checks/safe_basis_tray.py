# CRAM run: running register held lanewise on the Safe Basis tray {2,3,5,7,11,13} (untouched),
# plus a sister tray phase-locked beside it {20,23,37} (codex sign lane 20, eclipse prime 23, star anchor 37).
# Each station adds its step lanewise. A lane carry = that lane wraps on the add: r + (step mod p) >= p.
# Question: at each six-month step, what carries would the PLAIN step 177 fire, and do the codex's 178s
# sit where 177 fires a particular carry pattern?
import csv,sys,random
exec(open(__file__.rsplit('/',1)[0]+'/running_drift.py').read().split("consts=")[0])
SAFE=(2,3,5,7,11,13); SIS=(20,23,37); LANES=SAFE+SIS
reg={p:0 for p in LANES}          # lanewise register, never formed as one integer
recs=[]
for k,s in enumerate(steps):
    if s in(177,178):
        w177={p:int(reg[p]+177%p>=p) for p in LANES}
        w178={p:int(reg[p]+178%p>=p) for p in LANES}
        recs.append(dict(k=k+1,carry=s==178,w177=w177,w178=w178,res=dict(reg)))
    for p in LANES: reg[p]=(reg[p]+s)%p
idx=range(len(recs));car=[i for i in idx if recs[i]['carry']]
print("lane | carries whose plain-177 add wraps this lane / 7 | non-carries / 53 | perm p (carries wrap more) | p (less)")
random.seed(2)
for p in LANES:
    f=lambda i:recs[i]['w177'][p]
    o=sum(f(i) for i in car); n=sum(f(i) for i in idx if i not in car)
    perms=[sum(f(i) for i in random.sample(list(idx),7)) for _ in range(20000)]
    print(f"{p:>4} | {o}/7 | {n}/53 | {sum(x>=o for x in perms)/2e4:.4f} | {sum(x<=o for x in perms)/2e4:.4f}")
sig=lambda i:tuple(recs[i]['w177'][p] for p in SAFE)
print("Safe Basis wrap signature (2,3,5,7,11,13) under plain 177, at the carries:")
for i in car: print("  station",recs[i]['k'],sig(i)," residues",[recs[i]['res'][p] for p in SAFE])
from collections import Counter
cs=Counter(sig(i) for i in car); ns=Counter(sig(i) for i in idx if i not in car)
print("signatures shared with non-carries:",{s:(c,ns.get(s,0)) for s,c in cs.items()})

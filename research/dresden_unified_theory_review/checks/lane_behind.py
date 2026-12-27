import csv,sys,random
from fractions import Fraction as F
exec(open(__file__.rsplit('/',1)[0]+'/running_drift.py').read().split("consts=")[0])
c=F(11960,405)
# state BEFORE each six-month step: running total D, months M, previous written coef/sign
recs=[];D=M=0
for k,s in enumerate(steps):
    if s in(177,178):
        p=rows[k-1] if k>0 else None
        recs.append(dict(k=k+1,carry=s==178,D=D,M=M,behind=D-M*c<0,
            pc=coef(p['transcribed_coefficient']) if p else None, ps=rank(p['transcribed_day']) if p else None))
    D+=s; M+=5 if s==148 else 6
feats={}
for m in (5,13,20,23,36,37,73,260):
    feats[f'D mod {m}']=lambda r,m=m:r['D']%m
for m in (5,13,23,37):
    feats[f'M mod {m}']=lambda r,m=m:r['M']%m
    feats[f'station mod {m}']=lambda r,m=m:r['k']%m
feats['K=D//36 mod 37']=lambda r:(r['D']//36)%37
feats['v37=(r-K) mod 37']=lambda r:((r['D']%36)-(r['D']//36))%37
feats['shadow floor(r^2/13), r=D mod 13']=lambda r:((r['D']%13)**2)//13
feats['shadow floor(r^2/37), r=D mod 37']=lambda r:((r['D']%37)**2)//37
feats['shadow floor(r^2/23), r=D mod 23']=lambda r:((r['D']%23)**2)//23
feats['prev coefficient']=lambda r:r['pc']
feats['prev sign']=lambda r:r['ps']
feats['K20/13=(c-s)*2 mod13 of D']=lambda r:(((r['D']%13)-(r['D']%20))*2)%13
idx=[i for i in range(len(recs)) if recs[i]['behind']];car=[i for i in idx if recs[i]['carry']]
random.seed(1)
def stat(f,C):
    cls={f(recs[i]) for i in C}
    return sum(1 for i in idx if i not in C and f(recs[i]) in cls),cls
out=[]
for name,f in feats.items():
    obs,cls=stat(f,car)
    perms=[stat(f,random.sample(idx,7))[0] for _ in range(4000)]
    p=sum(x<=obs for x in perms)/len(perms)
    out.append((p,name,obs,sorted(cls,key=str)))
for p,name,obs,cls in sorted(out):
    print(f"p={p:.4f}  {name:36s} carries' classes {cls}  non-carries sharing them {obs}/{len(idx)-7}")
print("features tested:",len(feats),"  Bonferroni 0.05 line:",0.05/len(feats))
print("carry stations",[recs[i]['k'] for i in car],"D before",[recs[i]['D'] for i in car])

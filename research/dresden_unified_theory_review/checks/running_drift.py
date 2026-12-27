import csv,sys
from fractions import Fraction as F
exec(open('research/dresden_theory_of_one_reading/checks/eclipse_lanes.py').read().split("rows = list")[0].split('"""',2)[2])
rows=list(csv.DictReader(open(sys.argv[1])))
U=2;steps=[]
for i,cur in enumerate(rows):
    st=int(cur['transcribed_lower_step']) if cur['transcribed_lower_step'].lstrip('-').isdigit() else None
    if i==0: steps.append(st);continue
    p=rows[i-1];c0,c1=coef(p['transcribed_coefficient']),coef(cur['transcribed_coefficient']);s0,s1=rank(p['transcribed_day']),rank(cur['transcribed_day'])
    if None in (c0,c1,s0,s1): steps.append(st);continue
    r=(s1-s0-st)%20;s=(c1-c0-st)%13;d=r+20*(((s-r)*U)%13);sg=d-260 if d>130 else d
    steps.append(st if sg in(130,-130) else st+sg)
print(len(steps),steps[:3],sum(steps))
consts={'Palenque 2392/81':F(2392,81),'Copan 4400/149':F(4400,149),'mean 29.530588853':F(29530588853,10**9)}
mo=[6 if s in(177,178) else 5 for s in steps]
for name,c in consts.items():
    D=M=0;line=[];maxe=F(0);mine=F(0);hits={'floor':0,'round':0,'ceil':0}
    for s,m in zip(steps,mo):
        D+=s;M+=m;e=D-M*c;maxe=max(maxe,e);mine=min(mine,e)
        fl=(M*c).numerator//(M*c).denominator
        hits['floor']+=D==fl;hits['ceil']+=D==fl+1;hits['round']+=D==(fl+1 if M*c-fl>=F(1,2) else fl)
        line.append(e)
    print(f"{name}: final D={D} M={M} M*c={M*c} ({float(M*c):.4f}); cumulative D - M*c in [{float(mine):.3f},{float(maxe):.3f}]  station matches {hits} of {len(steps)}")
# where 178s fall, and the running error just before each
c=F(2392,81);D=M=0
for k,(s,m) in enumerate(zip(steps,mo),1):
    e0=D-M*c;D+=s;M+=m
    if s==178: print(f"  178 at station {k}: error before = {float(e0):+.3f}")
for name,c in consts.items():
    D=M=0;neg=0;neg178=0;n177neg=0
    for s,m in zip(steps,mo):
        e0=D-M*c
        if m==6:
            if e0<0: neg+=1; neg178+= s==178; n177neg+= s==177
        D+=s;M+=m
    six=sum(1 for m in mo if m==6)
    print(f"{name}: six-month steps {six}, behind before step {neg}; of those 178={neg178}, 177={n177neg}; 178 while ahead = {7-neg178}")

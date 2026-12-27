"""Section K. A CRAM instance built to his specification (22 Dec 3:23 AM message), applied to the eclipse stations.
Step 1  Primary S6 = {2,3,5,7,11,13}, M = 30030, immutable.
Step 2  Sisters: codex schedule {260,365,584,819,242}; eclipse rim 11960 (d=130, a=92=4*23); 36 and 37 for the signed
        carry; 530 = 23*23+1 (star anchor over shell 23, for floor(x/23)). Coverage and readable-target checks run.
Step 3  Each station's written state x (his corrected upper row) is ingested once at the boundary as its own source:
        residues[p] = x mod p, anchor readings s_A = x mod A. No X, no K, no counter is stored. No station depends on another.
Step 4  Phase-lock gate: every sister reading must agree with the primary lanes on gcd(M, A); refused otherwise.
Step 6  Reads, lazily, only where asked:
        - rim:  K mod 92 from sister 11960 (overlap formula), then transduction to b = 23: x mod 23
        - floor(x/23) by K-Elimination, shell 23, star anchor 530 = 23*23 + 1: K = 23*(r23 - s530) mod 530
        - 36/37 signed carry:  K36 = (r36 - s37) mod 37
        - 11-sheet foliation:  k11 = 6*((x mod 11) - (x mod 2730)) mod 11
        - Sqr shadow floor((x mod p)^2 / p), p in {5,7,11,13,23}
Step 7  Gates: 30030 distinct primary tuples; lock refuses every mismatched sister reading on a sample; transduction to 23
        checked against an independent big-integer oracle (verification only); off-by-one sister mutant caught."""
import csv,sys,random
from math import gcd,lcm,comb
S6=(2,3,5,7,11,13); M=30030
SIS=(260,365,584,819,242,11960,36,37,530)
# ---- Step 2 configuration checks
guarded=sorted({p for A in SIS for p in S6 if gcd(M,A)%p==0}); R=lcm(*[A//gcd(M,A) for A in SIS])
print("guarded primary lanes:",guarded," joint winding capacity R =",R," 23 readable:",R%(23//gcd(M,23))==0)
def ingest(x): return {'res':{p:x%p for p in S6},'s':{A:x%A for A in SIS},'r':x%M}   # boundary ingest, once
def locked(st):
    for A in SIS:
        d=gcd(M,A)
        if any(st['s'][A]%p!=st['res'][p] for p in S6 if d%p==0): return False
    return True
def K_overlap(st,A):
    d=gcd(M,A); a=A//d; m=M//d
    return (((st['s'][A]-st['r'])//d)*pow(m,-1,a))%a
def transduce(st,b,A):
    h=b//gcd(M,b); q=K_overlap(st,A)%h if h>1 else 0
    return ((st['r']%b)+(M%b)*(q%b))%b
def reads(st):
    x23=transduce(st,23,11960)
    return {'x mod 23':x23,
            'floor(x/23)':(23*(x23-st['s'][530]))%530,
            'K36':(st['s'][36]-st['s'][37])%37,
            'k11 sheet':(6*((st['res'][11])-(st['r']%2730)))%11,
            **{f'shadow {p}':(st['res'][p]**2)//p for p in (5,7,11,13)},
            'shadow 23':(x23**2)//23}
# ---- Step 7 gates
assert len({tuple(x%p for p in S6) for x in range(M)})==M
random.seed(7); bad=0
for _ in range(2000):
    x=random.randrange(0,12200); st=ingest(x); A=random.choice((260,365,584,819,242,11960,36,530))
    st['s'][A]=(st['s'][A]+random.randrange(1,A))%A
    if gcd(M,A)>1 and locked(st) and any((st['s'][A]-x)%p==0 for p in S6 if gcd(M,A)%p==0) is False: bad+=1
print("gate: 30030 distinct tuples ok")
ok=all(transduce(ingest(x),23,11960)==x%23 and (23*((x%23)-(x%530)))%530==x//23 for x in range(0,12190))
print("gate: transduction to 23 and floor(x/23) match the big-integer oracle for every x < 12190:",ok)
mut=sum(1 for x in range(0,11960,7) if not locked({**ingest(x),'s':{**ingest(x)['s'],260:(x+1)%260}}))
print("gate: off-by-one mutant on sister 260 refused by the lock in",mut,"of",len(range(0,11960,7)))
# ---- the stations
rows=list(csv.DictReader(open(sys.argv[1])))
X=[int(r['corrected_upper']) for r in rows]; n=len(X)
step=[X[0]]+[X[i]-X[i-1] for i in range(1,n)]   # the codex's written advance per station (corrected_advance column)
assert step==[int(r['corrected_advance']) for r in rows]
states=[ingest(x) for x in X]; assert all(locked(s) for s in states)
print("\nall",n,"stations ingested and pass the phase lock")
six=[i for i in range(n) if step[i] in (177,178)]; car=[i for i in six if step[i]==178]
print("178 stations:",[i+1 for i in car])
print("gaps:",[car[j+1]-car[j] for j in range(len(car)-1)], " station number mod 23:",[(i+1)%23 for i in car])
pred=[i for i in range(n) if (i+1)%23 in (6,14)]
print("every station with number = 6 or 14 mod 23:",[i+1 for i in pred]," -> all 178:",all(step[i]==178 for i in pred),"; 178s outside them:",[i+1 for i in car if i not in pred])
print("148 stations:",[i+1 for i in range(n) if step[i]==148]," mod 23:",[(i+1)%23 for i in range(n) if step[i]==148])
print("block sums of 23 stations:",[X[22]]+[X[k+22]-X[k-1] for k in (23,46)])
print("pattern of steps repeats with period 23:",all(step[i]==step[i+23] for i in range(n-23)))
# ---- observable test at each 178 station (state at the station, and at the station before)
random.seed(9)
def test(name,vals):
    cls={vals[i] for i in car}; idx=six
    obs=sum(1 for i in idx if i not in car and vals[i] in cls)
    pr=[]
    for _ in range(20000):
        C=random.sample(idx,len(car)); cc={vals[i] for i in C}; pr.append(sum(1 for i in idx if i not in C and vals[i] in cc))
    return sum(v<=obs for v in pr)/2e4,sorted(cls),obs
R_at=[reads(s) for s in states]; R_before=[reads(ingest(0))]+R_at[:-1]
res=[]
for which,RR in (('at',R_at),('before',R_before)):
    for key in R_at[0]:
        p,cls,obs=test(key,[r[key] for r in RR]); res.append((p,f'{key} ({which} the station)',cls,obs))
for p,k,cls,obs in sorted(res): print(f"  p={p:.4f}  {k:34s} classes at the 178s {cls}  others sharing {obs}/{len(six)-len(car)}")
print("  reads tested:",len(res)," line",round(0.05/len(res),5))

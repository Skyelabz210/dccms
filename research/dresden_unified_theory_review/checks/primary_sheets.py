"""No counter. Each station is its own source: the codex's written state at that station, loaded directly.
Primary shell M = 30030 with its six lane views (2,3,5,7,11,13), held intact. Every written state is below 30030,
so the primary holds each station whole and its winding over M is 0 at every station.
The primary's own sheets: for each split M = S * T (S a divisor of M, T = M/S, coprime), the sheet index of a source
is read by K-Elimination with shell S and anchor T taken from the intact primary:  K_S = ((x mod T) - (x mod S)) * S^-1 mod T.
A sheet carry between two stations = the derived K_S differs. Both stations are read independently; nothing is accumulated.
Question: do the stations where the codex has 178 sit at a sheet carry of the intact primary?"""
import csv,sys
from itertools import combinations
from math import comb
SAFE=(2,3,5,7,11,13); M=30030
rows=list(csv.DictReader(open(sys.argv[1])))
divs=sorted({__import__('math').prod(c) for k in range(1,6) for c in combinations(SAFE,k)})
def K(x,S): T=M//S; return (((x%T)-(x%S))*pow(S,-1,T))%T
def run(label,X,carry):
    six=[i for i in range(1,len(X)) if X[i]-X[i-1] in (177,178)]
    car=[i for i in six if i+1 in carry]
    out=[]
    for S in divs:
        cr=[i for i in six if K(X[i],S)!=K(X[i-1],S)]
        h=len(set(cr)&set(car)); n=len(cr)
        if n==0: continue
        P=sum(comb(len(car),j)*comb(len(six)-len(car),n-j) for j in range(h,min(len(car),n)+1))/comb(len(six),n)
        out.append((P,S,M//S,n,h,[i+1 for i in cr]))
    out.sort()
    print(f"\n[{label}] carries at stations {sorted(carry)}; six-month steps {len(six)}; shells tried {len(out)}; line 0.05/{len(out)} = {0.05/len(out):.4f}")
    for P,S,T,n,h,cr in out[:8]:
        print(f"  shell {S:>5} x anchor {T:>5}: sheet carries at {cr} ({n}); at the 178 stations {h}/{len(car)}; chance {P:.4f}")
# (a) his corrected upper row, written state per station
Xa=[int(r['corrected_upper']) for r in rows]
run("his corrected upper row",Xa,{i+1 for i in range(len(Xa)) if Xa[i]-(Xa[i-1] if i else 0)==178})
# (b) the same row with the date-read steps (reading section 4.4): stations 7,14,23,29,37,52,60 are 178, total 11,959
adv=[177,177,148]  # rebuilt from the reading's step list below

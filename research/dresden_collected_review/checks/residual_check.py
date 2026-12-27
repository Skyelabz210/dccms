import csv,sys
D=sys.argv[1]
names=['Ahau','Imix','Ik','Akbal','Kan','Chicchan','Cimi','Manik','Lamat','Muluc','Oc','Chuen','Eb','Ben','Ix','Men','Cib','Caban','Etznab','Cauac']
rank={n:i for i,n in enumerate(names)}; rank['Enzab']=rank['Eznab']=18
rows=list(csv.DictReader(open(D+'/stations.csv')))
def p(v):
    v=v.strip().strip('()'); return None if v in('?','') else v
def offs(t,c,s):
    return [d for d in range(260) if (c is None or c==(10+t+d)%13+1) and (s is None or s==(7+t+d)%20)]
def run(adv):
    t=0; res=[]
    for r,a in zip(rows,adv):
        t+=a; c=p(r['transcribed_coefficient']); s=p(r['transcribed_day'])
        res.append((int(r['station']),t,offs(t,int(c) if c else None, rank[s] if s else None)))
    return res
base=[int(r['corrected_advance']) for r in rows]
variants={'corrected (as in stations.csv)':base}
v=base[:]; v[22]=178; v[23]=177  # station 23 advance 178 as the codex lower step reads; keep later stations (24 stays 177)
variants['station 23 advance = 178 (codex lower step)']=v
v2=v[:]; v2[5]=177; v2[6]=178  # station 6 total 1033 as codex upper reads; 178 moves to station 7
variants['plus station 6 total 1033 (codex upper), 178 at station 7']=v2
for k,a in variants.items():
    res=run(a)
    nz=[(st,o) for st,t,o in res if o!=[0]]
    print(k,'| total',res[-1][1],'| 178s',a.count(178),'| non-zero rows:',[(st,o if len(o)<3 else f'{len(o)} offsets') for st,o in nz])

import csv,sys
D=sys.argv[1]
names=['Ahau','Imix','Ik','Akbal','Kan','Chicchan','Cimi','Manik','Lamat','Muluc','Oc','Chuen','Eb','Ben','Ix','Men','Cib','Caban','Etznab','Cauac']
alias={'Enzab':'Etznab','Eznab':'Etznab'}
rank={n:i for i,n in enumerate(names)}
rows=list(csv.DictReader(open(D+'/stations.csv')))
rep=list(csv.DictReader(open(D+'/replay.csv')))
def parse(v):
    v=v.strip().strip('()')
    return None if v in ('?','') else v
def offsets(t,c,s):
    out=[]
    for d in range(260):
        if c is not None and c!=(10+t+d)%13+1: continue
        if s is not None and s!=(7+t+d)%20: continue
        out.append(d)
    return out
# (a) recompute replay against corrected chronology
mism=0
for r,p in zip(rows,rep):
    t=int(r['corrected_upper']); c=parse(r['transcribed_coefficient']); s=parse(r['transcribed_day'])
    c=int(c) if c else None; s=rank[alias.get(s,s)] if s else None
    o='|'.join(map(str,offsets(t,c,s)))
    if o!=p['compatible_offsets'] or int(p['total'])!=t: mism+=1; print('MISMATCH',r['station'],o,p['compatible_offsets'])
print('replay rows',len(rep),'recomputed mismatches',mism)
# totals
adv=[int(r['corrected_advance']) for r in rows]
from collections import Counter
print('corrected advance counts',Counter(adv),'sum',sum(adv))
low=[int(r['transcribed_lower_step']) for r in rows]
print('lower step counts',Counter(low),'sum',sum(low))
# (b) cumulative of codex lower steps, with 157 at station 50 read as 177 (shown separately)
for label,steps in [('lower as written',low),('lower, st50 157->177',[177 if (r['station']=='50') else x for r,x in zip(rows,low)])]:
    t=0; res=[]
    for r,stp in zip(rows,steps):
        t+=stp
        c=parse(r['transcribed_coefficient']); s=parse(r['transcribed_day'])
        c=int(c) if c else None; s=rank[alias.get(s,s)] if s else None
        res.append((int(r['station']),t,offsets(t,c,s)))
    summ=Counter()
    for st,t,o in res:
        key=o[0] if len(o)==1 else ('multi' if o else 'none')
        summ[key]+=1
    print(label,'final total',res[-1][1],'offset histogram',dict(summ))
    print('  stations with offset != 0:',[(st,o[0] if len(o)==1 else len(o)) for st,t,o in res if not (len(o)==1 and o[0]==0)])

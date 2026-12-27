# Within-row red/black chain test: for consecutive tokens [red a][black d][red b] in one numeral row,
# does b == a + d (mod m)?  Integers only. Baseline for a random triple is 1/m.
import json, sys, itertools
F=json.load(open('/home/user/work/flat.json')); G=F['G']
def rows_of(groups, tol=45):
    gs=sorted(groups,key=lambda g:(g['y'],g['x']))
    rows=[]
    for g in gs:
        if rows and abs(g['y']-rows[-1][0]['y'])<=tol: rows[-1].append(g)
        else: rows.append([g])
    return [sorted(r,key=lambda g:g['x']) for r in rows]
by={}
for g in G: by.setdefault((g['pdf_page'],g['register']),[]).append(g)
def alts(g):
    s=[g['value']] if g['value']!='' else []
    s+= [int(v) for v in g['possible'].split() if v.lstrip('-').isdigit()] if g['possible'] else []
    return s
def test(m, pattern='RBR'):
    hits=tot=0; rescued=0; detail=[]
    for key,gs in sorted(by.items()):
        for row in rows_of(gs):
            for a,b,c in zip(row,row[1:],row[2:]):
                if a['ink']=='red' and b['ink']=='black' and c['ink']=='red' and '' not in (a['value'],b['value'],c['value']):
                    tot+=1
                    ok=(a['value']+b['value']-c['value'])%m==0
                    if ok: hits+=1
                    else:
                        res=[(x,y,z) for x in alts(a) for y in alts(b) for z in alts(c) if (x+y-z)%m==0]
                        if res: rescued+=1
                    detail.append((key[0],key[1],a['group_id'],b['group_id'],c['group_id'],a['value'],b['value'],c['value'],int(ok)))
    return hits,tot,rescued,detail
if __name__=='__main__':
    for m in (13,20,7,5,9,11,4):
        h,t,r,_=test(m); print(f'mod {m}: hits {h}/{t}, rescued by listed possible counts {r}')

# Where does each register's numeral chain start? Test the row's opening [black d][red b] against
# (i) a red group sitting above/beside an oval column on the same register, and
# (ii) the last red of the same register's main row on the previous PDF page.
import json, collections, importlib.util
spec=importlib.util.spec_from_file_location('c','/home/user/scripts/chain13.py'); c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
F=json.load(open('/home/user/work/flat.json')); G=F['G']; R=F['R']
by=c.by
def main_row(gs):
    best=None;bs=-1
    for row in c.rows_of(gs):
        s=sum(1 for a,b,cc in zip(row,row[1:],row[2:]) if a['ink']=='red' and b['ink']=='black' and cc['ink']=='red')
        alt=sum(1 for a,b in zip(row,row[1:]) if a['ink']!=b['ink'])
        sc=s*10+alt
        if sc>bs and len(row)>=3: best=row;bs=sc
    return best
regs=collections.defaultdict(list)
for r in R: regs[r['pdf_page']].append(r)
out=[]
info={}
for (p,rid),gs in by.items():
    row=main_row(gs)
    if not row: continue
    vals=[(g['ink'],g['value']) for g in row]
    info[(p,rid)]=row
pages=sorted(set(p for p,_ in info))
same=0;tot=0;rows=[]
for (p,rid),row in sorted(info.items()):
    # opening pair
    i=0
    while i<len(row) and row[i]['ink']!='black': i+=1
    if i+1>=len(row) or row[i+1]['ink']!='red' or row[i]['value']=='' or row[i+1]['value']=='': continue
    d=row[i]['value']; b=row[i+1]['value']
    # (i) start red above an oval column, left of the opening pair, above the row
    starts=[g for g in by[(p,rid)] if g['ink']=='red' and g['value']!='' and (g['pos']=='oval_column' or g['beside_oval']) and g['y']<row[0]['y']-20 and g['x']<row[i]['x']]
    s_hits=[(g['group_id'],g['value']) for g in starts if (g['value']+d-b)%13==0]
    # (ii) previous page, same register id
    prev=info.get((p-1,rid))
    pv=None;ph=None
    if prev:
        reds=[g for g in prev if g['ink']=='red' and g['value']!='']
        if reds:
            pv=reds[-1]['value']; ph=int((pv+d-b)%13==0)
    rows.append((p,rid,d,b,[(g['group_id'],g['value']) for g in starts],s_hits,pv,ph))
for r in rows: print(r)
n2=[r for r in rows if r[7] is not None]
print('cross-page tests',len(n2),'hits',sum(r[7] for r in n2))
n1=[r for r in rows if r[4]]
print('start-red tests',len(n1),'hits',sum(1 for r in n1 if r[5]))

# controls and cross-register test
def opening(row):
    i=0
    while i<len(row) and row[i]['ink']!='black': i+=1
    if i+1>=len(row) or row[i+1]['ink']!='red' or row[i]['value']=='' or row[i+1]['value']=='': return None
    return row[i]['value'],row[i+1]['value']
def closing(row):
    reds=[g for g in row if g['ink']=='red' and g['value']!='']
    return reds[-1]['value'] if reds else None
op={k:opening(v) for k,v in info.items()}; cl={k:closing(v) for k,v in info.items()}
adj_h=adj_t=0; ctl_h=ctl_t=0
for (p,rid),o in op.items():
    if not o: continue
    d,b=o
    for (q,rq),a in cl.items():
        if a is None or rq!=rid or q==p: continue
        hit=int((a+d-b)%13==0)
        if q==p-1: adj_h+=hit; adj_t+=1
        else: ctl_h+=hit; ctl_t+=1
print(f'adjacent previous page, same register: {adj_h}/{adj_t};  every other page, same register (control): {ctl_h}/{ctl_t}')
# cross-register on the same page: last red of register r -> opening of register r+1
xr_h=xr_t=0; lst=[]
for (p,rid),o in op.items():
    if not o or not rid.isdigit(): continue
    prev=cl.get((p,str(int(rid)-1)))
    if prev is None: continue
    d,b=o; hit=int((prev+d-b)%13==0); xr_h+=hit; xr_t+=1; lst.append((p,rid,prev,d,b,hit))
print(f'same page, register r -> r+1: {xr_h}/{xr_t}', [x for x in lst if x[5]])

# Along the physical strips (mounted adjacency from the scan edges) instead of PDF order
P1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,22,23,24]
P2=[25,26,27,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48]
P3=[49,65,66,67,68,69,70,71,72,73,74,75,76,77,64,28,29,30,31]
P4=[18,19,20,21,63,50,51,52,53,54,55,56,57,58,59,60,61,62,78]
phys_prev={}
for P in (P1,P2,P3,P4):
    for a,b in zip(P,P[1:]): phys_prev[b]=a
def along(prevmap,label):
    h=t=0; L=[]
    for (p,rid),o in op.items():
        if not o or p not in prevmap: continue
        a=cl.get((prevmap[p],rid))
        if a is None: continue
        d,b=o; hit=int((a+d-b)%13==0); h+=hit; t+=1; L.append((prevmap[p],p,rid,a,d,b,hit))
    print(f'{label}: {h}/{t}')
    return L
Lp=along({p:p-1 for p in range(2,79)},'PDF order (N-1 -> N)')
Lm=along(phys_prev,'physical strip order')
diff=[x for x in Lm if x[0]!=x[1]-1]
print('joints where physical neighbour differs from PDF neighbour:',diff)

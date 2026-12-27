# Tests A-M on the consolidated records. Integers and exact fractions only.
import json, csv, collections, importlib.util, io, contextlib
from fractions import Fraction as Fr
import numpy as np
from PIL import Image
OUT='/mnt/project-files/dresden_tests_A_I'
F=json.load(open('/home/user/work/flat.json')); G,R,O,T,FA,CH=F['G'],F['R'],F['O'],F['T'],F['FA'],F['CH']
V={}
import glob
for f in glob.glob('/home/user/work/visual/pg-*.json'):
    d=json.load(open(f)); V[d['page']]=d
geom={p:json.load(open(f'/home/user/work/geom/pg-{p:02d}.json')) for p in range(1,79)}
def fkey(p):
    if p<=28: return f'F{p}'
    if p in (29,30,31,64): return 'unnumbered'
    if p<=63: return f'F{p-3}'
    return f'F{p-4}'
res={}
# ---------- A
Aover={3:(3,[4],'agent split a thin 1746-1835 band on a faint partial line; Claude recheck reads one rule at ~1746 and one at ~2658, so 3 working, 4 possible')}
A={}
for p in range(1,79):
    regs=V[p]['registers']; ids=[str(r['id']) for r in regs]
    split=any(not i.isdigit() for i in ids)
    n=len(regs)
    w,poss,why=Aover.get(p,(n,[],''))
    A[p]={'registers':w,'possible':poss,'split_sections':split,'ids':ids,'why':why}
dist=collections.Counter(a['registers'] for a in A.values() if not a['split_sections'])
res['A_dist_unsplit']=dict(sorted(dist.items())); res['A_split_pages']=[p for p,a in A.items() if a['split_sections']]
res['A_by_count']={k:[p for p,a in A.items() if a['registers']==k and not a['split_sections']] for k in sorted(dist)}
# ---------- B turquoise: visual areas + measured pixel mass per register cell
def turq_mask(a):
    Rr,Gg,Bb=a[:,:,0],a[:,:,1],a[:,:,2]
    return (Gg-Rr>=20)&(Bb-Rr>=12)&(Gg>=70)
Bpix=[]
for p in range(1,79):
    g=geom[p]; x0,x1=g['x0'],g['x1']
    if g['turq_pixels']==0: continue
    a=np.asarray(Image.open(f'/home/user/work/r140/pg-{p:02d}.jpg').convert('RGB')).astype(np.int32)
    m=turq_mask(a)
    for r in V[p]['registers']:
        y0,y1=int(r['y_top']),int(r['y_bottom']); 
        if y1<=y0: continue
        rx0,rx1=x0,x1
        H=y1-y0; W=rx1-rx0
        cells={}
        for vi,vn in enumerate(('top','middle','bottom')):
            for hi,hn in enumerate(('left','center','right')):
                sub=m[y0+vi*H//3:y0+(vi+1)*H//3, rx0+hi*W//3:rx0+(hi+1)*W//3]
                cells[f'{vn}-{hn}']=int(sub.sum())
        tot=sum(cells.values())
        if tot>=2000:
            top=max(cells,key=cells.get)
            Bpix.append({'pdf_page':p,'f_key':fkey(p),'register':str(r['id']),'turq_px':tot,'densest_cell':top,'densest_cell_px':cells[top],**{f'px_{k}':v for k,v in cells.items()}})
with open(f'{OUT}/turquoise_pixels_by_register.csv','w',newline='') as fh:
    wr=csv.DictWriter(fh,fieldnames=list(Bpix[0].keys())); wr.writeheader(); wr.writerows(Bpix)
res['B_pages_visual']=sorted(set(t['pdf_page'] for t in T))
res['B_pages_pixels']=sorted(set(b['pdf_page'] for b in Bpix))
three=[p for p,a in A.items() if a['registers']==3 and not a['split_sections']]
reg_order={}
for r in R: reg_order[(r['pdf_page'],r['register'])]=r['order']
c3=collections.Counter(); cv=collections.Counter(); ch_=collections.Counter(); cvh=collections.Counter()
for t in T:
    if t['pdf_page'] in three:
        c3[reg_order[(t['pdf_page'],t['register'])]]+=1; cv[t['vpos']]+=1; ch_[t['hpos']]+=1; cvh[(reg_order[(t['pdf_page'],t['register'])],t['vpos'],t['hpos'])]+=1
res['B_3reg_register_counts']=dict(c3); res['B_3reg_vpos']=dict(cv); res['B_3reg_hpos']=dict(ch_)
res['B_3reg_top_cells']=[(list(k),v) for k,v in cvh.most_common(8)]
res['B_3reg_n']=sum(c3.values())
pixreg=collections.Counter(); pixcell=collections.Counter()
for b in Bpix:
    if b['pdf_page'] in three:
        o=reg_order[(b['pdf_page'],b['register'])]; pixreg[o]+=b['turq_px']; pixcell[(o,b['densest_cell'])]+=1
res['B_3reg_pixels_by_register']=dict(pixreg); res['B_3reg_densest_cells']=[(list(k),v) for k,v in pixcell.most_common(10)]
# ---------- C, H, J ovals
leftcols=[o for o in O if o['at_left_margin']]
res['C_left_columns']=len(leftcols); res['C_left_len_dist']=dict(sorted(collections.Counter(o['count'] for o in leftcols).items()))
res['C_all_len_dist']=dict(sorted(collections.Counter(o['count'] for o in O).items()))
res['C_cols_total']=len(O); res['C_ovals_total']=sum(o['count'] for o in O)
res['C_cols_len5']=sum(1 for o in O if o['count']==5); res['C_cols_mult5']=sum(1 for o in O if o['count']%5==0)
perpage_left={}
for o in leftcols: perpage_left.setdefault(o['pdf_page'],[]).append(o['count'])
res['C_left_by_page']={str(k):v for k,v in sorted(perpage_left.items())}
# H: oval column inside one register or spanning; nearest-rule distance
bounds={}
for r in R: bounds[(r['pdf_page'],r['register'])]=(r['y_top'],r['y_bottom'])
inside=span=0; near=far=0; per_reg=collections.Counter()
rules_by_page=collections.defaultdict(set)
for r in R:
    rules_by_page[r['pdf_page']].add(r['y_top']); rules_by_page[r['pdf_page']].add(r['y_bottom'])
for o in O:
    y0,y1=bounds.get((o['pdf_page'],o['register']),(None,None))
    if y0 is None: continue
    if o['y_top']>=y0-30 and o['y_bottom']<=y1+30: inside+=1
    else: span+=1
    ys=[int(v) for v in o['y_centers'].split()] if o['y_centers'] else []
    for y in ys:
        d=min(abs(y-b) for b in rules_by_page[o['pdf_page']])
        if d<=60: near+=1
        else: far+=1
res['H_columns_inside_one_register']=inside; res['H_columns_spanning']=span; res['H_oval_centres_within_60px_of_a_boundary']=near; res['H_oval_centres_farther']=far
# J pairing
res['J_ovals']=sum(o['count'] for o in O); res['J_paired']=sum(o['paired_ovals'] for o in O)
jp={}
for o in O:
    a=jp.setdefault(o['pdf_page'],[0,0]); a[0]+=o['paired_ovals']; a[1]+=o['count']
res['J_by_page']={str(k):v for k,v in sorted(jp.items())}
res['J_carrier_pages_25_28']={str(p):jp.get(p) for p in (25,26,27,28)}
fivecols=[o for o in O if o['count']==5]
res['J_five_oval_columns']=len(fivecols); res['J_five_oval_paired_dist']=dict(sorted(collections.Counter(o['paired_ovals'] for o in fivecols).items()))
# ---------- D chains
res['D_chains']=[(c['pdf_page'],c['register'],c['links'],c['possible']) for c in CH]
# ---------- E figure-animal
er=collections.Counter(); 
for a in FA:
    o=reg_order.get((a['pdf_page'],a['register'])); er[(o if a['pdf_page'] in three else 'other',a['figure_rel'])]+=1
res['E_by_register_rel']=[(list(map(str,k)),v) for k,v in sorted(er.items(),key=lambda x:(str(x[0][0]),str(x[0][1])))]
res['E_facing']=dict(collections.Counter(a['animal_facing'] for a in FA)); res['E_total']=len(FA)
# ---------- G positions
res['G_pos_counts']=dict(collections.Counter(g['pos'] for g in G))
g3=collections.Counter(g['pos'] for g in G if g['pdf_page'] in three); res['G_pos_counts_3reg_pages']=dict(g3)
# ---------- I
res['I_number_only']=[(r['pdf_page'],r['register']) for r in R if r['number_only']]
res['I_scene_only']=[(r['pdf_page'],r['register']) for r in R if r['scene_only']]
# ---------- K ink
res['K_ink']=dict(collections.Counter(g['ink'] for g in G))
res['K_ink_by_pos']={k:dict(v) for k,v in ((pos,collections.Counter(g['ink'] for g in G if g['pos']==pos)) for pos in ('top_band','bottom_band','in_scene','oval_column','table'))}
res['K_mixed']=[(g['pdf_page'],g['register'],g['group_id'],g['value'],g['note'][:120]) for g in G if g['ink']=='mixed']
# alternation within rows
spec=importlib.util.spec_from_file_location('c','/home/user/scripts/chain13.py'); cm=importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
alt=same=0
for key,gs in cm.by.items():
    for row in cm.rows_of(gs):
        for a,b in zip(row,row[1:]):
            if 'mixed' in (a['ink'],b['ink']): continue
            if a['ink']!=b['ink']: alt+=1
            else: same+=1
res['K_row_neighbours_alternating']=alt; res['K_row_neighbours_same']=same
nr=res['K_ink'].get('red',0); nb=res['K_ink'].get('black',0); n=nr+nb
res['K_alternation_expected_if_random']=f'{2*nr*nb}/{n*n} of neighbours'
# ---------- F
h,t,resc,det=cm.test(13); res['F_chain_mod13']=(h,t,resc)
ctrl={m:cm.test(m)[:2] for m in (4,5,7,9,11,20)}; res['F_chain_controls']={str(k):v for k,v in ctrl.items()}
# per 3-register page: counts, sums, AP/doubling checks
fr=[]
for p in three:
    regs=sorted([r for r in R if r['pdf_page']==p],key=lambda r:r['order'])
    cnt=[r['n_groups'] for r in regs]; sm=[r['sum_values'] for r in regs]
    ap_c=cnt[1]-cnt[0]==cnt[2]-cnt[1]; ap_s=sm[1]-sm[0]==sm[2]-sm[1]
    dbl_c=cnt[1]==2*cnt[0] and cnt[2]==2*cnt[1]; dbl_s=sm[1]==2*sm[0] and sm[2]==2*sm[1]
    fr.append({'pdf_page':p,'counts':cnt,'sums':sm,'counts_AP':ap_c,'sums_AP':ap_s,'counts_doubling':dbl_c,'sums_doubling':dbl_s,
               'sums_mod13':[s%13 for s in sm],'sums_mod20':[s%20 for s in sm]})
res['F_3reg_pages']=len(fr); res['F_counts_AP']=[x['pdf_page'] for x in fr if x['counts_AP']]; res['F_sums_AP']=[x['pdf_page'] for x in fr if x['sums_AP']]
res['F_doubling']=[x['pdf_page'] for x in fr if x['counts_doubling'] or x['sums_doubling']]
json.dump(fr,open('/home/user/work/F_rows.json','w'))
# ---------- M
vals=[g for g in G if g['value']!='']
res['M_groups']=len(G); res['M_shell']=sum(1 for g in G if g['shell']); res['M_valued']=len(vals)
res['M_dots_dist']=dict(sorted(collections.Counter(g['dots'] for g in G).items())); res['M_bars_dist']=dict(sorted(collections.Counter(g['bars'] for g in G).items()))
res['M_value_dist']=dict(sorted(collections.Counter(g['value'] for g in vals).items()))
res['M_five_plus_dots']=[(g['pdf_page'],g['register'],g['group_id'],g['dots'],g['bars'],g['ink'],g['note'][:100]) for g in G if g['dots']>=5]
res['M_ambiguous']=sum(1 for g in G if g['possible'])
res['M_orient']=dict(collections.Counter(g['orient'] for g in G))
s11=[g for g in G if g['pdf_page'] in (2,3,4,5,6,11,12,13,14,15,16,17,18,19,20)]
res['S11_ours_groups']=len(s11)
res['S11_ours_max_dots']=max(g['dots'] for g in s11); res['S11_ours_max_bars']=max(g['bars'] for g in s11)
res['S11_ours_bars_alone']=sum(1 for g in s11 if g['dots']==0 and g['bars']>0)
res['S11_ours_3dots_2bars']=sum(1 for g in s11 if g['dots']==3 and g['bars']==2)
res['S11_ours_3dots_2bars_ink']=dict(collections.Counter(g['ink'] for g in s11 if g['dots']==3 and g['bars']==2))
res['S11_ours_sideways']=sum(1 for g in s11 if g['orient']=='sideways'); res['S11_ours_mixed']=sum(1 for g in s11 if g['ink']=='mixed')
res['S11_ours_over4']=[(g['pdf_page'],g['group_id'],g['dots'],g['bars']) for g in s11 if g['dots']>4 or g['bars']>4]
res['S11_ours_ambiguous']=sum(1 for g in s11 if g['possible'])
# ---------- multiples of 5
res['five_ovals']=(sum(1 for o in O if o['count']%5==0),len(O))
res['five_links']=[(c['pdf_page'],c['links'],c['links']%5==0 if c['links'] is not None else None) for c in CH]
res['five_groups_per_register']=(sum(1 for r in R if r['n_groups']%5==0 and r['n_groups']>0),sum(1 for r in R if r['n_groups']>0))
res['five_values']=(sum(1 for g in vals if g['value']%5==0),len(vals))
res['five_values_bars_only']=sum(1 for g in vals if g['dots']==0)
# exact identity
res['exact_11960']=(46*260,920*13,46*260==920*13==11960)
json.dump(res,open('/home/user/work/results.json','w'),indent=1,default=str)
for k,v in res.items():
    s=json.dumps(v,default=str); print(k,':',s[:400])

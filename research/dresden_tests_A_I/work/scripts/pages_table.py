import json, csv, glob, collections, importlib.util
OUT='/mnt/project-files/dresden_tests_A_I'
F=json.load(open('/home/user/work/flat.json')); G,R,O,T,FA,CH=F['G'],F['R'],F['O'],F['T'],F['FA'],F['CH']
V={}
for f in glob.glob('/home/user/work/visual/pg-*.json'):
    d=json.load(open(f)); V[d['page']]=d
geom={p:json.load(open(f'/home/user/work/geom/pg-{p:02d}.json')) for p in range(1,79)}
mir=json.load(open('/home/user/work/mirror_ranks.json'))
inv=json.load(open('/home/user/work/inv_compare.json'))
def fkey(p):
    if p<=28: return f'F{p}'
    if p in (29,30,31,64): return 'unnumbered'
    if p<=63: return f'F{p-3}'
    return f'F{p-4}'
P={'P1':[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,22,23,24],'P2':[25,26,27,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48],
   'P3':[49,65,66,67,68,69,70,71,72,73,74,75,76,77,64,28,29,30,31],'P4':[18,19,20,21,63,50,51,52,53,54,55,56,57,58,59,60,61,62,78]}
panel={}; 
for k,L in P.items():
    for i,p in enumerate(L): panel[p]=(k,i+1)
leaf={}
for i,p in enumerate(P['P1']): leaf[p]=f'A{i+1:02d}'
for i,p in enumerate(P['P2']): leaf[p]=f'A{20-i:02d}'
for i,p in enumerate(P['P3']): leaf[p]=f'B{i+1:02d}'
for i,p in enumerate(P['P4']): leaf[p]=f'B{19-i:02d}'
spec=importlib.util.spec_from_file_location('c','/home/user/scripts/chain13.py'); cm=importlib.util.module_from_spec(spec); spec.loader.exec_module(cm)
_,_,_,det=cm.test(13)
ch_by=collections.defaultdict(lambda:[0,0])
for d in det: ch_by[d[0]][0]+=d[8]; ch_by[d[0]][1]+=1
trial_regs={2:'3',5:'3',6:'3',24:'dense columnar (no count)',26:'3',27:'3',28:'3',30:'unreadable',32:'3',33:'3',34:'3',35:'3',36:'3',37:'3',38:'3',39:'3',40:'3',41:'3'}
trial_ovals={26:'about 12-14',27:'about 12-14',28:'about 10-13 (damage)',24:'glyph column, not pure ovals',34:'mixed with other marks',35:'mixed',36:'mixed',37:'mixed',38:'mixed',39:'mixed',40:'mixed',41:'mixed'}
trial_turq={5:'top-right and bottom-right patches (registers 1 and 3, right)',6:'multiple patches, top/mid/bottom',36:'mid-left basin/rectangle (register 2)',37:'large mid-left block (register 2)',38:'mid-left basin and mid-right winding form (register 2)',39:'scattered accents',40:'scattered accents',41:'scattered accents'}
trial_chain={26:'about 5-6 segments',27:'about 5-6 segments',28:'same configuration'}
trial_fa={33:'upper and lower registers',36:'mid register',37:'mid register',38:'mid register'}
rows=[]
for p in range(1,79):
    d=V[p]; regs=d['registers']
    rr=[r for r in R if r['pdf_page']==p]; oo=[o for o in O if o['pdf_page']==p]; gg=[g for g in G if g['pdf_page']==p]
    tt=[t for t in T if t['pdf_page']==p]; ff=[a for a in FA if a['pdf_page']==p]; cc=[c for c in CH if c['pdf_page']==p]
    ic=d['inventory_check']
    def iv(t):
        v=ic.get(t) or {}; return (v.get('verdict') or 'silent').split()[0].strip(',;')
    A_count=3 if p==3 else len(regs)
    rows.append({
     'pdf_page':p,'f_key':fkey(p),'mount_panel':panel[p][0],'panel_position':panel[p][1],'leaf':leaf[p],
     'leaf_partner_pdf':int(mir['proposed'][str(p)]),'partner_rank_by_mirrored_losses_of_77':mir['ranks'][str(p)],
     'legibility':d['legibility'],
     'A_registers':A_count,'A_possible':'4' if p==3 else '','A_split_sections':int(any(not str(r['id']).isdigit() for r in regs)),
     'A_register_ids':' '.join(str(r['id']) for r in regs),'A_auto_rules_confirmed':len(d['auto_rules_confirmed']),'A_auto_rules_rejected':len(d['auto_rules_rejected']),'A_rules_added_by_eye':len(d['rules_added']),
     'B_turquoise_areas':len(tt),'B_turquoise_cells':' '.join(f"r{t['register']}:{t['vpos']}-{t['hpos']}" for t in tt),'B_turquoise_px_measured':geom[p]['turq_pixels'],
     'C_left_margin_columns':' '.join(str(o['count']) for o in oo if o['at_left_margin']),'C_all_oval_columns':' '.join(str(o['count']) for o in oo),
     'C_ovals_total':sum(o['count'] for o in oo),'C_columns_of_exactly_5':sum(1 for o in oo if o['count']==5),
     'D_chains_links':' '.join(f"r{c['register']}:{c['links']}" + (f"(or {c['possible']})" if c['possible'] else '') for c in cc),
     'E_figure_animal':' '.join(f"r{a['register']}:{a['figure_rel']}/{a['animal_facing']}" for a in ff),
     'F_groups_per_register':' '.join(str(r['n_groups']) for r in rr),'F_sums_per_register':' '.join(str(r['sum_values']) for r in rr),
     'F_mod13_chain_triples':f"{ch_by[p][0]}/{ch_by[p][1]}" if ch_by[p][1] else '',
     'G_top_band':sum(1 for g in gg if g['pos']=='top_band'),'G_bottom_band':sum(1 for g in gg if g['pos']=='bottom_band'),'G_in_scene':sum(1 for g in gg if g['pos']=='in_scene'),
     'G_oval_column':sum(1 for g in gg if g['pos']=='oval_column'),'G_table':sum(1 for g in gg if g['pos']=='table'),
     'H_oval_columns_inside_one_register':len(oo),
     'I_number_only':' '.join(r['register'] for r in rr if r['number_only']),'I_scene_only':' '.join(r['register'] for r in rr if r['scene_only']),
     'J_paired_ovals':sum(o['paired_ovals'] for o in oo),'J_ovals':sum(o['count'] for o in oo),
     'K_red':sum(1 for g in gg if g['ink']=='red'),'K_black':sum(1 for g in gg if g['ink']=='black'),'K_mixed':sum(1 for g in gg if g['ink']=='mixed'),
     'M_groups':len(gg),'M_shell':sum(1 for g in gg if g['shell']),'M_with_possible_counts':sum(1 for g in gg if g['possible']),
     'M_values_multiple_of_5':sum(1 for g in gg if g['value']!='' and g['value']%5==0),
     'five_oval_columns_multiple_of_5':sum(1 for o in oo if o['count']%5==0),'five_chain_links_multiple_of_5':' '.join(str(int(c['links']%5==0)) for c in cc if c['links'] is not None),
     'five_registers_with_group_count_multiple_of_5':sum(1 for r in rr if r['n_groups'] and r['n_groups']%5==0),
     'inv_A':iv('A'),'inv_B':iv('B'),'inv_C':iv('C'),'inv_D':iv('D'),'inv_E':iv('E'),'inv_I':iv('I'),'inv_J':iv('J'),
     'trial_registers':trial_regs.get(p,''),'trial_left_ovals':trial_ovals.get(p,''),'trial_turquoise':trial_turq.get(p,''),'trial_implement':trial_chain.get(p,''),'trial_figure_animal':trial_fa.get(p,''),
     'page_notes':d['page_notes'][:600]})
with open(f'{OUT}/pages.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# leaves table
L=[]
for k1,k2 in (('P1','P2'),('P3','P4')):
    a=P[k1]; b=P[k2]
    for i,p in enumerate(a):
        q=b[len(b)-1-i]
        L.append({'leaf':leaf[p],'face_1_pdf':p,'face_1_f':fkey(p),'face_1_panel':f'{k1} position {i+1}','face_2_pdf':q,'face_2_f':fkey(q),'face_2_panel':f'{k2} position {len(b)-i}',
                  'rank_of_face_2_for_face_1':mir['ranks'][str(p)],'rank_of_face_1_for_face_2':mir['ranks'][str(q)]})
with open(f'{OUT}/leaf_pairs.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(L[0].keys())); w.writeheader(); w.writerows(L)
print(len(rows),len(L))

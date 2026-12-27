# Flatten the 78 page records into CSV tables. Integers only.
import json, glob, csv, os
OUT='/mnt/project-files/dresden_tests_A_I'
def fkey(p):
    if p<=28: return f'F{p}'
    if p in (29,30,31,64): return 'unnumbered'
    if p<=63: return f'F{p-3}'
    return f'F{p-4}'
pages={}
for f in sorted(glob.glob('/home/user/work/visual/pg-*.json')):
    d=json.load(open(f)); pages[d['page']]=d
geom={int(f[-7:-5]):json.load(open(f)) for f in glob.glob('/home/user/work/geom/pg-*.json')}
G=[];R=[];O=[];T=[];FA=[];CH=[]
for p in sorted(pages):
    d=pages[p]
    for ri,r in enumerate(d['registers']):
        rid=str(r['id'])
        for g in r['groups']:
            G.append({'pdf_page':p,'f_key':fkey(p),'register':rid,'group_id':g['id'],'x':g['x'],'y':g['y'],'dots':g['dots'],'bars':g['bars'],
                      'shell':int(bool(g['shell'])),'value':'' if g['value'] is None else g['value'],'ink':g['ink'],'orient':g['orient'],'pos':g['pos'],
                      'beside_oval':int(bool(g['beside_oval'])),'possible':' '.join(str(v) for v in (g.get('possible') or [])),
                      'value_multiple_of_5':'' if g['value'] is None else int(g['value']%5==0),'reason':g.get('reason',''),'note':g.get('note','')})
        R.append({'pdf_page':p,'f_key':fkey(p),'register':rid,'order':ri+1,'y_top':r['y_top'],'y_bottom':r['y_bottom'],'bounded_by':r['bounded_by'],
                  'zones':' | '.join(r['zones']),'number_only':int(bool(r['number_only'])),'scene_only':int(bool(r['scene_only'])),
                  'n_groups':len(r['groups']),'n_red':sum(1 for g in r['groups'] if g['ink']=='red'),'n_black':sum(1 for g in r['groups'] if g['ink']=='black'),
                  'n_shell':sum(1 for g in r['groups'] if g['shell']),
                  'sum_values':sum(g['value'] for g in r['groups'] if g['value'] is not None),
                  'n_top_band':sum(1 for g in r['groups'] if g['pos']=='top_band'),'n_bottom_band':sum(1 for g in r['groups'] if g['pos']=='bottom_band'),
                  'n_in_scene':sum(1 for g in r['groups'] if g['pos']=='in_scene'),'n_oval_column':sum(1 for g in r['groups'] if g['pos']=='oval_column'),
                  'n_table':sum(1 for g in r['groups'] if g['pos']=='table'),
                  'n_turquoise':len(r['turquoise']),'n_figure_animal':len(r['figure_animal']),'n_chains':len(r['chains'])})
        for t in r['turquoise']:
            T.append({'pdf_page':p,'f_key':fkey(p),'register':rid,'vpos':t.get('vpos'),'hpos':t.get('hpos'),'bbox':' '.join(str(v) for v in (t.get('bbox') or [])),'shape':t.get('shape','')})
        for a in r['figure_animal']:
            FA.append({'pdf_page':p,'f_key':fkey(p),'register':rid,'figure_rel':a.get('figure_rel'),'animal_facing':a.get('animal_facing'),'form':a.get('form',''),'note':a.get('note','')})
        for c in r['chains']:
            CH.append({'pdf_page':p,'f_key':fkey(p),'register':rid,'links':c.get('links'),'possible':' '.join(str(v) for v in (c.get('possible') or [])),
                       'links_multiple_of_5':'' if c.get('links') is None else int(c['links']%5==0),'held_by_figure':c.get('held_by_figure'),'x':c.get('x'),'y':c.get('y'),'note':c.get('note','')})
    for c in d['oval_columns']:
        O.append({'pdf_page':p,'f_key':fkey(p),'register':str(c['register']),'x_center':c['x_center'],'y_top':c['y_top'],'y_bottom':c['y_bottom'],
                  'count':c['count'],'count_multiple_of_5':int(c['count']%5==0),'at_left_margin':int(bool(c['at_left_margin'])),
                  'y_centers':' '.join(str(v) for v in c['y_centers']),'paired_ovals':c['paired_ovals'],'pair_detail':c.get('pair_detail','')})
def w(name,rows):
    if not rows: return
    with open(os.path.join(OUT,name),'w',newline='') as fh:
        wr=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
w('dotbar_groups.csv',G); w('registers.csv',R); w('oval_columns.csv',O); w('turquoise.csv',T); w('figure_animal.csv',FA); w('chains.csv',CH)
json.dump({'G':G,'R':R,'O':O,'T':T,'FA':FA,'CH':CH},open('/home/user/work/flat.json','w'))
print(len(G),len(R),len(O),len(T),len(FA),len(CH))

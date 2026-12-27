import re,sys,json
F='/mnt/project-files/uploads/hearth/ac3e06b0-ad1f-4a68-b654-03f6b2bf7558'
txt=open(F,encoding='utf-8').read()
parts=re.split(r'^# PDF page (\d+)\s*$',txt,flags=re.M)
pages={}
for i in range(1,len(parts),2):
    pages[int(parts[i])]=parts[i+1]
json.dump(pages,open('/home/user/work/inventory_pages.json','w'))
kw={'oval':r'oval|cartouche|ellip','turq':r'turquoise|blue|green','chain':r'chain|link|rope|cord','register':r'register|band|tier|row','dotbar':r'dot|bar','animal':r'animal|serpent|reptil|turtle|bird|mammal|canine|jaguar|crocod|fish|deer|caiman'}
out={}
for p in sorted(pages):
    t=pages[p]
    sents=re.split(r'(?<=[.;])\s+',t.replace('\n',' '))
    out[p]={k:[s.strip() for s in sents if re.search(v,s,re.I)] for k,v in kw.items()}
json.dump(out,open('/home/user/work/inventory_kw.json','w'),indent=1)
for p in (24,26,27,28,30,34,35,38,41):
    print('==',p, ' | '.join(out[p]['oval'])[:900])

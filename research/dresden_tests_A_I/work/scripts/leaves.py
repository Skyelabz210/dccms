# L: object evidence for adjacency and leaf pairing. Integers only.
# (1) scan slivers: the right-edge sliver in image N is a neighbouring face; find which page's left edge it matches.
# (2) mirror maps: pale-zone and missing-substrate maps of page A against the left-right mirror of page B.
import numpy as np, json
from PIL import Image
imgs={n:np.asarray(Image.open(f'/home/user/work/pdfimg/pdf{n:02d}.jpg').convert('L')).astype(np.int32) for n in range(1,79)}
rgb={n:np.asarray(Image.open(f'/home/user/work/pdfimg/pdf{n:02d}.jpg').convert('RGB')).astype(np.int32) for n in range(1,79)}
def gut(n):
    s=rgb[n].sum(axis=2)[150:1200,:]; col=s.sum(axis=0)//s.shape[0]
    return min(range(0,140),key=lambda x:col[x]), min(range(540,684),key=lambda x:col[x])
G={n:gut(n) for n in imgs}
# (1) right sliver of N vs left strip of M
res={}
for n in imgs:
    lm,rm=G[n]; x0=rm+4; w=684-x0-2
    if w<20: continue
    w=min(w,48)
    S=imgs[n][120:1230:2, x0:x0+w]
    scores=[]
    for m in imgs:
        if m==n: continue
        lmm,_=G[m]; best=None
        for dx in range(-6,7,2):
            for dy in range(-24,25,4):
                xs=lmm+4+dx
                if xs<0: continue
                C=imgs[m][120+dy:1230+dy:2, xs:xs+w]
                if C.shape!=S.shape: continue
                sad=int(np.abs(S-C).sum())//S.size
                if best is None or sad<best: best=sad
        scores.append((best,m))
    scores.sort()
    res[n]=scores[:3]
seq_hits=sum(1 for n,s in res.items() if s[0][1]==n+1)
print('sliver best match = next PDF page:',seq_hits,'of',len(res))
for n in sorted(res):
    s=res[n]
    if s[0][1]!=n+1: print('  page',n,'sliver best',s[0],'then',s[1:],'(next page score', next((x for x in [ (b,m) for b,m in s] if x[1]==n+1),'not in top 3'),')')
json.dump({str(k):v for k,v in res.items()},open('/home/user/work/slivers.json','w'))

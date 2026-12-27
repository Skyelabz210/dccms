import numpy as np, json
from PIL import Image
imgs={n:np.asarray(Image.open(f'/home/user/work/pdfimg/pdf{n:02d}.jpg').convert('L')).astype(np.int32) for n in range(1,79)}
rgb={n:np.asarray(Image.open(f'/home/user/work/pdfimg/pdf{n:02d}.jpg').convert('RGB')).astype(np.int32) for n in range(1,79)}
def gut(n):
    s=rgb[n].sum(axis=2)[150:1200,:]; col=s.sum(axis=0)//s.shape[0]
    return min(range(0,140),key=lambda x:col[x]), min(range(540,684),key=lambda x:col[x])
G={n:gut(n) for n in imgs}
res={}
for n in imgs:
    lm,rm=G[n]; x1=lm-4; w=min(48,x1-2)
    if w<16: res[n]=None; continue
    S=imgs[n][120:1230:2, x1-w:x1]
    scores=[]
    for m in imgs:
        if m==n: continue
        _,rmm=G[m]; best=None
        for dx in range(-6,7,2):
            for dy in range(-24,25,4):
                xe=rmm-4+dx
                C=imgs[m][120+dy:1230+dy:2, xe-w:xe]
                if C.shape!=S.shape: continue
                sad=int(np.abs(S-C).sum())//S.size
                if best is None or sad<best: best=sad
        scores.append((best,m))
    scores.sort(); res[n]=scores[:3]
hits=sum(1 for n,s in res.items() if s and s[0][1]==n-1)
print('left sliver best match = previous PDF page:',hits,'of',sum(1 for s in res.values() if s))
for n in sorted(res):
    s=res[n]
    if s and s[0][1]!=n-1: print('  page',n,'left sliver best',s[0],'then',s[1:])
json.dump({str(k):v for k,v in res.items()},open('/home/user/work/slivers_left.json','w'))

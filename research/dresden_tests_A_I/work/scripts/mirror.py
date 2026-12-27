# Leaf pairing by mirror evidence: a leaf's two faces share its outline and its losses, left-right mirrored.
# Feature: per-cell count of dark (missing-substrate / mount-visible) pixels inside the page box, on a 12 x 24 grid.
import numpy as np, json
from PIL import Image
rgb={n:np.asarray(Image.open(f'/home/user/work/pdfimg/pdf{n:02d}.jpg').convert('RGB')).astype(np.int32) for n in range(1,79)}
def box(n):
    a=rgb[n]; s=a.sum(axis=2)
    col=s[150:1200,:].sum(axis=0)//1050
    lm=min(range(0,140),key=lambda x:col[x]); rm=min(range(540,684),key=lambda x:col[x])
    return lm,rm
CW,CH=12,24
def feat(n):
    lm,rm=box(n); a=rgb[n][:,lm+3:rm-2]; s=a.sum(axis=2)
    H=s.shape[0]; W=s.shape[1]
    dark=(s<210)
    f=np.zeros((CH,CW),np.int64)
    for i in range(CH):
        for j in range(CW):
            c=dark[i*H//CH:(i+1)*H//CH, j*W//CW:(j+1)*W//CW]
            f[i,j]=int(c.sum())*1000//c.size   # per-mille dark
    return f
Fe={n:feat(n) for n in rgb}
def dist(a,b): return int(np.abs(a-b).sum())
P1=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,22,23,24]
P2=[25,26,27,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48]
P3=[49,65,66,67,68,69,70,71,72,73,74,75,76,77,64,28,29,30,31]
P4=[18,19,20,21,63,50,51,52,53,54,55,56,57,58,59,60,61,62,78]
def proposed(A,B): return {A[i]:B[len(B)-1-i] for i in range(len(A))}
prop={}; prop.update(proposed(P1,P2)); prop.update(proposed(P3,P4))
prop.update({v:k for k,v in list(prop.items())})
ranks=[]; out=[]
for n in range(1,79):
    m=Fe[n][:, ::-1]
    sc=sorted((dist(m,Fe[k]),k) for k in Fe if k!=n)
    r=[k for _,k in sc].index(prop[n])+1
    darkmass=int(Fe[n].sum())
    ranks.append(r); out.append((n,prop[n],r,sc[0],darkmass))
for o in out: print(o)
print('rank of proposed partner among 77: rank1 =',sum(1 for r in ranks if r==1),' top3 =',sum(1 for r in ranks if r<=3),' top10 =',sum(1 for r in ranks if r<=10), 'median rank', sorted(ranks)[38])
json.dump({'proposed':{str(k):v for k,v in prop.items()},'ranks':{str(o[0]):o[2] for o in out}},open('/home/user/work/mirror_ranks.json','w'))

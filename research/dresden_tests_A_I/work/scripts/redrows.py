import sys
from PIL import Image
import numpy as np
def gutters(a):
    s=a.sum(axis=2)[150:1200,:]
    col=s.sum(axis=0)//s.shape[0]
    lm=min(range(0,140),key=lambda x:col[x]); rm=min(range(540,684),key=lambda x:col[x])
    return lm,rm
p=sys.argv[1]
a=np.asarray(Image.open(p).convert('RGB')).astype(np.int32)
lm,rm=gutters(a)
R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]
red=(R>=110)&(R-G>=45)&(R-B>=45)
x0,x1=lm+8,rm-8
W=x1-x0
prof=red[:,x0:x1].sum(axis=1)
# run-length by rows with prof*3>=W (a third of width)
print('W',W)
for y in range(a.shape[0]):
    if prof[y]*4>=W: print(y,prof[y])

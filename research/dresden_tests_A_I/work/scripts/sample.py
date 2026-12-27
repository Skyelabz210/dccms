import sys
from PIL import Image
import numpy as np
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.int32)
x0,y0,x1,y1=map(int,sys.argv[2:6])
c=a[y0:y1,x0:x1].reshape(-1,3)
R,G,B=c[:,0],c[:,1],c[:,2]
m=(G-R>=20)&(B-R>=10)
print('n',len(c),'turq-ish',int(m.sum()))
sel=c[m]
if len(sel):
    for q in (10,25,50,75,90):
        idx=len(sel)*q//100
        print(q, sorted(sel[:,0])[idx], sorted(sel[:,1])[idx], sorted(sel[:,2])[idx], sorted((sel[:,1]-sel[:,0]))[idx], sorted((sel[:,2]-sel[:,0]))[idx])
# also overall substrate
for q in (10,50,90):
    idx=len(c)*q//100
    print('all',q,sorted(R)[idx],sorted(G)[idx],sorted(B)[idx])

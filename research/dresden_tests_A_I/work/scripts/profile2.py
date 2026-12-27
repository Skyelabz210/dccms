import sys
from PIL import Image
import numpy as np
for p in sys.argv[1:]:
    a=np.asarray(Image.open(p).convert('RGB')).astype(np.int64)
    s=a.sum(axis=2)[150:1200,:]
    col=s.sum(axis=0)//s.shape[0]   # integer mean of R+G+B
    # print minima in left zone 0..140 and right zone 540..684
    L=list(range(0,140)); R=list(range(540,684))
    lm=min(L,key=lambda x:col[x]); rm=min(R,key=lambda x:col[x])
    print(p.split('/')[-1], 'leftmin',lm,col[lm],'rightmin',rm,col[rm],'mid',col[342])

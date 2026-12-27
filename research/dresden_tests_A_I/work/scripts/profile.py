import sys
from PIL import Image
import numpy as np
p=sys.argv[1]
a=np.asarray(Image.open(p).convert('RGB')).astype(np.int32)
H,W,_=a.shape
s=a.sum(axis=2)
# dark pixel: sum < 180
dark=(s<180)
band=dark[200:1150,:]
col=band.sum(axis=0)
print(H,W)
print(' '.join(f'{x}:{c}' for x,c in enumerate(col) if c>300))

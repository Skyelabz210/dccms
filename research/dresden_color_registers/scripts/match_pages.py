# Match each photo to the WDL page by integer sum of absolute differences on 57x112 grayscale thumbnails.
import sys, glob, numpy as np
from PIL import Image
ids={'IMG_2187':'4a30bb4f-2a01-4e4e-9b50-59dbef45cad3','IMG_2189':'612f0ed4-9b0f-492f-b366-ccfba861522a','IMG_2190':'4d9e468d-7ab1-433c-aff6-ccbcbbba485c','IMG_2199':'897510fd-ae0e-49cd-a444-60cd113a83b6','IMG_2200':'56cedeb5-750f-4475-8ec0-c115472c63fc','IMG_2201':'6af85676-fd1f-422c-a556-038508f4fe12'}
def thumb(path):
    im=Image.open(path).convert('L').resize((171,338),Image.BOX)
    return np.asarray(im,dtype=np.int64)
fs=sorted(glob.glob('wdl/p-*.jpg'))
W=[thumb(f) for f in fs]
for k,v in ids.items():
    t=thumb('/mnt/project-files/uploads/hearth/'+v)
    scores=[(int(np.abs(t-w).sum()),i+1) for i,w in enumerate(W)]
    scores.sort()
    print(k, 'best PDF pages (SAD, page):', scores[:3])

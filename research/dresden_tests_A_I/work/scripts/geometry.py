# Integer-only page geometry for the WDL facsimile rendered at 140 dpi (1774x3500).
# Measures: page x/y extent, horizontal red rules, vertical red rules, turquoise components.
import sys, json
from PIL import Image
import numpy as np
import scipy.ndimage as ndi

def load(p): return np.asarray(Image.open(p).convert('RGB')).astype(np.int32)

def gutters(a):
    H,W,_=a.shape
    s=a.sum(axis=2)[390:3110,:]
    col=s.sum(axis=0)//s.shape[0]
    lz=range(0,363); rz=range(1400,W)
    lm=min(lz,key=lambda x:col[x]); rm=min(rz,key=lambda x:col[x])
    return lm,rm,col

def vext(a,x0,x1):
    # page top/bottom: darkest row band in top and bottom 13% (mounting gap), page starts past it
    s=a.sum(axis=2)[:,x0:x1]
    m=s.sum(axis=1)//(x1-x0)
    H=a.shape[0]; z=H*13//100
    t=min(range(0,z),key=lambda y:m[y]); b=min(range(H-z,H),key=lambda y:m[y])
    # move inward until row mean recovers to >= half of mid-page mean
    seg=np.sort(m[H//4:3*H//4]); mid=int(seg[seg.size//2])
    y0=t
    while y0<z and m[y0]*2<mid: y0+=1
    y1=b
    while y1>H-z and m[y1]*2<mid: y1-=1
    return y0,y1

def red_mask(a):
    R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]
    return (R>=110)&(R-G>=45)&(R-B>=45)

def turq_mask(a):
    R,G,B=a[:,:,0],a[:,:,1],a[:,:,2]
    return (G-R>=20)&(B-R>=12)&(G>=70)

def runs_longest(v, gap):
    # v: 1D bool; longest run after closing gaps <= gap; returns (len,start,end)
    idx=np.flatnonzero(v)
    if idx.size==0: return (0,-1,-1)
    br=np.flatnonzero(np.diff(idx)>gap+1)
    starts=np.concatenate(([idx[0]],idx[br+1])); ends=np.concatenate((idx[br],[idx[-1]]))
    L=ends-starts+1; k=int(np.argmax(L))
    return (int(L[k]),int(starts[k]),int(ends[k]))

def horiz_rules(red,x0,x1,y0,y1,half=6,gap=24,num=1,den=2):
    sub=red[:,x0:x1].astype(np.int32)
    cs=np.vstack([np.zeros((1,sub.shape[1]),np.int32),np.cumsum(sub,axis=0)])
    W=x1-x0
    best=np.zeros(red.shape[0],np.int64); se=[None]*red.shape[0]
    for y in range(max(y0,half),min(y1,red.shape[0]-half-1)):
        pres=(cs[y+half+1]-cs[y-half])>0
        L,s,e=runs_longest(pres,gap)
        best[y]=L; se[y]=(s+x0,e+x0)
    hits=[y for y in range(red.shape[0]) if best[y]*den>=W*num]
    bands=[]
    for y in hits:
        if bands and y<=bands[-1][1]+2: bands[-1][1]=y; bands[-1][2]=max(bands[-1][2],int(best[y]))
        else: bands.append([y,y,int(best[y])])
    out=[]
    for b0,b1,L in bands:
        ym=(b0+b1)//2
        out.append({'y0':b0,'y1':b1,'y_mid':ym,'run_px':L,'run_of_width':f'{L}/{W}','x_start':se[ym][0],'x_end':se[ym][1]})
    return out,best

def vert_rules(red,x0,x1,y0,y1,half=6,gap=30,minlen=400):
    sub=red[y0:y1,:].astype(np.int32)
    cs=np.hstack([np.zeros((sub.shape[0],1),np.int32),np.cumsum(sub,axis=1)])
    out=[];cur=None
    for x in range(x0,x1):
        pres=(cs[:,x+half+1]-cs[:,x-half])>0
        L,s,e=runs_longest(pres,gap)
        if L>=minlen:
            if cur and x<=cur['x1']+2:
                cur['x1']=x
                if L>cur['run_px']: cur.update(run_px=L,y_start=s+y0,y_end=e+y0)
            else:
                cur={'x0':x,'x1':x,'run_px':L,'y_start':s+y0,'y_end':e+y0}; out.append(cur)
    return out

def main(p,outjson,overlay=None):
    a=load(p); H,W,_=a.shape
    lm,rm,col=gutters(a)
    x0,x1=lm+12,rm-12
    y0,y1=vext(a,x0,x1)
    red=red_mask(a); tq=turq_mask(a)
    hr,_=horiz_rules(red,x0,x1,y0,y1,num=1,den=3)
    vr=vert_rules(red,x0,x1,y0,y1)
    # turquoise components
    lab,n=ndi.label(tq[y0:y1+1,x0:x1+1],structure=np.ones((3,3),int))
    comps=[]
    if n:
        objs=ndi.find_objects(lab)
        areas=ndi.sum_labels(np.ones_like(lab),lab,index=np.arange(1,n+1)).astype(np.int64)
        for i,sl in enumerate(objs):
            ar=int(areas[i])
            if ar<400: continue
            comps.append({'x0':sl[1].start+x0,'y0':sl[0].start+y0,'x1':sl[1].stop-1+x0,'y1':sl[0].stop-1+y0,'area':ar})
    tq_total=int(tq[y0:y1+1,x0:x1+1].sum())
    red_total=int(red[y0:y1+1,x0:x1+1].sum())
    res={'page':p,'gutter_left':lm,'gutter_right':rm,'x0':x0,'x1':x1,'y0':y0,'y1':y1,
         'hrules':hr,'vrules':vr,'turq_components':comps,'turq_pixels':tq_total,'red_pixels':red_total,
         'page_pixels':(x1-x0+1)*(y1-y0+1)}
    json.dump(res,open(outjson,'w'),indent=1)
    if overlay:
        from PIL import ImageDraw
        im=Image.open(p).convert('RGB'); d=ImageDraw.Draw(im)
        d.rectangle([x0,y0,x1,y1],outline=(0,255,0),width=4)
        for r in hr: d.rectangle([r['x_start'],r['y0']-6,r['x_end'],r['y1']+6],fill=(255,0,255))
        for v in vr: d.rectangle([v['x0'],v['y_start'],v['x1'],v['y_end']],outline=(255,128,0),width=5)
        for c in comps: d.rectangle([c['x0'],c['y0'],c['x1'],c['y1']],outline=(0,0,255),width=5)
        im.resize((W//4,H//4)).save(overlay)
    return res

if __name__=='__main__':
    r=main(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
    print(r['page'].split('/')[-1],'x',r['x0'],r['x1'],'y',r['y0'],r['y1'],'H-rules',[(h['y_mid'],h['run_of_width']) for h in r['hrules']],'V-rules',len(r['vrules']),'turq comps',len(r['turq_components']),'turq px',r['turq_pixels'])

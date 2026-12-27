# Make ruler-annotated tiles in the 1774x3500 frame for visual reading.
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.load_default(size=22); Fs=ImageFont.load_default(size=28)
def ruler_tile(im, X0, Y0, X1, Y1, step=50, label_every=100):
    crop=im.crop((X0,Y0,X1,Y1))
    w,h=crop.size; S=90
    out=Image.new('RGB',(w+S*2,h+40),(255,255,255)); out.paste(crop,(S,40))
    d=ImageDraw.Draw(out)
    for y in range((Y0//step)*step, Y1+1, step):
        if y<Y0: continue
        yy=y-Y0+40; L=18 if y%label_every==0 else 8
        d.line([(S-L,yy),(S,yy)],fill=(0,0,0),width=2); d.line([(S+w,yy),(S+w+L,yy)],fill=(0,0,0),width=2)
        if y%label_every==0:
            d.text((2,yy-11),str(y),fill=(0,0,0),font=F); d.text((S+w+20,yy-11),str(y),fill=(0,0,0),font=F)
    for x in range((X0//100)*100, X1+1, 100):
        if x<X0: continue
        xx=x-X0+S; d.line([(xx,26),(xx,40)],fill=(0,0,0),width=2)
        if x%200==0: d.text((xx-20,2),str(x),fill=(0,0,0),font=F)
    return out
def main(n):
    g=json.load(open(f'/home/user/work/geom/pg-{n:02d}.json'))
    im=Image.open(f'/home/user/work/r140/pg-{n:02d}.jpg').convert('RGB')
    W,H=im.size
    X0=max(0,g['x0']-50); X1=min(W,g['x1']+50); Y0=max(0,g['y0']-40); Y1=min(H,g['y1']+40)
    d=f'/home/user/work/tiles/pg-{n:02d}'; os.makedirs(d,exist_ok=True)
    # overview: downscale by 3 with ruler labels every 250
    ov=ruler_tile(im,X0,Y0,X1,Y1,step=50,label_every=250)
    ov=ov.resize((ov.width//3,ov.height//3)); ov.save(f'{d}/overview.jpg',quality=90)
    # tiles: height 640, overlap 120
    th=640; ov_=120; y=Y0; k=0
    while y<Y1:
        y2=min(Y1,y+th)
        t=ruler_tile(im,X0,y,X1,y2); k+=1
        t.save(f'{d}/tile{k:02d}_y{y}-{y2}.jpg',quality=92)
        if y2>=Y1: break
        y=y2-ov_
    return k
if __name__=='__main__':
    for n in range(1,79): print(n, main(n))

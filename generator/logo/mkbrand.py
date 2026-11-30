"""Builds brand assets from their real Facebook badge (white bg soft-keyed). Logo shown on cream tiles only."""
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
SRC='/workspace/lead-lfn8/logo_fb_badge_crop.png'
def key(im):
    a=np.asarray(im).astype(float); d=(255-a).max(axis=2)
    return a,d,np.clip((d-18)*255/(90-18),0,255)
im=Image.open(SRC).convert('RGB')
a,d,al=key(im)
L=Image.fromarray(np.dstack([a,al]).astype('uint8'),'RGBA');L=L.crop(L.getbbox())
L2=L.resize((L.width*2,L.height*2),Image.LANCZOS);L2.save('assets/brand/badge.png',optimize=True);L2.save('assets/brand/badge.webp','WEBP',quality=90)
im=Image.open(SRC).convert('RGB').crop((140,125,520,438))
a,d,al=key(im);mask=d>40
lab,n=ndimage.label(mask);sizes=ndimage.sum(mask,lab,range(1,n+1))
keep=np.zeros_like(mask)
for i,s in enumerate(sizes,1):
    if s>800: keep|=lab==i
keep=ndimage.binary_dilation(keep,iterations=3)
E=Image.fromarray(np.dstack([a,al*keep]).astype('uint8'),'RGBA');E=E.crop(E.getbbox())
E2=E.resize((E.width*2,E.height*2),Image.LANCZOS);E2.save('assets/brand/emblem.png',optimize=True);E2.save('assets/brand/emblem.webp','WEBP',quality=90)
for s in (16,32,180,512):
    bg=Image.new('RGBA',(s,s),(0,0,0,0));ImageDraw.Draw(bg).rounded_rectangle([0,0,s-1,s-1],radius=max(2,s//5),fill=(246,241,230,255))
    e=E2.copy();e.thumbnail((int(s*.92),int(s*.92)),Image.LANCZOS)
    bg.alpha_composite(e,((s-e.width)//2,(s-e.height)//2));bg.save(f'assets/brand/icon-{s}.png')
Image.open('assets/brand/icon-512.png').save('assets/brand/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
print('brand ok',L2.size,E2.size)

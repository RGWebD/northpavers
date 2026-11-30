from PIL import Image, ImageFilter, ImageDraw, ImageOps
import os,sys
import numpy as np
from photos import P,BLUR,CROP
SRC='/workspace/lead-lfn8';OUT='assets/img';W='/workspace/northpavers-work'
def fblur(im,b):
    Wd,H=im.size;x0,y0,x1,y1=[int(v) for v in (b[0]*Wd,b[1]*H,b[2]*Wd,b[3]*H)]
    bl=im.filter(ImageFilter.GaussianBlur(30))
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse([x0,y0,x1,y1],fill=255) if (x1-x0)<Wd*.15 else ImageDraw.Draw(m).rounded_rectangle([x0,y0,x1,y1],radius=20,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(14))
    return Image.composite(bl,im,m)
os.makedirs(OUT,exist_ok=True)
for n,_,_ in P:
    im=ImageOps.exif_transpose(Image.open(f'{SRC}/{n}.jpg')).convert('RGB')
    for b in BLUR.get(n,[]): im=fblur(im,b)
    if n in CROP:
        c=CROP[n];im=im.crop((int(c[0]*im.width),int(c[1]*im.height),int(c[2]*im.width),int(c[3]*im.height)))
    if n in BLUR: im.save(f'{W}/blur_{n}.jpg',quality=85)
    for w in (1500,1000,600):
        if w>im.width: continue
        j=im.copy()
        if j.width>w: j=j.resize((w,round(j.height*w/j.width)),Image.LANCZOS)
        j.save(f'{OUT}/{n}-{w}.webp','WEBP',quality=78,method=5)
    if im.width<1500 and not os.path.exists(f'{OUT}/{n}-{im.width}.webp'):
        im.save(f'{OUT}/{n}-{im.width}.webp','WEBP',quality=78,method=5)
# line-sketch of the same walkway photo for the compare slider (Canny edges on a grid)
import cv2
g=cv2.imread(f'{SRC}/g02.jpg',0);g=cv2.resize(g,(1000,1333),interpolation=cv2.INTER_AREA)
b=cv2.GaussianBlur(cv2.bilateralFilter(g,9,60,60),(5,5),0)
e=cv2.dilate(cv2.Canny(b,45,120),np.ones((2,2),np.uint8))
o=np.zeros((1333,1000,3),np.uint8);o[:]=(28,48,17)
for x in range(0,1000,40): o[:,x]=(40,66,28)
for y in range(0,1333,40): o[y,:]=(40,66,28)
o[e>0]=(216,231,239)
Image.fromarray(o[:,:,::-1]).save(f'{OUT}/sketch-g02-1000.webp','WEBP',quality=82)
print('done',len(P))

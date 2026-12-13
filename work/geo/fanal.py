"""Survey height sections to compare the dimensions of the four roofs."""
import numpy as np
from scipy.stats import binned_statistic_2d as bin
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
p=Path('qa/cim')
x,y,z=np.load(p/'L.npy').T
# Retain highest return per 25cm inside slab. Partial obstruction from the cranes
def tile(a,b,c,title,vmin,vmax,box,sz=5):
    x0,y0,x1,y1=box
    r=(c>vmin)&(c<vmax)
    w=(x1-x0)*sz;h=(y1-y0)*sz
    u=bin(a[r],b[r],c[r],'max',bins=(w,h),range=((x0,x1),(y0,y1))).statistic.T[::-1]
    from scipy.ndimage import maximum_filter as maximum
    t=maximum(np.nan_to_num(u,nan=-999.),size=2)
    g=np.interp(t,[vmin-1,vmin,vmax],[12,18,235]).astype('uint8')
    img=np.stack([np.clip(g*.94,0,255),g,g*1.04],axis=2).astype('uint8')
    o=Image.fromarray(img)
    d=ImageDraw.Draw(o,'RGBA')
    for i in np.arange(x0,x1,5):
        t=(i-x0)*sz
        d.line((t,0,t,h),fill=(121,191,221,123 if i%10 else 223))
        d.text((t+1,4),str(i))
    for i in np.arange(y0,y1,5):
        t=h-(i-y0)*sz
        d.line((0,t,w,t),fill=(121,191,221,123 if i%10 else 223))
        d.text((0,t),str(i))
    o.save(p/(title+'.png'))
tile(x,y,z,'terrats',.5,67,(-50,-70,50,60),7)
tile(x,z,y,'gloria',-65,-50,(-35,0,35,65),9)
tile(y,z,x,'creuer',7,26,(-65,0,50,65),7)
tile(x,z,y,'absis',20,43,(-40,0,40,65),9)
tile(x,z,y,'transepte',-6,6,(-45,0,45,61),8)

"""El pas del temps. Full-resolution type, set once per change.
Ink plate and secondary text opacity remain independent in the DI."""
from pathlib import Path
from functools import lru_cache
import os,math
import numpy as np
from PIL import Image,ImageDraw as Draw,ImageFont as Font,ImageFilter
from dates import value,root,FPS,timing
from aspecte import ease
base=Path('/System/Library/Fonts')
stock={
 'serif':('Supplemental/Baskerville.ttc',4),
 'book':('Supplemental/Baskerville.ttc',0),
 'classic':('Optima.ttc',0),
 'modern':('Avenir Next.ttc',5),
 'bold':('Avenir Next.ttc',2),
 'bodoni':('Supplemental/Bodoni 72.ttc',0),
 'monument':(str(root/'type/Cinzel.ttf'),0),
 'italic':('Supplemental/Baskerville.ttc',2)}
@lru_cache(None)
def glyphs(name,sz):
    f,i=stock[name]
    obj=Font.truetype(str(base/f),sz,index=i)
    if name=='monument':
        try:obj.set_variation_by_axes([482])
        except Exception:pass
    return obj
paper=(255,251,240)
sun=(253,224,173)
ash=(237,235,229)
W,H=3840,2160
def spacing(d,text,x,y,name,sz,tracking,fill,align='left',monospace=None,stroke=0):
    font=glyphs(name,sz)
    lengths=[monospace or font.getlength(c) for c in text]
    if align=='centre':x-=(sum(lengths)+tracking*(len(text)-1))*.5
    for j,c in enumerate(text):
        if c!=' ':
            loc=round(x+lengths[j]*.5),int(y)
            d.text(loc,c,font=font,anchor='ms',fill=fill,stroke_width=stroke)
        x+=lengths[j]+tracking
    return x-tracking
def inscribe(img,kernel=5,level=.67,soft=.46):
    # A fine contact shadow, then a diffuse lift against bright cloud.
    import cv2
    a=np.asarray(img)
    alpha=a[...,3]
    inner=cv2.GaussianBlur(alpha,(0,0),kernel)
    outer=cv2.GaussianBlur(alpha,(0,0),kernel*2.6)
    shadow=(255.-(255.-inner.astype('f')*level)*(1.-(soft/255.)*outer.astype('f'))).astype('uint8')
    ink=Image.new('RGBA',img.size,(8,8,13,0))
    ink.putalpha(Image.fromarray(shadow))
    ink=ink.transform(ink.size,Image.Transform.AFFINE,(1,0,-1,0,1,-3))
    ink.alpha_composite(img)
    return ink
def fade(img,amount):
    if amount>=.999:return img
    n=img.copy()
    n.putalpha(img.getchannel('A').point(lambda i:round(amount*i)))
    return n
def cross(t,start,stop,width=.57):
    return ease(start,start+width,t)*(1.-ease(stop-width,stop,t))
# Keep the counter in one place and in the same four tabular widths.
@lru_cache(maxsize=12)
def cartouche(year,face):
    a=Image.new('RGBA',(484,213));d=Draw.Draw(a)
    x=52;y=153
    if face=='serif':
        spacing(d,str(year),x,y,face,136,4,paper)
    elif face=='classic':spacing(d,str(year),x,y,face,135,1,paper,stroke=1)
    elif face=='bodoni':spacing(d,str(year),x,y,face,134,4,paper,stroke=1)
    elif face=='modern':spacing(d,str(year),x,y,face,122,5,paper)
    else:spacing(d,str(year),x,y,face,136,5,paper,monospace=73,stroke=1)
    return inscribe(a,kernel=6,level=.572,soft=.453)
@lru_cache(maxsize=12)
def signature(line):
    a=Image.new('RGBA',(1676,161));d=Draw.Draw(a)
    spacing(d,line,62,86,'bold',61,6,paper,stroke=1)
    return inscribe(a,kernel=4,level=.968,soft=.797)
@lru_cache(maxsize=3)
def projection():
    a=Image.new('RGBA',(1454,263));d=Draw.Draw(a)
    spacing(d,'A VISION OF',62,95,'bold',45,9,paper)
    spacing(d,'COMPLETION',58,194,'monument',82,5,paper)
    return inscribe(a,level=.85)
@lru_cache(maxsize=2)
def final():
    a=Image.new('RGBA',(W,622));d=Draw.Draw(a)
    spacing(d,'SAGRADA FAMÍLIA',W/2.,309,'monument',161,27,paper,'centre')
    spacing(d,'BARCELONA',W/2.,443,'bold',46,17,sun,'centre')
    return inscribe(a,kernel=9,level=.73,soft=.69)
cues=[(.161,4.019,.453,'BARCELONA  ·  SAGRADA FAMÍLIA'),
 (4.296,7.02,.44,'ANTONI GAUDÍ TAKES OVER'),
 (20.114,24.461,.653,'NATIVITY FAÇADE'),
 (28.986,30.664,.229,'FIRST BELL TOWER'),
 (33.57,37.168,.494,'GAUDÍ’S WORKSHOP BURNS'),
 (37.902,41.461,.649,'PASSION FAÇADE'),
 (47.594,49.768,.371,'CENTRAL NAVE'),
 (56.119,60.781,.693,'THE NAVE IS COMPLETE'),
 (75.954,78.396,.421,'THE STAR OF MARY'),
 (80.233,82.828,.441,'THE EVANGELISTS'),
 (92.746,99.231,.766,'144 YEARS LATER')]
def calendar(t,year):
    if year:
        line,opacity='',0.
        for start,stop,ramp,event in cues:
            if start<=t<stop:line,opacity=event,cross(t,start,stop,ramp)
        return (year,line,round(opacity*120)),ease(.038,.703,t)*(1.-ease(99.028,99.651,t))
    if t<108.95:return ('vision',),cross(t,100.182,107.916,.754)
    return ('mark',),ease(111.513,113.164,t)*(1.-ease(115.16,115.974,t))
class Lettering:
    def __init__(self,m):
        self.m=m;self.last=None
        self.face=os.environ.get('TYPECAST','F')
    def typeset(self,state):
        if self.face in list('ABCDEFGHIJ'):
            from foneria import apply
            return apply(self,state)
        canvas=Image.new('RGBA',(W,H))
        if state[0]=='mark':
            canvas.alpha_composite(final(),(0,779))
            # Composer attribution travels in both file tags, the post and credits page.
        elif state[0]=='vision':
            canvas.alpha_composite(projection(),(119,82))
        else:
            year,caption,alpha=state
            canvas.alpha_composite(cartouche(year,self.face),(119,74))
            if caption:canvas.alpha_composite(fade(signature(caption),alpha/120.),(119,219))
        if self.m.w!=W:canvas=canvas.resize((self.m.w,self.m.h),Image.Resampling.LANCZOS)
        self.m.titles(np.asarray(canvas))
    def set(self,p,k,n,year=None):
        t=(float(p[4,2])-1)/24.
        year=value(k,n) if year is None else year
        state,opacity=calendar(t,year)
        if k=='DV07' and t<38.4:
            # Emerge from the dark workshop over 15 exposures.
            opacity*=.417+.583*ease(37.411,37.713,t)
            p[15,0]*=.302+.698*ease(37.39,38.041,t)
            p[15,1:]=[.028,.021,.016]
        if k=='DX13' and n<16:
            p[15,0]*=.88+.12*ease(1,15,n)
        if k=='DS11':
            if n<=146:
                p[15,0]*=1.-.249*ease(73.15,73.692,t)
                p[15,1:]=[.049,.06,.087]
            else:
                # Carry a trace of bright sky onto the reverse shot.
                p[15,0]*=.848+.152*ease(73.705,74.238,t)
                p[15,1:]=[.587,.574,.561]
            opacity*=1.-ease(77.864,78.519,t)
        if k=='DL11':
            opacity*=ease(79.788,80.263,t)
        if opacity>0.:
            if state!=self.last:
                self.typeset(state);self.last=state
            burn=.282
            if k=='DS11':burn+=.217*ease(73.24,73.691,t)*(1.-ease(75.22,76.05,t))
            if k in ('DG06','DD09','DM10'):burn=.127
            p[13,0]=opacity*(burn if state[0]!='mark' else 0)
            p[13,1]=opacity
        # Let the first image be seen immediately. Retire the view on the natural ring.
        p[15,0]*=(.78+.22*ease(0.,.541,t))*(1.-ease(111.467,114.792,t))


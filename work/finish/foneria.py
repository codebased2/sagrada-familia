"""Optical proofs for the year, intertitles and final card on the photographed plates."""
import temps as t
from temps import spacing,inscribe,fade,Draw,Image,paper,sun,glyphs,root
from functools import lru_cache
import numpy as np,os,sys
t.stock.update({
 'Didot':('Supplemental/Didot.ttc',0),'Didot italic':('Supplemental/Didot.ttc',1),
 'Helvetica Neue':('HelveticaNeue.ttc',10),'Helvetica':('HelveticaNeue.ttc',0),'Neue Bold':('HelveticaNeue.ttc',1),
 'Optima':('Optima.ttc',0),'Optima Bold':('Optima.ttc',1),'Gill Sans':('Supplemental/GillSans.ttc',0),
 'Bodoni':('Supplemental/Bodoni 72.ttc',0),'Bodoni Italic':('Supplemental/Bodoni 72.ttc',1),
 'Futura':('Supplemental/Futura.ttc',0),'Futura Condensed':('Supplemental/Futura.ttc',3)})
options={
 'A':('Didot','Helvetica Neue',('Didot',149,1,82,1),('Helvetica Neue',53,8,0),('Didot',229,1,1),('Helvetica Neue',45,16)),
 'B':('Helvetica Neue','Helvetica Neue',('Helvetica Neue',139,-3,77,0),('Helvetica Neue',62,0,0),('Helvetica Neue',201,-5,0),('Helvetica',54,4)),
 'C':('Optima','Gill Sans',('Optima',145,4,79,1),('Gill Sans',58,9,1),('Optima',163,21,1),('Gill Sans',49,14)),
 'D':('Bodoni Italic','Futura',('Bodoni Italic',159,0,77,2),('Futura',52,8,0),('Bodoni Italic',245,0,1),('Futura',45,13))}
from tallerTipus import register,drawtitle
register(t,options)
captions={'THE STAR OF MARY':'The star of Mary','THE EVANGELISTS':'The Evangelists','THE NAVE IS COMPLETE':'The nave is complete','144 YEARS LATER':'144 years later','BARCELONA  ·  SAGRADA FAMÍLIA':'Barcelona  /  Sagrada Família','ANTONI GAUDÍ TAKES OVER':'Antoni Gaudí takes over','NATIVITY FAÇADE':'Nativity façade','FIRST BELL TOWER':'First bell tower','GAUDÍ’S WORKSHOP BURNS':'Gaudí’s workshop burns','PASSION FAÇADE':'Passion façade','CENTRAL NAVE':'Central nave'}
@lru_cache(36)
def yearface(k,year):
    a=Image.new('RGBA',(578,240));d=Draw.Draw(a)
    f,s,track,mono,stroke=options[k][2]
    spacing(d,str(year),49 if k!='D' else 39,167,f,s,track,paper,monospace=mono,stroke=stroke)
    return inscribe(a,kernel=5,level=.70,soft=.69)
@lru_cache(24)
def label(k,line):
    a=Image.new('RGBA',(1964,170));d=Draw.Draw(a)
    f,s,track,stroke=options[k][3]
    if k in ('B','G','I','J'):line=captions.get(line,line)
    end=spacing(d,line,59,96,f,s,track,paper,stroke=stroke)
    assert end<1910,end
    return inscribe(a,kernel=4,level=.89,soft=.79)
@lru_cache(8)
def last(k):
    a=Image.new('RGBA',(3840,720));d=Draw.Draw(a)
    if k in 'EFGHIJ':
        drawtitle(k,a,d,t)
        return inscribe(a,kernel=8,level=.65,soft=.63)
    f,s,track,stroke=options[k][4]
    title='SAGRADA FAMÍLIA' if k=='C' else 'Sagrada Família'
    if track<=1:
        font=glyphs(f,s)
        d.text((1920,361),title,font=font,fill=paper,anchor='ms',stroke_width=stroke)
    else:spacing(d,title,1920,352,f,s,track,paper,'centre',stroke=stroke)
    f,s,track=options[k][5]
    spacing(d,'Barcelona' if k=='B' else 'BARCELONA',1920,490,f,s,track,sun,'centre')
    return inscribe(a,kernel=8,level=.65,soft=.63)
@lru_cache(6)
def completion(k):
    a=Image.new('RGBA',(1576,329));d=Draw.Draw(a)
    _,_,(ff,_,_,_,stroke),(f,s,track,st),_,_=options[k]
    if k=='F':
        # Maintain the distinction between the celebration and the imagined
        # exterior even when the screening copy plays inline on a phone.
        spacing(d,'A VISION OF',58,99,'Berkeley Mono',88,2,paper,stroke=1)
        spacing(d,'Completion',54,244,'DIN Condensed',153,0,paper)
        return inscribe(a,kernel=5,level=.84,soft=.77)
    spacing(d,'A vision of' if k=='B' else 'A VISION OF',58,100,f,s-4,track,paper,stroke=st)
    spacing(d,'COMPLETION' if k=='C' else 'Completion',56,227,ff,101 if k=='C' else 119,5 if k=='C' else 0,paper,stroke=stroke)
    return inscribe(a,kernel=5,level=.86,soft=.72)
def apply(self,state):
    k=self.face
    canvas=Image.new('RGBA',(3840,2160))
    if state[0]=='mark':canvas.alpha_composite(last(k),(0,739))
    elif state[0]=='vision':canvas.alpha_composite(completion(k),(119,78))
    else:
        y,caption,alpha=state
        canvas.alpha_composite(yearface(k,y),(119,60))
        if caption:canvas.alpha_composite(fade(label(k,caption),alpha/120.),(119,222))
    if self.m.w!=3840:canvas=canvas.resize((self.m.w,self.m.h),Image.Resampling.LANCZOS)
    self.m.titles(np.asarray(canvas))
def proofs():
    from positiu import Lab,frame,rgb8,resize
    dest=root.parent/'outputs'/'Type'
    lab=Lab()
    t.Lettering.typeset=apply
    for k,i,name in [('DH14',334,'title'),('DT05',131,'tower'),('DE13',36,'pond'),('DP01',37,'stone'),('DG06',47,'studio'),('DH14',73,'epilogue')]:
        src=frame(k,i)
        for v in os.environ.get('PROOFS','ABCDEFGHIJ'):
            lab.letters.face=v;lab.letters.last=None
            im=rgb8(lab.print(k,i,src))
            resize(im,1920).save(dest/f'{v}-{name}.jpg',quality=95,subsampling=0)
        print(name,flush=True)
if __name__=='__main__':proofs()

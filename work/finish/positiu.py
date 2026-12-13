"""Native picture finishing and scene rolls. Frame numbers are one-based inside each shot."""
from pathlib import Path
import json,sys,subprocess as sp,time,os
from guio import clock,idx,takes,root,timeline,FPS
import numpy as np
sys.path.insert(0,str(root/'src'))
sys.path.insert(0,str(root/'finish'))
from edl import index,schedule,check,filehash
from camera import Machine,plate
from aspecte import design
from PIL import Image,ImageDraw,ImageFont
from contextlib import contextmanager
ff=['ffmpeg','-hide_banner','-loglevel','error','-xerror','-nostdin','-y']
fflags='lanczos+accurate_rnd+full_chroma_int'
recut={'DP02':'EP02','DC02':'EC02','DA03':'EA03'}
def tracks(k):
    if k=='DR04':return [('FP04',1,12),('FB04',13,26),('FT04',27,40),('FP04',41,54),('DR04',55,145)]
    if k=='DT05':return [('DT05',1,33),('FQ05',34,96),('DT05',97,105),('FJ05',106,140),('DT05',141,173),('FC05',174,207),('DT05',208,218)]
    if k=='DG06':return [('EG06',1,94)]
    if k=='DL11':return [('FM11',1,40),('FA11',41,74)]
    if k=='DX13':return [('DX13',1,60),('FX13',61,75),('AX13',76,108),('BX13',109,141),('CX13',142,174),('DX13',175,218)]
    if k=='DH14':return [('DH14',1,136),('EO14',137,148),('FG14',149,184),('FK14',185,218),('EV14',219,279),('DH14',280,392)]
    if k=='DN08':return [('DN08',1,122),('EN08',123,191),('DN08',192,228)]
    if k=='DM10':return [('DM10',1,60),('EM10',61,145)]
    if k=='DS11':return [('ES11',1,173),('ET11',174,292)]
    return [('EL11' if k=='DL11' else recut.get(k,k),1,len(takes[k]['points']) if k in takes else 100000)]
def depth_source(k,n):
    if k in ('DR04','DT05'):
        segment=next(s[0] for s in tracks(k) if s[1]<=n<=s[2])
        return segment if segment!=k else None
    if k=='DL11':return 'FM11' if n<=40 else 'FA11'
    if k=='DX13' and 61<=n<=174:return next(code for code,a,b in tracks(k) if a<=n<=b)
    if k=='DH14' and 149<=n<=218:return 'FG14' if n<=184 else 'FK14'
    if k=='DN08' and 123<=n<=191:return 'EN08'
    if k=='DS11':return 'ES11' if n<=173 else 'ET11'
    return recut.get(k)
def unroll(key,first,last,stem,w=3840,h=2160):
    src,filt=schedule(stem,tracks(key),first,last)
    return ff+['-threads','4']+src+['-filter_threads','4','-vf',filt+f',scale={w}:{h}:in_color_matrix=bt709:flags={fflags},format=rgb48le','-threads','2','-f','rawvideo','pipe:1']
def frame(key,n,w=3840,h=2160):
    name,i,sz=index(tracks(key),n,n)[n]
    data=sp.check_output(ff+['-threads','5','-i',str(name),'-filter_threads','5','-vf',f"select='eq(n,{i})',scale={w}:{h}:in_color_matrix=bt709:flags={fflags},format=rgb48le",'-frames:v','1','-threads','2','-f','rawvideo','pipe:1'])
    return np.frombuffer(data,np.uint16).reshape(h,w,3)
def compressor(w,h,target,bitrate=107,fast=False):
    tag=['-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-color_range','tv']
    targetcodec='yuv420p' if fast else 'p010le'
    is4k=w>3200
    if fast:
        extra=['-c:v','h264_videotoolbox','-profile:v','high','-b:v',('52M' if is4k else '19M'),'-tag:v','avc1']
    else:
        extra=['-c:v','hevc_videotoolbox','-profile:v','main10','-b:v',str(bitrate)+'M','-tag:v','hvc1']
    return ff+['-f','rawvideo','-pix_fmt','rgb48le','-video_size',f'{w}x{h}','-framerate','24','-i','pipe:0','-filter_threads','4',
       '-vf',f'scale=out_color_matrix=bt709:flags={fflags},format={targetcodec}','-r','24']+extra+[
       '-allow_sw','0','-prio_speed','0','-g','24']+tag+['-video_track_timescale','24000','-movflags','+faststart+write_colr',str(target)]
def number(key,n):
    return takes[key]['start']+n-1
def lookup(g):
    for k in timeline:
        v=takes[k]
        if v['start']<=g<v['stop']:return k,g-v['start']+1
    raise ValueError(g)
def rgb8(x):
    return Image.fromarray((x>>8).astype('uint8'))
def resize(im,w):
    return im.resize((w,round(w*im.height/im.width)),Image.Resampling.LANCZOS)
class Lab:
    def __init__(self,w=3840,h=2160,titles=True):
        self.m=Machine(w,h)
        if titles:
            from temps import Lettering
            self.letters=Lettering(self.m)
        else:self.letters=None
    def print(self,key,n,src=None,debug=0,grade=design,**opts):
        if key=='DR04' and 15<=n<=31:
            from obturador import edge_shutter
            src=edge_shutter(n,self.m.src if src is None else src)
        if key=='DM10' and 61<=n<=76:
            from contrallum import visitor
            src=visitor(n,self.m.src if src is None else src,frame)
        p,z=plate(key,n,depth_source(key,n))
        sky=grade(p,key,n,**opts)
        p[19,0]=debug
        if self.letters:self.letters.set(p,key,n)
        image=self.m.expose(p,z,sky,src)
        if key=='DM10' and n<=76 and not debug:
            from porcellana import warm
            image=warm(n,image)
        if key=='DN08' and 211<=n<=228 and not debug:
            from aspecte import ease
            import cv2
            base=image.copy()
            glow=frame('EJ08',n,self.m.w,self.m.h)
            other,z2=plate('DD09',1)
            skies=grade(other,'DD09',1)
            other[4,:3]=p[4,:3]
            other[13,:]=p[13,:]
            mix=ease(211,225,n)
            image=cv2.addWeighted(base,1.-mix,self.m.expose(other,z2,skies,glow),mix,0.)
        if key=='DH14' and n<=32 and not debug:
            from crepuscle import dissolve
            base=image.copy()
            tail=frame('EF13',n,self.m.w,self.m.h)
            p,z=plate('DE13',114)
            skies=grade(p,'DE13',114)
            p[4,2]+=n
            image=dissolve(self.m.expose(p,z,skies,tail),base,n)
        if key=='DH14' and 40<=n<=92:
            from finestres import horizon
            image=horizon(image,n)
        if key=='DH14' and 165<=n<=173:
            from finestres import dusk_shutter
            image=dusk_shutter(image,n)
        return image
    def still(self,key,n,raw=False,**opts):
        c=frame(key,n,self.m.w,self.m.h)
        return rgb8(c if raw else self.print(key,n,c,**opts))
    def render(self,key,folder,first=1,last=None,**opts):
        v=takes[key]
        if not last:last=len(v['points'])
        w,h=self.m.w,self.m.h
        folder.mkdir(parents=True,exist_ok=True)
        name=key if first==1 and last==len(v['points']) else key+'_%04i-%04i'%(first,last)
        out=folder/(name+'.mp4')
        partial=out.with_suffix('.tmp.mp4')
        cmd=unroll(key,first,last,out,w,h)
        cmdout=compressor(w,h,partial,**opts)
        print('PRINT',key,first,last,out,time.ctime(),flush=True)
        t=time.perf_counter()
        read=sp.Popen(cmd,stdout=sp.PIPE,bufsize=524288)
        encode=sp.Popen(cmdout,stdin=sp.PIPE,bufsize=0)
        try:
            for i in range(first,last+1):
                amount=read.stdout.readinto(self.m.src)
                assert amount==self.m.src.nbytes,(amount,i)
                y=self.print(key,i)
                got=encode.stdin.write(y)
                assert got==y.nbytes
                if i%24==0 or i==last:
                    print(key,i,round((i-first+1)/(time.perf_counter()-t),2),'fps',flush=True)
            assert read.stdout.read(1)==b''
            read.stdout.close();encode.stdin.close()
            assert read.wait()==0
            assert encode.wait()==0
        finally:
            for p in read,encode:
                if p.poll() is None:p.kill();p.wait()
        meta=check(partial,last-first+1)
        assert (meta['width'],meta['height'])==(w,h)
        meta.update(sha256=filehash(partial),first=first,last=last,scene=key,original_start=number(key,first))
        partial.replace(out)
        out.with_suffix('.json').write_text(json.dumps(meta,indent=2))
        return out
def contact(out,samples,comp=False,w=572,cols=2,titles=False,hd=True,save=False,debug=0):
    out=Path(out)
    out.parent.mkdir(parents=True,exist_ok=True)
    l=Lab(*( (3840,2160) if hd else (1536,864)),titles)
    rows=(len(samples)+cols-1)//cols
    h=round(w*9/16)
    b=2 if comp else 1
    im=Image.new('RGB',(cols*w*b,rows*(h+20)),(17,17,17));title=ImageDraw.Draw(im)
    typ=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',14)
    for i,(key,n) in enumerate(samples):
        src=frame(key,n,l.m.w,l.m.h)
        res=rgb8(l.print(key,n,src,debug=debug))
        if save:res.save(out.parent/f'{out.stem}_{key}_{n:03}.jpg',quality=97,subsampling=0)
        x=(i%cols)*w*b
        y=(i//cols)*(h+20)
        if comp:im.paste(resize(rgb8(src),w),(x,y))
        im.paste(resize(res,w),(x+(b-1)*w,y))
        title.text((x+7,y+h+2),f'{key} / {n}     {number(key,n)/24:.2f}s',font=typ,fill='white')
        print(key,n,flush=True)
    im.save(out,quality=95,subsampling=0)
def samples(items):
    for name in items:
        if '/' in name:
            k,indices=name.split('/')
            for i in indices.split(','):yield k,int(i)
        else:yield lookup(idx(float(name)))
if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument('mode',choices=['contact','roll'])
    a.add_argument('out')
    a.add_argument('--hd',action='store_true',help='use smaller 1536x864 working size')
    a.add_argument('--before',action='store_true')
    a.add_argument('--plain',action='store_true')
    a.add_argument('--save',action='store_true')
    a.add_argument('--debug',type=int,default=0)
    a.add_argument('--fast',action='store_true')
    a.add_argument('--width',type=int,default=512)
    a.add_argument('--cols',type=int,default=2)
    a.add_argument('shots',nargs='+')
    args=a.parse_intermixed_args()
    if args.mode=='contact':
        contact(args.out,list(samples(args.shots)),args.before,args.width,args.cols,not args.plain,not args.hd,args.save,args.debug)
    if args.mode=='roll':
        lab=Lab(*( (1536,864) if args.hd else (3840,2160)),not args.plain)
        for item in args.shots:
            k,*r=item.split('/')
            spans=[int(x) for x in r[0].split(',')] if r else []
            lab.render(k,Path(args.out),*spans,fast=args.fast)


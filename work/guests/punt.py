"""Rest coordinates for woven workwear. An interpolated field replaces the old
triangle labels around yoke, sleeve bands and selvages. Bind every stitch and
rub mark to the garment before it is animated. Retain topology for the SH bake.
"""
import json
import numpy as np
from sastre import cut_body,root
dest=root/'guests/cuir';dest.mkdir(exist_ok=True)
crew=json.loads((root/'guests/cota.json').read_text())['crew']
m=np.load(root/'cast/mesh/mestre.npz')
v=m['v'];v/=v[:,2].max()
a=np.load(root/'guests/poses/ajustador.npz')
_,F,ma,_,v,A=cut_body(v,m['f'],a['co'][:1])
x,y,z=v.T
for label,(_,__,h,sign,index) in crew.items():
    p=dict(np.load(root/'guests'/(label+'.npz')))
    co=p['co']
    assert np.array_equal(p['f'][:len(F)],F)
    # Collect all of the jacket into one material with two panels. The
    # reflective trim is ironed across the two panels then bent by the pose.
    mm=p['m'];bod=mm[:len(F)]
    body=v[F].mean(1);sleeve=A[F].mean(1)>.44
    ix=(body[:,2]>.538)&(body[:,2]<.865)&((ma==1)|(ma==2)|(ma==0)|((ma==5)&sleeve&(body[:,2]>.569)))
    bod[ix]=2
    # Two different jackets. First has a yoke following the shoulder and
    # interrupted reflective braid, second a silver stripe on the sleeves.
    dist=np.ones(len(p['t']),np.float32)
    dy=.766+.094*abs(x)-.0066*np.sin(45*y)-z
    dy+=.00531*np.sin(19*x-12*y)
    d1=.632+.018*np.cos(10*x-14*y)-z
    d2=.701-.006*np.sin(12*x+67*y)-z
    sleeve=np.minimum(np.abs(d1),.012+abs(d2))
    seam=np.where(A,sleeve+.014 if sign>0 else np.abs(d2+.006)+.013,dy)
    dist[:len(v)]=.29+seam*8.
    # Rest-parameterised compression and surface variation.
    point=np.vstack((v,co[9,len(v):])).astype('f')
    matco=np.zeros_like(co[0],dtype='f');matco[:len(v)]=point[:len(v)]*h
    surf=np.zeros_like(matco)
    # (distance across, distance lengthwise, design group)
    div=np.array([-.5,-.451,-.29,-.228,.22,.29,.451,.5])
    begin=len(v)
    for length,d,drape in [(49,.028,0),(49,.031,1),(13,.028,2)]*2+[(33,.035,3),(33,.017,4)]*2:
        stop=begin+length*8
        strip=np.arange(begin,stop).reshape(-1,8)
        assert strip.max()<len(matco)
        span=co[:,strip]
        # Fair the width and stagger the crossing tapes. Avoid replacing
        # the deformation with a rigid torso or re-targeting to a single pose.
        left=span[:,:,:1];right=span[:,:,-1:]
        t=(div+.5)[None,None,:,None]
        line=left*(1.-t)+right*t
        front={0:1.,1:-1.,2:0.,3:1.,4:1.}[drape]
        if drape==2:
            line=left*(1.-np.linspace(0.,1.,8)[None,None,:,None])+right*np.linspace(0.,1.,8)[None,None,:,None]
        dr=np.zeros((length,8,3))
        dr[:,:,1]=front*(.00109*(1.-div**2*4))[None,:]
        out=.49*span+.51*line+dr
        if drape==0:
            mid=(1.-np.exp(-(np.arange(49)/6)**2))*(1.-np.exp(-((48.-np.arange(49))/6)**2))
            out[:,:,:,1]+=.00091*mid[None,:,None]
        co[:,strip]=out
        seg=out[10].mean(1)*h
        u=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(seg,axis=0),axis=1))]
        surf[strip,0]=div+.5 if drape!=2 else np.linspace(0,1,8)
        surf[strip,1]=u[:,None]
        surf[strip,2]=drape
        matco[strip,0]=surf[strip,0]*d*h
        matco[strip,1]=surf[strip,1];matco[strip,2]=np.sin(surf[strip,1]*3.)*.008
        begin=stop
    idx=(p['f'][:,0]>=len(v))&(p['f'][:,0]<begin)
    mm[idx&(mm==9)]=7
    print(label,len(v),begin,len(mm),np.bincount(mm),np.min(p['f'][mm>=8]),np.max(p['f'][mm>=8]))
    matco[begin:]=point[begin:]*h
    np.savez(dest/(label+'.npz'),**p,dist=dist,matco=matco,surf=surf,body=len(v))

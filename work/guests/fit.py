"""Seat the shoulder caps on the moving work clothes. Project onto a set
of neighbouring tangent planes and secure front and back to the same edge.
No shrinkwrap modifier or other moving dependency is required at render."""
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
from sastre import unit,gauss,ease
R=Path(__file__).resolve().parent
def normal(p,f):
    n=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
    return unit(np.stack([np.bincount(f.ravel(),np.repeat(c,3),minlength=len(p)) for c in n.T],1))
def fit(l,h):
    p=dict(np.load(R/'cuir'/(l+'.npz')));a=p['co'];n=p['body'].item()
    f=p['f'][p['f'][:,0]<n]
    rest=p['matco'][:n]/h
    x,y,z=rest.T
    idx=np.flatnonzero((z>.703)&(abs(x)>.027)&(abs(x)<.141))
    # Sew around upper chest and shoulder instead of bridging the shoulder.
    # Each of the two arched pieces joins the other strap at the front.
    pieces=[]
    for start,end in [(n,n+888),(n+888,n)]:
        block=np.arange(start+784,start+888).reshape(-1,8)
        trail=np.arange(start+392-5*8,start+392).reshape(-1,8)
        lead=np.arange(end+784-5*8,end+784).reshape(-1,8)
        pieces.append((block,trail,lead))
    errs=[];new=[]
    for i,q in enumerate(a):
        pos=q[idx];nr=normal(q[:n],f)[idx]
        reverse=np.sign(np.median(nr[pos[:,2]>np.quantile(pos[:,2],.95),2]))
        nr*=reverse
        tree=cKDTree(pos)
        def snap(x):
            d,j=tree.query(x,10)
            w=np.exp(-(d**2-d[:,:,:1]**2)/.000028)
            w/=w.sum(axis=-1,keepdims=True)
            N=unit(np.sum(w[...,None]*nr[j],axis=-2))
            # Prefer the upper surface of the deltoid. A very sharp transition
            # in the hidden underarm is not a target surface.
            N[:,:,2]=np.maximum(.14,N[:,:,2]);N=unit(N)
            P=(w[...,None]*pos[j]).sum(axis=-2)
            return N,((x-P)*N).sum(axis=-1)
        for block,trail,lead in pieces:
            b=q[block].copy()
            b[0]=.35*b[0]+.65*q[trail[-1]]
            b[-1]=.35*b[-1]+.65*q[lead[-1]]
            v=np.linspace(-1.,1.,8)
            # About 5 mm at the shoulder, a little more under stitched edges.
            desired=(.0046+.00115*v**2)/h
            _,d=snap(b);errs.extend(h*1000*d[3:10].ravel())
            for _ in range(4):
                N,d=snap(b)
                dr=gaussian_filter((desired-d)[...,None]*N,(.671,1.37,0))
                b+=np.clip(dr,-.0066,.0066)*.831
            # Fair the line without shaving material off the curve.
            b[1:-1]=.759*b[1:-1]+.1205*(b[2:]+b[:-2])
            _,d=snap(b);new.extend(h*1000*d[3:10].ravel())
            for patch,edge in [(trail,b[0]),(lead,b[-1])]:
                delta=edge-q[patch[-1]]
                q[patch]+=delta[None,:,:]*np.array([.0,.111,.411,.801,1.])[:,None,None]
            q[block]=b
    # Tame temporal oscillation from changes of nearest face, exactly welding
    # seam edges in every pose, including the two component-wise endpoints.
    for block,trail,lead in pieces:
        a[:,block]=gaussian_filter(a[:,block],(.474,.0,.0,0),mode='nearest')
        a[:,trail[-1]]=a[:,block[0]]
        a[:,lead[-1]]=a[:,block[-1]]
    # Secure the lower tape inside the load-bearing hip belt. Bias the last
    # three rows forward so the tape end cannot pop through a belt pouch.
    for b in (n,n+888):
        for off,side in [(b,1.),(b+392,-1.)]:
            block=np.arange(off,off+7*8).reshape(-1,8)
            d=ease((6.-np.arange(7))/6)
            a[:,block,1]-=side*.01237*d[None,:,None]
            a[:,block,2]+=.003*d[None,:,None]
    print(l,'cap tangent clearance mm',np.round(np.percentile(errs,[2,25,50,75,98]),2),'→',np.round(np.percentile(new,[2,25,50,75,98]),2),flush=True)
    assert np.isfinite(a).all()
    (R/'cenyit').mkdir(exist_ok=True)
    np.savez(R/'cenyit'/(l+'.npz'),**p)
if __name__=='__main__':
    fit('ajustador',1.81);fit('oficial',1.743)

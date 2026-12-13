"""Twelve to nineteen exposures of full body work for the final arm.
Fitting derived from mocap.cs.cmu.edu. The head and helmet are separately
articulated in Blender. Keep the feet centered on the diagonal staging."""
from cota import *
from pathlib import Path
dest=root/'guests'/'altura'
dest.mkdir(exist_ok=True)
def bake(name):
    a=dict(np.load(output/('c'+name+'.npz')))
    actor=str(a['actor'])
    p=np.load(root/'cast'/'mesh'/(actor+'.npz'))
    v=p['v'].copy();v/=v[:,2].max()
    co=a['co']
    feet=(co[:,:,2]<.059)
    tracks=(co*feet[:,:,None]).sum(1)/feet.sum(1)[:,None]
    # Neutralise only the capture's stage drift. Keep toe-to-heel shifts.
    centre=np.median(tracks,axis=0)
    centre[2]=0.
    drift=(tracks-centre)*.64
    drift[:,2]=0.
    for key in ['lhand','rhand','lwrist','rwrist','lelbow','relbow','head']:
        a[key]-=centre+drift
    co-=(centre+drift)[:,None,:]
    seq,F,ma,shade,v,arms=cut_body(v,p['f'],co,levels=0)
    straps,ff,mm,points=harness(v,arms,seq)
    ff+=seq.shape[1]
    F=np.vstack((F,ff))
    seq=np.concatenate((seq,straps),axis=1)
    ma=np.r_[ma,mm]
    shade=np.r_[shade,np.ones(straps.shape[1],dtype='f')]
    hands=[]
    for i in range(len(seq)):
        h=Hand()
        for j,side in [('r',-1),('l',1)]:
            edge=seq[i,:len(v)][arms&(side*v[:,0]>.0)&(v[:,2]<.57)].mean(0)
            h.geom(1200+i,side,a[j+'hand'][i],a[j+'wrist'][i],a[j+'elbow'][i],edge,.823+.107*np.sin(i*.394+side*1.116),a[j+'wrist'][i,1]*H,1.64)
        hands.append(np.asarray(h.verts,dtype='f')/H)
    F=np.vstack((F,np.array(h.faces,dtype=np.int32)+seq.shape[1]))
    seq=np.concatenate((seq,np.array(hands)),1)
    ma=np.r_[ma,np.array(h.ma,dtype='i')]
    shade=np.r_[shade,np.ones(len(hands[0]),dtype='f')]
    assert np.isfinite(seq).all()
    # Mark the reflective strip at the cuff, the calf and high on the vest.
    offs=F.max(axis=1)<len(v);ix=F[offs];rest=v[ix].mean(axis=1)
    x,y,z=rest.T
    ma[np.flatnonzero(offs)[(abs(z-.193)<.016)|(abs(z-.712)<.012)]]=9
    dz=seq[:,:,2].min(axis=1)
    seq[:,:,2]-=dz[:,None]
    points[:,:,2]-=dz[:,None]
    a['head'][:,2]-=dz
    print(name,seq.shape,F.shape,len(shade),np.round(np.max(dz),3),flush=True)
    assert len(shade)==seq.shape[1]
    np.savez(dest/(name+'.npz'),co=seq.astype('f'),f=F,m=ma,t=shade,ring=points,head=a['head'],rot=a['headrot'],rhand=a['rhand'],lhand=a['lhand'])
if __name__=='__main__':
    for key in ('look','hammer','duck','signal','sight','lift','carry'):
        bake(key)


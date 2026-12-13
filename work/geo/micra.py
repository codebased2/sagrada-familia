"""Joint uncertainty in the lower and upper photo surveys.
Lift the bevelled figures as actual solids in the mesh, preserving the source UV seam topology.
Only registered concordant, front-facing samples may adjust depth, never extrapolate over a gap."""
from consensus import *
from baixa import area
from scipy.ndimage import map_coordinates
from qa.pedra.delivery.upper import upper_lens as L
place=Path('surf/portals')
place.mkdir(exist_ok=True)
def ease(t):
    k=sat(t);return k*k*(3.-2.*k)
def maskproject(a):
    ref,valid=a.reference(True)
    if a.primary!='Sf_gp':
        # Only upper masonry. Remove visitors, tents and foreground colour.
        valid[int(max(0,a.z0-8.67)*a.ppm):]=0
        valid[ref[...,0]>ref[...,2]*1.156+8]=0
    green=(ref[...,1]>ref[...,2]*1.07+5)&(ref[...,1]>ref[...,0]*1.03+3)
    valid[cv2.dilate(green.astype('B'),np.ones((13,13),'B'))>0]=0
    return ref,valid
def colour(a,name,save=True):
    rgb,valid=maskproject(a)
    # Remove broad baked illumination. Retain the mineral colour and recessed pattern within the stones.
    src=rgb.astype('f')+6
    grey=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
    log=np.log(grey)
    fine=cv2.GaussianBlur(log,(0,0),.024*a.ppm)
    mid=cv2.GaussianBlur(cv2.resize(log,None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA),(0,0),.094*.35*a.ppm)
    large=cv2.GaussianBlur(cv2.resize(log,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),.517*.125*a.ppm)
    up=lambda f:cv2.resize(f,(a.w,a.h),interpolation=cv2.INTER_LINEAR)
    medium=up(mid)
    residual=np.clip(.643*(log-fine)+.63*(fine-medium)+.273*(medium-up(large)),-.856,.581)
    color=np.exp(residual)*.501
    mask=cv2.GaussianBlur(valid.astype('f'),(0,0),a.ppm*.035)
    color=.501+(color-.501)*mask
    if save:
        color=np.uint8(np.clip(color*255.,0,255))
        cv2.imwrite(str(place/(name+'.png')),color,[16,4])
    return residual,valid
def split(V,F,UV):
    # Two triangles on either side of a UV boundary use the same point in 3-space.
    edges=np.sort(np.stack((F,np.roll(F,-1,axis=1)),2).reshape(-1,2),axis=1)
    ind=edges[:,0].astype('int64')*len(V)+edges[:,1]
    _,ii,back=np.unique(ind,return_index=True,return_inverse=True)
    e=edges[ii];f=back.ravel().reshape(-1,3)+len(V)
    coords=np.vstack([V,V[e].mean(1)]).astype('f')
    tex=np.vstack([UV,UV[e].mean(1)]).astype('f')
    a,b,c=F.T;d,k,l=f.T
    tris=np.stack((np.stack((a,d,l),1),np.stack((d,b,k),1),np.stack((l,k,c),1),np.stack((d,k,l),1)),1)
    return coords,tris.astype('i'),tex
def load():
    m=np.load('guests/natal/survey.npz')
    v=np.load('guests/natal/world.npy')
    return split(v,m['f'],m['uv'])
def normal(v,f):
    a=v[f[:,1]]-v[f[:,0]];b=v[f[:,2]]-v[f[:,0]]
    n=np.cross(a,b)
    # Duplicate UV vertices within .3 mm are welded for the orientation estimate only.
    i=np.rint(v*4100).astype('int64')
    quant=i[:,0]*1000003**2+i[:,1]*1000003+i[:,2]
    _,id=np.unique(quant,return_inverse=True);id=id.ravel()
    N=np.stack([np.bincount(id[f.ravel()],np.repeat(p,3))[id] for p in n.T],1)
    return np.float32(N/np.maximum(.0001,np.linalg.norm(N,axis=1,keepdims=True)))
def correction(v,n,a,hi=False):
    data=np.load(dst/(a.key+'-result.npz'))
    x,q,cnt,orig=(data[k] for k in ('x','q','n','orig'))
    keep=(q>.483)&(cnt>=3)&(abs(x-orig)<.154)&(orig>34.3)
    dc=meanfill((x-orig),keep*q,.911)
    view=a.coords(v)
    pix=view[:,:2].copy()
    uv=(pix+.5)/[a.w,a.h]
    uv[:,1]=1.-uv[:,1]
    idx=(pix[:,1],pix[:,0])
    def get(data,order=1):return map_coordinates(data,idx,order=order,cval=0.,mode='constant')
    cos=np.sum(n*(a.C-v),axis=1)/np.linalg.norm(a.C-v,axis=1)
    # Confirm visibility at each sample. Low confidence points never change position.
    dist=get(orig)-v[:,0]
    facing=ease((cos-.141)/.46)
    z=v[:,2]
    region=ease((z-21.46)/2.61) if hi else ease((24.043-z)/2.656)*ease((z-7.6)/2.44)
    weight=(1.-ease((abs(dist)-.022)/.129))*facing*region
    residual,valid=colour(a,'low' if not hi else 'high',False)
    weight*=get(valid.astype('f'))
    support=get(box(keep.astype('f'),3))*weight*get(keep.astype('f'),0)
    change=get(dc)*support
    # Displacement is small compared to the held-out uncertainty of the underlying side-view data.
    change=.063*np.tanh(change*11.63)
    print(a.key,'accepted',int((support>.002).sum()),'95th mm',np.round(1000*np.percentile(abs(change[support>.002]),95),3),flush=True)
    return np.c_[np.float32(uv),np.float32(weight)],change
def place_vertices(V):
    # The first ten metres are interlocked with the pre-existing survey landing.
    # Increase the weight of the independently registered ICGC section above the arcade.
    reg=L.to_icgc(V)
    w=ease((V[:,2]-13.76)/20.43)
    shift=(reg-V)*w[:,None]
    shift[:,2]*=.87
    return V+shift
def solve():
    a=Frustum(64);b=area(64)
    v,f,uv=load()
    print('subdivision',v.shape,f.shape,flush=True)
    N=normal(v,f.reshape(-1,3))
    u,d1=correction(v,N,a,True)
    l,d2=correction(v,N,b)
    v[:,0]+=d1+d2
    pos=place_vertices(v)
    np.savez(place/'fitted.npz',v=np.float32(pos),f=f,uv=uv,high=u,low=l)
    print('max shift',np.max(abs(d1+d2)),'MESH',pos.shape,flush=True)
    del N,f,u,l,d1,d2
    colour(area(85),'low');colour(Frustum(148),'high')
if __name__=='__main__':solve()

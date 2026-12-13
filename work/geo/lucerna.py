"""Consolidate calibrated projections on measured *surfaces*, including occlusion
and angular resolution loss. Work in vertex order of the registered mesh. Stored
maps are UVs and weight fields. No photographed geometry in screen space."""
from vitri import *
from scipy.sparse import coo_matrix,diags
from PIL import Image
from scipy.ndimage import distance_transform_edt
def smoothfilter():
    pts,order,inv=np.unique(np.rint(xyz*4000.).astype('i'),axis=0,return_index=True,return_inverse=True)
    inv=inv.ravel()
    # Connect UV islands through their actual, shared 3D edge.
    index=inv[f]
    i=index.reshape(-1);j=np.roll(index,1,axis=1).reshape(-1)
    a=coo_matrix((np.ones(len(i),'f'),(i,j)),shape=(len(order),len(order))).tocsr()
    a=a+a.T
    a=diags(1./np.maximum(np.array(a.sum(1)).ravel(),1.))@a
    a=(a+diags(np.full(len(order),.847,'f')))/1.847
    a=a.astype('f')
    def smooth(v,n):
        b=v[order]
        for _ in range(n):b=a@b
        return b[inv]
    return smooth
def normalise(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1.e-8)
def geometry():
    t=xyz[f]
    normal=normalise(np.cross(t[:,2]-t[:,0],t[:,1]-t[:,0]))
    area=np.linalg.norm(np.cross(t[:,2]-t[:,0],t[:,1]-t[:,0]),axis=1)*.5
    norm=np.stack([np.bincount(f.ravel(),np.repeat(np.sqrt(area)*normal[:,k],3),minlength=len(xyz)) for k in range(3)],-1)
    return normalise(norm)
def data(name,n,normal,smooth):
    params=np.load(q/(str(name)+'-params.npy'))
    with Image.open(Path('photography/raw')/(str(name)+'.jpg')) as src:
        w,h=src.size;ratio=max(w,h)
    w0,h0=[round(i*n/ratio) for i in (w,h)]
    im,depth,ix,space=render(params,(w0,h0),False,False)
    projection=project(params,(w0,h0))
    u,v,d=projection.T
    tol=(.135+.0055*d+.00712*abs(xyz[:,1]+8.)).clip(.091,.391)
    # A small dilation at the silhouette prevents interpolation onto
    # occluded stone behind each support.
    valid=(d>1.)&(u>=1)&(v>=1)&(u<w0-1)&(v<h0-1)
    x0=np.round(u.clip(1,w0-2)).astype('i');y0=np.round(v.clip(1,h0-2)).astype('i')
    dep=cv2.erode(depth,np.ones((3,3),'uint8'))[y0,x0]
    dist=((d-dep-.019)/tol).clip(0.,1.)
    fade=np.minimum(np.minimum(u,w0-u),np.minimum(v,h0-v))
    edge=((fade/n-.006)*31.97).clip(0.,1.)
    radii=np.linalg.norm(xyz-params[:3],axis=-1)
    quality=(ratio*params[6]/radii/94.).clip(.02,1.)
    dot=np.abs((normalise(xyz-params[:3])*normal).sum(axis=-1))
    reliability=(valid*(1.-dist)*edge*np.power(dot,.116)*np.sqrt(quality)).astype('f')
    confidence=np.minimum(1.,1.633*smooth(reliability,3)).astype('f')
    confidence[~valid]=0.
    confidence*=np.clip(1.-np.maximum(0.,d-dep-.211)*2.68,.0,1.)
    confidence=np.minimum(smooth(confidence,1)*1.16,confidence)
    uvw=np.column_stack([((u+.5)/w0).clip(.0001,.9999),1.-((v+.5)/h0).clip(.0001,.9999),confidence])
    print(name,tuple(np.round(params,4)),np.sum(confidence>.51),'covered',flush=True)
    return uvw.astype('f')
if __name__=='__main__':
    normal=geometry();sm=smoothfilter()
    path=Path('surf/interior');path.mkdir(exist_ok=True)
    for name in (sys.argv[1:] or ['175879204','197452340','175879189','62232348','62125746']):
        rr=data(name,2608,normal,sm)
        np.save(path/(name+'.npy'),rr)


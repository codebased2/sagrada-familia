"""Orthogonal sections for the crossing and the presbytery, measured
from the dense reconstruction. Use a separate solved picture for colour."""
from vitri import *
from scipy.ndimage import gaussian_filter,median_filter
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
out=Path('qa/coberta')
def ortho(x,y,w,h,z0=39.,z=75.,res=32,src='175879204',tag='key'):
    n=int(w*res);m0=int(h*res)
    p=xyz.copy();p[:,0]=(p[:,0]-x)*res+.5*n;p[:,1]=(p[:,1]-y)*res+.5*m0
    p[:,2]=p[:,2]-z0
    ix=np.flatnonzero((xyz[f,2].min(1)>z0)&(xyz[f,2].min(1)<z))
    faces=np.ascontiguousarray(f[ix]);materials=np.ascontiguousarray(m[ix])
    space=np.zeros((m0,n,3),'f')
    dist=np.full((m0,n),1.e4,'f');ids=np.full((m0,n),-1,'i')
    orig=np.zeros((m0,n,3),'uint8');t=textures()
    dll.draw(addr(p),addr(uv),addr(faces),addr(materials),len(faces),addr(t),t.shape[1],n,m0,addr(dist),addr(ids),addr(orig),addr(space),addr(xyz))
    mask=(ids!=-1)
    srcim=cv2.imread('photography/raw/'+src+'.jpg',cv2.IMREAD_COLOR)
    params=np.load(q/(src+'-params.npy'))
    xy=project(params,(srcim.shape[1],srcim.shape[0]),space.reshape(-1,3)).reshape(m0,n,3)
    detail=cv2.remap(srcim,xy[:,:,:2].astype('f'),None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    detail[~mask]=0
    depth=cv2.applyColorMap((255*((dist-4.)/(z-z0-4.)).clip(0.,1.)).astype('uint8'),cv2.COLORMAP_TWILIGHT_SHIFTED);depth[~mask]=0
    cv2.imwrite(str(out/(tag+'-photo.jpg')),detail)
    cv2.imwrite(str(out/(tag+'-survey.jpg')),orig)
    cv2.imwrite(str(out/(tag+'-depth.png')),depth)
    np.save(out/(tag+'-d.npy'),space)
    # Bright centres from the settled fixtures.
    grey=np.asarray(cv2.cvtColor(detail,cv2.COLOR_BGR2GRAY),'f')
    sm=gaussian_filter(grey,.113*res)
    xy=np.argwhere((sm>213)&(cv2.dilate(sm,np.ones((int(.95*res),)*2,'uint8'))==sm))
    print(tag,len(xy),'fixtures')
    z0=space[xy[:,0],xy[:,1]]
    print(np.round(z0[:26],2))
if __name__=='__main__':
    ortho(0.,.0,26,26,42.,66.,36)
    ortho(0.,24.,27.,23.,42.,76.,34,'197452340','abs')
    ortho(0.,-31.,21.,32.,32.,49.,32,'62232348','axis')


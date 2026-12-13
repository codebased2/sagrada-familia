from pathlib import Path
import numpy as np
from scipy.ndimage import zoom
from skimage.measure import marching_cubes
rng=np.random.default_rng(1882)
step=.0033
x,y,z=[np.arange(a,b,step,dtype='f') for a,b in ((-.59,.59),(-.478,.464),(-.023,.176))]
org=np.array([x[0],y[0],z[0]],'f')
size=np.array([len(x),len(y),len(z)])
def noise(scale):
    kar=np.array(scale)
    s=np.maximum(np.ceil(size*step/kar),2).astype(int)
    return zoom(rng.standard_normal(s,dtype='f'),size/s,order=1,prefilter=False)
x=x[:,None,None];y=y[None,:,None];z=z[None,None,:]
rough=noise([.026,.031,.027])*.0063+noise([.0087,.009,.0086])*.0031+noise([.0037]*3)*.00198
upper=.1174+np.sin(62*x+6*y+.71*np.cos(22*x-18*y))*.003
n=noise([.082,.093,.09])
edge=.395+.008*n-.009*np.cos(24*x+y)+.009*np.sin(41*x+24*z)+.024*np.square((.093-z)/.135)
width=np.minimum(abs(x)-.528,.046-abs(abs(x)-.341))
# Slightly narrower mixture near the two sling passages.
width=np.maximum(abs(x)-.527,.042-abs(abs(x)-.341))
def unite(a,b,r=.016):
    s=np.maximum(r-abs(a-b),0)
    return np.minimum(a,b)-s*s/(4*r)
D=-unite(-width,-(abs(y)-edge),.044)
D=-unite(-D,-(z-upper),.039)
D=-unite(-D,-(.008-z),.019)
D=D+rough-.0022*n
D=np.maximum(D,.006-z)
v,f,n,val=marching_cubes(D,0.,spacing=(step,)*3,allow_degenerate=False)
v+=org
if (np.cross((v[f[:,1]]-v[f[:,0]]),(v[f[:,2]]-v[f[:,0]]))[:,2]*(v[f[:,0],2]-.06)).sum()<0:
 f=f[:,::-1]
print(v.shape,f.shape)
np.savez_compressed(Path(__file__).parent.parent/'surf/lime.npz',v=v.astype('f'),f=f.astype('i'))


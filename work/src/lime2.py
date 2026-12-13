from pathlib import Path
import numpy as np
from scipy.ndimage import zoom
from skimage.measure import marching_cubes
rng=np.random.default_rng(1882)
step=.0033
x,y,z=[np.arange(a,b,step,dtype='f') for a,b in ((-.59,.59),(-.55,.524),(-.023,.176))]
org=np.array([x[0],y[0],z[0]],'f')
size=np.array([len(x),len(y),len(z)])
def noise(scale):
    kar=np.array(scale)
    s=np.maximum(np.ceil(size*step/kar),2).astype(int)
    return zoom(rng.standard_normal(s,dtype='f'),size/s,order=1,prefilter=False)
x=x[:,None,None];y=y[None,:,None];z=z[None,None,:]
rough=noise([.026,.031,.027])*.0063+noise([.0087,.009,.0086])*.0031+noise([.0037]*3)*.00198
upper=.119+np.sin(49*x+15*y+.71*np.cos(28*x-6*y))*.0065+.0098*np.cos(14*x+9*y)+.0037*np.sin(y*37.)+.0031*noise([.046,.073,.038])
n=noise([.082,.093,.09])
edge=.383+.014*n-.014*np.cos(24*x+y)+.013*np.sin(41*x+24*z)+.029*np.square((.093-z)/.135)
edge+=.024*np.cos(x*14.63-1.378*z)*np.sin(8*y)+.0096*np.sin(52*x+4*y)
edge+=.039*np.exp(-np.square((x-.151)/.093))-.023*np.exp(-np.square((x+.145)/.061))
width=np.minimum(abs(x)-.528,.046-abs(abs(x)-.341))
# Slightly narrower mixture near the two sling passages.
width=np.maximum(abs(x)-.519+.016*n+.0073*np.sin(23.*y+7*z),.046-abs(abs(x)-.341)+.0052*n-.017*np.sin(y*7.21+x*.277)**4)
width+=.0041*np.cos(29.*y+3.*x+14.*z)
# Heel of the comb at the far wall, small loose ribbons to one side.
width=np.minimum(width,np.maximum(.287-y,abs(x)-.528))
def unite(a,b,r=.016):
    s=np.maximum(r-abs(a-b),0)
    return np.minimum(a,b)-s*s/(4*r)
D=-unite(-width,-(abs(y)-edge),.044)
D=-unite(-D,-(z-upper),.039)
D=-unite(-D,-(.008-z),.019)
for i in range(14):
 px=rng.uniform(-.512,.521);py=rng.uniform(-.439,-.386);pz=rng.uniform(.008,.061)
 if abs(abs(px)-.341)<.056:continue
 dist=np.sqrt(((x-px)*.738)**2+((y-py)*1.1)**2+((z-pz)*.91)**2)-rng.uniform(.021,.047)
 D=unite(D,dist,.026)
D=D+rough-.0031*n
D=np.maximum(D,.006-z)
v,f,n,val=marching_cubes(D,0.,spacing=(step,)*3,allow_degenerate=False)
v+=org
if (np.cross((v[f[:,1]]-v[f[:,0]]),(v[f[:,2]]-v[f[:,0]]))[:,2]*(v[f[:,0],2]-.06)).sum()<0:
 f=f[:,::-1]
print(v.shape,f.shape)
np.savez_compressed(Path(__file__).parent.parent/'surf/lime2.npz',v=v.astype('f'),f=f.astype('i'))


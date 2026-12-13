"""Metric ashlar. Cubed peripheral sampling on a partly squared stone. Uneven
arris, irregular impact spalls, grain-following quartz inclusions and small
boasting chisel scores. Output is actual geometry in metres, plus a mask for
fresh cuts. Run env/bin/python geo/llosa.py from the working directory."""
import numpy as np
from pathlib import Path
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
from math import sin,cos
rng=np.random.default_rng(102138)
r=np.array([.685,.39,.308])
def steps(h):
 return np.unique(np.r_[np.arange(0,max(0,h-.063),.00306),np.linspace(h-.064,h,48)])
grids=[np.unique(np.r_[-steps(i),steps(i)]) for i in r]
vsize=np.prod([len(x) for x in grids])
def idx(a,b,c):return (a*len(grids[1])+b)*len(grids[2])+c
faces=[]
for axis in range(3):
 i,j=(axis+1)%3,(axis+2)%3
 V,W=np.indices((len(grids[i]),len(grids[j])))
 for sign in (-1,1):
    uv=[0,0,0];uv[axis]=0 if sign<0 else len(grids[axis])-1;uv[i]=V;uv[j]=W
    k=idx(*uv)
    B=np.stack([k[:-1,:-1],k[1:,:-1],k[1:,1:],k[:-1,1:]],axis=-1).reshape(-1,4)
    faces.append(B if sign>0 else B[:,::-1])
f=np.concatenate(faces)
keep,F=np.unique(f.ravel(),return_inverse=True)
I=np.unravel_index(keep,[len(x)for x in grids])
orig=np.stack([grids[j][I[j]] for j in range(3)],1)
print('Corners',orig.shape,flush=True)
# Vary chip depth over many scales. Cut planes along the three arrises
# nearest the focus plane, as opposed to a uniform fillet.
def pattern(v,s,blur=1,seed=None):
 u=(v+r+.01)/np.array(s)
 rnd=np.random.default_rng(seed or rng.integers(1,2**29))
 dims=np.ceil(np.max(u,axis=0)).astype(int)+3
 g=rnd.standard_normal(dims,dtype='f')
 return map_coordinates(g,u.T+1.,order=blur,mode='reflect',prefilter=blur>1)
def norm(a):return np.linalg.norm(a,axis=-1)
x,y,z=orig.T
bevel=.0048+.0016*np.sin(23.92*x-6.*y+35.54*z)+.0028*np.cos(5.76*x+21.93*y-38*z)+.0013*np.sin(151*x-112*y+97*z)
bevel=np.clip(bevel,.0022,.0086)
limit=r-bevel[:,None]
base=np.clip(orig,-limit,limit)
delta=orig-base
n=delta/norm(delta)[:,None]
v=base+n*bevel[:,None]
distances=cKDTree(orig)
abraded=np.zeros(len(v))
normal=np.zeros_like(v)
def scar(loc,axis,diam,depth,ratio,rot=0):
 point=np.array(loc)
 near=distances.query_ball_point(point,diam*1.62)
 ix=np.array(near,dtype=int)
 if not len(ix):return
 rel=orig[ix]-point;axis=np.array(axis,dtype=float)
 axis/=norm(axis)
 # The punch splits the stone into two or three adjoining flat facets.
 u=np.cross(axis,[0,1,0] if abs(axis[1])<.891 else [0,0,1])
 u/=norm(u);w=np.cross(axis,u)
 j=u*cos(rot)+w*sin(rot);k=u*(-sin(rot))+w*cos(rot)
 a=rel@j/diam;b=rel@k/(diam*ratio)
 bite=np.minimum.reduce([1.+1.029*a+.271*b,1.-.916*a+.093*b,1.086-.193*a+.894*b,1.091+.182*a-1.17*b,1.141-.673*a-.718*b,1.039+.763*a-.671*b])
 d=np.minimum(np.maximum(bite,0),1.)*depth
 d+=np.minimum(0,rel@axis)
 d=np.maximum(d,0.)
 take=d>abraded[ix]
 abraded[ix[take]]=d[take]
 normal[ix[take]]=axis
for axis in range(3):
 other=list({0,1,2}-{axis})
 for s1 in (-1.,1.):
    for s2 in (-1.,1.):
        for i in range(24 if axis==0 else 12):
            coord=r.copy();coord[axis]=rng.uniform(-r[axis],r[axis])
            coord[other[0]]*=s1;coord[other[1]]*=s2
            wind=np.zeros(3);wind[axis]=rng.normal()*.04
            wind[other[0]]=rng.uniform(.52,.95)*s1;wind[other[1]]=rng.uniform(.43,.92)*s2
            diam=rng.uniform(.0062,.0236)
            scar(coord,wind,diam,diam*rng.uniform(.135,.521),rng.uniform(.51,1.171),rng.uniform(.04,2.64))
for p,a,d,h,q,o in [
 ((.685,-.39,-.281),(.641,-.68,-.141),.046,.028,.931,1.447),
 ((.685,-.39,-.242),(.643,-.468,.074),.036,.018,.583,1.208),
 ((.685,-.39,.078),(.812,-.4,.176),.044,.012,.79,1.311),
 ((.656,-.39,-.308),(.027,-.76,-.481),.053,.016,.49,-.22),
 ((.057,-.39,-.308),(.034,-.47,-.676),.041,.014,.58,.067),
 ((-.604,-.39,-.308),(.056,-.609,-.66),.021,.008,.68,.091),
 ((-.685,-.39,-.253),(-.672,-.691,-.167),.034,.011,.68,1.28),
 ((.482,-.39,.308),(.014,-.704,.419),.047,.012,.812,.028),
 ((.518,-.39,.308),(.061,-.646,.55),.029,.007,.659,.134)
]:scar(p,a,d,h,q,o)
# Keep a small patch of scribe marks where a mason has dressed the face.
tool=np.zeros(len(v))
for cx,cz,width,slope,n0 in [(.124,-.113,.102,.714,13),(-.432,.096,.123,1.077,7),(.558,.134,.097,1.16,8),(-.04,.26,.094,1.079,7)]:
 for j in range(n0):
    px=cx+(j-(n0-1)*.5)*.012
    pz=cz+rng.uniform(-.014,.015)+.009*sin(j*.72)
    a=slope+rng.uniform(-.084,.071)
    length=rng.uniform(.028,.059);d=rng.uniform(.0023,.0058)
    S=distances.query_ball_point((px,-.39,pz),length*1.04)
    u=(x[S]-px)*cos(a)+(z[S]-pz)*sin(a)
    w=-(x[S]-px)*sin(a)+(z[S]-pz)*cos(a)
    cut=rng.uniform(.0014,.00371)*np.maximum(0.,1.-np.abs(u/length)**2-np.abs(w/d))
    tool[S]=np.maximum(cut,tool[S])
fresh=np.clip(abraded/.006+tool/.003,0,1)
rough=.001871*pattern(orig,(.123,.164,.11),3)+.000794*pattern(orig,(.071,.076,.022),3)+.000512*pattern(orig,(.017,.023,.009),1)+.000411*pattern(orig,(.006,.009,.005))
# Dense end grain on the cleave planes, less weathering.
rough=rough*(1.-.38*fresh)+.000148*rng.standard_normal(len(v))
rough[z<-.286]*=.31
v+=n*(rough-tool)[:,None]
v-=normal*abraded[:,None]
v[:,2]+=.308
tri=np.c_[F.reshape(-1,4)[:,[0,1,2]], F.reshape(-1,4)[:,[0,2,3]]].reshape(-1,3)
print('Surface',v.shape,tri.shape,'bounds',v.min(0),v.max(0),'fresh',fresh.mean(),flush=True)
np.savez('surf/llosa.npz',v=v.astype('f'),tri=tri.astype('i'),fresh=fresh.astype('f'))


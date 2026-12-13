"""Construct a metred skeleton from Carnegie Mellon's ASF/AMC paired data.
The data used in this project was obtained from mocap.cs.cmu.edu. The database was
created with funding from NSF EIA-0196217. Z up, actors face -Y. 120 samples/sec."""
from pathlib import Path
import numpy as np
import re,sys
from scipy.spatial.transform import Rotation as R
from scipy.ndimage import gaussian_filter1d
from functools import lru_cache
from collections import defaultdict
here=Path(__file__).resolve().parent/'mocap'
unit=.0254/.45
base=np.array([[1.,0,0],[0,0,-1],[0,1,0]])
sides=['l','r']
def af(x):return np.asarray(x,dtype='f')
def rot(e):return R.from_euler('xyz',e,degrees=True).as_matrix()
@lru_cache(128)
def load(code):
 name=code.split('_')[0]
 data=(here/(name+'.asf')).read_text(errors='replace')
 bn=data.split(':bonedata')[-1].split(':hierarchy')[0].strip()
 detail={}
 for sect in re.split(r'\bbegin\b',bn)[1:]:
    row={a[0]:a[1:] for l in sect.splitlines() if (a:=l.split())}
    detail[row['name'][0]]=(rot(af(row['axis'][:3])),af(row['direction'])*float(row['length'][0])*unit,['xyz'.index(a[-1]) for a in row.get('dof',[])])
 tree={ch:st[0] for line in data.split(':hierarchy')[-1].splitlines() if (st:=line.split()) for ch in st[1:]}
 rows=defaultdict(list)
 for line in (here/(code+'.amc')).read_text(errors='replace').splitlines():
    if not line or line[0] in ('#',':'):continue
    parts=line.split()
    if len(parts)<2:continue
    rows[parts[0]].append(parts[1:])
 n=min(map(len,rows.values()))
 angles={k:af(v[:n]) for k,v in rows.items()}
 origin=angles['root'][:,:3]
 count=len(origin)
 pos={'root':origin*unit@base.T}
 attitude={'root':base@rot(angles['root'][:,3:])}
 def fk(name):
    if name in pos:return
    q=tree[name];fk(q)
    axis,vec,dof=detail[name]
    if not dof:o=attitude[q]
    else:
        mot=np.zeros((count,3))
        mot[:,dof]=angles[name]
        o=attitude[q]@axis@rot(mot)@axis.T
    pos[name]=(o@vec)+pos[q];attitude[name]=o
 for child in detail:fk(child)
 return {k:gaussian_filter1d(v,1.44,axis=0) for k,v in pos.items()},attitude
def rotate(pts,angle):
 A=R.from_rotvec([0,0,float(angle)]).as_matrix()
 return {k:v@A.T for k,v in pts.items()}
def align(p,mode='face',l=0,r=None):
 dk=p['lhipjoint']-p['rhipjoint']
 if mode=='travel':
    vec=p['root'][r-1 if r is not None else -1]-p['root'][l]
    angle=-np.arctan2(vec[1],vec[0])-np.pi*.5
 elif mode=='face':
    v=np.mean(dk[l:r],axis=0);angle=-np.arctan2(v[1],v[0])
 else:angle=mode
 p=rotate(p,angle)
 shift=p['root'][l].copy()
 shift[2]=np.percentile(np.vstack([p[a+b] for a in sides for b in ['toes','foot']])[:,2],1.)
 return {k:v-shift for k,v in p.items()}
def sample(code,mode='face',l=0,r=None):
 return align(load(code)[0],mode,l,r)
def inspect(code):
 p=sample(code)
 n=len(p['root']);t=p['root'][-1]-p['root'][0]
 y=p['rhand'];z=p['lhand']
 print(code,'%d (%.1fs)'%(n,n/120), 'drift',np.round(t[:2],2),'hip span',round(np.ptp(p['root'][:,2]),2),'height',round(p['head'][:,2].max()+.11,2),'hands',*[np.round([q[:,2].min(),q[:,2].max()],2) for q in (y,z)],'max fwd',round(np.max(-y[:,1]+p['root'][:,1]),2))
if __name__=='__main__':
 for k in sys.argv[1:] or [f.stem for f in sorted(here.glob('*.amc'))]:
    inspect(k)

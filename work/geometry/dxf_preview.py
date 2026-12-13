from inspect_dxf import *
from previews import *
raw=[]
for e in entities():
 if e['0']=='3DFACE':
  points=[coords(e,i) for i in range(4)]
  raw.append(points[:3])
  if points[2]!=points[3]:raw.append([points[0],points[2],points[3]])
s=np.array(raw).reshape(-1,3)
m=t.Trimesh(s,np.arange(len(s)).reshape(-1,3),process=True)
print(len(raw),m.extents,m.bounds)
print(np.percentile(s,[.1,1,5,50,95,99,99.9],axis=0))
sheet([('Draft study, 2014, isolated face entities',m)],'refs/dxf.jpg',angles=[(90,0),(34,15),(0,0)],N=355)

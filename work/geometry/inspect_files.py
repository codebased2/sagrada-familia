from pathlib import Path
import json,struct
import numpy as np,trimesh as t
for p in sorted(Path('models').rglob('*')):
 if p.suffix.lower() not in ['.glb','.stl','.obj','.3mf']:continue
 if p.suffix=='.glb':
  with open(p,'rb') as f:
   magic,version,size,jlen,jmagic=struct.unpack('<4sIII4s',f.read(20));meta=json.loads(f.read(jlen))
  print(p,meta.get('asset'),{k:len(meta.get(k,[])) for k in ('nodes','meshes','materials','images')},meta.get('extensionsUsed'),str([m.get('name') for m in meta.get('meshes',[])])[:350],str([m.get('name') for m in meta.get('materials',[])])[:250])
 try:
  a=t.load_scene(p,process=False,allow_remote=False)
  print(p,'geometries:',len(a.geometry),'nodes:',len(a.graph.nodes_geometry),'faces:',sum(len(v.faces)for v in a.geometry.values()),'bounds:',np.round(a.bounds,4).tolist(),'extents:',np.round(a.extents,4).tolist(),'material:',str(set(v.visual.kind for v in a.geometry.values())))
 except Exception as e:print(p,repr(e))

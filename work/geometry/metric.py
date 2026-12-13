from pathlib import Path
import sys,os
sys.path.insert(0,str(Path('libraries').resolve()))
from previews import *
import manifold3d as mf
out=Path('models/metric')
out.mkdir(exist_ok=True)
m=t.load_mesh('models/3619249/seccio_sagrada_familia_1.stl',process=True)
m=max(m.split(only_watertight=False),key=lambda g:len(g.faces))
m.fix_normals(multibody=True)
v=m.vertices.copy()
m.vertices=np.stack([-(v[:,1]-.29)*22.5/40.3,(v[:,0]+9.25)*15/37.5,np.interp(v[:,2],[0,2,51.7,77.87,127.8],[-1.20,0,30,45,71.2])],axis=1)
base=mf.Manifold(mf.Mesh(np.array(m.vertices,dtype=np.float32),np.array(m.faces,dtype=np.uint32)))
print(base.status(),base.volume())
base=base.trim_by_plane([0,0,1],.001).trim_by_plane([0,1,0],-7.49998).trim_by_plane([0,-1,0],-7.49998)
def to_mesh(m):
 assert str(m.status()).lower().replace(" ","").endswith("noerror"),m.status()
 s=m.to_mesh()
 return t.Trimesh(vertices=np.array(s.vert_properties[:,:3]),faces=np.array(s.tri_verts),process=False)
def save(m,key):
 mesh=to_mesh(m);print(key,len(mesh.faces),np.round(mesh.bounds,3).tolist(),mesh.is_watertight,m.volume())
 mesh.export(out/(key+'.stl'))
 return mesh
allmesh=save(base,'Double-bay')
s=0
for sign,side in [(1,"NE"),(-1,"SW")]:
 half=base.trim_by_plane([sign,0,0],0)
 shell=half.trim_by_plane([sign,0,0],20.03)
 wall=save(shell,side+'-wall')
 for k,(z0,z1) in enumerate([(0,14.99),(15,30.01),(30.02,43.97),(43.98,75)]):
  piece=shell.trim_by_plane([0,0,1],z0).trim_by_plane([0,0,-1],-z1)
  if piece.volume()>.01:save(piece,side+f'-wall-level-{k+1}')
 outboard=half.trim_by_plane([-sign,0,0],-20.03)
 roof=outboard.trim_by_plane([0,0,1],29.976)
 save(roof,side+'-roof')
 save(outboard.trim_by_plane([0,0,-1],-29.976),side+'-structure')
 s+=half.volume()
print('agreement',s,base.volume())
sheet([('2 bay section, no print bed',allmesh),('NE wall',load(out/'NE-wall.stl')),('SW roof',load(out/'SW-roof.stl'))],'refs/bay_metric.jpg',angles=[(90,0),(35,18),(0,0)],N=420)
(out/'LICENSE.txt').write_text('Interior structure of Sagrada Família Barcelona (2019) by Joel Ristol (jristol). https://www.thingiverse.com/thing:3619249\nhttps://creativecommons.org/licenses/by/3.0/ per bundled LICENSE.txt. The Archive catalog points to CC BY 4.0.\nAdapted here by orienting and scaling, deleting loose faces, removing the plate, and slicing into closed modules. No endorsement by the original creator is implied.\n')
(out/'PLACEMENT.txt').write_text('All files use metres and Z-up. +X points to Nativity NE. +Y toward apse NW. Each double-bay is 15 m long, x roughly −25 to +25, y −7.50 to +7.50, z 0 to 71.2. Set the crossing centre at world (0,0,0). Place the unit at y=−15, −30 or −45. The wall files alone are best, with custom mullion glass behind x=±22.15. The roof is an approximation. Do not overlap the complete double-bay with its parts, or wall levels with the uncut wall. The narrow side pillar grid in the source does not fully reflect the as-built interior.\n')

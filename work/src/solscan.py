"""Measure occlusions for candidate azimuths and altitudes. Store only a
small table of sight lines. Do not change the scene."""
import bpy,sys,numpy as np
from mathutils import Vector as V
from pathlib import Path
take=sys.argv[sys.argv.index('--')+1]
bpy.ops.wm.open_mainfile(filepath=str(Path.cwd()/('3d/'+take+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
ee=np.arange(2.5,15.01,.25);aa=np.arange(-108.,-76.9,.25)
z=np.deg2rad(np.repeat(ee,len(aa)));a=np.deg2rad(np.tile(aa,len(ee)))
vec=[V(q) for q in np.column_stack((np.cos(a)*np.cos(z),np.sin(a)*np.cos(z),np.sin(z)))]
frames=range(1163,1201,2)
loc=[(1163,-.164,139.524),(1169,-.031,139.746),(1179,.187,140.142),(1191,.447,140.378),(1200,.683,140.392)]
fx,dx,dz=zip(*loc)
data=[]
for f in frames:
 s.frame_set(f);deps=bpy.context.evaluated_depsgraph_get()
 c=s.camera;pt=c.location.copy()
 pt.z=np.interp(f,fx,dz)
 pt+=V((.965925826,-.258819,0.))*np.interp(f,fx,dx)
 # Keep the city and towers. A dot means a direct solar ray, before the
 # projection of an iris diffraction pattern.
 vals=np.asarray([not s.ray_cast(deps,pt,d,distance=1900.)[0] for d in vec]).reshape(len(ee),len(aa))
 data.append(vals)
 print(f,np.sum(vals),flush=True)
data=np.array(data)
np.savez('qa/sol'+take+'.npz',data=data,ee=ee,aa=aa,frames=list(frames))
for offset in [0,2,6,10]:
 keep=data[offset:offset+5].sum(0)
 rate=keep*5.-np.absolute(4.-data.sum(0))-np.abs(aa+92.)*.17-np.abs(ee[:,None]-6.76)*.28
 for _ in range(2):
    i,j=np.unravel_index(rate.argmax(),rate.shape)
    print(ee[i],aa[j],round(rate[i,j],2),''.join('.#'[int(v)] for v in data[:,i,j]),flush=True)
    rate[:,max(0,j-8):j+8]=-1000.

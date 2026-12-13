"""Read only the lens path and projected corners of props for the foreground splice.
Doesn't import external geometry or invoke any rendering."""
from pathlib import Path
import bpy,sys,json,numpy as np,math
root=Path(__file__).resolve().parents[1]
bpy.ops.wm.open_mainfile(filepath=str(root/'3d/10_Vitralls.blend'),load_ui=False,use_scripts=False)
sc=bpy.context.scene
phone=next(o for o in sc.objects if o.name.startswith('Càmera de butxaca'))
hair=next(o for o in sc.objects if o.name.startswith('Reflex de coure'))
print('OBJS',phone, hair)
times=json.loads((root/'farm/EM10.json').read_bytes())
out={}
for label,t in [(str(i),i+0.) for i in range(973,982)]+[('n'+str(i),times[str(i)][0]) for i in range(56,80)]:
    sc.frame_set(int(t),subframe=t%1)
    dg=bpy.context.evaluated_depsgraph_get()
    c=sc.camera.evaluated_get(dg)
    V=np.array(c.matrix_world.inverted(),float)
    P=np.array(c.calc_matrix_camera(dg,x=3840,y=2160),float)
    F=np.array([[1920,0,0,1919.5],[0,-1080,0,1079.5],[0,0,0,1.]])@P@V
    def project(o,offs):
        M=F@np.array(o.evaluated_get(dg).matrix_world,float)
        xy=M@np.column_stack([np.array(offs),np.ones(len(offs))]).T
        return np.array([xy[0]/xy[2],xy[1]/xy[2],xy[2]]).T
    tel=project(phone,[(.07,.006,.035),(-.07,.006,.035),(-.07,.006,-.035),(.07,.006,-.035),(0.,0.,0.)])
    head=project(hair,[(.11,.041,1.825),(-.11,.041,1.825),(-.11,.041,1.623),(.11,.041,1.623),(-.02,.04,1.761)])
    out[label]=[t,tel.tolist(),head.tolist(),F.tolist(),V.tolist()]
    print('P',label,round(t,3),tel[-1].round(2),head[-1].round(2),flush=True)
(root/'finish/projeccio.json').write_text(json.dumps(out))

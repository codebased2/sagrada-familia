"""Sample Cycles' animated cameras and the actual tessellated site for
atmospheric treatment in the DI. Holdouts include the backs of quarry stones,
guy ropes, the outlines of every parcel and the hills beyond the city.
"""
import numpy as np,bpy,sys,ctypes as C,zlib,time,os,json
from pathlib import Path
from math import *
from mathutils import Vector,Matrix
from concurrent.futures import ThreadPoolExecutor
p=Path(__file__).resolve().parents[1]
scene,take,span=sys.argv[sys.argv.index('--')+1:][:3]
W=int(os.environ.get('MASKWIDTH',2880));H=W*9//16
root=p/'finish'/('z'+str(W))/take
root.mkdir(parents=True,exist_ok=True)
fs=[]
for field in span.split(','):
    seq=list(map(int,field.split(':')))
    fs+=seq if len(seq)==1 else list(range(seq[0],seq[1]+1,seq[2] if len(seq)>2 else 1))
fs=[f for f in fs if not(root/f'{f}.z').is_file() or not(root/f'{f}.json').is_file()]
if not fs:sys.exit(0)
bpy.ops.wm.open_mainfile(filepath=str(p/'3d'/(scene+'.blend')),load_ui=False,use_scripts=False)
s=bpy.context.scene
timing=json.loads((p/'farm'/(take+'.json')).read_bytes())
m=C.CDLL(str(p/'apps/grua.dylib'));ptr=C.c_void_p
m.vertexData.argtypes=[C.c_int,C.c_int,ptr,C.c_int,ptr]
m.readDepth.argtypes=[ptr]
m.project.argtypes=[C.c_int,ptr]
assert m.initialise(W,H)>0
lut={}
ti=time.monotonic
def write(f,arr,meta):
    raw=zlib.compress(arr,2)
    tmp=root/f'{f}.tmp'
    tmp.write_bytes(raw)
    (root/f'{f}.json').write_text(json.dumps(meta,ensure_ascii=False))
    tmp.replace(root/f'{f}.z')
def shot(f):
    t=ti()
    value,shutter=timing[str(f)]
    base=int(value)
    s.frame_set(base,subframe=value-base)
    deps=bpy.context.evaluated_depsgraph_get()
    cam=s.camera.evaluated_get(deps)
    camera=cam.matrix_world.copy()
    lens=cam.data.lens
    mv=cam.calc_matrix_camera(deps,x=W,y=H)@camera.inverted()
    sun=next((o for o in s.objects if o.type=='LIGHT' and o.data.type=='SUN' and not o.hide_render),None)
    light=sun.matrix_world.to_quaternion()@Vector((0.,0.,1.)) if sun else Vector((.1,.1,1.))
    intensity=sun.data.energy if sun else 0.
    meta=dict(frame=f,sourceTime=value,requestedShutter=shutter,scene=scene,width=W,height=H,view=[list(row) for row in camera],lens=lens,sun=list(light),power=intensity,iso=s.view_settings.exposure,
       shift=[cam.data.shift_x,cam.data.shift_y],sensor=cam.data.sensor_width,stop=cam.data.dof.aperture_fstop,focus=cam.data.dof.focus_distance,shutter=s.render.motion_blur_shutter if s.render.use_motion_blur else 0.)
    upd=set();count=0;ntri=0
    m.beginScene()
    # Matrix multiplication uses Blender's mathutils. The last storage
    # transpose below gives the column-major Metal ABI.
    for inst in deps.object_instances:
        o=inst.object
        if o.type!='MESH' or o.hide_render or not o.visible_camera or not inst.show_self:continue
        a=o.data
        n=len(a.vertices)
        if not n:continue
        key=(o.original.session_uid if inst.is_instance else o.original.session_uid)
        dynamic=bool(a.shape_keys or o.modifiers or o.data.original.animation_data)
        if not dynamic:key=-a.original.session_uid
        if key not in lut or (dynamic and key not in upd):
            t0=len(a.loop_triangles)
            if not t0:continue
            prev=lut.get(key,(-1,0,0))
            pts=np.empty(n*3,'f');a.vertices.foreach_get('co',pts)
            faces=None
            if (prev[1],prev[2])!=(n,t0):
                faces=np.empty(t0*3,'i');a.loop_triangles.foreach_get('vertices',faces)
            index=m.vertexData(prev[0],n,pts.ctypes.data,t0,faces.ctypes.data if faces is not None else None)
            lut[key]=(index,n,t0);upd.add(key)
        idx,num,tris=lut[key]
        x=mv@inst.matrix_world
        mt=np.fromiter((c for v in x.transposed() for c in v),count=16,dtype='f')
        m.project(idx,mt.ctypes.data)
        count+=1;ntri+=tris
    data=np.empty((H,W),dtype='e')
    ns=m.readDepth(data.ctypes.data)
    assert ns>=1 and count>3,(ns,count)
    print('PLATE',f,'seconds',round(ti()-t,3),'batches',count,'unique',ns,'upload',len(upd),'triangles',ntri,'clear',round(float((data[::9,::9]>48100.).mean()),4),flush=True)
    return data,meta
with ThreadPoolExecutor(max_workers=1) as io:
    prev=None
    for f in fs:
        img,meta=shot(f)
        if prev:prev.result()
        prev=io.submit(write,f,img,meta)
    if prev:prev.result()
m.shutdownGPU()


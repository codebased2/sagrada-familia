"""Replacement camera optics on saved Blender workprints. Script-free results.
Invoke ./src/bl polir NaixementAG NaixementAH 04,05
(supply only camera numbers that exist in a given blend)."""
import sys,os,ast
sys.path.insert(0,os.path.dirname(__file__))
from machina import *
def table(f,name):
    root=ast.parse((BASE/'src'/(f+'.py')).read_text())
    return ast.literal_eval(next(a.value for a in root.body if isinstance(a,ast.Assign) and a.targets[0].id==name))
def smoother(keys,t):
    return frenet(keys,t)
def roll_in(cat,wide,start,end,f,shooter):
    a,b,c=shooter((f-start)/(end-start))
    return (a,b,c)
def fixed(sc,cam,start,end,path,focus=None):
    marker=next(o for o in sc.timeline_markers if o.camera and o.camera.name.startswith(cam+' '))
    ob=marker.camera
    curves=list(channels(ob))+list(channels(ob.data))
    where=[];prior=None
    for tick in range(2*start-4,2*end+5):
        f=.5*tick
        t=(f-start)/(end-start)
        p,q,lens=path(t)
        rot=track(p,q)
        if prior and rot.dot(prior)<0:rot.negate()
        dist=focus(t) if focus else (V(q)-V(p)).length
        prior=rot
        where.append((f,{'location':p,'rotation_quaternion':rot,'lens':[lens],'dof.focus_distance':[dist]}))
    for cu in curves:
        if cu.data_path not in where[0][1]:continue
        v=np.array([(f,d[cu.data_path][cu.array_index]) for f,d in where],dtype='f')
        cu.keyframe_points.clear()
        cu.keyframe_points.add(len(v))
        cu.keyframe_points.foreach_set('co',v.ravel())
        for p in cu.keyframe_points:p.interpolation='LINEAR'
        cu.update()
    print(ob.name,len(where),len(curves),flush=True)
def retime():
    old,new,ids=args[:3]
    dest=BASE/'3d'/(new+'.blend')
    if dest.exists():raise RuntimeError('Choose a new name for a workprint')
    bpy.ops.wm.open_mainfile(filepath=str(BASE/'3d'/(old+'.blend')),load_ui=False,use_scripts=False)
    sc=bpy.context.scene
    for cam in ids.split(','):
        if cam=='02':
            keys=table('early','PULL');fixed(sc,cam,71,185,lambda t:smoother(keys,t))
        if cam=='04':
            fixed(sc,cam,270,396,corso,trackfocus)
            ob4=next(o.camera for o in sc.timeline_markers if o.camera and o.camera.name.startswith('04 '))
            for cu in channels(ob4.data):
                if cu.data_path!='dof.aperture_fstop':continue
                for k in cu.keyframe_points:
                    k.co.y=prop(k.co.x,[(270,3.854),(279,2.421),(299,3.15),(325,5.572),(396,7.188)])
                cu.update()
            for cu in channels(sc):
                if cu.data_path!='render.motion_blur_shutter':continue
                for k in cu.keyframe_points:
                    if 270<k.co.x<315:k.co.y=prop(k.co.x,[(278,.112),(284,.103),(292,.125),(315,.147)])
                cu.update()
        if cam=='07':
            keys=table('oest','WEST');fixed(sc,cam,576,703,lambda t:frenet(keys,t))
    sc.frame_set(sc.frame_start);bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=True)
retime()

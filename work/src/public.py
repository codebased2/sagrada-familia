"""Animated congregants. The root travels the distance baked into each walk.
Only the moving hips track accumulates displacement at a cycle boundary.
The mesh retains skinned hands and feet and the original normal and UV data.
"""
from casting import Figura
from vidre import *
from random import Random
VIS='07 • Llum/06   Visitants'
def retime(figure,frame,speed=1.,phase=0.):
    # Scene keys in the .blend are evaluated entirely by Blender.
    anchor=frame-phase/speed
    used=set()
    for o in figure.acts:
        if o.animation_data.action in used:continue
        used.add(o.animation_data.action)
        for ch in channels(o):
            if not ch.keyframe_points:continue
            pts=ch.keyframe_points
            arr=np.empty((len(pts),2),'f');pts.foreach_get('co',arr.ravel())
            arr[:,0]=anchor+(arr[:,0]-figure.begin)/speed
            pts.foreach_set('co',arr.ravel())
            for p in pts:p.interpolation='LINEAR'
            if len(pts)>1 and figure.end-figure.begin>1:
                m=ch.modifiers.new('CYCLES')
                t='REPEAT_OFFSET' if ch.data_path.endswith('.location') and 'Hips' in ch.data_path and figure.key in ['kana','leisure'] else 'REPEAT'
                m.mode_before=t;m.mode_after=t
            ch.update()
    return used
def costume(figure,col):
    if not col:return
    done=set()
    for mesh in figure.mesh:
        for mat0 in mesh.data.materials:
            if not mat0 or mat0 in done or not mat0.node_tree:continue
            done.add(mat0)
            nt=mat0.node_tree
            sh=next((n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'),None)
            if sh is None:continue
            color=sh.inputs['Base Color']
            src=color.links[0].from_socket if color.is_linked else tuple(color.default_value)
            # Treat knit fabrics and linen separately from faces and hands.
            if figure.key=='sitw' and not ('knit' in mat0.name.lower() or 'melton' in mat0.name.lower()):continue
            if figure.key=='sitn' and not ('Top' in mat0.name or 'Hat' in mat0.name):continue
            if isinstance(src,tuple):
                color.default_value=srgb(col);continue
            hue=nd(nt,'ShaderNodeHueSaturation',-981,671)
            hue.inputs['Saturation'].default_value=.112
            hue.inputs['Value'].default_value=1.284
            edge(nt,src,hue.inputs['Color'])
            spun=mix(nt,hue.outputs[0],srgb(col),'MULTIPLY',1.,-651,673)
            if figure.key not in ['sitw','sitn']:
                co=nd(nt,'ShaderNodeTexCoord',-1325,1011)
                sep=nd(nt,'ShaderNodeSeparateXYZ',-1042,921);edge(nt,co.outputs['Generated'],sep.inputs['Vector'])
                # In many glTF meshes generated Z is object-space, which can
                # correspond to depth. A warm skin threshold avoids face tint.
                hsv=nd(nt,'ShaderNodeSeparateColor',-1353,411);hsv.mode='HSV';edge(nt,src,hsv.inputs[0])
                hue0=hsv.outputs[0];sat=hsv.outputs[1]
                lo=nd(nt,'ShaderNodeMath',-1096,187);lo.operation='LESS_THAN'
                edge(nt,hue0,lo.inputs[0]);lo.inputs[1].default_value=.133
                ss=nd(nt,'ShaderNodeMath',-1068,37);ss.operation='GREATER_THAN'
                edge(nt,sat,ss.inputs[0]);ss.inputs[1].default_value=.219
                m=nd(nt,'ShaderNodeMath',-777,285);m.operation='MULTIPLY'
                edge(nt,lo.outputs[0],m.inputs[0]);edge(nt,ss.outputs[0],m.inputs[1])
                spun=mix(nt,spun,src,'MIX',m.outputs[0],-426,617)
            edge(nt,spun,color)
            sh.inputs['Metallic'].default_value=.013
def glance(figure,at,seed=0):
    # Small glances and slight changes in posture layered onto held poses.
    if figure.duration>1. or not figure.arm:return
    rng=Random(45910+seed)
    rig=figure.arm[0]
    for label,extent in [('Head',.129),('Spine2',.0211),('Neck',.0453)]:
        b=next((b for b in rig.pose.bones if b.name.endswith(label)),None)
        if not b:continue
        quat=b.rotation_quaternion.copy()
        f0=at-110+rng.uniform(4.,19.)
        yaw0=rng.uniform(-1.,1.)*extent
        for i in range(14):
            t=i*.748+seed*.713
            a=yaw0+extent*(.9*sin(t*2.1)+.26*sin(t))
            tilt=extent*(.677*cos(t*1.941)+.244*sin(t))
            b.rotation_quaternion=quat@Quaternion((0,1,0),a)@Quaternion((1,0,0),tilt)
            b.keyframe_insert(data_path='rotation_quaternion',frame=f0)
            f0+=rng.uniform(11.,25.)
def guest(key,p,angle,h,frame,col=None,seed=0,rate=1.,phase=0):
    a=Figura(key)
    # Horizontal anchor is directly under the pelvis. Recover the seating
    # plane from the underside of both thighs, excluding the shins.
    v=a.set(phase)
    bones=a.bones(['Hips','Head','Spine2'])
    hip=bones['Hips'];pos=hip.copy()
    floor=v[:,2].min()
    unit=h/max(1.e-3,v[:,2].max()-floor)
    offset=floor
    if key in ['sitw','sitb','sitn']:
        thigh=np.linalg.norm((v[:,:2]-hip[:2])*unit,axis=1)<.183
        bottom=np.percentile(v[thigh,2],.45)
        unit=clamp(.458/(bottom-floor),.841*unit,unit*1.137)
        offset=bottom-(.458/unit)
        if key=='sitb':angle-=.867
        note(key,'seated',round((bottom-offset)*unit,3),'shoe',round((floor-offset)*unit,3),'crown',round((v[:,2].max()-offset)*unit,3))
    pos[2]=offset
    glance(a,frame,seed)
    retime(a,frame,rate,phase)
    costume(a,col)
    # Isolate the imported rig from any collection and camera side effects.
    category=VIS+'/Gent '+str(seed)
    group0=group(category)
    for o in a.ob:
        for c in list(o.users_collection):
            if c!=group0:c.objects.unlink(o)
        if group0 not in o.users_collection:group0.objects.link(o)
    root=empty('Visita a la basílica • '+key,category)
    for o in a.top:o.parent=root
    root.scale=(unit,)*3;root.rotation_euler=(0,0,angle)
    root.location=V(p)-Quaternion((0,0,1),angle)@(V(pos)*unit)
    root['source']=json.loads((BASE/'guests'/(key+'.json')).read_text())['viewerUrl']
    root['seed']=seed
    return a,root


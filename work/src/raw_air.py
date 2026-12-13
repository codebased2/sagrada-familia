import bpy,math,os,mathutils
def key(o,prop,values):
 for frame,val in values:
    setattr(o,prop,val);o.keyframe_insert(data_path=prop,frame=frame)
 for curve in o.id_data.animation_data.action.fcurves:
    for k in curve.keyframe_points:
        k.interpolation='LINEAR'
def clear_air(sc,until=114,full=130):
 # Volumetric interactions do not contribute geometric depth. During the shaft close-up
 # it is the scattering medium that provides aerial perspective, not the world mist pass.
 for node in sc.node_tree.nodes:
    if node.type=='MATH' and node.operation=='MULTIPLY' and not node.inputs[1].is_linked and node.inputs[1].default_value<-.5:
        i=node.inputs[1]
        val=i.default_value
        key(i,'default_value',[(71,0.),(until,0.),(full,val)])
        print('Atmospheric transition',until,full,val)
def prelight(sc,idx):
 if idx.startswith('pit'):
    clear_air(sc)
    data=bpy.data
    m=data.materials['Pols de calç']
    sh=next(x for x in m.node_tree.nodes if x.type=='VOLUME_SCATTER')
    g=sh.inputs['Density'];m.node_tree.animation_data_clear()
    key(g,'default_value',[(71,.00414),(85,.0041),(89,.0053),(106,.00059),(109,0.)])
    if 'off' in idx:
        m.node_tree.animation_data_clear()
        g.default_value=.0
    if 'side' in idx or 'back' in idx:
        sun=next(x for x in sc.objects if x.type=='LIGHT' and x.data.type=='SUN')
        sun.animation_data_clear()
        head=-184 if 'back' in idx else -23
        def axis(a,e):
            return mathutils.Quaternion((0,0,1),math.radians(a))@mathutils.Quaternion((0,1,0),math.radians(90-e))
        key(sun,'rotation_quaternion',[(71,axis(head,30.275)),(88,axis(head+5.,36.422))])
    if 'tight' in idx:
        sc.cycles.max_bounces=5
        sc.cycles.filter_width=1.02
        sc.view_settings.exposure=-.316
    if 'cloud' in idx:
        sun=next(x for x in sc.objects if x.type=='LIGHT' and x.data.type=='SUN')
        sun.data.animation_data_clear()
        sun.data.energy=1.378
        sc.view_settings.exposure=.281
        sun.data.angle=.16
    print('FOTOMETRIA',idx)

 if idx.startswith('horts'):
    from brisa import silhouette
    silhouette(sc)
    if 'sun' in idx:
        def rot(a,h):
            return mathutils.Quaternion((0,0,1),math.radians(a))@mathutils.Quaternion((0,1,0),math.radians(90-h))
        sun=next(x for x in sc.objects if x.type=='LIGHT' and x.data.type=='SUN')
        sun.animation_data_clear()
        az=[(186,-31,19),(200,-51,29),(211,-22,19),(223,-17,15),(235,-27,23),(241,-66,51),(245,-132,57),(252,-218,31),(269,-249,14)]
        angles=[]
        for f,a,h in az:
            q=rot(a,h)
            if angles and q.dot(angles[-1][1])<0:q.negate()
            angles.append((f,q))
        key(sun,'rotation_quaternion',angles)
        map=next(x for x in sc.world.node_tree.nodes if x.type=='MAPPING')
        import json
        from pathlib import Path
        proj=Path(__file__).resolve().parents[1]
        phase=json.loads((proj/'surf/light.json').read_text())
        d=[phase[k][2] for k in ('kloofendal_38d_partly_cloudy_puresky','qwantani_late_afternoon_puresky','qwantani_sunrise_puresky')]
        print('PHASES',d)
        def phaseAt(f):
            z=min(1,max(0,(f-235)/14))
            w=min(1,max(0,(f-260)/9))
            return d[0]*(1-z)+d[1]*(z-w)+d[2]*w
        for fc in sc.world.node_tree.animation_data.action.fcurves:
            if 'Mapping' in fc.data_path and fc.array_index==2:
                fc.keyframe_points.clear()
                for f,a,h in az:fc.keyframe_points.insert(f,math.radians(phaseAt(f)-a)).interpolation='LINEAR'
                fc.update()
        print('AIRE',idx)

 if idx.startswith('stone'):
    from esgrafiat import apply
    apply(sc)


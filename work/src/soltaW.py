"""La creu. The camera circles one site. Between the three big lifts the
machine now has to come back for the hub and all three intermediate arms."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile,clear_cameras
import common
openfile(common.option('from','13_Creu'))
from culminacio import *
import elevador as e
from stage import sunlight
delay=36
def insert_time():
    clear_cameras(1219,1295)
    # Open up the former 1231 cut. Preserve original tangents outside.
    for act in D.actions:
        for lay in act.layers:
            for strip in lay.strips:
                for ch in strip.channelbags:
                    for c in ch.fcurves:
                        if not len(c.keyframe_points) or c.keyframe_points[-1].co[0]<1231.55:continue
                        for key in reversed(c.keyframe_points[:]):
                            t,y=key.co
                            if t<1231.55:break
                            key.co_ui=(t+delay,y)
                        c.update()
    for m in sc.timeline_markers:
        if m.frame>=1232:m.frame+=delay
    sc.frame_end=1277+delay
def crane():
    old=next(o for o in sc.objects if o.name.startswith("Punt d’eslinga"))
    cling=[o for o in old.children if not o.name.startswith('Ganxo giratori')]
    for ob in cling:ob.parent=None
    retired=[o for o in sc.objects if any(c.name.startswith(('23   Grua central darrere',' Corretges i accessos','Corretges i accessos')) for c in o.users_collection)]
    assert old in retired
    print('OLD CRANE',len(retired),len(cling),flush=True)
    D.batch_remove(retired)
    # The second and third arms are presented across the front of the shaft.
    waves=[('core',1233,1239),('N',1242,1248),('P',1251,1256.35),('M',1258.65,1265.45)]
    pts=portion('foot')
    def command(k,a,b):
        c=SEAT+pick(k)
        axis,tangent,_,_=AXES.get(k,(ZZ,XX,None,None))
        def approach(d,y,z,rot):
            v=c+axis*d+tangent*y+ZZ*z
            return (v.x,v.y,v.z,rot)
        track=[(a-1.317,*approach(.1,.0,7.347,.012))]
        if k=='core':
            data=[(0,6.26,4.91,5.086,.215),(1,3.737,3.156,4.772,.139),(2,1.273,1.163,3.761,.064),
             (3,.118,.187,2.367,.014),(4,.018,.066,1.244,.007),(5,.009,.021,.374,.004),(6,0.,0.,0.,0.)]
            for n,x,y,z,r in data:track.append((a+n,c.x+x,c.y+y,c.z+z,r))
        else:
            distance=7.719 if k!='M' else 6.732
            data=[(0,distance,1.714,3.215,.173),(1,distance*.739,1.082,2.464,.133),(2,3.673,.551,1.773,.094),
              (3,1.875,.172,.841,.048),(4,.617,.041,.249,.022),(5,.173,.011,.052,.006),(6,.0,.0,.0,.0)]
            if k=='P':
                data=[(0,5.94,-3.18,5.29,-.194),(1,4.036,-2.145,4.516,-.145),(2,1.995,-.912,3.081,-.08),(3,.673,-.345,1.382,-.045),(4,.258,-.116,.452,-.019),(5,.065,-.021,.088,-.009),(6,0,0,0,0)]
            if k=='M':
                data=[(0,distance,2.489,4.87,.165),(1,5.437,1.094,4.28,.105),(2,3.559,.386,3.242,.046),(3,1.497,.183,1.928,.023),(4,.518,.056,.774,.01),(5,.156,.023,.166,.004),(6,0,0,0,0)]
            for n,*row in data:track.append((a+n*(b-a)/6.,*approach(*row)))
        if k=='M':
            for dt,z in [(.265,0.),(.763,-.071),(1.26,-.277),(1.623,-.335),(1.734,-.331)]:
                track.append((b+dt,c.x,c.y,c.z+z,0.))
            return track
        track.append((b+.394,*track[-1][1:]))
        return track
    for k,a,b in waves:pts.extend(command(k,a,b))
    for k in ['G','apex']:
        pts.extend([(t+delay,x,y,z,q) for t,x,y,z,q in portion(k)])
    fn=e.level_h
    e.level_h=lambda t:fn(t if t<1232 else max(1231,t-delay))
    hook=e.machine(pts,1219,1277+delay)
    def active(ob,a,b):
        for p in ('hide_render','hide_viewport'):
            act=getattr(ob,'animation_data',None)
            if act and act.action:
                for c in channels(ob):
                    if c.data_path==p:c.keyframe_points.clear()
            anim(ob,p,[(1200,True),(a,False),(b,True)],'CONSTANT')
    for o in cling:
        o.parent=hook
        if 'Braç inferior' in o.name:active(o,1219,1231.26)
    lower=next(o for o in sc.objects if o.name.startswith('Braç inferior') and 'fixat' in o.name)
    active(lower,1231.26,1441.)
    for k,a,b in waves:
        stable=next(o for o in sc.objects if o.name.startswith(NOMS[k]+' • gener'))
        active(stable,b+.24,1441.)
        fly=stable.copy()
        fly.animation_data_clear()
        group(XCAT).objects.link(fly)
        fly.name='Elevació • '+NOMS[k]
        fly.parent=hook
        fly.location=-(SEAT+pick(k))
        active(fly,a-.216,b+.24)
        SCHEDULE[k]=b;RIDES[k]=a
        rig(k,hook)
        tie=next(o for o in sc.objects if o.name.startswith('Aparell • '+NOMS[k]))
        active(tie,a-.216,b+(1.619 if k=='M' else .24))
        if k=='M':
            import bmesh
            m=tie.data
            bm=bmesh.new();bm.from_mesh(m)
            edges=[e for e in bm.edges if e.calc_length()>5.]
            assert len(edges)>12
            bmesh.ops.subdivide_edges(bm,edges=edges,cuts=12,use_grid_fill=True)
            bm.to_mesh(m);bm.free()
            base=tie.shape_key_add(name='Sota càrrega')
            relax=tie.shape_key_add(name='Eslingues alliberades')
            axis,right,_,_=AXES[k]
            # Each pair of studs stays on the ceramic skin as the tackle pays out.
            for v in relax.data:
                r=v.co.dot(right)
                h=max(0.,min(1.,(-v.co.z-.24)/7.18))
                direction=1. if r>.0 else -1.
                v.co+=ZZ*(.335*h)+right*(direction*.832*sin(pi*h))
            anim(relax,'value',[(b+.265,0.),(b+.763,.21194),(b+1.26,.826866),(b+1.623,1.)])
            print('Webbing',len(m.vertices),'vertices',len(edges),'strips')
    # No sling trail between consecutive exposures.
    for k in ['foot','apex','G']:
        key=next(o for o in cling if o.name.startswith('Elevació • '+NOMS[k]))
        def placement(t):
            sc.frame_set(t);bpy.context.view_layer.update()
            print('LAND',k,t,list(key.matrix_world.translation),'goal',list(SEAT+pick(k)),flush=True)
        placement(SCHEDULE[k]+(delay if k!='foot' else 0))
def sunshine():
    D.objects.remove(next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN'),do_unlink=True)
    # Daylight after the cloudbreak, falling to a low amber sun over Montjuïc.
    sky=[
      (1219,2,-166.4,16.128,5.67,'ffd197',1.07,.251),
      (1228,2,-160.3,17.41,5.991,'ffda9e',.956,.236),
      (1237,2,-148.3,19.827,6.22,'ffddb1',.873,.214),
      (1247,2,-130.6,22.26,6.461,'ffe1ba',.922,.224),
      (1257,2,-119.9,23.13,6.673,'ffe5c7',.886,.245),
      (1268,2,-114.6,22.15,6.51,'ffe3bc',.917,.231),
      (1277,2,-119.4,20.14,6.253,'ffe0b4',.912,.206),
      (1287,2,-129.01,17.12,5.82,'ffdaa9',.978,.2),
      (1295,2,-136.64,14.78,5.427,'ffd69c',1.035,.197),
      (1304,2,-147.12,12.38,5.062,'ffcd87',1.044,.181),
      (1313,2,-154.63,10.16,4.278,'ffc175',1.191,.172)]
    orig=sc.world
    sunlight(sky)
    from air import horizon
    horizon(sc,(.48,.575,.721,1),.224)
    sc.view_layers[0].use_pass_mist=True;sc.view_layers[0].use_pass_z=False
    sc.world.mist_settings.start=14
    sc.world.mist_settings.depth=5950
    sc.world.mist_settings.falloff='LINEAR'
    sc.view_layers[0].update_render_passes()
    # Carry the existing environment through the same haze falloff.
    sc.frame_set(1219)
    tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)
    def replace(o,p,vals):
        path=o.path_from_id(p)
        for c in channels(o):
            if c.data_path==path:c.keyframe_points.clear()
        anim(o,p,vals)
    replace(tau.inputs[1],'default_value',[(1219,-2.364),(1234,-1.932),(1257,-1.52),(1277,-1.61),(1290,-1.737),(1313,-2.067)])
    replace(sc.view_settings,'exposure',[(1219,-.174),(1242,-.145),(1267,-.181),(1289,-.211),(1301,-.209),(1313,-.209)])
    replace(sc.render,'motion_blur_shutter',[(1219,.119),(1232,.18),(1267,.181),(1285,.141),(1294,.115),(1313,.193)])
def fly():
    flight=[
    (1219,34.841,16.781,157.992,1.836,-2.384,162.691,34.492),
    (1226,31.911,21.498,159.453,.379,-.841,161.235,36.613),
    (1232,28.867,25.491,161.87,.529,-.159,161.977,37.021),
    (1239,24.696,29.132,164.125,.695,.067,162.961,37.581),
    (1246,19.114,31.951,165.295,.871,.429,164.076,38.662),
    (1253,11.871,33.518,166.456,.352,.541,164.899,40.016),
    (1260,4.61,33.937,167.211,.112,.621,165.316,41.756),
    (1268,-4.537,32.123,167.995,-.033,-.117,165.736,42.693),
    (1277,-14.082,29.721,168.873,-.081,-.607,166.214,39.137),
    (1283,-20.421,24.356,170.838,-.883,-.762,168.529,35.193),
    (1287,-24.711,18.673,171.241,-1.787,-1.315,170.818,32.964),
    (1292,-27.465,8.725,173.114,-1.268,-.731,171.095,32.187),
    (1297,-26.546,-.981,175.007,-.581,-.116,170.096,35.216),
    (1302,-23.692,-8.624,176.373,-.27,.071,169.56,37.413),
    (1307,-20.792,-13.137,176.778,-.157,.165,169.363,40.637),
    (1313,-18.812,-14.942,176.913,-.059,.212,169.274,42.684)]
    sc.camera=camera('13 • Set peces, un sol cel',1219,1313,lambda t:frenet(flight,t),stop=6.41)
insert_time()
crane()
sunshine()
fly()
assert 'norender' in args
finish(option('take','CreuW'),'1219,1225,1231,1234,1239,1243,1248,1253,1257,1261,1266,1272,1280,1287,1293,1299,1306,1313',1306)


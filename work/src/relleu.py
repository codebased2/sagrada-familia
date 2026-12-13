"""Retake on the Mary tower. The cap, bearings, bracing, rebar, ceramic
panels and temporary access all have separate setting times. Lens and action
are timed in camera. No animation uses visibility on a single full tower."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('EstelS')
from stage import *
from random import Random
from machina import frenet
from barcelona import level
from eixos import site_xy
from company import travel
rng=Random(37516)
def remove(ob):
    bpy.data.objects.remove(ob,do_unlink=True)
def change(ob,path,pairs,index=-1,hold=False):
    target=ob if ob.id_data==ob else ob.id_data
    path0=path if ob==target else ob.path_from_id(path)
    if target.animation_data and target.animation_data.action:
        for c in list(channels(ob)):
            if c.data_path==path0 and (index<0 or index==c.array_index):
                c.keyframe_points.clear()
    anim(ob,path,pairs,'CONSTANT' if hold else 'LINEAR',index)
def arrive(o,on):
    # Retain removal at the wrap of the Marià work. No integer rounding.
    for p in ('hide_render','hide_viewport'):
        cs=[c for c in channels(o) if c.data_path==p] if o.animation_data else []
        end=next((q.co.x for c in cs for q in c.keyframe_points if q.co.y>.5 and q.co.x>on+1. and q.co.x>1070.),None)
        if end is not None and 1105.<end<1115.9:end=1116.08
        pairs=[(on-.18,True),(on,False)]
        if end and end>on+.1:pairs.extend([(end-.03,False),(end,True)])
        change(o,p,pairs,hold=True)
def fixings():
    sc.frame_set(1058)
    # The footbridges must already be tied to the finished course by the
    # time the next panel comes into view. Fit just the first pair.
    for o in list(sc.objects):
        if o.name in ('Passera • Marc','Passera • Lluc'):
            arrive(o,1011.258)
        if o.name.startswith('Corona • arrencada '):
            n=int(o.name[-2:])-1
            t=1053.341+.128*((n+1)*7%12)
            arrive(o,t)
            change(o,'location',[(t,(0.,0.,.212)),(t+.231,(0.,0.,.048)),(t+.334,(0.,0.,0.))])
        elif o.name=='Coronament de la llanterna':
            arrive(o,1054.331)
        elif o.name.startswith(('Bastida • trencadís','Xarxa • trencadís')):
            i=int(o.name[-3:]) if o.name[-3:].isdigit() else 0
            j,col=divmod(i,3)
            t=1054.628+j*.969+.264*((col+2)%3)+(.46 if o.name.startswith('Xarxa') else .0)
            arrive(o,t)
        elif o.name.startswith('Fust • trencadís'):
            k,j=map(int,o.name.split(' ')[-1].split('.'))
            arrive(o,1057.151+(j-1)*2.111+.467*((k+1)%3))
        elif o.name.startswith('Ofici •') and not o.parent:
            x,y,z=o.location
            if abs(x)<4.2 and abs(y-23.555)<4.2 and 118.9<z<125.1:
                t=1055.386+(z-115.7)*.505+rng.uniform(.0,.392)
                for child in [o,*o.children_recursive]:
                    if child.animation_data and child.animation_data.action and any(c.data_path=='hide_render' for c in channels(child)):
                        arrive(child,t)
    # Repack the lower cast reinforcement in physical courses, rather than
    # animating ten metres of starter bars and shuttering on one exposure.
    o=sc.objects['Fust • sis potes'];m=o.data
    sections=defaultdict(list)
    for poly in m.polygons:
        z=poly.center.z
        sector=int(((atan2(poly.center.y,poly.center.x)+.12)%T)/(T/3))
        j=max(0,min(6,int((z-115.58)/1.573)))
        sections[j,sector].append(poly)
    for (j,sector),polys in sorted(sections.items()):
        typ='Ferralla • %02d.%s'%(j,sector)
        mesh=D.meshes.new(typ);v=[];lut={};faces=[]
        for poly in polys:
            face=[]
            for vertex in poly.vertices:
                if vertex not in lut:
                    lut[vertex]=len(v);v.append(m.vertices[vertex].co.copy())
                face.append(lut[vertex])
            faces.append(face)
        mesh.from_pydata(v,[],faces)
        for mat0 in m.materials:mesh.materials.append(mat0)
        mesh.polygons.foreach_set('material_index',np.array([poly.material_index for poly in polys],'i'))
        mesh.polygons.foreach_set('use_smooth',np.array([poly.use_smooth for poly in polys],'?'));mesh.update()
        copy=obj(typ,mesh,o.users_collection[0]);copy.matrix_world=o.matrix_world
        arrive(copy,1055.064+j*.834+((sector+1)%3)*.208)
    remove(o)
    note('Ferralla',len(sections))
    # Rebuild the two original motion captures. Their ropes are driven by
    # the wrist joints. Feet retain support until both guides have moved outboard.
    kill=set()
    for o in list(sc.objects):
        if o.name.startswith(('Muntador 211 •','Muntador 213 •','Cinta • coronament','Coronament • guia')):
            kill.update([o,*o.children_recursive])
    for o in kill:remove(o)
    from ferrada import guides
    guides()
def daylight():
    # Cast shade from a front passing the sun. Both lifting operations
    # retain steady daylight while elapsed years change its direction.
    source=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN')
    world=sc.world.node_tree
    base=world.nodes['Value'].outputs[0]
    schedule=[]
    events=[(1013.,1.,0.),(1028.,1.,0.),(1032.,.751,-8.),(1035.,.915,-15.),(1039.,.637,-11.),(1042.,1.036,-6.),(1044.,.524,-3.),(1046.,.683,.0),(1049.,1.062,16.),(1053.,.946,28.),(1054.8,.594,29.),(1056.7,.641,32.),(1059.3,1.086,25.),(1062.31,1.049,15.),(1066.87,1.02,1.),(1068.,1.,0.)]
    for t,factor,az in events:
        sc.frame_set(int(t),subframe=t-int(t))
        q=Quaternion((0,0,1),radians(az))@source.rotation_quaternion
        if schedule and q.dot(schedule[-1][2])<0:q.negate()
        col=V(source.data.color)*1.
        if 1049<t<1057:col=col.lerp(V((1.,.65,.34)),.47)
        schedule.append((t,source.data.energy*factor,q,tuple(col),base.default_value*(1.+max(0.,1.-factor)*.392)))
    # Use the pre-existing curve after the first move.
    for ob,path,ix in [(source.data,'energy',1),(source,'rotation_quaternion',2),(source.data,'color',3),(base,'default_value',4)]:
        p=ob.path_from_id(path) if ob!=ob.id_data else path
        for c in channels(ob):
            if c.data_path!=p:continue
            for k in reversed(list(c.keyframe_points)):
                if k.co.x<1068.001:c.keyframe_points.remove(k,fast=True)
            c.update()
        anim(ob,path,[(row[0],row[ix]) for row in schedule])
def trajectory():
    lens=next(o for o in sc.objects if o.type=='CAMERA' and 'Estel de Maria' in o.name)
    # Slow the yaw as the star settles. Keep moving almost imperceptibly
    # behind the lantern for the final three seconds of blue hour.
    sample=[(1069,1069),(1072,1072),(1076,1076),(1080,1080),(1082,1082.01),(1085,1085.19),(1089,1088.283),(1095,1091.998),(1103,1097.712),(1115,1109.38)]
    def map_t(t):
        return prop(t,sample)
    def rewrite(ob,props,extra=None):
        curves=list(channels(ob))
        for c in curves:
            name=c.data_path
            if name not in props:continue
            times=np.arange(1069.,1115.3,.25)
            tab=[]
            for x in times:
                v=c.evaluate(map_t(x))
                if name=='location' and c.array_index==2:v+=.133*ease((x-1091)/24.)
                tab.append((float(x),float(v)))
            c.keyframe_points.clear()
            c.keyframe_points.add(len(tab));c.keyframe_points.foreach_set('co',np.array(tab,'f').ravel())
            for key in c.keyframe_points:key.interpolation='LINEAR'
            c.update()
    rewrite(lens,['location','rotation_quaternion'])
    rewrite(lens.data,['lens','dof.focus_distance'])

def activity():
    # The scene already has 945 shadowed lights. Keep their positions.
    # The farthest district reads by bounced light and strings of traffic.
    # Shape the effective source sizes, tint and intensity by lane.
    group_name='01 • Barcelona/11   Últim torn'
    windows=sc.objects['Llums de les cases • Eixample']
    fac=[.72,.41,.66,1.15,.331,.46,.521,.701,.893,.128,.589,.641]
    for d in D.lights:
        if d.name.startswith('Circuit '):
            i=int(d.name.split(' ')[1])-1
            d.shadow_soft_size=.581 if i%2==0 else .413
            if d.type=='SPOT':
                d.spot_size=2.21+.12*(i%3);d.spot_blend=.872
            for c in channels(d):
                if c.data_path=='energy':
                    for k in c.keyframe_points:k.co.y*=2.161+1.51*sin(i*964.4)**2
                    c.update()
    # Slightly adjust the occupied aperture of each distant window in object
    # space, keeping the bottom edge on the actual storey datum.
    a=windows.data
    pos=np.empty(len(a.vertices)*3,'f')
    a.vertices.foreach_get('co',pos)
    pos=pos.reshape(-1,3)
    if len(a.polygons)*4==len(a.vertices):
        q=pos.reshape(-1,4,3)
        centre=q.mean(axis=1,keepdims=True)
        h=np.random.default_rng(449).random((len(q),1,2))
        q[:,:,:2]=centre[:,:,:2]+(q[:,:,:2]-centre[:,:,:2])*(.571+.641*h[:,:,:1])
        q[:,:,2:]=centre[:,:,2:]+(q[:,:,2:]-centre[:,:,2:])*(.379+.708*h[:,:,1:])
        a.vertices.foreach_set('co',q.ravel());a.update()
    for m in a.materials:
        if not m or not m.name.startswith('Eixample • llum domèstica'):continue
        ii=int(m.name.split(' ')[-1])-1
        for c in channels(m.node_tree):
            if 'default_value' in c.data_path and c.array_index==0:
                for k in c.keyframe_points:k.co.y*=fac[ii]
                c.update()
    # Street function retained into dusk. Two directions of staggered,
    # singly connected lanes with headlamps on the outlying streets.
    values=[(1012,.0),(1077,.0),(1081,.29),(1084,.52),(1087,.792),(1091,.918),(1098,1.),(1116,1.)]
    lamps=[]
    for k,(colour,power) in enumerate([('ffdfc8',6.4),('e2f6ff',7.6),('ff5e32',1.753),('f7522d',3.61)]):
        m=mat('Fanal de cotxe '+str(k),'251f1c',.242,.12)
        bs=m.node_tree.nodes['Principled BSDF']
        bs.inputs['Emission Color'].default_value=srgb(colour)
        m.cycles.emission_sampling='NONE'
        anim(bs.inputs['Emission Strength'],'default_value',[(f,p*power)for f,p in values]);lamps.append(m)
    bulbs=[]
    for k in range(3):
        b=D.lights.new('Encreuament • llums curts '+str(k),'SPOT')
        b.color=srgb('fff2d6' if k==0 else 'deeeff')[:3]
        b.spot_size=.938;b.spot_blend=.782;b.shadow_soft_size=.317
        anim(b,'energy',[(f,p*(496.+k*121.))for f,p in values])
        bulbs.append(b)
    vehicles=[('blue-electric-hatchback',3.956),('compact-cargo-van',4.161),('red-hot-hatchback',4.074),('gray-station-wagon',4.56)]
    count=0
    for axis in (0,1):
        for k in range(-8,2):
            # Main east-west roads are one way in alternate directions.
            if axis==0 and k==-1:continue
            direction=(-1 if k%2 else 1)*(1 if axis else -1)
            if axis==1 and k==-1:direction=-1
            start=-66.-133.*max(0,-k-2)*.25
            for lane in (-1,1):
                if abs(k)>5 and lane<0:continue
                phase=rng.uniform(-.28,.28)
                speed=rng.uniform(2.796,4.312) if lane<0 else rng.uniform(3.423,4.763)
                distance=rng.uniform(71.,103.) if abs(k)<3 else rng.uniform(109.,146.)
                for j in range(-8,6):
                    at=start+(j+phase)*distance+rng.uniform(-.08,.08)*distance
                    name,size=rng.choice(vehicles)
                    off=lane*1.97+rng.uniform(-.163,.163)
                    def road(t):
                        d=at+direction*(t-1060.)*speed
                        x,y=site_xy(axis,k,d,off)
                        return V((x,y,level(x,y)+.103))
                    if road(1012).length>1337 and road(1116).length>1337:continue
                    car=travel(group_name,name,road(1012),road(1116),1012,1117,size)
                    anim(car,'location',[(f,road(f)) for f in range(1012,1118,3)])
                    g=Geo()
                    for side in (-1,1):
                        g.sphere((side*.622,-size*.477,.639),(.164,.103,.088),lamps[count%2],7,4)
                        g.sphere((side*.625,size*.491,.746),(.137,.072,.086),lamps[2+int(count%7==1)],6,3)
                    lampbox=g.make('Cua de trànsit',group_name,1078,1117,parent=car)
                    lampbox.scale=(1./car.scale.x,)*3
                    if abs(k)<6 and count%3!=1:
                        l=obj('Feix curt',bulbs[count%3],group_name)
                        l.parent=car;l.location=(0.,(-size*.5-.07)/car.scale.x,.685/car.scale.x)
                        l.rotation_euler=V((.0,-4.,-.938)).to_track_quat('-Z','Y').to_euler()
                    count+=1
    note('New traffic',count)
fixings()
daylight()
trajectory()
activity()
sc.cycles.adaptive_threshold=.021
# Print the physical lighting curve at the actual lift times for checks.
for f in [1014,1029,1054,1057,1063,1077,1085,1091,1106,1115]:
    sc.frame_set(f)
    q=sc.objects['Sun / one moving azimuth']
    note('Light',f,round(q.data.energy,3),round(q.rotation_quaternion.magnitude,3),round(sc.world.node_tree.nodes['Value'].outputs[0].default_value,3))
save('SerenaM',1081)


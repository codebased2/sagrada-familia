"""A longer lens tail. Keep the sprays in motion as the city becomes morning."""
import sys,os,json
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('13d_Estany')
from stage import *
import bengala as b
timing=json.loads((BASE/'farm/EF13.json').read_text())
sc.frame_set(1309)
sc.frame_end=1325
D.batch_remove([o for o in list(sc.objects) if o.type=='VOLUME' or o.name.startswith('Foc • reflexos i filaments')])
for v in list(D.volumes):
    if not v.users:D.volumes.remove(v)
# Hold the date and the architecture, including the steady street bulbs, on
# the night shot. The Glory façade is a separate film exposure.
for act in list(D.actions):
    for layer in act.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for c in bag.fcurves:
                    pts=c.keyframe_points
                    if len(pts) and pts[-1].co.x>1309. and pts[0].co.x<=1309:
                        v=c.evaluate(1309.)
                        for k in reversed(list(pts)):
                            if k.co.x>1309.00061:pts.remove(k,fast=True)
                        c.update()
                        pts.insert(1309.,v,options={'FAST'}).interpolation='LINEAR'
                        c.update()
for o in sc.objects:
    if o.type!='LIGHT' or not o.name.startswith(('Punt de llum','Traca • llum','Reflexos de la festa')):continue
    direct=o.name.startswith('Punt de llum')
    power=o.data.energy
    loc=o.location.copy()
    vals=[];light=[]
    if direct:
        key=int(o.name.split('• ')[1].split('.')[0])
        s=next(x for x in b.sparks() if x['key']==key)
    for j,(t,_) in timing.items():
        k=t-1309.;transfer=ease(k/3.256)
        level0=power*exp(-.279*k)
        if direct:
            q=V(b.path(s,t))
            vals.append((t,loc.lerp(q,transfer)))
            level1=62613.*b.hot(s,t)**1.14+sum(70236.*exp(-a*1.11) for _,a,_,_ in b.glowcloud(s,t))
            level0=blend(level0,level1,transfer)
        light.append((t,level0))
    if vals:anim(o,'location',[(1309.,loc)]+vals)
    anim(o.data,'energy',[(1309.,power)]+light)
# Continue the last travel velocity, with a gentle rolloff in the speed.
for ob,p in [(sc.camera,'location'),(sc.camera,'rotation_quaternion'),(sc.camera.data,'lens')]:
    for c in channels(ob):
        if c.data_path!=p:continue
        v=c.evaluate(1309.)
        d=v-c.evaluate(1308.)
        for t in range(1310,1326):
            k=t-1309.
            c.keyframe_points.insert(t,v+6.942*d*(1.-exp(-k/7.4))).interpolation='LINEAR'
        c.update()
water=next(o for o in sc.objects if o.name.startswith('Làmina • garbí'))
for k,w in enumerate([1.437,1.01,.796,1.247,2.641,.634,3.581]):
    omega=sqrt(9.81*T/w*np.tanh(T/w*.69))
    for j,fn in enumerate((cos,sin)):
        sk=water.data.shape_keys.key_blocks['Onatge %d / %d'%(k+1,j+1)]
        anim(sk,'value',[(t,fn(omega*(t-1278.)/24.+k*2.61)) for t in range(1310,1326)])
def expose(o,j):
    t=timing[str(j)][0]
    a=.5*(t+timing[str(j-1)][0]) if j>1 else 1309.
    bb=.5*(t+timing[str(j+1)][0]) if j<len(timing) else t+1.
    o.animation_data_clear()
    for path in ['hide_render','hide_viewport']:anim(o,path,[(1308.,True),(a,False),(bb,True)],'CONSTANT')
for item,(t,_) in timing.items():
    j=int(item)
    v=D.volumes.new('Fumerola • %03d'%j)
    v.filepath='//../geometry/llum5/guia_%04d.vdb'%j
    assert Path(bpy.path.abspath(v.filepath)).is_file()
    v.materials.append(b.vapor())
    if hasattr(v,'render'):v.render.step_size=.317
    ob=obj('Fum de festa %04d'%j,v,b.PART)
    expose(ob,j);ob.display_type='WIRE'
    b.jets(t)
    for o in list(sc.objects):
        if o.name.startswith('Foc • reflexos i filaments'):
            o.name='Darrera festa • %03d'%j
            expose(o,j)
    note('Filament exposure',j,t)
save('CaliuQ',1312)


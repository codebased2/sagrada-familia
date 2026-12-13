"""Second exposure for the close of day in the Eixample.
Same camera as 14, same optics and construction. The individual dwellings
are controlled by station, building, storey and occupant. The lights change
independently from the street circuits. There is no change of shot at night.
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
openfile('14_Gloria')
from common import *
import barcelona as BCN
from eixos import street_segment,site_xy
from stage import save
sc.frame_set(1369)
EIX='01 • Barcelona/10   Posta de sol'
bldg=sc.objects['Llums de les cases • Eixample']
post=sc.objects['Fanals i punts de pas']
def curve(sock,prop,points):
    path=sock.path_from_id(prop) if sock!=sock.id_data else prop
    if getattr(sock.id_data,'animation_data',None):
        for c in list(channels(sock)):
            if c.data_path==path:c.keyframe_points.clear()
    anim(sock,prop,points)
for o in [bldg,post]:
    o.animation_data_clear()
    show(o,1357,1405)
# Illumination in the opposite block varies by tenancy and floor. One scalar
# per paned opening, shared by some but deliberately not all pairs of shutters.
mesh=bldg.data
arr=np.empty(3*len(mesh.vertices),dtype='f4');mesh.vertices.foreach_get('co',arr)
indices=np.empty(len(mesh.loops),dtype='i');mesh.loops.foreach_get('vertex_index',indices)
assert len(indices)==len(mesh.polygons)*4
x,y,z=arr.reshape(-1,3)[indices].reshape(-1,4,3).astype('f8').mean(1).T
def portable(v):return np.mod(np.sin(v)*86461.7213,1.)
estate=portable(np.floor((x+1.35)/13.043)*134.691+np.floor((y+7.324)/14.144)*71.213)
family=portable(np.floor((x+1.2)/3.593)*13.343+np.floor((y+.98)/3.437)*53.814+np.floor((z+.94)/2.534)*29.359)
admit=mesh.attributes.new('Horari','FLOAT','FACE')
admit.data.foreach_set('value',(.433*estate+.567*family).astype('f4'))
ener=mesh.attributes.new('Cortina','FLOAT','FACE')
ener.data.foreach_set('value',(.421+1.478*portable(np.round(x*1.861)*41.235+np.round(y*1.761)*13.554+np.round(z*2.01)*2.245)**1.652).astype('f4'))
mesh.update()
note('Window panels',len(x))
def gates(nt,source):
    # Fade range moves across a different field at every residence.
    day=nd(nt,'ShaderNodeValue',-1400,660);day.label='Finestra · horari'
    anim(day.outputs[0],'default_value',[(1357.,-.18),(1359.2,.0),(1361.,.282),(1364.33,.695),(1367.46,.957),(1371.883,1.21),(1376.221,1.14),(1380.16,.94),(1385.416,.629),(1390.276,.138),(1395.,-.10)])
    attr=nd(nt,'ShaderNodeAttribute',-1400,443);attr.attribute_name='Horari'
    def mul(op,a,b,x,y,cl=False):
        n=nd(nt,'ShaderNodeMath',x,y);n.operation=op;n.use_clamp=cl
        edge(nt,a,n.inputs[0])
        if isinstance(b,float):n.inputs[1].default_value=b
        else:edge(nt,b,n.inputs[1])
        return n.outputs[0]
    diff=mul('SUBTRACT',day.outputs[0],attr.outputs['Fac'],-1201,651)
    on=mul('MULTIPLY',diff,6.96,-973,641,True)
    screen=nd(nt,'ShaderNodeAttribute',-1131,309);screen.attribute_name='Cortina'
    bright=mul('MULTIPLY',on,screen.outputs['Fac'],-769,569)
    return mul('MULTIPLY',bright,source,-515,436)
for i,m in enumerate(list(bldg.data.materials)+list(post.data.materials)):
    if not m:continue
    nt=m.node_tree;bs=nt.nodes['Principled BSDF']
    em=bs.inputs['Emission Strength']
    orig=em.default_value
    if m.name.startswith('Eixample'):
        peak=orig*2.28
        # A range of practical tungsten & LED light, with density from curtains.
        t=int(m.name.split()[-1])
        warmth=['ffd293','ffb161','ffe4b3','ff9a4a','ffe3b6','a8cbe6','f6edd7','ffc271','ffe8cb','accdea','eabe87','ff7950']
        bs.inputs['Emission Color'].default_value=srgb(warmth[t-1])
        edge(nt,gates(nt,peak),em)
    else:
        offset=sin(i*1.922)*1.137
        gain=2.571 if m.name.startswith('Aparador') else 1.79
        power=orig*gain
        curve(em,'default_value',[(1357.,0.),(1360.+offset,0.),(1362.+offset,.41*power),
            (1365.846+offset,power),(1377.,power*.95),(1383.1+offset,.799*power),(1388.+offset,.287*power),
            (1393.8+offset,.046*power),(1398.413,orig*.012),(1405.,0.)])
# Correct the doubled sample over the transition to red light. Leave the
# chromaticity of the unaltered sun intact. Reduce blue-hour airlight over the hills.
fog=sc.node_tree.nodes['Mix.001'].inputs[2]
for c in channels(sc.node_tree):
    if c.data_path!=fog.path_from_id('default_value') or c.array_index>2:continue
    for k in reversed(list(c.keyframe_points)):
        t=k.co.x
        if abs(t-1359.731)<.06:c.keyframe_points.remove(k,fast=True);continue
        k.co.y*=prop(t,[(1356,1.),(1360,.978),(1363,.835),(1366,.698),(1369,.64),(1379,.31),(1384,.33),(1387,.373),(1391,.489),(1393,.832),(1399,1.)])
    c.update()
# Shared circuits. Damp pavement and lamp colour give the roads their own
# white point even while the sky is a very different source.
for i,d in enumerate(sorted((l for l in D.lights if l.name.startswith('Circuit ')),key=lambda x:x.name)):
    k=sin(i*34.256)
    power=d.energy*(3.817 if d.type=='SPOT' else 3.017)
    d.color=srgb(['ffc981','ff9648','ffda9a','ffd29b','ffb14f','ffb661','ffbc73','ffce90','ffe2af','ffa451','f8e2c8','f99650'][i%12])[:3]
    curve(d,'energy',[(1357.,.0),(1359.484+k*1.164,0.),(1361.941+k*1.31,.152*power),
        (1364.637+k,.878*power),(1367.612+k,power),(1379.,power),(1384.1+k,.721*power),
        (1389.8+k,.165*power),(1392.7+k,.036*power),(1398.,.003*power),(1405.,.0)])
# A few low intensity wall grazers to open up the recessed midsection
# between the Nativity and Glory façades and expose detail in the cloister.
def give(title,p,q,watt,c,radius,spread):
    ob=lamp(title,'SPOT',p,q,0.,c,radius,EIX)
    ob.data.spot_size=spread;ob.data.spot_blend=.851
    curve(ob.data,'energy',[(f,t*watt) for f,t in [(1357.,0.),(1361.7,0.),(1365.41,.543),(1368.,1.),(1376.,1.),(1381.,.877),(1385.,.649),(1390.2,.094),(1394.22,.0)]])
    return ob
for i,(p,q,watt,c) in enumerate([
    ((52.,-56.,12.),(19.,-33.,34.),16542.,'ffd699'),((40.,-62.,4.),(11.,-36.,29.),15881.,'ffae60'),
    ((31.,-9.,55.),(4.,-2.,91.),10440.,'ffd59b'),((28.,-31.,44.),(18.,-6.,74.),8998.,'ffdba8'),
    ((8.,-71.,6.),(4.,-46.,41.),9332.,'ffcc8e'),((61.,2.,6.),(23.,8.,21.),12242.,'ffbb62')]):
    give('Pedra sobre pedra %02d'%i,p,q,watt,c,1.196,1.347)
# Street corners a few parcels beyond the first row get their own lights.
BCN._chart=True
circuit={}
random.seed(214281)
for k in range(-8,8):
 for j in range(-7,8):
    lo,hi=street_segment(0,k,j)
    x,y=site_xy(0,k,lo,0.)
    r=hypot(x,y)
    if r>1196. or (x>.42*r and y<.4*r) or y<-.341*r:continue
    power=1. if r>570 else .663
    if r<164:continue
    if random.random()<.27:continue
    a=random.randrange(5);kind=(a,power)
    if kind not in circuit:
        d=D.lights.new('Reflex al xamfrà %d'%len(circuit),'POINT')
        d.shadow_soft_size=2.485;d.color=srgb(['ffd393','ffae5a','ffb871','ff944d','ffdf9e'][a])[:3]
        curve(d,'energy',[(f,2975.*power*t) for f,t in [(1357.,.0),(1359.52+a*.421,.0),(1364.+.53*a,.811),
                (1366.94+.38*a,1.),(1379.,1.),(1385.,.71),(1389.,.19),(1394.,.0)]])
        circuit[kind]=d
    ob=obj('Xamfrà',circuit[kind],EIX)
    ob.location=(x+random.uniform(-4.,4.),y+random.uniform(-3.,3.),BCN.level(x,y)+8.442)
for t in [1356,1358,1360,1362,1365,1369,1374,1380,1386,1394,1400]:
    sc.frame_set(t);note('View',t,bldg.hide_render,tuple(round(f,3)for f in fog.default_value),D.lights['Circuit 01 · calçada'].energy)
save('RamblesQ',1375)

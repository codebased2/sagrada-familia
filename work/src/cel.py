"""Xaloc. Preserve the direction and most of the energy of daylight.
Advect the angular HDR field by horizontal wind divided by cloud height.
Pin the image at ground level. Reconcile the onset of mist on actual
architecture with the same colour of air on the sky side of the horizon.
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
if __name__=='__main__':openfile(common.option('from','FuturE'))
from stage import *
# frame, spectrum scale, colour at infinite path length
RAY=[
 (1369,(.034,.044,.081),(.029,.043,.085)),
 (1379,(.093,.088,.151),(.147,.138,.218)),
 (1384,(.165,.144,.227),(.277,.237,.314)),
 (1387,(.251,.198,.259),(.384,.292,.352)),
 (1391,(.358,.294,.332),(.516,.396,.399)),
 (1393,(.431,.326,.361),(.588,.438,.414)),
 (1399,(.533,.453,.489),(.671,.534,.505)),
 (1405,(.528,.497,.598),(.695,.596,.586)),
 (1421,(.518,.561,.717),(.683,.639,.658)),
 (1440,(.499,.571,.749),(.659,.655,.693))]
def moving():
    nt=sc.world.node_tree
    end=next(n for n in nt.nodes if n.type=='OUTPUT_WORLD')
    old=end.inputs['Surface'].links[0].from_socket
    end.location=(4235,372)
    def add(k,x,y):
        return nd(nt,'ShaderNode'+k,x,y)
    def vect(operation,src,x,y,val=None):
        ob=add('VectorMath',x,y);ob.operation=operation
        edge(nt,src,ob.inputs[0])
        if val is not None:ob.inputs[1].default_value=val
        return ob
    def pin(sock,i):anim(sock,'default_value',[(v[0],v[i]+(1.,)) for v in RAY])
    name=option('sky','evening_road_01')+'_puresky_4k'
    az=float(option('az','-63'))
    folder=BASE/'surf/nuvols'
    med,peak,sun,alt=json.loads((folder/'data.json').read_text())[name]
    d=add('TexCoord',1273,-626).outputs['Generated']
    z=add('SeparateXYZ',1491,-701);edge(nt,d,z.inputs[0])
    xyz=add('CombineXYZ',1674,-714)
    for i in range(3):edge(nt,z.outputs[2],xyz.inputs[i])
    wind=vect('MULTIPLY',xyz.outputs[0],1847,-689);wind.label='Vent / altura'
    anim(wind.inputs[1],'default_value',[(1369,(-.45,.14,.56)),(1440,(.22,-.11,.56))])
    shift=vect('ADD',d,2023,-438)
    edge(nt,wind.outputs[0],shift.inputs[1])
    north=add('Mapping',2207,-402);north.inputs['Rotation'].default_value[2]=radians(sun-az)
    edge(nt,shift.outputs[0],north.inputs[0])
    src=add('TexEnvironment',2416,-478)
    src.image=D.images.load(str(folder/(name+'.hdr')),check_existing=True)
    src.interpolation='Linear'
    edge(nt,north.outputs[0],src.inputs[0])
    hdr=scale(nt,src.outputs[0],1./med,2717,-470)
    cap=vect('MINIMUM',hdr,2906,-451,(6.,)*3)
    chrom=add('MixRGB',3088,-461);chrom.inputs[0].default_value=.144
    chrom.inputs[2].default_value=(1.,1.,1.,1.)
    edge(nt,cap.outputs[0],chrom.inputs[1])
    grade=add('MixRGB',3274,-466);grade.blend_type='MULTIPLY'
    grade.inputs[0].default_value=1.;edge(nt,chrom.outputs[0],grade.inputs[1])
    pin(grade.inputs[2],1)
    fade=add('MapRange',2779,-875);fade.clamp=True;fade.interpolation_type='SMOOTHSTEP'
    edge(nt,z.outputs[2],fade.inputs[0])
    fade.inputs[1].default_value=.0032;fade.inputs[2].default_value=.084
    sky=add('MixRGB',3468,-329)
    edge(nt,fade.outputs[0],sky.inputs[0]);pin(sky.inputs[1],2)
    edge(nt,grade.outputs[0],sky.inputs[2])
    comp=next(n for n in sc.node_tree.nodes if n.type=='MIX_RGB' and n.blend_type=='ADD' and not n.inputs[2].is_linked)
    pin(comp.inputs[2],2)
    pin(next(n for n in nt.nodes if n.label=='Aerosols at the horizon').inputs['Color'],2)
    bg=add('Background',3657,-260);edge(nt,sky.outputs[0],bg.inputs[0])
    paths=add('LightPath',2378,113)
    choose=add('Math',2652,102);choose.operation='MAXIMUM'
    for i,key in enumerate(['Is Camera Ray','Is Glossy Ray']):edge(nt,paths.outputs[key],choose.inputs[i])
    bias=add('Math',2916,128);bias.operation='MULTIPLY_ADD'
    edge(nt,choose.outputs[0],bias.inputs[0]);bias.inputs[1].default_value=.779;bias.inputs[2].default_value=.183
    switch=add('Math',3260,219);switch.operation='MULTIPLY'
    edge(nt,bias.outputs[0],switch.inputs[0])
    anim(switch.inputs[1],'default_value',[(1368,0.),(1369,1.)])
    blend=add('MixShader',3944,302);edge(nt,switch.outputs[0],blend.inputs[0])
    edge(nt,old,blend.inputs[1]);edge(nt,bg.outputs[0],blend.inputs[2])
    edge(nt,blend.outputs[0],end.inputs[0])
    note('Xaloc',name,az,sun,med)
if __name__=='__main__':
    moving()
    finish(option('take','FuturF'),'1369,1388,1399,1416,1440',1440)


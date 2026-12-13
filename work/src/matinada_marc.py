"""Early lift over the city. Cobalt on marble, 30 November 2022.
The November star and this delivery are a year apart. Carry the same colour
through the cut and then let direct sunlight overtake the work lights.
"""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile
openfile('11b_Marc')
from common import *
from stage import save
import llums
# Keep the lens and surface placements from the reviewed survey.
tracks=[
    (1115.5,1.,.007,.036,-158.4,.8,'f47755',.294),
    (1116.,.998,.012,.037,-158.3,.944,'f47755',.292),
    (1118.,.929,.031,.047,-158.01,1.34,'ff8457',.285),
    (1120.,.723,.327,.069,-157.83,2.49,'ff975b',.241),
    (1122.,.491,1.380,.101,-157.54,4.81,'ffac6b',.091),
    (1124.,.279,2.941,.123,-157.14,7.652,'ffb97b',-.052),
    (1126.,.092,4.029,.152,-156.87,11.67,'ffcb91',-.115),
    (1128.,.023,5.046,.167,-156.88,15.714,'ffd99e',-.201),
    (1130.,0.,5.873,.178,-157.43,19.715,'ffe1b0',-.289),
    (1135.,0.,6.376,.167,-158.811,23.296,'ffe5c2',-.334),
    (1144.5,0.,6.447,.157,-159.841,23.818,'ffe1b8',-.321)]
llums.DUSK=[(f,a) for f,a,*_ in tracks]
llums.lit_era=lambda first,last:[(1114,1131)]
llums.homes(1116,1144,2060.)
llums.blue_hour(sc)
def settrack(ob,prop,pairs):
    owner=ob.id_data
    path=ob.path_from_id(prop) if ob!=owner else prop
    if owner.animation_data and owner.animation_data.action:
        for curve in list(channels(ob)):
            if curve.data_path==path:curve.keyframe_points.clear()
    anim(ob,prop,pairs)
sun=sc.objects['Sun / one moving azimuth']
def path(az,alt):
    return Quaternion((0,0,1),radians(az))@Quaternion((0,1,0),radians(90-alt))
settrack(sun,'rotation_quaternion',[(f,path(az,alt))for f,_,_,_,az,alt,*_ in tracks])
settrack(sun.data,'color',[(f,srgb(hex)[:3])for f,_,_,_,_,_,hex,_ in tracks])
settrack(sun.data,'angle',[(f,radians(.621+1.417*a)) for f,a,*_ in tracks])
settrack(sun.data,'energy',[(f,value) for f,_,value,*_ in tracks])
settrack(sc.view_settings,'exposure',[(row[0],row[-1])for row in tracks])
world=sc.world.node_tree
settrack(world.nodes['Value'].outputs[0],'default_value',[(f,value)for f,_,_,value,*_ in tracks])
# Keep the star burning a little past first light. The body of the lion
# is washed by the soft flood from an adjoining jib on the station side.
for m in D.materials:
    if m.name.startswith('Estel • vidre'):
        s=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        settrack(s,'default_value',[(f,(.658+int(m.name[-1])*.054)*a)for f,a,*_ in tracks])
for o in list(sc.objects):
    if o.type=='LIGHT' and o.name.startswith('Corona • reflex'):
        settrack(o.data,'energy',[(f,42.2*a) for f,a,*_ in tracks])
sc.frame_set(1116)
leo=sc.objects['Marc • Maniobra del lleó']
center=leo.matrix_world @ (sum((V(p)for p in leo.bound_box),V())/8)
view=sc.camera.matrix_world.translation
d=V((view.x-center.x,view.y-center.y,0.)).normalized()
left=V((-d.y,d.x,0))
note('Aim',center,view)
for i,(dx,dy,dz,power,col,radius) in enumerate([(6.,-6.2,6.33,728.,'ffd8a5',3.741),(-5.86,4.86,4.91,1035.,'8dbeff',3.118)]):
    o=lamp('Primera maniobra '+str(i+1),'AREA',center+dx*d+dy*left+V((0,0,dz)),center,power,col,radius)
    anim(o.data,'energy',[(f,power*a**.797)for f,a,*_ in tracks])
for k in [1116,1119,1123,1127,1133,1144]:
    sc.frame_set(k)
    note('Testing',k,round(sun.data.energy,3),round(sc.view_settings.exposure,3),len(sc.objects))
save('AlbaMarc',1123)


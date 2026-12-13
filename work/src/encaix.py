"""Lens and light studies for the final image. These are discontinuous
set-ups. The actual motion curve is composed separately in futur.py.
"""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile,clear_cameras
openfile(common.option('from','FuturD'))
from stage import *
clear_cameras(1369,1440)
experiments=[
# x,y,z, aim z above setting out, 36mm gate lens, sun azimuth, altitude
 (317.,-198.,129.,77.21,30.674,-62.,12.5),
 (288.,-257.,129.,75.17,31.37,-61.,14.2),
 (251.,-281.,93.,80.69,30.226,-23.,11.1),
 (193.,-316.,153.,79.84,31.27,-21.,15.14),
 (174.,-248.,93.,85.83,26.67,-11.,10.81),
 (252.,-369.,222.,77.9,38.418,-18.,11.41),
 (374.,-33.,132.,74.33,31.277,-42.,16.92),
 (343.,118.,115.,74.12,30.04,-38.,14.18),
 (338.,202.,108.,77.491,33.14,-32.,13.29),
 (304.,277.,193.,73.21,34.113,-14.,14.),
 (224.,319.,132.,79.64,32.61,-7.42,15.),
 (164.,417.,126.,78.311,37.113,-8.,11.),
 (-242.,340.,123.,80.161,34.741,-179.,16.11),
 (-302.,212.,128.,73.274,30.238,-168.,10.6),
 (-364.,113.,179.,75.171,31.642,-155.,13.94),
 (-371.,-141.,131.,76.218,31.761,-127.,16.17),
 (-297.,-231.,86.,79.713,30.913,-124.,13.132),
 (-217.,-267.,135.,77.036,28.11,-162.,14.653),
 (-167.,-381.,138.,77.214,33.952,-156.,11.23),
 (16.,-289.,93.,84.91,23.587,-67.,17.),
 (281.,-173.,197.,74.381,28.891,-40.17,11.73),
 (257.,-268.,242.,76.365,34.083,-17.367,10.71),
 (279.,-361.,173.,85.371,42.316,-14.5,16.),
 (254.,-284.,108.,76.361,28.914,-71.,9.47)]
f0=1417
source=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN')
source.animation_data_clear();source.data.animation_data_clear();source.data.angle=radians(.697)
source.data.energy=5.656;source.data.color=srgb('ffbe7e')[:3]
nt=sc.world.node_tree
rot=next(n for n in nt.nodes if n.type=='MAPPING')
props=json.loads((BASE/'surf/light.json').read_text())
qs=[];rs=[]
for f,(x,y,z,h,lens,a,b) in enumerate(experiments,f0):
    q=Quaternion((0,0,1),radians(a))@Quaternion((0,1,0),radians(90.-b))
    qs.append((f,q));rs.append((f,radians(props[SKIES[0]][2]-a)))
    camera('F • %04d'%f,f,f,lambda t:((x,y,z),(.0,-11.7,h),lens),stop=7.616)
anim(source,'rotation_quaternion',qs,'CONSTANT')
anim(rot.inputs['Rotation'],'default_value',rs,'CONSTANT',index=2)
sc.render.use_motion_blur=False
sc.frame_start=f0;sc.frame_end=f0+len(experiments)-1
finish(option('take','EnquadramentA'),'1418,1424,1430,1433',1418)


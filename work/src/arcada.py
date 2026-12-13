"""131-exposure uninterrupted flight over Mallorca. One shared pupil,
one sun dipping through dusk and one sky flowing over the last tower."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import common
from rodar import openfile,clear_cameras
openfile(common.option('from','FuturE'))
from stage import *
from machina import frenet
import cel
climb=[
(1310,-89.16,-146.611,71.236,-2.494,-41.043,42.78,23.026),
(1317,-70.473,-136.781,59.641,-2.41,-48.187,34.296,22.6),
(1325,-46.237,-129.712,51.977,-1.629,-53.213,32.671,21.893),
(1332,-20.488,-127.794,48.713,-.721,-54.917,35.629,21.393),
(1338,2.821,-131.265,51.844,.0,-54.612,44.149,21.421),
(1345,31.721,-141.919,62.477,.221,-48.558,61.198,22.629),
(1351,57.341,-162.622,72.373,.417,-40.347,75.52,23.863),
(1357,83.72,-193.146,81.205,.226,-30.81,87.771,25.439),
(1363,109.552,-227.671,88.401,.0,-19.241,94.124,26.926),
(1369,127.612,-246.773,91.674,.0,-16.714,95.221,27.931),
(1379,155.684,-254.839,95.436,.0,-16.129,93.129,28.671),
(1392,196.138,-262.638,102.789,.0,-14.938,87.721,29.143),
(1404,233.929,-265.334,111.721,.0,-13.386,81.011,30.157),
(1416,264.281,-262.774,120.737,.0,-12.462,77.495,30.716),
(1428,283.322,-258.313,126.859,.0,-11.828,75.982,30.962),
(1435,287.255,-257.223,128.647,.0,-11.727,75.742,31.054),
(1440,288.061,-256.984,128.986,.0,-11.703,75.681,31.062)]
# Preserve the sky-light rig in the hot part of the day. At dusk fade the
# bounce sources independently of direct sunlight. Keep a definite blue hour.
lampkeys=[
 (1309,-29.441,3.86,2.376,'ff9e52',.122,.22),
 (1316,-54.828,15.361,5.327,'ffbe76',.236,-.146),
 (1324,-80.517,26.323,5.936,'ffdfad',.274,-.167),
 (1330,-99.431,32.216,5.936,'ffebc9',.271,-.236),
 (1337,-118.988,32.119,6.236,'ffdfb3',.262,-.214),
 (1344,-135.311,24.971,5.822,'ffd495',.249,-.203),
 (1351,-149.327,15.528,5.356,'ffb979',.225,-.152),
 (1356,-159.169,10.36,4.824,'ffad68',.173,-.094),
 (1360,-165.293,5.629,3.776,'ff9849',.157,.024),
 (1363,-169.271,2.52,1.116,'ff8245',.132,.243),
 (1366,-171.141,.364,.064,'ff764b',.068,.553),
 (1368,-172.356,-.641,.017,'fb7846',.049,.658)]
atmo=[
 (1309,(.209,.175,.221),(.464,.333,.366)),
 (1316,(.373,.442,.564),(.678,.588,.534)),
 (1324,(.458,.491,.714),(.617,.652,.713)),
 (1330,(.507,.593,.756),(.601,.636,.711)),
 (1337,(.379,.466,.719),(.521,.599,.709)),
 (1344,(.312,.436,.678),(.532,.603,.693)),
 (1351,(.306,.377,.596),(.627,.589,.623)),
 (1356,(.301,.31,.477),(.707,.552,.492)),
 (1360,(.293,.235,.328),(.637,.388,.317)),
 (1363,(.238,.166,.254),(.442,.264,.309)),
 (1366,(.11,.083,.168),(.124,.104,.172)),
 (1368,(.042,.047,.084),(.046,.055,.097))]
def exposure():
    s=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN' and o.name.startswith('Sun / one'))
    # Use the same quaternion hemisphere on either side of the sun's return.
    sc.frame_set(1369)
    q0=s.rotation_quaternion.copy()
    for f,a,b,e,c,h,ex in reversed(lampkeys):
        q=Quaternion((0,0,1),radians(a))@Quaternion((0,1,0),radians(90-b))
        if q.dot(q0)<0:q.negate()
        anim(s,'rotation_quaternion',[(f,q)])
        q0=q
    anim(s.data,'energy',[(k[0],k[3]) for k in lampkeys])
    anim(s.data,'color',[(k[0],srgb(k[4])[:3]) for k in lampkeys])
    tree=sc.world.node_tree
    gain=next(n for n in tree.nodes if n.type=='VALUE')
    anim(gain.outputs[0],'default_value',[(k[0],k[5]) for k in lampkeys])
    anim(sc.view_settings,'exposure',[(k[0],k[6]) for k in lampkeys]+[(1334,-.227),(1341,-.203)])
    # Growing illuminated area at dusk across towers and individual households.
    moved=0
    for d in list(D.lights)+[m.node_tree for m in D.materials if m.use_nodes]+[sc.node_tree]:
        if not d or not d.animation_data or not d.animation_data.action:continue
        for c in channels(d):
            pts=c.keyframe_points
            right=next((k for k in pts if abs(k.co.x-1369)<.01),None)
            left=next((k for k in pts if abs(k.co.x-1368)<.01),None)
            if not left or not right or abs(left.co.y-right.co.y)<.00001:continue
            left.co.x=1359.731 if d==sc.node_tree else 1359.46+.918*sin(.913*moved)
            c.update();moved+=1
    note('Lighting ignition',moved)
def cloud():
    cel.RAY[:]=atmo+[(f,(r*.941,g*.91,b*1.004),a) for f,(r,g,b),a in cel.RAY]
    cel.moving()
    nt=sc.world.node_tree
    ctrl=next(n for n in nt.nodes if n.type=='MATH' and abs(n.location.x-3260)<3.)
    anim(ctrl.inputs[1],'default_value',[(1309,1.),(1368,1.)])
    anim(next(n for n in nt.nodes if n.label=='Vent / altura').inputs[1],'default_value',[(1309,(-1.596,.711,.56)),(1345,(-.771,.257,.56))])
    # Highlight separation in the stratocumulus. Higher aerosol column on sunset.
    mix=next(n for n in nt.nodes if n.type=='MIX_RGB' and abs(n.location.x-3274)<2.)
    gamma=nd(nt,'ShaderNodeGamma',3170,-758);gamma.inputs[1].default_value=1.36
    edge(nt,mix.inputs[1].links[0].from_socket,gamma.inputs[0]);edge(nt,gamma.outputs[0],mix.inputs[1])
    flare=nd(nt,'ShaderNodeHueSaturation',3351,-814)
    flare.inputs['Saturation'].default_value=1.051
    edge(nt,mix.outputs[0],flare.inputs['Color'])
    sky=next(n for n in nt.nodes if n.type=='MIX_RGB' and abs(n.location.x-3468)<2.)
    edge(nt,flare.outputs[0],sky.inputs[2])
    key=next(n for n in nt.nodes if n.type=='MAP_RANGE' and abs(n.location.x-2779)<3.)
    key.inputs[2].default_value=.071
    anim(sc.render,'motion_blur_shutter',[(1310,.171),(1346,.205),(1368,.235),(1369,.237)])
    clear_cameras(1296,1440)
    sc.camera=camera('14 • Mallorca, una sola mirada',1310,1440,lambda t:frenet(climb,t),stop=7.3)
def strike():
    # The last lift is done. The head and the cable remain until the jib has
    # swung to the Passion side. Remove two mast units per exposure, then
    # take off the boom when it clears the roof.
    import elevador as e
    e.FAR=1379
    e.ERECT=1369
    prev=e.level_h
    heights=[(1372,117.894),(1373,106.494),(1374,95.094),(1375,83.694),(1376,72.294),(1377,66.594),(1378,60.894),(1379,55.194)]
    e.level_h=lambda f:prev(f) if f<1372 else prop(f,heights)
    path=[(1368,-12.835,-53.131,139.183,6.688),(1369,-19.748,-52.453,141.839,6.931),
       (1370,-24.42,-43.147,150.433,7.233),(1371,-28.631,-32.238,155.29,7.41),
       (1372,-32.614,-26.457,151.147,7.691),(1373,-34.241,-23.422,138.94,7.781),
       (1374,-33.441,-25.411,125.719,7.723),(1375,-32.417,-24.327,115.321,7.863),
       (1376,-38.717,-25.265,99.37,7.725),(1377,-46.151,-25.291,86.381,7.711),
       (1378,-51.109,-26.317,69.981,7.825),(1379,-53.313,-26.213,57.093,7.822)]
    prior=set(sc.objects)
    e.machine(path,1369,1378)
    fresh=set(sc.objects)-prior
    for o in fresh:
        if o.type!='MESH':continue
        for ch in ('hide_render','hide_viewport'):
            anim(o,ch,[(1368,True),(1369,False)],'CONSTANT')
    note('Bowed out',len(fresh))
exposure();cloud();strike()
finish(option('take','FuturG'),'1310,1334,1341,1356,1368,1369,1391,1440',1399)


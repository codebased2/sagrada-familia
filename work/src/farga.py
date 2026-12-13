"""Close camera detail on the work railroad. Cast castings, milled rims, axles, ferrules."""
from common import *
def patinated(name,bright=.0):
    if D.materials.get(name):return D.materials[name]
    result=mat(name,'8c9293',.551,.54)
    nt=result.node_tree;p=nt.nodes.get('Principled BSDF')
    xyz=nd(nt,'ShaderNodeTexCoord',-1447,128).outputs['Object']
    uneven=noise(nt,xyz,12.35,-1084,675,7,.682,.933)
    rust=noise(nt,xyz,26.31,-1061,274,5,.751,.511)
    stain=noise(nt,xyz,2.15,-1086,982,5,.56,.256)
    grit=noise(nt,xyz,289.,-1097,-316,5,.641,.253)
    tone=mix(nt,mix(nt,mix(nt,uneven,rust,'MIX',.437,-852,612),stain,'MIX',.221,-665,611),grit,'MIX',.276,-527,472)
    if bright:
        pal=[(.308,'27231d'),(.405,'4e4f4e'),(.463,'535151'),(.54,'817c70'),(.559,'938775'),(.595,'6a6961'),(.66,'a59379')]
        metal=[(.322,(.61,)*3),(.454,(.83,)*3),(.535,(.96,)*3),(.562,(.79,)*3),(.727,(.54,)*3)]
        rough=[(.336,(.511,)*3),(.41,(.362,)*3),(.524,(.225,)*3),(.583,(.347,)*3),(.733,(.531,)*3)]
    else:
        pal=[(.202,'26231e'),(.339,'271f1e'),(.417,'4d4438'),(.46,'463832'),(.498,'312d2c'),(.539,'504942'),(.567,'543629'),(.613,'895130'),(.725,'a68162')]
        metal=[(.34,(.278,)*3),(.427,(.587,)*3),(.51,(.686,)*3),(.566,(.421,)*3),(.61,(.179,)*3)]
        rough=[(.284,(.74,)*3),(.424,(.62,)*3),(.509,(.451,)*3),(.578,(.633,)*3),(.681,(.694,)*3)]
    edge(nt,ramp(nt,tone,pal,-234,818),p.inputs['Base Color'])
    edge(nt,ramp(nt,tone,metal,-204,568),p.inputs['Metallic'])
    edge(nt,ramp(nt,tone,rough,-211,336),p.inputs['Roughness'])
    b=nd(nt,'ShaderNodeBump',-271,-66)
    b.inputs['Strength'].default_value=.442 if bright else .786
    b.inputs['Distance'].default_value=.000368 if bright else .00172
    edge(nt,mix(nt,rust,grit,'MIX',.613,-568,-146),b.inputs['Height']);edge(nt,b.outputs['Normal'],p.inputs['Normal'])
    return result
def wheel(g,y,sign,iron,steel):
    # Narrow rolling surface and a deep inside flange. Seven real through-openings in the casting.
    def section(profile,mat,n=84):
        for i,a in enumerate(circle(n)):
            b=a+T/n
            for j,((z,r),(w,s)) in enumerate(zip(profile,profile[1:]+profile[:1])):
                g.panel([(r*cos(a),y+sign*z,r*sin(a)),(r*cos(b),y+sign*z,r*sin(b)),(s*cos(b),y+sign*w,s*sin(b)),(s*cos(a),y+sign*w,s*sin(a))],mat,smooth=abs(s-r)<.002)
    section([(-.056,.192),(-.052,.198),(-.041,.199),(-.038,.198),(-.031,.187),(-.027,.176),(-.024,.173),(.026,.172),(.037,.168),(.039,.157),(.036,.148),(.028,.144),(.017,.141),(-.017,.141),(-.023,.148),(-.048,.152),(-.056,.164)],iron)
    section([(-.033,.176),(-.029,.175),(.028,.1741),(.033,.172),(.032,.169),(-.031,.169)],steel)
    section([(-.03,.072),(-.014,.073),(.018,.073),(.035,.068),(.056,.055),(.055,.033),(.03,.029),(-.055,.029),(-.064,.047),(-.056,.068)],iron,56)
    # Spoke webs with an inboard fillet at both ends.
    for i,a in enumerate(circle(7)):
        xy=[(.059,.31,.027),(.077,.207,.023),(.103,.145,.018),(.127,.172,.021),(.143,.218,.024),(.147,.25,.025)]
        g.strip([[(r*cos(a+w*vx),y+sy*h,r*sin(a+w*vx)) for vx,sy in [(-.85,-1.),(.85,-1.),(1.,-.658),(1.,.635),(.851,1.),(-.834,1.),(-1.,.68),(-1.,-.69)]] for r,w,h in xy],iron)
        x,z=.061*cos(a),.061*sin(a)
        g.rod((x,y+.029*sign,z),(x,y+.047*sign,z),.0071,iron,6,smooth=False)
def sideboard(g,y,m,iron,rng):
    # Exposed face of plank with old splits, steel hold-downs, shear bolts and crushed corners.
    for i in range(27):
        x=rng.uniform(-.783,.783);z=rng.uniform(.444,.529)
        g.rod((x,y,z),(x+rng.uniform(.027,.163),y,z+rng.uniform(-.006,.003)),rng.uniform(.00032,.0018),m,5,.00004)
    for x in [-.361,.319]:
        g.roughblock(x,y,.491,.052,.011,.124,.005,iron,.0017,.0014)
        for w in [.46,.529]:
            g.rod((x,y-.015,w),(x,y+.015,w),.008,iron,6,smooth=False)

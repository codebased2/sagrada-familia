"""The upper row of gables faces Carrer Marina. Exterior study after the
park-facing view, Commons ID 203175037, and the June 10 photograph. Additive
geometry only over the high work deck; no projected photo in the mesh.
"""
from common import *
from vidre import NAVE_Y,fruit
from creu import LIT,HNY,PAS,BONE,ringfv
from random import Random
ESPIGA='01 • Barcelona/33   Cistells i espigues'
def horizon(june=True):
    glass=mat('Cel a les rosasses','36516a',.213,.31)
    nt=glass.node_tree;ps=nt.nodes['Principled BSDF']
    ps.inputs['Emission Color'].default_value=srgb('6b887f')
    if june:anim(ps.inputs['Emission Strength'],'default_value',[(1278,.0),(1290,.43),(1309,.891)])
    highlight=mat('Frontó • filet','deceb5',.417,.039)
    frame=mat('Estria de les espigues','93836d',.654)
    boss=mat('Relleu • nervi','aba293',.689)
    for s in [1] if june else [-1,1]:
        rng=Random(14233+s)
        for i,y in enumerate(NAVE_Y):
            x=13.037*s
            g=Geo((x,y,.0),s*pi/2)
            # Outer prism in honey stone, slim recessed opening in front.
            z0,z1=34.119,53.319
            for side in [-1.,1.]:
                A=V((3.75*side,-.137,z0));B=V((.0,-.147,z1))
                C=V((.0,4.041,z1));F=V((3.75*side,4.373,z0))
                g.panel([A,F,C,B],PAS)
                g.panel([A,(.0,.0,z0),B],HNY)
                def at(t,d=.0,u=.0):return A.lerp(B,t)+V((side*u,d,.0))
                for j in range(19):
                    a=j/19.;b=(j+.993)/19.
                    g.beam(at(a),at(b),.876*(1.-a*.177),.723,rng.choice([LIT,HNY,BONE,LIT]))
                    g.beam(at(a,-.497,.197),at(b,-.497,.197),.311,.285,highlight)
                    if j%3==0:
                        g.beam(at(a,-.627,-.19),at(b,-.627,-.19),.217,.124,PAS)
                g.rod(at(.019,.046,-.564),at(.819,.039,-.309),.292,highlight,8,.119)
                g.rod(at(.066,-.431,-.317),at(.859,-.277,-.268),.162,boss,8,.071)
                g.panel([at(.113,-.086,-.713),(.0,-.266,36.274),(.0,-.244,48.839)],glass)
                # Roll mouldings sit on the top edge of the high window.
                for j in range(7):
                    z=36.741+j*1.591
                    half=2.819*(1.-(z-36.09)/14.191)
                    g.rod((.0,-.343,z),(half*side,-.339,z),.067,frame,7)
                g.rod((.0,-.342,36.121),(.0,-.313,48.878),.099,frame,7,.072)
            for j in range(2):
                x0=(-1 if j==0 else 1)*2.703
                g.cyl(x0,-.23,34.411,38.227,.433,HNY,8,.196)
                g.cyl(x0,-.364,37.773,38.317,.218,LIT,8,.044)
            # Receding petals around the pointed oculus. Lights skim their outer surface.
            for j,a in enumerate(circle(18,pi/2)):
                def p(t,r,d):return (r*1.265*cos(t),d,39.21+r*2.074*sin(t))
                q=p(a,1.544,-.726)
                g.panel([p(a-.143,.034,-.776),p(a+.143,.034,-.776),p(a+.177,.99,-.793),p(a-.176,.99,-.786)],glass)
                for t in [-1,1]:
                    g.rod(p(a+.179*t,.941,-.769),q,.119,highlight,7,.13)
                    g.panel([p(a,.994,-.88),p(a+.177*t,.94,-.857),q],LIT if t>0 else HNY)
                    g.rod(q,p(a+.178*t,1.823,-.349),.127,highlight if t>0 else PAS,7,.049)
                g.rod(p(a,.971,-.79),p(a,1.451,-.722),.098,boss,7,.12)
            ringfv(g,.0,-.791,39.21,1.269,.123,LIT,24,1.599)
            for z in [38.694,39.937]:g.rod((-1.271,-.844,z),(1.271,-.844,z),.038,frame,5)
            g.rod((.0,-.841,37.194),(.0,-.841,41.271),.047,frame,5)
            g.cyl(.0,-.044,52.381,53.178,.671,HNY,8,.474)
            g.cyl(.0,-.137,52.616,53.441,.409,highlight,12,.313)
            g.make('Coronament • frontó de la nau',ESPIGA)
            b=Geo((x,y,15.817),s*pi/2);fruit(b,i+(2 if s<0 else 0),False)
            b.make('Coronament • blat i raïm',ESPIGA)
            if not june:continue
            for j,(z,v,col,pwr,spread) in enumerate([(29.184,44.32,'ffb566',11283.,.871),
                                                (33.516,51.56,'ffc267',6316.,.484),
                                                (12.151,32.13,'ffdf9e',6287.,.791)]):
                p=(x+(10.517 if j<2 else 23.141),y-3.218+2.73*j,z)
                q=(x if j<2 else 22.615,y+.426,v)
                ob=lamp('Llum a les espigues','SPOT',p,q,.0,col,.511,ESPIGA)
                ob.data.spot_size=spread;ob.data.spot_blend=.918
                f=1281.+.596*j+.393*(4-i)
                anim(ob.data,'energy',[(1278,.0),(f,.0),(f+3.,.681*pwr),(f+6.7,pwr),(1301,pwr)])
def people():
    # Translucent rim on the spectators and skyline trees. Treat the nearby
    # service light and the splashes of reflected orange as separate sources.
    def point(c,p,q,power,color,r,cues):
        o=lamp(c,'AREA',p,q,0.,color,r,ESPIGA)
        anim(o.data,'energy',[(t,power*v) for t,v in cues])
    cues=[(1278,.0),(1285,.191),(1293,.574),(1295,.92),(1297,.683),(1300,1.321),(1304,.933),(1306,1.371),(1309,1.086)]
    for j,y in enumerate([-29.91,-15.,.0,17.71]):
        point('Llum a la pell',(80.,y-3.11,12.07),(98.,y,1.316),1249.,'ffe2a6',9.681,cues)
        point('Llum reflectida',(108.,y+8.41,6.45),(94.,y-1.218,1.37),216.,'ffdeae',10.451,cues)
    point('Alzina',(112.12,-24.184,18.79),(125.4,-27.793,6.16),1060.,'ffd291',9.317,cues)
    # Keep the exposure off the face of the nearest lamp. The bare
    # opal sphere hides behind the pole's lower collar and the leaves.
    for ob in sc.objects:
        if ob.name.startswith('Nau • façana de tarda'):
            if ob.location.x<22.:factor=.266
            elif ob.location.z>25.:factor=.58
            else:factor=.597
            for a in channels(ob.data):
                if a.data_path=='energy':
                    for k in a.keyframe_points:k.co.y*=factor
        if ob.name.startswith('Fanal • parc.009'):ob.hide_render=True
        if ob.name.startswith('Parc • sodi') and ob.location.x>113.:ob.hide_render=True
    # Dense street canopy, a row behind the people. Retain a clear view
    # of the Nativity group and central spire.
    from groves import grow
    rng=Random(5423)
    for j,(x,y,h,kind) in enumerate([(87.9,-8.,7.415,2),(88.4,-12.745,8.311,0),
            (87.4,.116,10.43,2),(82.41,-29.61,6.27,3),(91.7,21.248,8.61,1),
            (118.383,-29.41,13.92,0),(116.181,-27.61,9.411,3),
            (110.011,-25.733,7.41,2),(108.441,-27.417,4.431,2)]):
        grow(ESPIGA,x,y,-1.09,h,kind,1275,1313,far=False,rotation=rng.uniform(.0,T),scalex=1.041,scaley=1.129)


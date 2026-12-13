"""Exterior design study. The last 72 exposures depict a possible future
illumination. Cross and lanterns are on the present-day circuit in brases.
Use off-axis washers: near lamps graze the uprights, long throws skim the
carving from the park side. The pavement receives only reflected light."""
from creu import *
from bell import CASES
def facanes(june=False,gain=1.):
    def project(tag,p,q,beam,power,color,spread=.277,blend=.649):
        if june and tag.split(" • ")[-1] in ("terra","relleu","Caritat","Amor"):power*=.286 if "terra" in tag else .449 if "relleu" in tag else .57
        if june and tag.split(" • ")[-1] in ("canya","cim","lateral"):power*=1.32
        power*=gain
        ob=lamp('Aurora • '+tag,'SPOT',p,q,power,color,spread,LAMP)
        ob.data.spot_size=beam
        ob.data.spot_blend=blend
        if june:
            z=q[2]
            f0=1278.32+.054*min(z,93)+.017*(p[1]+30.)+.017*max(0,p[0]-16.)
            anim(ob.data,'energy',[(1277,0.),(f0,0.),(f0+2.81,.369*power),(f0+4.69,.892*power),(f0+6.866,power)])
        else:anim(ob.data,'energy',[(f,power*u**1.213 if f>1368 else 0.) for f,u in KEYS_GLOW])
    for id in ('NP' if june else 'NGP'):
        name,ang,where,n,body,trim,smoke=CASES[id]
        for j,(apostle,x,y,h) in enumerate(where):
            def pt(u,d,z):
                return points2(x,y,ang,(u,-d,z))
            s=-1. if j<2 else 1.
            project(apostle+' • canya',pt(s*4.67,12.513,40.923),pt(.0,2.98,64.716),.429,12919.,'ffd896',.281)
            project(apostle+' • cim',pt(-s*1.976,6.188,h-25.911),pt(s*.4,.587,h-4.216),.351,5712.,'ffdfa1',.214)
            project(apostle+' • relleu',pt(s*4.917,17.271,5.476),pt(.0,4.09,34.672),.611,19418. if id=='N' else 10261.,'ffcd8e',.423,.763)
            project(apostle+' • lateral',pt(s*6.139,-1.012,44.666),pt(s*2.134,.0,76.33),.484,6327.,'ffbc77',.284)
            project(apostle+' • terra',pt(s*4.477,23.693,3.761),pt(-2.17*s,5.91,13.713),.958,8971. if id=='N' else 6094.,'ffedca',.163)
    for s in (-1.,1.):
        project('Caritat',(64.913,14.337*s,7.597),(41.71,-3.517*s,19.677),.931,19533. if s==1 else 9906.,'ffdc9a',.386,.617)
        project('Amor',(66.431,16.947*s,5.831),(42.734,-7.616*s,33.417),.608,17791.,'ffd193',.329)
        for j,y in enumerate([-42.381,-27.313,29.924,41.347]):
            x=37.376*s
            project('Finestrals',(x,y+2.311,4.271),(22.108*s,y-3.146,28.57),.873,7441. if y<0 else 6407.,'ffe3b6')
        project('Sagristia',(50.74*s,26.872,3.441),(36.731*s,38.11,23.347),.844,8384.,'ffd696')
        for j in range(5):
            y=(22.613+6.743*j)*s
            project('Claustre',(55.338,y,.773),(49.061,y+.34,7.478),1.063,1287.,'ffb86a',.083)
        for j in ([] if june else range(2)):
            x=(10.499+11.317*j)*s
            project('Glòria',(x,-76.317,9.613),(x*.753,-60.859,43.471),.751,22661.,'ffbd7e',.294)
        for u in [-1.,1.]:
            project('Cimboris',(s*23.917,u*19.773,51.632),(s*11.147,u*11.26,98.391),.432,16104.,'ffd884')
    project('Mare de Déu',(20.654,38.111,51.417),(1.449,26.881,102.317),.694,25133.,'ffdaab')


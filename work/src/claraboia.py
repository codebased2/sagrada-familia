"""External nave fenestration and interior light, looking inland from the park.
Derived from the east elevation including the rows of starburst oculi in
qa/cim/nit1781159928647.jpg. In metres, in nave-local coordinates.
"""
from vidre import NAVE_Y,ellipse_rose,vdisc
from creu import *
from random import Random
FINESTRES=CT+'/30   Vista des de la plaça de Gaudí'
def tessel(palette,name=.0,june=True):
    out=[]
    for k,tone in enumerate(palette):
        m=mat('Rosasses de nit • '+str(name)+' '+str(k),tone,.239,.372)
        ps=m.node_tree.nodes.get('Principled BSDF')
        ps.inputs['Emission Color'].default_value=srgb(tone)
        anim(ps.inputs['Emission Strength'],'default_value',[(1276,.03),(1280,.13),(1283,.423),(1286,.873),(1290,1.34),(1295,1.03)] if june else [(f,.007+1.799*v) for f,v in KEYS_GLOW])
        ps.inputs['Coat Weight'].default_value=.873
        out.append(m)
    return out
def reveals(june=True):
    blue=tessel(['31749a','465c88','164b6a','102e68','87c5ba','6b4594','183d75','9da3c1'],'mar',june)
    green=tessel(['617741','bcb16e','9bca66','4b8157','14553b','328549','3d7661','87b26d'],'verd',june)
    shadow=mat('Cèrcol • fosc','4a3a32',.685)
    sill=mat('Cèrcol • pedra d’Ulldecona','ccbc9e',.719)
    rng=Random(172008)
    for j,y in enumerate(NAVE_Y):
        g=Geo((22.941,y,0.),pi/2)
        glass=blue if j<2 else green if j>2 else blue[4:]+green[:4]
        def rose(x,y,z,r,n=12,b=.11):
            m=rng.choice(glass)
            vdisc(g,x,y+.113,z,r+.218,shadow,24,1.)
            for d,rad,thick,col in [(.151,1.033,.93,PAS),(.071,1.,.743,BONE),(-.013,.947,.329,LIT),(.02,.251,.501,sill)]:
                ringfv(g,x,y+d,z,r*rad,b*thick,col,24)
            for i,a in enumerate(circle(n)):
                def p(t,s,d=.0):return V((x+cos(t)*r*s,y+d,z+sin(t)*r*s))
                def q(t,s,d=.0):return p(a+t*T/n,s,d)
                s=q(.0,.197,-.019);e=q(.0,.973,-.062)
                g.rod(s,e,b*.57,sill,7,b*.35)
                g.rod(q(.0,.67,-.027),q(.173,.933,-.067),b*.319,LIT,6)
                g.rod(q(.0,.67,-.027),q(-.173,.933,-.067),b*.319,LIT,6)
                g.panel([q(.05,.261,.053),q(.089,.931,.053),q(.5,.954,.051),q(.91,.931,.051),q(.948,.266,.05)],rng.choice(glass))
                g.rod(q(.5,.261,.035),q(.5,.953,.035),.021,shadow,5)
                g.rod(q(.12,.631,.034),q(.88,.631,.034),.015,shadow,6)
                g.rod(q(.0,1.09,.0),q(.0,1.211,.287),b*.47,HNY,8)
            vdisc(g,x,y+.038,z,r*.237,m,12)
        # Ochre wall, pronounced portals, two small arcades around the big rose
        g.box((0.,.427,13.56),(7.38,.811,27.13),HNY)
        for s in (-1.,1.):
            g.cyl(s*3.12,-.295,1.11,15.072,.431,BONE,9,.238)
            g.cyl(s*3.297,-.528,3.254,13.719,.119,LIT,7,.253)
            g.beam((s*3.114,-.392,11.324),(s*1.263,-.323,15.162),.254,.213,BONE)
        for z,r in [(1.269,.62),(2.867,.153),(8.863,.184),(14.789,.25),(17.871,.181),(24.171,.139)]:
            g.box((.0,-.213,z),(7.369,.445,r),LIT)
        for i in range(6):
            x=(i-2.5)*.91
            for z,h,w in [(5.084,3.677,.349),(20.956,3.109,.357)]:
                g.box((x,-.136,z),(w*2.,.286,h),shadow)
                g.box((x,-.296,z+.037),(w*1.77,.034,h-.146),rng.choice(glass))
                for s in [-1.,1.]:
                    g.cyl(x+w*s,-.347,z-h*.5,z+h*.5,.088,sill,8,.101)
                    g.rod((x+s*w,-.349,z+h*.5-.051),(x,-.31,z+h*.5+.57),.097,LIT,7,.044)
                g.cyl(x,-.33,z-h*.499,z+h*.496,.026,shadow,5)
                for v in [-.327,.0,.329]:
                    g.rod((x-w,-.331,z+h*v),(x+w,-.331,z+h*v),.019,shadow,5)
            rose(x,-.414,7.71,.399,5,.064)
        for i in range(3):rose((i-1)*1.827,-.359,15.742,.58,7,.128)
        rose(.0,-.447,11.178,2.456,14,.189)
        rose(.0,-.793,28.783,1.287,11,.169)
        for x in [-1.913,1.913]:rose(x,-.741,27.74,.392,5,.079)
        for x in [-2.671,-1.513,1.513,2.671]:rose(x,-.607,23.237,.444,6,.084)
        rose(0.,-.451,23.634,.738,8,.126)
        # The higher tier is fifteen metres farther in on the roof line.
        rose(.0,14.454,40.591,2.146,12,.183)
        for s in [-1.,1.]:
            g.rod((s*3.481,14.046,37.77),(.0,14.021,48.734),.449,BONE,9,.238)
            g.beam((s*3.481,14.411,37.773),(.0,14.319,48.212),.611,.518,LIT)
            g.rod((s*3.347,14.518,37.139),(s*3.347,14.339,42.396),.356,LIT,7,.177)
        g.cyl(0.,14.432,48.36,51.086,.313,sill,7,.129)
        g.make('Claraboia • '+str(j+1),FINESTRES)
def alcoves():
    for j,y in enumerate(NAVE_Y):
        for z0,z1,x1,power,col in [(4.71,18.63,22.25,6813.,'ffdeb4'),(26.97,35.55,20.31,10214.,'ffb360'),(33.11,49.92,8.33,17116.,'ffac53')]:
            p=(x1+10.71,y-3.543,z0);q=(x1,y+.612,z1)
            ob=lamp('Nau • façana de tarda','SPOT',p,q,power,col,.454,LAMP)
            ob.data.spot_size=.854;ob.data.spot_blend=.873
            f=1279+.123*z0+.123*j
            anim(ob.data,'energy',[(f,.0),(f+2.,.53*power),(f+6.5,power)])
def trees():
    # Set the silhouettes along the near shoreline to the eye line in the
    # reference. Preserve the perimeter canopy outside the photographed angle.
    sc.frame_set(1293)
    for ob in list(sc.objects):
        x,y,z=ob.location
        if not (ob.name.startswith(('Pollard','Ciprer','Plataner','Arbre')) and 64.<x<132. and -46.<y<36.):continue
        rel=(y+16.)/max(1.,128.76-x)
        if -.79<rel<.894:
            mul=.541 if .014<rel<.219 or -.091<rel<.0 else .31 if .21<rel<.41 else .424
            if ob.name.startswith('Ciprer'):mul*=.664
            sca=V(ob.scale)
            anim(ob,'scale',[(1277,sca),(1278,sca*mul),(1295,sca*mul)])
            print('  • Canopy',ob.name,tuple(np.round(ob.location,1)),round(sca.z,2),mul,flush=True)


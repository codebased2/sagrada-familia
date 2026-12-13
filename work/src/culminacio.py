"""Seven operations, 30 October 2025 to 20 February 2026. Dusk on June 10.
Dimensions in metres. Relative to the centre of the junction of six octagons.
Lift order follows Foundation releases. Hook tracks, hardware, labour, timing
between placements and lighting directions reconstructed from photo sequences.
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from cota import *
from bastida_alta import scaffold
from llums import homes,blue_hour
from itertools import product
from performance import play
from random import Random
FIRST,LAST=1219,1295
SEAT=V((*XY['X'],HUBMID))
# Slings reference the actual metal hook socket. On a side arm the lifting eye
# is 2.2 m past the seating face. Displaced centre so the bearing lands level.
RIDES={'foot':1219,'G':1232,'apex':1250}
PALMA=CT+'/27   Eines i eslingues'
QUADRILLA=CT+'/28   Muntadors a la coberta'
def pick(k):
    if k=='foot':return ZZ*7.26
    if k=='apex':return ZZ*17.23
    if k=='core':return ZZ*10.621
    return AXES[k][0]*4.631+ZZ*10.812
def portion(k):
    at=SCHEDULE[k]
    if k=='apex':
        # Western approach, settle, unload, quarter-turn, return to hoist.
        pts=[(1250,-10.116,-6.371,5.276,.371),(1251,-8.802,-5.913,5.123,.342),
           (1253,-6.344,-4.917,5.011,.271),(1256,-3.154,-3.031,4.79,.164),
           (1258,-1.472,-1.614,4.053,.092),(1260,-.488,-.621,3.119,.043),
           (1262,-.157,-.161,2.004,.019),(1264,-.021,-.039,.926,.008),
           (1265,-.011,-.019,.614,.004),(1266,-.006,-.011,.387,.0016),
           (1267,-.004,-.006,.211,.0009),(1268,-.002,-.003,.093,.0004),
           (1269,.0,-.001,.028,.0001),(1270,.0,.0,.0,.0),(1271,.0,.0,-.011,.0),
           (1272,.0,.0,-.044,.0),(1273,.0,.0,-.093,.0),(1274,.0,.0,-.159,.0),
           (1275,.0,.0,-.218,.0),(1276,.0,.0,-.268,.0),(1277,.0,.0,-.288,.0)]
        if LAST>=1278:
            pts[-1]=(1277.0,.0,.0,-.288,.0)
            pts.extend([(1277.22,.0,.0,-.294,.0),(1277.81,17.672,-35.722,-21.249,1.915),
            (1278,17.672,-35.722,-21.249,1.915),(1286,17.729,-35.438,-21.197,1.938),
            (1295,17.684,-35.366,-21.202,1.947)])
    elif k=='foot':
        pts=[(1218,7.71,-8.482,7.263,-.473),(1219,6.581,-7.517,6.922,-.429),
             (1221,4.209,-5.182,6.103,-.311),(1223,2.199,-2.497,5.541,-.188),
             (1225,.733,-.589,4.361,-.085),(1226,.189,-.168,3.816,-.042),
             (1227,.043,-.057,2.691,-.014),(1228,.016,-.022,1.523,-.004),
             (1229,.008,-.011,.698,-.003),(1230,.002,-.003,.157,-.001),(1231,.0,.0,.0,.0)]
    elif k=='G':
        pts=[(1232,-.837,-5.531,1.718,-.124),(1234,-.407,-3.384,1.182,-.071),
             (1236,-.151,-1.864,.697,-.041),(1238,-.091,-.883,.273,-.022),
             (1240,-.043,-.461,.099,-.012),(1241,-.027,-.291,.041,-.009),
             (1242,-.016,-.144,.026,-.005),(1243,.001,-.066,.017,-.003),
             (1244,-.003,-.024,.005,-.001),(1245,.0,.0,.0,.0),(1246,.0,.0,-.029,.0),
             (1247,.0,.0,-.109,.0),(1248,.0,.0,-.209,.0),(1249,.0,.0,-.256,.0)]
    elif k=='core':
        pts=[(1225,-5.985,-7.439,6.103,.367),(1226,-1.473,-2.004,4.187,.106),
             (1227,-.151,-.035,2.361,.039),(1228,-.003,-.0,.477,.003),(1229,.0,.0,.0,.0)]
    else:
        axis,cross,_,_=AXES[k]
        pts=[]
        for dt,d,slide,rise,ang in [(-4,7.469,-1.062,2.187,-.123),(-3,3.577,-.433,.884,-.073),
              (-2,1.422,-.028,.261,-.027),(-1,.268,-.008,.046,-.006),(0,.0,.0,.0,.0)]:
            p=axis*d+cross*slide
            pts.append((at+dt,p.x,p.y,rise,ang))
    lug=SEAT+pick(k)
    # Hold the line within the shutter at the interval jumps, dispatching the
    # empty tackle between exposures. No geometry scales on the incoming load.
    data=[(t,x+lug.x,y+lug.y,z+lug.z,q) for t,x,y,z,q in pts]
    return [(data[0][0]-.192,*data[0][1:])]+data+[(data[-1][0]+.192,*data[-1][1:])]
def webbing():
    return tuple(mat('Alta càrrega • '+s,s,.576,.026) for s in ['b83922','c56c1c','c93927','b52719','fdb544','f0b770','342629','474447'])
def rig(k,hook):
    if k=='G':
        from finestra import carrying
        return carrying(hook,pick(k),PALMA)
    # Core and lower arm use anchored lifting studs. Two pairs of stays
    # run to the four lifting sockets on each side arm.
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    ropes=webbing()
    lug=pick(k)
    start=RIDES[k]
    g=Geo(-lug)
    g.rod(lug-ZZ*.29,lug-ZZ*.083,.077,iron,11)
    ringfv(g,lug.x,lug.y,lug.z-.158,.151,.038,alert,19,1.114)
    if k in ['N','P','G','M']:
        axis,right,up,H=AXES[k]
        web=mat('Eslinga • polièster blau','1877a3',.662,.054)
        tail=mat('Eslinga • tirant','d0a36e',.874)
        tie=mat('Creu • cenyidor','584772',.394)
        for sign in (-1.,1.):
            p0=axis*(HALF+.054+.209)+right*(.582*sign)+up*1.561
            p1=axis*(HALF+H-.914)+right*(.26*sign)+up*2.654
            for i,p in enumerate([p0,p1]):
                q=p+up*.208
                b=lug+axis*(.053*(i*2-1))+right*.067*sign-up*.241
                g.rod(q-up*.151,q,.036,rail,10)
                g.rod(q-.117*right,q+.117*right,.062,alert,9)
                g.rod(q-.086*right,q+.086*right,.089,iron,9)
                for r in (-.067,.067):
                    g.beam(q+right*r,q+up*.184,.044,.041,web)
                mid=q+up*.181
                g.beam(mid,b,.11,.033,web if i==0 else ropes[1])
                g.beam(mid,mid.lerp(b,.048),.135,.038,iron)
                g.beam(mid.lerp(b,.96),b,.117,.045,iron)
                g.rod(mid-.024*right,b-.023*right,.009,tail,6)
                g.rod(mid+.024*right,b+.023*right,.009,tail,6)
                g.rod(p+axis*.06+up*.273,b+axis*.036,.015,zinc,6)
            if k=='G':continue
            q=axis*(HALF+.208)+right*sign*1.821
            g.pipe([q,q+right*sign*.098+axis*.035-up*.467,q+axis*.144-up*1.534,
                   q+axis*.27+right*sign*.113-up*2.084,q+axis*.419-up*2.812],.014,tail,7)
        for d in ((.056,.523) if k=='G' else (.071,.494)):
            r,l=dimensions(k,d)
            q=axis*(HALF+d*H)
            X=(right+up)/sqrt(2.);Y=(up-right)/sqrt(2.)
            rim=[q+((r if i%2==0 else l*sqrt(2.))+.027)*(X*cos(a)+Y*sin(a)) for i,a in enumerate(circle(8))]
            for a,b in zip(rim,rim[1:]+rim[:1]):
                g.beam(a,b,.054,.041,tie)
                g.rod(a,b,.012,rail,6)
    else:
        top=(-HALF if k=='foot' else HALF)
        for x,y0 in product((-1.,1.),repeat=2):
            a=V((x*1.097,y0*1.097,top))
            b=lug-ZZ*.217+XX*(x*.044)+YY*(y0*.051)
            g.box(a,(.223,.163,.052),iron)
            g.rod(a,a+ZZ*.262,.038,rail,12)
            ringfv(g,a.x,a.y,a.z+.244,.109,.031,iron,16,1.336)
            g.beam(a+.269*ZZ,b,.102,.028,ropes[1 if x*y0>0. else 3])
            g.beam(a+.268*ZZ,a.lerp(b,.126),.119,.044,ropes[6])
            g.beam(b,b.lerp(a,.058),.109,.053,ropes[6])
    g.make('Aparell • '+NOMS[k],PALMA,start,SCHEDULE[k]+1,parent=hook)


def crownrig(hook):
    # Geometry at the cab's point of support. The four ends hang after
    # release, rather than stretching as the crane leaves the crown.
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    tape=webbing()
    lug=pick('apex')
    def straps(dz,release,sag):
        g=Geo()
        ringfv(g,0.,0.,-.192,.191,.046,y,22,1.348)
        g.rod((0.,0.,-.439),(.0,.0,-.147),.061,iron,10)
        for i,(r,t) in enumerate(product([-1.,1.],repeat=2)):
            a=V((r*2.087,t*2.087,7.247))-lug-ZZ*dz
            b=(r*XX+t*YY)*.054-ZZ*.313
            freed=b-ZZ*10.142+XX*(r*.548-.171)+YY*(t*.372-.091)
            a=a.lerp(freed,release)
            tangent=(r*XX-t*YY).normalized()
            away=(r*XX+t*YY).normalized()
            def point(u):
                v=sin(pi*u)
                return a.lerp(b,u)+sag*v*(away*(.862+.131*t+.089*sin(i-2.719*sag))+tangent*(.46*cos(2.*u*pi+i)))+release*v*(XX*.183+YY*.092)
            base=point(0.)
            g.rod(base-.127*ZZ,base+.106*ZZ,.042,iron,12)
            ringfv(g,base.x,base.y,base.z+.039,.117,.029,zinc,18,1.198)
            for d in [-1.,1.]:
                q=base+tangent*.096*d
                g.rod(q,q-ZZ*.107,.021,rust,10)
            for j in range(22):
                u=j/22.;v=(j+1)/22.
                p0=point(u);p1=point(v)
                g.beam(p0,p1,.115,.031,tape[i])
                for d in [-1.,1.]:
                    g.rod(p0+d*tangent*.046,p1+d*tangent*.046,.005,tape[4],6)
                if j in (0,1,20,21):g.beam(p0,p1,.121,.051,tape[7])
                if j in (2,19):g.rod(p0,p0.lerp(p1,.163),.071,rail,10)
        return g
    g=straps(.0,.0,.0)
    strap=g.make('Creu • quatre ramals',PALMA,1250,1278,parent=hook)
    strap.shape_key_add(name='Càrrega',from_mix=False)
    for f,d,off,sag in [(1271,-.011,.0,.172),(1272,-.044,.0,.391),(1273,-.093,.0,.577),(1274,-.159,.0,.719),
                    (1275,-.218,.0,.873),(1276,-.268,.0,.982),(1277,-.288,.0,1.036)]:
        a=straps(d,off,sag);assert len(g.v)==len(a.v)
        shape=strap.shape_key_add(name='Alliberament %d'%f,from_mix=False)
        shape.data.foreach_set('co',np.asarray(a.v,dtype='f').ravel())
        anim(shape,'value',[(f-1,.0),(f,1.)]+([(f+1,.0)] if f<1279 else []))
def guidetrack(j,side):
    # One line for each crew. At the beginning the nearest workers have
    # a wide bight out. The last few metres are taken in at hand level.
    from muntadors import keep,posed
    k=['N','P','G','M'][j];A,X,_,H=AXES[k]
    path=portion('apex')
    a=.382*side
    local=A*1.751+X*a+ZZ*(HALF+.146)
    def rope(palm,seed,p):
        tracks=[]
        start=max(min(palm),1250);finish=min(max(palm),1278)
        for f in range(start,finish+1):
            t=min(f,1270)
            x,y,z,r=[prop(t,[(q[0],q[i]) for q in path]) for i in [1,2,3,4]]
            bearing=V((x,y,z))+Quaternion((0.,0.,1.),r)@(local-pick('apex'))
            held=palm[f]
            distance=(bearing-held).length
            slack=.068+.041*distance+.041*sin(.728*f+1.78*j)+.319*ease((f-1269)*.371)
            def free(u):
                w=sin(u*pi)
                return bearing.lerp(held,u)+w*(-ZZ*slack+X*side*(.076+.06*sin(4.61*u+.31*f+j))+(A*.149+XX*.127))
            g=Geo()
            nodes=[free(u/16.) for u in range(17)]
            g.pipe(nodes,.022 if j in (1,2) else .017,'node',7)
            g.rod(bearing,bearing.lerp(nodes[1],.651),.036,'node',8)
            for i in (-1.,1.):
                g.rod(bearing,bearing+A*.087+X*.041*i,.022,'node',7)
            # The fall from the hand to the deck. Irregular turns in the bight.
            floor=p+X*side*.296-A*.174+ZZ*.032
            loose=[held.lerp(floor,w/7.)+sin(pi*w/7.)*(X*.058+A*-.127) for w in range(8)]
            g.pipe(loose,.014,'node',7)
            for i in range(3):
                def ring(a):return floor+X*.181+A*(.178+.017*i)*sin(a)-X*(.178+.011*i)*cos(a)+ZZ*(i*.021)
                g.pipe([ring(u*.2*pi) for u in range(11)],.014,'node',6)
            tracks.append(g.v)
        tri=np.array([(r[0],r[i],r[i+1]) for r in g.f for i in range(1,len(r)-1)],dtype='i')
        rope=mat('Guia • cànem trenat %d'%j,('e4ccb4','854227','f4be72','9e8874')[j],.867)
        ob=posed('Guia • braç superior %d'%j,np.asarray(tracks),tri,None,None,start,rope)
        keep(ob,QUADRILLA);show(ob,start,finish+1)
    return ('lhand' if side<0 else 'rhand',rope)
def receiving(first,last):
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    for j,k in enumerate(['N','P','G','M']):
        A,X,_,H=AXES[k]
        g=Geo(SEAT)
        for side in (-1.,1.):
            p=A*HALF+X*side*.997
            g.beam(p-XX*.03-ZZ*.936,p+ZZ*1.081,.089,.159,iron)
            for dz in np.linspace(-.831,.831,6):
                u=p+ZZ*float(dz)
                g.rod(u-.183*A,u+.083*A,.033,zinc,8)
        g.make('Unió '+NOMS[k],XCAT,SCHEDULE['core'])
    # Steel work gangway just outside the upper collar. Open diagonal gaps.
    for j,k in enumerate(['N','P','G','M']):
        A,X,_,H=AXES[k]
        from muntadors import crew,rails,stair
        g=Geo(SEAT);z=3.147
        h0=SEAT.z+z
        rug=mat('Acer de pas','737271',.537,.461)
        start=1250
        off=1278
        rbal=Random(2758+j*117)
        for sgn in (-1.,1.):
            b=ZZ*z+sgn*X*1.219
            # Outer edge of a lateral arm is 4.50 m, with a vertical diagonal. Three bearing frames.
            g.beam(b+A*2.018,b+A*5.893,.136,.156,iron)
            for d in (2.506,3.388,4.454,5.653):
                R,L=dimensions(k,clamp((d-HALF)/H))
                p=b+A*d
                g.rod(p,p-ZZ*(z-L*sqrt(2.)+1.271),.053,iron,9)
                g.beam(p,p-.656*A-ZZ*(z-L*sqrt(2.)+1.621),.034,.033,zinc)
            rails(g,A,X,z,1.388,2.176,6.112,sgn)
            for dz in (.483,1.027):
                p=b+sgn*X*.171+ZZ*dz
                g.rod(p+A*2.167,p+A*6.123,.031,zinc,9)
            for d in [2.182,3.492,4.914,6.117]:
                p=b+sgn*X*.171+A*d
                g.rod(p-ZZ*.117,p+ZZ*1.092,.026,rail,8)
                g.rod(p+ZZ*.992,p+ZZ*1.072,.043,alert,8)
            for d in (2.177,6.118):
                p=b+sgn*X*.169+A*d
                for h in [.432,1.019]:
                    g.rod(p+h*ZZ,p+h*ZZ-X*sgn*(1.387 if d>3. else .677),.027,zinc,9)
            g.beam(b+sgn*X*.127+A*2.114,b+sgn*X*.127+A*6.171,.116,.172,iron)
            # Ring sockets, fixings, webs and pin clips on the outside of the step.
            for dd in (2.273,3.475,4.928,6.109):
                t=b+sgn*X*.171+A*dd
                for h in [.041,.512,1.007]:
                    p=t+h*ZZ
                    g.rod(p-.061*ZZ,p+.061*ZZ,.053,zinc,8)
                    g.rod(p+.043*X*sgn,p+.137*X*sgn,.02,rust,7)
                g.rod(t-ZZ*.206+A*.141,t-ZZ*.844-A*.616,.019,zinc,7)
                g.beam(t-.229*ZZ,t-.223*ZZ-X*sgn*2.224,.085,.116,rail)
                g.rod(t-.224*ZZ,t-1.222*ZZ-sgn*X*.133,.028,rail,8)
                if rbal.random()<.686:
                    p=t+.539*ZZ
                    g.rod(p-X*sgn*.451,p+X*sgn*.115,.008,rail,6)
                    g.rod(p-X*sgn*.396,p-.506*ZZ,.015,zinc,7)
            if j in (1,2) and sgn==1 or j==0 and sgn==-1:
                # Soft tools, coiled wire rope and a ratchet box.
                p=b-X*sgn*.209+A*rbal.uniform(4.674,5.741)
                g.box(p+ZZ*.151,(.448,.342,.298),cobalt,atan2(A.y,A.x))
                g.box(p+ZZ*.305,(.482,.347,.048),blue,atan2(A.y,A.x))
                for u in (-.118,.13):
                    q=p+A*u+ZZ*.269
                    g.rod(q-X*.191,q+X*.191,.016,zinc,7)
                for u in range(6):
                    p1=p+ZZ*(.049+u*.02)-A*.39
                    g.hoop(*p1,.138+.011*sin(u*1.196),.013,webbing()[(j*5)%6],17,5)
                g.rod(p+.177*ZZ,p+.181*ZZ-X*sgn*.473,.026,rust,7)
        if j in (0,1,3):stair(g,A,X,3.342,z,6.613,Random(1995+j))
        for i in range(17):
            d=2.275+.228*i
            p=ZZ*(z-.023)+A*d
            g.beam(p-X*1.342,p+X*1.342,.224,.047,rail if (i+2*j)%7==6 else rug)
        for d in (2.903,3.014,5.916):
            if rbal.random()>.541:continue
            p=A*d+X*1.102+ZZ*(z+.09)
            g.box(p,(.148,.221,.174),alert if d>5 else rust)
        # A pair of low rope stays between the landing poles.
        for sgn in (-1.,1.):
            q=A*2.317+X*sgn*1.416+ZZ*(z+.993)
            p=A*5.906+X*sgn*1.453+ZZ*(z+.812+rbal.random()*.14)
            g.pipe([q.lerp(p,i/13.)-ZZ*.193*sin(pi*i/13.) for i in range(14)],.012,rail,6)
        g.make('Passera • '+NOMS[k],QUADRILLA,start,off)
        for i,(u,d) in enumerate([(-.823,2.949),(.546,2.792),(.918,3.891),(-.831,4.243),(.284,4.927),(-.571,5.697)]):
            if i==5 and j!=2 or i==2 and j in (1,2) or i==0 and j==3 or i==4 and j in (0,2) or i==0 and j==1:continue
            p=SEAT+ZZ*z+A*(d+sin(i*2.37+j)*.136)+X*(u+.121*cos(i*7.57+j))
            role=[('duck','lift','signal','hammer','carry','sight'),
                ('look','lift','sight','duck','carry','lift'),('lift','hammer','look','signal','carry','look'),
                ('sight','look','hammer','duck','signal','carry')][j][i]
            a=atan2(A.y,A.x)-pi*.5+.294*sin(i*1.41+j)
            arrival=start
            lane=[1,1,0,1][j];s0=[1.,1.,-1.,1.][j]
            guide=guidetrack(j,s0) if i==lane else None
            crew(p,a,role,1.635+.042*((i+3*j)%6),arrival,off,6*j+i,guide)
def installed(first,last):
    for k,at in SCHEDULE.items():
        if at>=first:continue
        g=piece(k,SEAT)
        g.make(NOMS[k],XCAT)
def assemble(first,last):
    points=[q for k in RIDES for q in portion(k)]
    hook=machine(points,first,last)
    receiving(first,last)
    from descarrega import arrival
    arrival(portion('G'),pick('G'))
    for k,at in SCHEDULE.items():
        if at>=first:
            if k not in RIDES:
                g=piece(k,SEAT)
                g.make(NOMS[k]+' • gener',XCAT,at)
                continue
            begin=RIDES[k]
            g=piece(k,-pick(k))
            fly=g.make('Elevació • '+NOMS[k],XCAT,begin,at+1,parent=hook)
            set0=fly.copy()
            set0.animation_data_clear();set0.parent=None
            set0.location=SEAT+pick(k)
            set0.name=NOMS[k]+' • fixat'
            group(XCAT).objects.link(set0);show(set0,at+1)
            if k=='apex':crownrig(hook)
            else:rig(k,hook)
    installed(first,last)
def emphasis(first,last):
    from brases import lighting
    lighting(first,last)
    # The glazed tile takes direct light from projectors scattered among
    # the two rings of towers. A different beam cuts each arm.
    for i,k in enumerate('AKLJ'):
        x,y=XY[k]
        start=(x*.947,y*.93,125.72)
        aim=(x*.143,y*.174,165.793)
        ob=lamp('Projector • '+PARTS[k],'SPOT',start,aim,8047.,'ffdfbb',.168,LAMP)
        ob.data.spot_size=.463;ob.data.spot_blend=.549
        anim(ob.data,'energy',[(f,15471.*t) for f,t in KEYS_GLOW])
        origin=V((.0,.0,124.147))
        unit=lamp('Projector • tetramorf '+k,'AREA',V((x*1.291,y*1.263,121.101)),(x,y,128.491),1571.,'ffcd92',1.37,LAMP)
        anim(unit.data,'energy',[(f,537.*t) for f,t in KEYS_GLOW])
        for z,h in [(74.741,98.431),(101.847,120.724)]:
            p=V((x*1.719,y*1.72,z));q=(x,y,h)
            low=lamp('Projector • cúpula '+k,'SPOT',p,q,7291.,'ffc588',.34,LAMP)
            low.data.spot_size=.621;low.data.spot_blend=.661
            anim(low.data,'energy',[(f,4861.*t) for f,t in KEYS_GLOW])


SUN=[
 (1219,2,-171.413,15.074,5.214,'ffcd8a',.919,.203),
 (1223,2,-172.551,14.773,5.197,'ffcb88',.918,.199),
 (1228,2,-173.721,14.317,5.113,'ffc987',.917,.196),
 (1231,2,-174.142,13.861,5.037,'ffc686',.916,.192),
 (1232,0,-93.213,24.834,6.628,'fff1da',.731,.165),
 (1240,0,-95.638,24.128,6.528,'ffeed3',.717,.172),
 (1249,0,-98.192,23.317,6.417,'ffecd2',.692,.179),
 (1250,0,-91.474,37.612,7.616,'fff4e3',1.294,.251),
 (1256,0,-94.927,37.461,7.419,'fff3df',1.278,.261),
 (1269,0,-99.211,36.322,7.264,'fff1db',1.218,.251),
 (1277,0,-103.421,35.711,7.102,'fff2d9',1.196,.241),
 (1278,2,-163.224,12.744,4.682,'ffc079',1.224,.217),
 (1282,2,-171.306,6.941,2.793,'ff9c58',1.413,.142),
 (1286,4,-174.091,2.022,.321,'ff7640',1.917,.0812),
 (1290,4,-175.147,.596,.026,'ff8a63',2.322,.032),
 (1295,4,-176.139,.164,.009,'ff7b52',2.449,.0176)]
def minutes():
    def move(cap,track,stop):
        camera(cap,track[0][0],track[-1][0],lambda t:frenet(track,t),stop=stop)
    move('13a   El peu de la creu',[
        (1219,33.361,16.071,154.566,.027,-.097,153.669,36.711),
        (1223,30.914,21.612,158.998,.189,-.572,158.759,36.917),
        (1227,27.126,25.942,163.286,.302,-.873,160.539,37.549),
        (1231,22.821,29.323,167.586,.061,-.049,159.827,39.117)],5.713)
    move('13b   A Glòria',[
        (1232,-6.426,-1.877,166.601,-.304,-6.314,165.612,18.473),
        (1237,-5.927,-1.613,166.834,-.167,-4.998,165.037,19.253),
        (1242,-5.441,-1.514,167.048,-.248,-4.062,164.841,19.141),
        (1246,-5.183,-1.614,167.152,-.376,-3.694,164.691,18.787),
        (1249,-5.124,-1.673,167.179,-.406,-3.605,164.651,18.716)],7.686)
    move('13c   El braç superior',[
        (1250,-34.566,-6.781,171.811,-8.515,-5.182,172.886,27.671),
        (1254,-30.726,-8.759,172.914,-4.316,-3.817,172.154,31.032),
        (1258,-26.594,-11.122,174.489,-1.441,-1.362,170.893,34.976),
        (1263,-21.973,-13.512,175.864,-.396,-.296,169.861,38.831),
        (1268,-19.385,-14.594,176.636,-.181,.147,169.487,41.272),
        (1273,-18.636,-14.811,176.814,-.071,.198,169.248,42.736),
        (1277,-18.509,-14.837,176.849,-.061,.216,169.219,42.979)],6.583)
    move('13d   Barcelona, juny de 2026',[
        (1278,-98.753,63.646,158.229,.0,.0,149.957,45.464),
        (1282,-104.614,65.597,155.519,.0,.0,148.907,44.815),
        (1286,-110.133,67.215,152.823,.0,.0,147.841,44.282),
        (1290,-115.284,68.437,150.267,.0,.0,146.889,43.907),
        (1295,-121.148,69.471,147.391,.0,.0,145.807,43.676)],5.733)
def build13():
    first,last=FIRST,LAST
    stone();llevant()
    cut='cut' in args
    if not cut:
        skyline(first,last)
        from gloria import chapel
        chapel(first,last,0)
    if not cut or 'others' in args:
        bases(first,last);ties(first,last);spine(first,last)
        lanterns(first,last)
        de_deu(first,last,None)
        symbols(first,last)
    else:lanterns(first,last,'X')
    terminal(first,last)
    scaffold(first,last)
    assemble(first,last)
    emphasis(first,last)
    if not cut:homes(first,last)
    minutes()
    look(first,last,SUN,[(1219,-.108),(1223,-.153),(1229,-.223),(1231,-.187),(1232,-.154),(1242,-.132),(1249,-.109),(1250,-.293),(1261,-.29),
                (1277,-.263),(1278,-.16),(1282,-.061),(1286,.019),(1290,.18),(1295,.306)],
        [(1219,.101),(1229,.084),(1249,.103),(1250,.097),(1259,.137),(1268,.174),(1277,.189),(1278,.144),(1295,.168)])
    blue_hour(sc)
    # Clear January air on the arm close-up. Keep the sea horizon soft.
    tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)
    anim(tau.inputs[1],'default_value',[(1218,-2.703),(1226,-1.974),(1231,-1.884),
        (1232,-1.034),(1249,-1.073),(1250,-1.652),(1277,-1.685),(1278,-2.373)])
    finish(option('take','CreixA'),'1221,1225,1229,1237,1244,1251,1259,1263,1268,1272,1277,1281,1294',1267)
if __name__=='__main__':build13()


"""Assembly of the fourth arm, viewed over an existing arm.
Reference in qa/cim/ref_braç0_0.jpg. The spider inside the flange acts on
radial pairs of lifting bolts. The fixing rig is all in arm coordinates.
"""
from creu import *
from elevador import paint
from bastida_alta import DECKS,rad
from muntadors import crew,keep,posed
from random import Random
CREW=CT+'/29   Arribada del braç frontal'
def flange_g(g,A,X,Y,D,H,p):
    _,_,mortar,nickel,gasket,glass,_=enamel()
    steel=mat('Vora interior • acer rectificat','adacac',.223,.636)
    blue=mat('Suport • matisat','3c454a',.311,.724)
    hem=mat('Marc • galvanitzat','8f918f',.243,.629)
    patina=mat('Espàrrec • fosfat','303131',.333,.47)
    collar=mat('Baga • senyal','e8ca3f',.486,.189)
    edge=mat('Llautó • guia','cea86b',.272,.714)
    rng=Random(75132)
    for i,a in enumerate(circle(8)):
        b=a+T/8.
        # Socket rail, underside gasket and alternating nuts along the flange
        for R,d,v,w,m in [(1.552,.026,.051,.194,patina),(1.72,-.034,.133,.093,steel),
                (1.695,-.083,.192,.016,hem),(1.786,-.073,.032,.041,steel)]:
            g.beam(p(a,R,d),p(b,R,d),v,w,m)
        for u in [.021,.189,.336,.478,.543,.691,.812,.944]:
            point=p(a,1.654,-.096).lerp(p(b,1.654,-.096),u)
            g.rod(point+A*.02,point-A*.012,.035,patina,10)
            if rng.random()<.351:
                g.rod(point,point-A*.024,.031,steel,6)
                g.rod(point,point-A*.036,.016,blue,10)
        q=p(a,1.548,-.021)
        r=p(a,.274,-.071)
        outward=(q-r).normalized()
        side=A.cross(outward)
        # A webbed bracing cylinder. The thread and flats catch low sunlight.
        g.rod(q,r,.061,hem,12)
        g.beam(q-outward*.223,r,.078,.103,hem)
        g.beam(q-side*.103,q+side*.103,.114,.116,blue)
        g.beam(r-side*.101,r+side*.101,.094,.163,hem)
        for d,len0,m,sz in [(.0,.061,blue,.101),(.045,.098,hem,.071),(.111,.041,edge,.081),
                  (.154,.051,steel,.076),(.238,.162,steel,.064),(.374,.023,blue,.086),(.402,.016,hem,.074),
                  (.433,.024,steel,.081),(.518,.018,hem,.072),(.599,.084,steel,.08),(.811,.137,patina,.072),
                  (.861,.033,edge,.077),(.911,.09,steel,.096)]:
            t=q.lerp(r,d)
            g.rod(t,t-len0*outward,sz,m,6 if d in (.154,.111,.599,.861) else 14)
        for j in range(14):
            t=q.lerp(r,.17+j*.0065)
            g.rod(t,t-outward*.0037,.065,patina,10)
        for d in (-1.,1.):
            v=p(a,1.629)+d*side*.076
            g.rod(v,v-A*.126,.026,blue,8)
            g.rod(v-.104*A,v-.127*A,.025,hem,6)
            w=r+side*.062*d-A*.063
            g.rod(w,w-.043*A,.022,patina,8)
        # Inner edge strut and diagonal to the side of the window.
        behind=p(a,1.608,.837)
        g.rod(q,behind,.041,patina,9)
        g.rod(q-outward*.223,behind,.044,steel,10)
        for d in [.13,.718]:
            u=behind.lerp(q,d)
            g.rod(u,u-.074*A,.069,hem,8)
        if i%3==0:
            u=q-.481*outward
            g.rod(u,u+.067*outward,.071,collar,9)
    c=A*(D-.087)
    g.rod(c+.089*A,c-.063*A,.331,blue,8)
    g.rod(c-.064*A,c-.089*A,.262,hem,8)
    g.rod(c-.09*A,c-.092*A,.117,patina,9)
    for j,a in enumerate(circle(8,.192)):
        t=c+(cos(a)*X+sin(a)*Y)*.186-A*.078
        g.rod(t,t-.052*A,.022,nickel,6)
    # Purple load wrapping and the edge protectors from the photograph.
    suede=mat('Biga • fundes de cinta','d5d1bd',.862)
    purple=mat('Cinta • violeta','543f77',.581,.037)
    for i in [0,2,4,6]:
        alpha=i*pi/4.
        U=cos(alpha)*X+sin(alpha)*Y
        S=U.cross(A)
        q=p(alpha,1.797,.241)
        prev=None
        for t in range(13):
            a=(t-6)*.048
            line=[]
            for u in (-1.,1.):
                v=q+A*(.132*u+.023*sin(14.*a))-U*(abs(a)*.378+1.646*a*a)+S*1.783*a
                line.append(v+U*(.048+.061*cos(a*7.4)+.019*sin(t*2.547+u*.582)))
            if prev:
                g.panel(prev+line[::-1],suede)
                for u,v in zip(prev,line):g.rod(u,v,.016,hem,7)
                v1=prev[0].lerp(prev[1],.529);v2=line[0].lerp(line[1],.529)
                g.rod(v1,v2,.029,purple,8)
            prev=line
def guard(z):
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    g=Geo()
    orange=mat('Llinda • pintura gastada','bb4913',.55,.281)
    gray=mat('Llinda • cable fi','4c5358',.379,.571)
    r=rad(z)-.136
    rng=Random(1171)
    for i,a in enumerate(circle(20,-.05*pi)):
        b=a+T/20
        if i%5==0:continue
        def p(t,d=.0,dz=.0):return V(polar(*XY['X'],z+dz,r+d,t))
        v=p(a)
        for h in (.011,.583,1.073):
            g.rod(p(a,.0,h),p(b,.0,h),.022 if h>.5 else .038,rail,9)
        for t in [a,b] if i%5==4 else [a]:
            g.rod(p(t,.0,-.159),p(t,.0,1.139),.029,zinc,10)
            for h in (.083,.525,1.071):
                g.rod(p(t,.0,h-.073),p(t,.0,h+.073),.041,zinc if h<1 else orange,10)
                g.rod(p(t,-.039,h),p(t,.079,h),.018,iron,7)
            g.rod(p(t,.03,.948),p(t,-.566,.072),.013,gray,7)
        for h in (.214,.783):
            g.pipe([p(blend(a,b,j/11.),-.031+.071*sin(j*.57),h-.081*sin(j*pi/11.)) for j in range(12)],.008,gray,6)
        # Temporary steel sheets with studs on the working floor.
        for j in range(7):
            u=r-.018-j*.316
            g.sector(*XY['X'],a+.0011,b-.0011,u-.309,u,z-.011,z+.006,rail,3)
            for sgn in (a+.032,b-.032):
                t=p(sgn,u-r-.144,.008)
                g.rod(t,t+ZZ*.012,.021,iron,7)
        if i%5 in (1,4):
            for j in range(7):
                def ring(t):return p((a+b)*.5+.051*sin(t),-.329+.213*cos(t),.093+j*.0137)
                g.pipe([ring(t) for t in circle(19)],.011,orange if (i*7)%9>3 else gray,7,True)
        if i in [2,7,13,18]:
            c=p(a+.159,-.386,.017)
            g.box(c+ZZ*.124,(.424,.291,.246),iron,a)
            g.box(c+ZZ*.262,(.431,.301,.068),blue if i<11 else alert,a)
            g.rod(c+ZZ*.311-.116*XX,c+ZZ*.311+.117*XX,.018,rail,9)
    return g.make('Protecció i límit del replà',CREW,1232,1278)

def arrival(path,lug):
    z=DECKS[-1]
    guard(z)
    start=1232;end=1250
    def line(s):
        def solver(palm,seed,base):
            frames=range(start-1,end+1)
            ref=XX*(s*1.896)+ZZ*.037-YY*2.692-lug
            tracks=[]
            for f in frames:
                pose=[prop(min(f,1245.),[(q[0],q[i]) for q in path]) for i in (1,2,3,4)]
                pin=V(pose[:3])+Quaternion((0.,0.,1.),pose[3])@ref
                fist=palm[f]
                slack=min(.631,.032+.046*(pin-fist).length)+.446*ease((f-1244)*.25)
                steps=[]
                for j in range(16):
                    t=j/15.;dw=sin(t*pi)
                    steps.append(pin.lerp(fist,t)-ZZ*dw*slack+XX*s*dw*(.083+.091*sin(8*t+f*.181+s)))
                g=Geo();g.pipe(steps,.014,'Cable',9)
                g.rod(pin,pin.lerp(steps[1],.533),.027,'Cable',9)
                floor=base+V((.271*s,.221,.014))
                local=[fist.lerp(floor,j/8.)+V((.113*s,-.071,-.087))*sin(pi*j/8.) for j in range(9)]
                for j in range(31):
                    a=j*.2*pi
                    local.append(floor+XX*(1.-cos(a))*.121*s-YY*sin(a)*.181+ZZ*(.013*j/10.))
                g.pipe(local,.013,'Cable',8)
                tracks.append(g.v)
            faces=np.asarray([(t[0],t[i],t[i+1]) for t in g.f for i in range(1,len(t)-1)],dtype='i')
            role=posed('Amarra • presa lateral',np.asarray(tracks),faces,None,None,start-1,mat('Guia • poliamida','b99364',.716,.024))
            keep(role,CREW);show(role,start,end)
        return ('rhand' if s<0 else 'lhand',solver)
    for i,(x,y,angle,role,seed) in enumerate([(-2.188,-2.438,.387,'lift',24),(-2.892,-2.941,.848,'signal',28),
                        (-3.497,-2.124,1.276,'duck',30),(2.262,-2.654,-.531,'hammer',26),
                        (2.997,-2.972,-.981,'look',29),(2.451,1.794,-2.986,'duck',32),
                        (-2.175,2.782,2.611,'sight',31),(-2.828,2.078,2.128,'carry',36)]):
        p=V((x+.041,y-.015,z+.009))
        crew(p,angle,role,1.651+.031*((i*5+3)%6),start,end,seed,line(-1. if x<0 else 1.) if i in (0,3) else None)


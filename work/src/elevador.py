"""Crane erected on the 54 m nave deck in May 2024. Coordinate convention
throughout the file is absolute z except inside the slewing head. Reach and
tower module from the 710 HC-L 32/64 data sheet, 20 x 10 m anchor at the
130 m level after Liebherr Tower Crane Solutions' project report. Handrails,
ladders, cab details and rotations are a reconstruction for the film only.
"""
from creu import *
from muntatge import batch
from math import acos,atan2
from viatge import rig_controls
PIVOT=V((1.184,0.,2.301))
ARROW=53.816
HEAD=V((-6.122,0.,16.615))
ORIGIN=V((.041,-24.481,54.24))
GANTRY=V((2.407,0.,8.971))
FIX=V((-1.718,0.,3.977))
SLINGS=['712e23','db9b46','b85b34','e7a15d']
ERECT=1164
FAR=1369
YARD=MAQUINA+' / Corretges i accessos'
def level_h(t):
    return prop(t,[(1164,54.924),(1165,66.114),(1166,77.394),(1167,88.794),
                   (1168,100.794),(1169,106.494),(1170,112.194),(1171,117.894),
                   (1172,123.594),(1173,129.294),(1174,134.994),(1175,140.694),(1176,146.394),(1296,146.394),(1297,140.694),(1298,129.294),
                   (1299,117.894),(1324,117.894)])
@lru_cache(None)
def paint():
    zinc,red,green,rail,tarp,white=batch()
    yellow=mat('710 • RAL 1007','e7a236',.391,.312)
    sun=mat('710 • parcialment assolellat','f3b04c',.452,.217)
    rusty=mat('710 • patina de l’acer','ac6933',.592,.398)
    charcoal=mat('710 • antracita','303336',.451,.448)
    blue=mat('710 • blau d’acer','283d52',.378,.388)
    cobalt=mat('710 • blau nit','1d2b3a',.389,.513)
    grey=mat('710 • blocs de formigó','bcb6a9',.748,.077)
    foil=mat('710 • pantalla','efebe4',.36,.186)
    alert=mat('710 • senyal de vol','c72d21',.329,.051)
    timed(alert.node_tree.nodes.get('Principled BSDF'),7.573,'ff3511',.881)
    return yellow,sun,rusty,charcoal,blue,cobalt,grey,foil,alert,zinc,rail
def guard(g,p,q,r,metal,gap=1.417):
    axis=V(q)-V(p);p=V(p);q=V(q)
    n=max(round(axis.length/gap),1)
    for j in range(n+1):
        pos=p+axis*j/n
        g.rod(pos,pos+ZZ*1.113,r,metal,6)
    for h in [.553,1.102]:g.rod(p+ZZ*h,q+ZZ*h,r,metal,7)
    g.beam(p+ZZ*.042,q+ZZ*.042,.046,.102,metal)
def fixed_ladder(g,p,q,side=.172):
    y,s,_,iron,blue,cobalt,_,_,_,zinc,rail=paint()
    n=max(1,round((q-p).length/.302))
    for i in (-1.,1.):g.rod(p+XX*i*side,q+XX*i*side,.027,iron,6)
    for j in range(n):
        v=p.lerp(q,j/n)
        g.rod(v+XX*side,v-XX*side,.021,rail,6)
def mast(first,last):
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    g=Geo(ORIGIN)
    for i in [-1,1]:
        g.box((i*1.204,.0,.122),(.571,6.973,.258),iron)
        for j in [-1.,1.]:
            g.box((i*1.2,j*1.2,.277),(.69,.69,.133),rail)
            for u in [-1.,1.]:
                for v in [-1.,1.]:
                    g.cyl(i*1.2+.263*u,j*1.2+.262*v,.297,.423,.051,rust,6)
                    g.cyl(i*1.2+.263*u,j*1.2+.262*v,.385,.441,.029,iron,8)
            g.beam((i*1.2,2.911*j,.253),(i*1.2,1.2*j,2.446),.176,.212,iron)
    g.box((0,0,.229),(1.938,2.777,.158),zinc)
    g.make('Bastidor • coberta',YARD,1164,FAR)
    rng=Random(768)
    for k in range(16):
        bottom=ORIGIN.z+.354+k*5.7
        ztop=bottom+5.7
        start=next(t for t in range(1166,1177) if level_h(t)>ztop-.1) if k>=4 else 1165+k//2
        end=next((t for t in range(1297,FAR+1) if level_h(t)<ztop-.1),FAR)
        if end<=first or start>last:continue
        g=Geo((ORIGIN.x,ORIGIN.y,bottom))
        for j in range(4):
            a=j*pi/2
            U=V((cos(a),sin(a),0.));V0=V((-sin(a),cos(a),0.))
            h=1.2*U
            p=h-V0*1.2
            q=h+V0*1.2
            g.beam(p,p+ZZ*5.7,.225,.225,y)
            for u in [.0,2.85,5.7]:
                g.beam(p+ZZ*u,q+ZZ*u,.107,.119,s if k%7==3 else y)
            g.beam(p+ZZ*.134,q+ZZ*2.847,.103,.114,y)
            g.beam(q+ZZ*2.855,p+ZZ*5.571,.103,.114,y)
            for z in (.084,5.616):
                g.box(p+ZZ*z,(.316,.313,.157),s if k%5==1 else y)
                g.rod(p+ZZ*z+U*.112,p+ZZ*z+U*.21,.057,iron,9)
            # Wind sensor feeds and internal supply cables
            if j==2:
                for z in [.183,4.878,5.514]:
                    g.rod(p+ZZ*z-U*.311,p+ZZ*z,.041,zinc)
                g.rod(p-U*.27,p-U*.27+ZZ*5.7,.053,iron,8)
            if j==0 and k in (5,8,11,14):
                g.rod(p+ZZ*2.35,p+ZZ*4.463,.037,rail,6)
                g.rod(p+ZZ*4.119,p+U*.291+ZZ*4.119,.053,blue)
                g.sphere(p+U*.264+ZZ*4.144,(.091,.091,.142),alert,7,5)
        for u in (-1.,1.):
            g.box((u*.687,.0,.061),(.817,2.166,.095),zinc)
            g.rod((u*.532,-.406,.154),(u*.532,-.406,1.256),.023,rail,6)
        j=1. if k%2 else -1.
        fixed_ladder(g,V((.0,.421*j,.08)),V((.0,-.421*j,5.78)))
        g.rod((.331,.421*j,.08),(.331,-.421*j,5.78),.022,blue,6)
        g.make('Fust • 24 HC %02d'%(k+1),YARD,start,end,arrival=.673 if k<2 and first<start else 0)
    # Brace girders tie into two of the vertical spines. Access via a narrow
    # protected catwalk on an independent run at the outboard edge.
    if first>1295:return
    g=Geo((ORIGIN.x,ORIGIN.y,129.682))
    for sgn in (-1.,1.):
        p=V((1.526*sgn,.0,0.));q=V((4.85*sgn,20.047,0.))
        for d in [-.324,.324]:
            g.beam(p+ZZ*d,q+ZZ*d,.38,.063,zinc)
        g.beam(p,q,.114,.626,blue)
        for j in range(8):
            a=p.lerp(q,j/8.)
            b=p.lerp(q,(j+1)/8.)
            c=V((-b.x,b.y,0))
            g.beam(a,V((.0,b.y,.0)),.194,.389,zinc)
            g.beam(b,c.lerp(b,.5),.144,.386,rail)
            for d in [-.155,.155]:
                g.box(a+XX*d,(.056,.081,.625),rail)
            for t in [-.226,.226]:
                g.rod(a+ZZ*t-XX*.126,a+ZZ*t+XX*.126,.048,iron,7)
        g.box(q,(1.053,.846,1.879),blue)
        for d in [-.724,.724]:g.rod(q+ZZ*d-YY*.411,q+ZZ*d-YY*.539,.125,y,6)
        g.beam(p+XX*.3*sgn,p+YY*1.419,.318,.453,y)
    for j in range(4):
        U=V((cos(j*pi/2),sin(j*pi/2),0))
        V0=V((-U.y,U.x,0))
        g.beam((U+V0)*1.536,(U-V0)*1.536,.318,.393,y)
    g.box((.0,10.638,.482),(1.72,18.683,.107),zinc)
    for sgn in [-1.,1.]:
        guard(g,(sgn*.794,1.288,.53),(sgn*.794,19.082,.53),.028,rail)
        for j in range(20):
            for d in [.324,.812]:
                z=.53+d
                g.rod((sgn*.79,1.298+.882*j,z),(sgn*.79,2.18+.882*j,z+.227),.009,blue,4)
    g.make('Biga de travada • planta 130',YARD,1174,1297)
def sheave(g,p,d,r,n=14):
    y,s,_,iron,blue,cobalt,_,_,_,zinc,rail=paint()
    g.rod(p-YY*d,p+YY*d,r,iron,n)
    for a in [-1.,1.]:
        g.rod(p+YY*d*a,p+YY*(d+.033)*a,1.078*r,rail,n)
        g.rod(p+YY*d*a,p+YY*(d+.072)*a,r*.441,y,9)
def frame_head(swivel):
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    g=Geo()
    g.cyl(.0,.0,-.191,.316,1.727,y,40)
    g.cyl(.0,.0,.267,.814,1.691,iron,48)
    g.hoop(.0,.0,.717,1.671,.092,zinc,40,7)
    for j,a in enumerate(circle(36)):
        g.cyl(1.623*cos(a),1.623*sin(a),.12,.37,.058,iron,6)
    for k in [-1.,1.]:
        g.box((-2.62,k*1.089,.99),(10.611,.269,.799),blue)
        g.box((-2.62,k*1.127,1.407),(10.991,.443,.076),cobalt)
        g.box((-1.862,k*1.938,1.278),(8.174,1.403,.119),iron)
        guard(g,(-4.163,k*2.54,1.337),(2.008,k*2.54,1.337),.021,rail)
        p=V((-1.363,k*1.013,1.458))
        q=HEAD+YY*.712*k
        g.beam(p,q,.313,.327,blue)
        g.beam((-7.147,k*1.031,1.41),q,.194,.207,iron)
        for j in range(10):
            a=p.lerp(q,j*.1);b=p.lerp(q,(j+1)*.1)
            g.rod(a,b-YY*2*b.y,.065,cobalt)
            if k>0:g.rod(b,b-YY*2*b.y,.056,blue)
        g.beam(p+ZZ*.399,PIVOT+YY*.951*k,.227,.229,cobalt)
        g.beam(p,PIVOT+YY*.954*k,.211,.292,cobalt)
        g.beam(p+ZZ*.376,p.lerp(q,.34),.211,.243,cobalt)
        g.beam(p.lerp(q,.392),GANTRY+YY*.892*k,.123,.214,cobalt)
        g.rod(PIVOT+YY*.952*k,PIVOT+YY*1.101*k,.227,iron,12)
        # Counterweights with stepped retaining hardware and lifting eyes.
        for j in range(6):
            g.box((-6.721,k*1.106,.569+.617*j),(2.393,2.147,.587),cement)
            for t in [-1.,1.]:
                g.box((-6.721+.742*t,k*2.139,.599+.617*j),(.173,.122,.313),zinc)
        g.beam((-7.919,k*1.36,.312),(-7.919,k*1.36,4.323),.193,.244,cobalt)
    for j in range(45):
        p=V((-1.363,.0,1.458)).lerp(HEAD,j/45)
        g.rod(p+YY*.289,p-YY*.289,.021,rail,6)
    for q in (-.301,.301):g.beam((-1.363,q,1.458),HEAD+YY*q,.043,.024,rail)
    sheave(g,HEAD,.783,.469)
    sheave(g,GANTRY,.412,.271)
    for x in [-3.312,-5.175]:
        sheave(g,V((x,.0,2.38)),1.018,.834,20)
        for j in range(17):
            g.rod((x,-.973+j*.113,2.38),(x,-.918+j*.113,2.38),.879,zinc,17)
    # Narrow, outward-facing glazed cab in the characteristic grey, white & ochre.
    g.box((1.812,-1.926,1.119),(4.24,1.551,.271),blue)
    g.box((1.915,-1.917,1.567),(3.928,1.473,.74),y)
    g.box((1.932,-1.917,2.433),(3.931,1.479,1.119),foil)
    g.box((2.864,-1.944,3.281),(1.981,1.496,1.885),'Glass')
    g.box((1.167,-1.944,3.497),(1.549,1.464,1.48),foil)
    g.box((1.969,-1.944,4.288),(4.107,1.611,.179),blue)
    for x in [1.858,3.029,3.854]:
        g.beam((x,-2.705,2.361),(x,-2.705,4.221),.073,.077,cobalt)
    for d in [-1.,1.]:
        g.box((3.838,-1.936+d*.741,3.461),(.082,.087,1.673),cobalt)
    for j in range(7):g.box((.762+j*.082,-2.702,3.114),(.026,.063,.336),zinc)
    g.box((1.628,1.214,2.192),(2.24,.128,.967),blue)
    g.rod(HEAD+ZZ*.236,HEAD+ZZ*1.233,.038,iron)
    g.sphere(HEAD+ZZ*1.314,(.142,.142,.197),alert,8,6)
    g.sphere((-7.263,.0,4.169),(.131,.137,.167),alert,8,6)
    g.make('Torreta, cabina i llast',MAQUINA,ERECT,FAR,parent=swivel)
def boom(swivel):
    # The pivot remains horizontal, only the jib moves around this line.
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    arrow=empty('Fletxa  •  radi de 55 m',MAQUINA,PIVOT);arrow.parent=swivel
    g=Geo()
    def w(u):return prop(u,[(0,.626),(3.,.996),(39.,1.027),(49.,.997),(ARROW,.337)])
    def station(u):
        d=w(u)
        return [V((u,d,0)),V((u,d*.901,1.911*d)),V((u,-d*.901,1.911*d)),V((u,-d,.0))]
    spans=[0.,8.507,18.867,29.227,39.587,49.947,ARROW]
    for i,(u,v) in enumerate(zip(spans,spans[1:])):
        n=max(3,round((v-u)/1.417))
        c=y if i>=1 else blue
        for step in range(n):
            x=blend(u,v,step/n);xx=blend(u,v,(step+1)/n)
            a=station(x);b=station(xx)
            for j in range(4):
                l,r0=a[j],a[(j+1)%4]
                m,t=b[j],b[(j+1)%4]
                g.beam(l,m,.118,.138,c)
                g.rod(l,r0,.047,blue if i==0 else y,7)
                e,f=(l,t) if (j+step)%2 else (r0,m)
                g.rod(e,f,.054 if j%2==0 else .042,c if step%3 else s,7)
                if step==0:
                    g.beam(l-XX*.14,l+XX*.14,.18,.196,cobalt if i==0 else rust)
                    g.rod(l-YY*.119,l+YY*.119,.057,iron,7)
        # Inner catwalk and pulleys along the boom.
        for j in [-1.,1.]:
            g.beam((u,.261*j,.158),(v,.261*j,.158),.067,.052,iron)
        for j in range(round((v-u)/.327)):
            x=u+j*.327
            g.rod((x,-.275,.148),(x,.275,.148),.016,rail,6)
    for side in [-1.,1.]:
        g.rod((0,side*.404,.0),(.041,side*1.071,.0),.274,cobalt,12)
        g.rod((0,side*1.083,.0),(0,side*1.154,.0),.111,zinc,9)
        g.box((ARROW-.349,side*.438,.12),(.927,.057,1.048),cobalt)
        g.rod((0,.327*side,.841),(ARROW,.327*side,.246),.019,iron)
        g.rod((39.587,.891*side,1.806),(39.587,.519*side,3.091),.077,iron)
        g.rod((38.539,.864*side,1.774),(39.587,.519*side,3.091),.057,cobalt)
        for k in [1.361,2.254,3.247,5.419]:
            g.rod((k,side*.872,.0),(k,side*.874,.119),.057,rail)
    sheave(g,V((ARROW-.277,.0,.047)),.394,.449)
    sheave(g,V((39.587,.0,3.091)),.542,.307)
    g.sphere((ARROW,.0,.837),(.173,.186,.179),alert,9,6)
    g.make('Ploma de gelosia, passarel·la i politges',MAQUINA,ERECT,FAR,parent=arrow)
    return arrow

def wire(swivel,p0,p1,times,r,m,tag):
    # p0 and p1 are in the turntable coordinates. Quaternions are unwrapped
    # before interpolation, including when a pair of lines is nearly vertical.
    g=Geo();g.cyl(.0,.0,.0,1.,r,m,7)
    o=g.make(tag,MAQUINA,ERECT,FAR,parent=swivel)
    loc=[];rot=[];length=[];prior=None
    for t,z,theta,d,h,k in times:
        p,q=p0(t,theta),p1(t,theta)
        line=q-p
        a=line.to_track_quat('Z','Y')
        if prior and a.dot(prior)<0:a.negate()
        prior=a
        loc.append((t,p));rot.append((t,a));length.append((t,line.length))
    o.rotation_mode='QUATERNION'
    anim(o,'location',loc);anim(o,'rotation_quaternion',rot);anim(o,'scale',length,index=2)
    return o
def fall(swivel,times):
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    # The live end of the fall is a child of the hook trolley, not the jib.
    # The latter rotates in the vertical plane as well as the horizontal.
    trolley=empty('Politja a la punta del braç',MAQUINA);trolley.parent=swivel
    anim(trolley,'location',[(t,(d,.0,PIVOT.z+ARROW*sin(theta))) for t,z,theta,d,h,k in times])
    g=Geo()
    g.box((0.,0.,-.256),(1.317,.947,.241),y)
    g.box((.0,.0,-.413),(.917,.732,.117),iron)
    for sign in [-1.,1.]:
        g.rod((.117,.228*sign,.743),(.476,.391*sign,-.261),.067,y,8)
    g.make('Capsal i limitador',MAQUINA,ERECT,FAR,parent=trolley)
    g=Geo()
    for i in [-1.,1.]:
        for j in [-1.,1.]:
            g.cyl(.324*i,.165*j,-1.,-.001,.0243,iron,7)
    chain=g.make('Quatre ramals • acer',MAQUINA,ERECT,FAR,parent=trolley)
    anim(chain,'scale',[(t,PIVOT.z+ARROW*sin(theta)+z-h) for t,z,theta,d,h,k in times],index=2)
    hook=empty('Aparell d’elevació • 64 t',MAQUINA);hook.parent=swivel
    anim(hook,'location',[(t,(d,.0,h-z)) for t,z,theta,d,h,k in times])
    g=Geo()
    for j in [-1.,1.]:
        sheave(g,V((.0,.165*j,.0)),.13,.336)
        g.box((.0,.359*j,-.242),(.921,.079,.991),y)
        for n in range(4):
            a=-.718+.202*n
            g.beam((-.441,.421*j,a),(.433,.421*j,a+.197),.018,.099,iron)
        g.rod((0,.498*j,.0),(0,.346*j,.0),.114,rail,10)
    g.rod((0,.0,-.57),(0,.0,-.856),.316,iron,14,.214)
    g.cyl(.0,.0,-.947,-.789,.187,rail,14)
    g.cyl(.0,.0,-1.065,-.901,.105,iron,11)
    g.make('Pasteca • aixecament',MAQUINA,ERECT,FAR,parent=hook)
    sling=empty('Punt d’eslinga • gir lliure',MAQUINA,(0.,0.,-1.331));sling.parent=hook
    anim(sling,'rotation_euler',[(t,k) for t,z,theta,d,h,k in times],index=2)
    g=Geo()
    shape=[(.0,.0,.374),(.0,.0,.213),(-.167,.0,.071),(-.186,.0,-.084),(-.117,.0,-.176),(.0,.0,-.211),(.128,.0,-.166),(.195,.0,-.08),(.193,.0,.072)]
    g.pipe(shape,.072,iron,9,False)
    g.rod((.0,.0,.189),(.175,.0,.023),.029,rail,8)
    g.rod((.0,-.065,.183),(.0,.066,.183),.052,rail,9)
    g.make('Ganxo giratori',MAQUINA,ERECT,FAR,parent=sling)
    return sling
def machine(path,first,last):
    # WORLD xyz at the *inside* of the hook. Resample positions, not angles,
    # at the shutter centre and either side. Roll-off at the luff limit is
    # explicitly checked before accepting any payload track.
    if last<1167 or first>=FAR:return None
    mast(first,last)
    if last<ERECT:return None
    p=sorted(path)
    assert min(np.diff([s[0] for s in p]))>0.,'duplicate crane commands'
    az=None;times=[]
    start=max(first-1,ERECT-1);stop=min(last+1,FAR)
    fs=sorted(set([k/4. for k in range(start*4,stop*4+1)]+[row[0] for row in p if start<=row[0]<=stop]))
    for f in fs:
        h0=level_h(f)
        x,y,z,rot=[prop(f,[(row[0],row[i]) for row in p]) for i in range(1,5)]
        d=hypot(x-ORIGIN.x,y-ORIGIN.y);a=atan2(y-ORIGIN.y,x-ORIGIN.x)
        if az is not None:a=az+((a-az+pi)%T-pi)
        az=a;z+=1.331
        assert 3.84<d<55.01,(f,d)
        q=acos(clamp((d-PIVOT.x)/ARROW))
        clearance=h0+PIVOT.z+ARROW*sin(q)-z
        assert clearance>1.39,(f,d,clearance)
        times.append((f,h0,q,d,z,rot-a))
    swivel=empty('Gir • 710 HC-L',MAQUINA,(ORIGIN.x,ORIGIN.y,.0))
    anim(swivel,'location',[(t,z) for t,z,q,d,h,k in times],index=2)
    anim(swivel,'rotation_euler',[(t,prop(t,[(r[0],r[4]) for r in p])-k) for t,z,q,d,h,k in times],index=2)
    frame_head(swivel)
    arrow=boom(swivel)
    anim(arrow,'rotation_euler',[(t,-q) for t,z,q,d,h,k in times],index=1)
    y,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    g=Geo()
    g.cyl(.0,.0,-.92,-.177,1.623,y,28)
    g.box((.0,.0,-.663),(2.791,2.798,.217),iron)
    o=g.make('Suport del bloc',YARD,ERECT,FAR)
    anim(o,'location',[(t,(ORIGIN.x,ORIGIN.y,z)) for t,z,q,d,h,k in times])
    def A(t,theta):return HEAD
    def B(t,theta):return PIVOT+Quaternion((0.,1.,0.),-theta)@V((39.587,0.,3.091))
    def C(t,theta):return PIVOT+Quaternion((0.,1.,0.),-theta)@V((ARROW-.277,.0,.264))
    def D(t,theta):return GANTRY
    def shift(v,x):return lambda t,q:v(t,q)+YY*x
    def interp(v,w,f):return lambda t,q:v(t,q).lerp(w(t,q),f)
    for sgn in [-1.,1.]:
        for j in [0,1]:
            u=shift(A,sgn*(.367+.104*j));v=shift(B,sgn*(.253+.104*j))
            wire(swivel,u,interp(u,v,.47),times,.031,iron,'Tirant múltiple')
        pole=shift(A,.406*sgn);pin=shift(B,.286*sgn)
        wire(swivel,interp(pole,pin,.468),interp(pole,pin,.511),times,.109,cobalt,'Tensor')
        wire(swivel,interp(pole,pin,.511),pin,times,.034,rail,'Tirant')
        wire(swivel,pin,shift(C,.26*sgn),times,.032,iron,'Tirant de punta')
        wire(swivel,shift(D,sgn*.337),shift(C,sgn*.277),times,.024,iron,'Cable')
    return fall(swivel,times)


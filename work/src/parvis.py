"""Outer court. Block corners, masonry huts, historic street edges and work sheds."""
from portal import *
from groves import fields,renew_trees,grow
COURT='02 • Recinte/01   Obrador'
RIG='05 • Naixement/03   Bastides'
def escola(x,y,ang,start,end):
    # 1909 school. Ruled, alternating convex and concave brick surface, length 20 m.
    from teulades import local
    tiles,plaster,bricks,zinc,oak=local()
    bed=pbr('Teulada • esquena de les Escoles','806758','grey_plaster_02',2.227,.577,.015,.637,.321)
    lime=pbr('Teulada • antiga maó','765b45','brick_wall_001',1.976,.587,.013,.784,.55)
    g=Geo((x,y,.077),ang);steps=120
    rng=Random(1909)
    def point(s,u,v):
        return ((u-.5)*20.25,s*(4.673+.561*cos(6*pi*u)*(.07+.93*v)),v*(3.855+s*.792*cos(6*pi*u)))
    for sign in [-1,1]:
        for j in range(steps):
            a,b=j/steps,(j+1)/steps
            p0=point(sign,a,0);p1=point(sign,b,0);q0=point(sign,a,1);q1=point(sign,b,1)
            g.panel([p0,p1,q1,q0],bricks[3])
            g.rod(q0,q1,.084,tiles[6],6)
            gm=point(0,a,1);gn=point(0,b,1)
            g.panel([q0,q1,gn,gm],lime if sign>0 else bed)
            if sign>0:g.rod(gm,gn,.052,tiles[2],6)
            if j%2==0:g.rod(q0,gm,.012,bed,5)
            for i in range(17):
                u=i/17.
                a0=V(q0).lerp(V(gm),u);a1=V(q1).lerp(V(gn),u)
                b0=V(q0).lerp(V(gm),u+.0546);b1=V(q1).lerp(V(gn),u+.0546)
                if rng.random()<.19:
                    v=V((0,0,.006))
                    g.panel([a0+v,a1+v,b1+v,b0+v],rng.choice([bed,lime,'987960','a07e63','94694d']))
            g.rod((q0[0],q0[1],q0[2]-.168),(q1[0],q1[1],q1[2]-.168),.061,'8d5d43',6)
        g.panel([point(-1,sign*.5+.5,0),point(1,sign*.5+.5,0),point(1,sign*.5+.5,1),point(-1,sign*.5+.5,1)],'Terracotta')
        for j in range(13):
            u=(j+.5)/13
            p=V(point(sign,u,0));q=V(point(sign,u,1))
            if j in (1,6,11):
                g.box((q.x,(q.y+p.y)*.5+sign*.205,1.141),(1.116,.363,2.287),'Timber')
            else:
                g.box((q.x,(q.y+p.y)*.5+sign*.194,1.857),(.911,.298,1.507),'Glass')
                for h in [1.16,1.788,2.621]:
                    g.box((q.x,(q.y+p.y)*.5+sign*.361,h),(.965,.129,.081),'Ochre')
                g.box((q.x,(q.y+p.y)*.5+sign*.36,1.857),(.056,.079,1.482),'Formwork')
    return g.make('Escoles • ruled brick and Catalan vault',COURT,start,end)
def closeground(a=1,b=1441,modern=False,west=False):
    # Grade disturbed soil with hard packed wear, service routes and site wall.
    from milieu import dusty
    rng=Random(8125);g=Geo();n=188
    start=None
    for j in range(n+1):
        y=-57.32+110.15*j/n
        row=[]
        for i in range(n+1):
            x=-60.75+122.667*i/n
            h=-.061+.047*sin(x*.51+.583*y)*cos(y*.295)+.029*sin(x*2.134-.489*y)+rng.uniform(-.047,.041)
            if abs(x)<38 and abs(y)<34:h*=.396
            if modern:h=-.037+.013*sin(x*1.21+y*.831)
            row.append((x,y,h+level(x,y)))
        z=g.verts(row)
        if start is not None:
            for i in range(n):
                w=g.v[z+i]
                n1=sin(.221*w[0]+1.287)*cos(.187*y-.076*w[0])+.147*sin(.879*w[0]+.159*y)
                m=dusty('Site soil') if not modern else 'Paving'
                if modern:m='Paving' if (abs(w[0])>40 or y>39) else 'Ochre'
                g.fc((start+i,start+i+1,z+i+1,z+i),m,True)
        start=z
    ob=g.make('Passeig • grade',COURT,a,b)
    if west:
        from rasants import excavation
        excavation(ob,COURT)
    if not modern:
        g=Geo()
        g.cyl(0,23.5,-.48,.934,19.992,'Terracotta',38)
        g.box((0,15,.444),(39.621,17.281,.964),'Mortar')
        g.cyl(0,23.5,.93,.974,19.921,CUT,38)
        for j in range(10):
            d=4.17-.416*j
            g.box((0,3.021+j*.407,j*.091),(19.1,.416,.246),EARLY)
        for j in range(6):
            x=(j-2.5)*2.923
            g.box((x,22.566,1.463),(1.39,2.084,.921),'Formwork')
            g.box((x,22.566,1.963),(1.51,2.19,.128),'Timber')
        g.make('Coberta de la cripta',COURT,a,b)
def parc(year):
    era='historic' if year<=1934 else 'early' if year<1978 else 'late'
    if 'void' not in args:
        land(era=era,charted=True)
        fabric(era,2190 if year>1934 else 1755,modernise=True)
        avenues(era,year>1934,True)
        if year<=1934:fields('01 • Barcelona/05   Horts particulars')
        renew_trees()
        from teixit import streets,pedestrians
        from provenca import corner
        corner(era)
        streets(era);pedestrians(era)
        from barris import places
        places(era)
        if era=="historic":
            from horts import abans,textura
            abans();textura()
    closeground(modern=year>1977,west=year==1977)
    if 1954<=year<=2009:
        from coberts import pati as schoolyard
        schoolyard(COURT)
    escola(-30.1,-46.21,.013,fr(1909),fr(2002))
    if year>1990:escola(-56.1,-37.41,pi/2+.011,fr(2002),1441)
def rim(a,b):
    g=Geo()
    rr=Random(733)
    for origin,theta,L,gate in [((53.71,.21,0),pi/2,89.36,0),((-53.557,-3.191,0),-pi/2,93.891,22.73),((0,-53.845,-.143),0,91.343,-14.117),((0,49.31,0),pi,92.76,-31.67)]:
        g.frame(origin,theta)
        for i in range(int(L/3.46)):
            x=-L/2+i*3.46
            if abs(x-gate)<5.19:continue
            g.box((x,0,1.013),(.491,.52,2.13),DARK)
            g.box((x+1.726,0,.466),(3.481,.298,.934),'Terracotta')
            for j in range(12):
                x0=x+(j+.58)*.283
                h=rr.uniform(1.044,1.169)
                g.box((x0,0,h*.5+.919),(.264,.105,h),'Timber' if j%3==1 else 'Formwork')
            for h in [1.24,1.776]:
                g.box((x+1.694,-.101,h),(3.61,.123,.131),'Timber')
        for s in (-1,1):
            g.box((s*(L*.5+2.845),2.493,1.008),(7.892,.433,2.116),EARLY,pi*.25*s)
    g.make('Tanca del solar',COURT,a,b)
def oldward():
    age_period()
    rim(262,576)
    rng=Random(834)
    for i,(x,y,w,d,ang) in enumerate([(-38.723,35.108,23.633,11.542,.047),(14.338,-47.94,17.89,9.643,pi),(-37.711,-22.31,13.513,7.333,pi/2),(-8.327,-22.43,17.33,8.36,pi),(22.88,-35.139,14.99,7.551,pi*.5)]):
        shed(COURT,x,y,w,d,rng.uniform(3.42,5.15),229 if i<3 else 344,527,ang)
    for j,(x,y,a) in enumerate([(26.105,-22.39,pi/2),(15.08,-15.541,pi*.34),(46.118,15.94,pi/2),(24.637,3.961,-.035),(-12.224,-8.61,.33),(48.932,-28.41,.11)]):
        benches(COURT,x,y,270,448+j*13,a)
    g=Geo()
    for i in range(61):
        x=rng.uniform(-37,41);y=rng.uniform(-39.32,32.11)
        if (y>6 and abs(x)<23.7) or (x>26 and abs(y)<21.3):continue
        if i%4==1:
            mound(g,x,y,rng.uniform(2.7,4.521),rng.uniform(1.281,3.74),rng.uniform(.655,1.71),rng.random()*pi,rng.choice(['Site soil','Cut','Quarry floor']))
        else:
            g.frame((x,y,0),rng.random()*.26-.132)
            for j in range(rng.randint(8,21)):
                w=rng.uniform(.731,1.397)
                g.roughblock((j%4-1.5)*1.28,((j//4)%2-.5)*.892,.232+.47*(j//8),w,.817,.468,.021,rng.choice(DRESSED),.017)
            g.frame()
        chips(g,x,y,.037,6.762,4.112,29,.165,'Rough • 1')
    for i in range(163):
        x=47.094+rng.uniform(-1.909,2.112);y=rng.uniform(-29.36,21.9)
        chips(g,x,y,.011,1.248,.714,11,.088,'Rough • 0')
    g.make('Stone cutting racks',COURT,262,546)

    cart(COURT,359,437,(46.576,-25.123,.066),(46.576,16.136,.066),1893,rails=False)
    cart(COURT,440,517,(46.576,-24.146,.066),(46.576,16.136,.066),1893,rails=False)
    cart(COURT,306,419,(-41.366,-30.153,.034),(35.281,-30.153,.034),1898)
    for a,b in [(359,437),(440,517)]:
        transit(COURT,(46.561,-26.859,.042),(46.561,14.109,.042),a,b,VEST,1.734,'haul',8,cap='554234')
    for i in range(52):
        x=rng.uniform(-36.86,25.761);y=rng.uniform(-42.49,3.98)
        if i%2==1:x=44.846+rng.uniform(0,.886);y=rng.uniform(-19,18)
        a=rng.randint(291,471)
        if x>44.5 and y<0 and a<322:a+=41
        transit(COURT,(x,y,.042),(x+rng.uniform(-.226,.251),y+rng.uniform(-12.391,12.337),.039),a,a+rng.randrange(36,88),rng.choice([SAPPER,VEST,'man-in-gray-suit',VEST]),rng.uniform(1.605,1.827),'walk')
    transit(COURT,(50.44,-39.32,.041),(49.19,39.61,.048),279,387,'horse-cart',2.087,'trot',11)
def sangla(code,k,cat,modern=False):
    if code=='N' and not modern:
        from andami import timber_floor
        return timber_floor(k,cat)
    # Rope platforms climbing each belfry on successive putlogs. Upper deck bears the derrick.
    name,rot,places,n,body,trim,smoke=CASES[code]
    _,x,y,h=places[k]
    rng=Random(261+k)
    wood='Steel' if modern else 'Timber'
    rope='Cable' if modern else 'Rope'
    zb=32 if code=='N' else 30
    steps=round((h-zb)/5.26)
    for j in range(steps):
        za=blend(zb,h,j/steps);ze=blend(zb,h,(j+1)/steps)
        rx,ry=bellsize(code,k,za)
        rx+=.791;ry+=.791
        a=round(lift(code,k,za))-5
        b=max(a+4,round(lift(code,k,min(ze+4.213,h)))+3)
        origin=(x,y,za)
        g=Geo(origin,rot)
        for t in range(2):
            zz=t*(ze-za)*.482
            for i,theta in enumerate(circle(12)):
                if k in (0,2) and cos(theta)>.52:continue
                if k in (1,3) and cos(theta)<-.52:continue
                a0=theta-pi/12;a1=theta+pi/12
                def p(a,h,d=0):return (cos(a)*(rx+d),sin(a)*(ry+d),zz+h)
                for d in [-.973,-.612,-.247,.094,.342]:
                    m=wood if d==.34 else 'Formwork'
                    g.beam(p(a0,.023*(d+.174),d),p(a1,.019*(d+.191),d),.357 if d<.3 else .283,.082,m)
                g.rod(p(a0,0,.43),p(a0,2.859,.164),.061,wood,7)
                bay=(code=='N' and k==0 and j==3 and t==1 and i in (8,9))
                if not(bay and i==9):g.rod(p(a0,1.,.394),p(a1,1.,.394),.034,rope,5)
                g.rod(p(a0,-.159,.551),p(a0,-.157,-1.571),.081,wood,7)
                g.rod(p(a0,-.177,.392),p(a0,-1.289,-1.141),.062,wood,7)
                if (i+j)%2 and not bay:g.rod(p(a0,.061,.437),p(a1,2.49,.16),.048,wood,6)
                if t==1 and i%4==j%4 and not bay:g.box(p(theta,.28,-.518),(.523,.47,.484),CUT,theta)
        g.make('Hoisting floor • '+str(j+1),cat,a,b)
        if code=='N':
            from treball import labor
            labor(cat,code,k,j,x,y,rx,ry,rot,za,ze,a,b,modern)
        elif (j+k)%2==0 or j>=steps-2:
            pos=points2(x,y,rot,(0,-ry+.185,za+.117))
            player(cat,pos,pi+rot+.149,'tend' if j%4 else 'chisel',rng.choice([WORK,WOMAN]) if modern else rng.choice([VEST,SAPPER]),1.708,a,b,13)
def scaffoldold():
    from fusters import erect as scaffold,access
    access(RIG)
    for i in [-1,1]:
        scaffold(RIG,(42.166,i*11.89,0.),pi*.5,13.813,26.84,263,297,340,2.835,False,True)
        scaffold(RIG,(33.17,i*19.842,0.),pi if i>0 else 0,11.841,35.96,272,322,350,2.771,False,True)
        scaffold(RIG,(27.129,i*9.23,.0),-pi/2,17.22,32.15,263,316,352,2.947,False,False)
        derrick(RIG,42.08,i*20.63,.062,8.136,12.47,270,334 if i>0 else 328,-i*1.981,.657,False,27,1.092,7.474,'Horse gin')
    scaffold(RIG,(42.195,.014,.06),pi/2,10.552,36.74,276,341,362,2.761,False,True)
    for k in range(4):sangla('N',k,RIG)
    from pescant import spine
    spine(RIG)


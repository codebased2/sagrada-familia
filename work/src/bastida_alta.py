"""Cantilevered floors behind the perimeter mesh and four scalloped catch nets.
Comparable views: geometry/refs/details/cross8.jpg and cross11.jpg. The actual
dates within which pieces of the scaffold went up and came down are estimated."""
from elevador import *
from tetramorf import protective
from performance import play
PONTO=FORT+' / Replans'
SCREEN=FORT+' / Lones i xarxes'
PEOPLE13=FORT+' / Treballadors'
baycount=20
origin=V((*XY['X'],.0))
STEP=1.963
DECKS=[130.336+j*STEP for j in range(17)]
def rad(z):
    return prop(z,[(128,7.807),(130.3,7.515),(138.477,6.691),(145.234,6.244),(153.571,5.581),(158.391,5.185),(163.573,4.793)])
def outer(a,z,d=.0):return V(polar(.0,.0,z,rad(z)+d,a))
def fabric():
    m=mat('Cim • malla prima','766a57',.793)
    nt=m.node_tree
    tex=nd(nt,'ShaderNodeTexCoord',-791,-28)
    gate=noise(nt,tex.outputs['Object'],7.092,-531,-116,3.467,.612,.149)
    fold=ramp(nt,gate,[(.148,(.137,.137,.137)),(.426,(.227,.227,.227)),(.649,(.312,.312,.312)),(.837,(.518,.518,.518))],-279,-34)
    bs=nt.nodes.get('Principled BSDF');edge(nt,fold,bs.inputs['Alpha'])
    bs.inputs['Sheen Weight'].default_value=.364
    return m
def drape(g,a,b,z,hgt,rng,m):
    def pt(u,v):
        t=blend(a,b,u);h=z+v*hgt
        d=.038+.041*sin(pi*u)+.063*sin(2*pi*v+.52)*sin(pi*u)
        d+=rng.uniform(-.014,.014)+sin(3*u*pi+v*3.)*.016
        return outer(t,h,d)
    last=None
    for i in range(6):
        row=[pt(j/6.,i/5.) for j in range(7)]
        if i==0 or i==5:g.pipe(row,.012,'b9bbab',5)
        if last is not None:
            for j in range(6):g.panel([last[j],last[j+1],row[j+1],row[j]],m)
        last=row
def valance(g,a,b,z,m,rng):
    # Light skirts fixed with small shackles at each node. The outboard arc
    # sags between props, ending in a white hauling cord.
    y,s,_,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    def p(u,v):
        t=blend(a,b,u)
        length=2.013+.231*sin(t*3+.67)
        d=.023+v*length
        h=z+(.099-.548*sin(pi*v))*v+.704*v**1.783-(.061+.268*v)*sin(pi*u)**1.491
        return outer(t,h,d)
    g.rod(p(0,0),p(0,1),.028,rail,7)
    g.rod(outer(a,z-.918),p(0,.739),.021,zinc,7)
    prev=None
    for j in range(6):
        line=[p(i/10.,j/5.) for i in range(11)]
        if j==5:g.pipe(line,.023,'eae4d1',7)
        if j>0:
            for i in range(10):
                g.panel([prev[i],prev[i+1],line[i+1],line[i]],m)
        prev=line
    g.sphere(p(0,1),(.061,.061,.044),iron,7,4)
def prep(j):
    return [1167,1168,1171,1174,1178,1200,1201,1203,1204,1207,1209,1211,1215,1218,1222,1225,1227][j]
def scaffold(first,last):
    if first>1291:return
    rng=Random(162721)
    m=protective();skirt=fabric()
    zinc,red,green,rail,tarp,white=batch()
    y,s,rust,iron,blue,cobalt,cement,foil,alert,_,_=paint()
    for j,z in enumerate(DECKS):
        top=j==len(DECKS)-1
        h=.113 if top else STEP
        if last<prep(j) or (j>=14 and first==1162):continue
        for segment in range(4):
            g=Geo(origin);w=Geo(origin)
            start=prep(j)+int((j+segment)%4>.5)+int((j+segment)%4==2)
            if first==1219:start=1232 if j>=14 else min(1218,start)
            if start>last:continue
            end=1278
            if first>=end:continue
            for i in range(5*segment,5*(segment+1)):
                a=(i-.5)*T/baycount;b=a+T/baycount
                # Dedicated viewing bay in front of the hand-set panel.
                if first==1162 and j in (3,4,5) and i in (13,14,15):continue
                def p(t,r,h):return outer(t,z+h,r)
                inner=-1.073 if j<10 else -1.161 if j<13 else -1.791 if j<15 else -2.431
                if top:inner=-2.624
                for d in [-.077,inner]:
                    p0=p(a,d,-.093);p1=p(a,d,h+.039)
                    g.rod(p0,p1,.031,zinc,8)
                    for v in [0.,.706,1.216] if not top else [0.,.079]:
                        g.rod(p(a,d,v),p(b,d,v),.023,rail,7)
                        g.rod(p(a,d,v-.047),p(a,d,v+.041),.058,zinc,7)
                if i%2 or j%2==0:
                    c,d=(a,b) if (i+j)%2==0 else (b,a)
                    if not top:g.rod(p(c,-.124,.061),p(d,-.124,h-.071),.028,zinc,6)
                for t in (a,b):
                    g.rod(p(t,inner,-.034),p(t,-.0,-.034),.041,zinc,7)
                    g.rod(p(t,-.083,-.866),p(t,inner,-.092),.026,zinc,6)
                for k in range(4):
                    u=blend(inner,-.094,k/4.);v=blend(inner,-.094,(k+.977)/4.)
                    g.sector(0,0,a+.001,b-.001,rad(z)+u,rad(z)+v,z-.092,z-.001,tarp if (k+i)%3 else rail,2)
                g.sector(0,0,a,b,rad(z)-.132,rad(z)-.084,z-.137,z+.118,red if (13*i+17*j)%11==3 else zinc if rng.random()<.242 else rail if rng.random()<.41 else rng.choice([cement,iron,rust,tarp]),2)
                # Few scaffold markings are continuous across two runs.
                if not top and rng.random()<.218:
                    t=(a+b)*.5
                    g.box(p(t,-.148,.171),(.721,.047,.212),rng.choice([white,green,rust,cement]),t+pi/2)
                    if rng.random()<.477:
                        for ax in [-.041,.0,.041]:g.rod(p(t+ax,-.119,.156),p(t+ax+.012,-.119,.214),.016,rail,5)
                if j%4==0 or j==15:
                    # Ties reach in to the tensioned panel underneath each working ring.
                    rr=radius('X',min(z,142.5))-.226 if z<=142.5 else 2.784 if z<155.5 else 1.609
                    g.rod(p(a,-.062,-.134),polar(.0,.0,z-.173,rr,a),.063,zinc,8)
                    g.rod(p(a,-.222,-.166),polar(.0,.0,z-1.241,rr+.084,a),.048,zinc,7)
                    if (i+j)%7==4:
                        g.box(p((a+b)*.5,-.447,.125),(.48,.51,.264),white if j%2 else green,a)
                if i in (5,14) and not top:
                    for d in (-.179,.179):
                        g.rod(p(a+.072,-.593+d,.011),p(a+.012,-.549+d,h+.188),.026,rail,6)
                    for d in range(7):
                        t=d/7.;ang=blend(a+.072,a+.012,t)
                        g.rod(p(ang,-.779,t*h),p(ang,-.321,t*h),.021,zinc,7)
                if j in [0,5,9,13]:
                    valance(w,a,b,z,skirt,rng)
                if not top and (j<14 or i%5!=1) and (i*17+23*j)%29>0:
                    drape(w,a,b,z,h,rng,m)
                elif top and i%5 in (2,3):
                    g.rod(p(a,-.017,.088),p(b,-.017,.088),.019,red,7)
            g.make('Bastida • nivell %02d / %d'%(j+1,segment+1),PONTO,None if first>=start else start,end)
            w.make('Malla • nivell %02d / %d'%(j+1,segment+1),SCREEN,None if first>=start+1 else (start if start==1232 else start+1),end)
    for group,(j,a,b,count) in enumerate([(4,1174,1180,4),(5,1202,1213,3),(8,1207,1217,5),(10,1211,1226,3),(12,1219,1232,9),(13,1219,1232,6),(15,1232,1250,5),(16,1250,1278,9),(11,1232,1278,4),(8,1250,1278,4)]):
        if first>=b or last<a:continue
        for k in range(count):
            ang=(k+.297)*T/count+1.589*group+.076*k
            if j==16:
                # Keep the four horizontal axes clear before committing the arms.
                ang=pi*.25+(k%4)*pi/2+(.172 if k//4==1 else -.193 if k//4==2 else .0)
            z=DECKS[j]+.001
            R=rad(z)-(.582 if j<13 else 1.004 if j<15 else 1.226)
            p=polar(*XY['X'],z,R,ang)
            role=['wduck','vsight','vlook','vhammer','vsignal','wlook','whammer'][k%7]
            play(PEOPLE13,p,ang-pi*.5+.137*sin(k),role,1.644+.027*(k%6),max(a,prep(j)+2),b if b>=1250 else b-k%3,
              a+k*.745+group*.737,15.024+(.794*k)%4.,loop=(b-a>31))

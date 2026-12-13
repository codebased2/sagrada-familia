"""Western sacristy and the cloister. 18.55 m base, twelve intersecting
paraboloids with triangular windows, the four medallions and bronze ring.
Profile and positions checked against 2022 ICGC point layer and SF10 6–8.
The eastern counterpart is a reconstruction for the planned building."""
from cimboris import *
from random import Random
SG=CT+'/09   Sagristies'
CENT=-29.706,42.685
wheights=[(8.,9.983),(11.,9.754),(13.,9.489),(15.,9.170),(17.,8.779),(19.,8.386),(21.,7.52),(23.,6.75),(25.,5.657),(27.,4.7),(29.,3.47),(31.,2.16),(33.,1.19)]
def er(z):return prop(z,wheights)
def glacis(g,i,x,y,v,w,n0):
    # Rectified 2022 scans. The terminating courses are steeper than the
    # central lanterns and bed against the adjacent arris.
    rng=Random(i*192+347)
    def p(u,z,d=0.):
        r=er(z);c=remap(z,10.,33.,.356,.107)
        return u*(r+c)*sin(pi/12),-(r-c)-u*u*((r+c)*cos(pi/12.)-(r-c))+d,z
    glass=panels_glass('X')
    for ix,(z,t) in enumerate(zip(v,w)):
        for s in [-1.,1.]:
            g.panel([p(0,z,.31),p(.891*s,z,.31),p(.891*s,t,.31),p(0.,t,.31)],glass)
        def parts(y):
            a=y if (ix+n0)%2 else 1-y
            m=max(0.,1.-a/.792)*.231
            n=max(0.,1.-(1.-a)/.773)*.224
            if a<.074:m=.0
            if a>.926:n=.0
            return [(-1.,-.342-m),(-.342+m,-n),(n,.342-m),(.342+m,1.)]
        ys=[.0,.074,.224,.391,.577,.792,.926,1.]
        for k in range(len(ys)-1):
            a=ys[k];b=ys[k+1]
            h=blend(z,t,a);H=blend(z,t,b)
            lo=parts(a+.003);hi=parts(b-.003)
            m=rng.choice(stones())
            for (l,r),(l1,r1) in zip(lo,hi):
                g.add([p(u,d,c) for c in [.0,.353] for u,d in [(l,h),(r,h),(r1,H),(l1,H)]],faces_box,m)
        g.rod(p(1.,z),p(1.,t),.146 if z<23 else .117,arris('X')[2],8)
        if ix+n0 in (1,3,5):
            A,B=p(1.,z-.14),p(1.,t+.141)
            C=vec(A,B,.5)
            b=.331 if ix+n0<5 else .261
            q=[C+V((s*b,-b*.54,.0)) for s in (-1.,1.)]
            g.strip([[A,vec(A,B,.006)+V((0,-.001,0.)),vec(A,B,.004)],
                     [q[0],C+V((0,-.491,0)),q[1]],
                     [B,vec(A,B,.994),vec(A,B,.997)]],arris('X')[0])
def cloister_bay(g,w,k,full=True):
    light=panels_glass('X')
    ring=mat('Claustre • bronzes verds','505346',.374,.671)
    # The perforated gable is made from three ranks of oculi.
    g.box((0,.516,3.511),(w+.032,1.067,7.131),HNY)
    for i in [-1,1]:
        x=i*w*.489
        g.box((x,.045,3.719),(.41,.556,7.451),LIT)
        g.cyl(x,-.211,-.01,6.956,.206,HNY,9,.157)
        g.cyl(x,-.227,6.536,7.18,.216,LIT,9,.061)
        g.beam((x,-.109,6.671),(0,-.109,10.872),.394,.461,LIT)
        g.beam((x,-.301,6.571),(0,-.31,10.668),.111,.153,BONE)
    g.panel([(-w*.5,.01,6.709),(.0,.01,10.798),(w*.5,.01,6.709)],HNY)
    for row in range(4):
        z=5.032+row*1.2
        for idx in range(4-row):
            x=w*.218*(idx-(3-row)*.5)
            rr=.429 if row<2 else .513
            ringfv(g,x,-.17,z,rr,.084,LIT,16)
            vdisc(g,x,-.143,z,rr-.041,light,18)
            if full:
                ringfv(g,x,-.176,z,rr-.076,.027,ring,16)
                g.rod((x,-.184,z-.363),(x,-.184,z+.363),.011,ring,7)
                g.rod((x-.363,-.184,z),(x+.363,-.184,z),.011,ring,7)
    for s in [-1.,1.]:
        g.lancet(s*.226*w,-.145,.82,w*.31,3.534,light,LIT,.146,.248,.031)
    g.lathe(0,-.135,[(10.371,.132),(10.644,.223),(10.81,.133),(10.97,.254),(11.17,.076),(11.876,.046)],BONE,8)
    for a in [0.,pi/2.]:g.rod((.0,-.135,11.231),(.369*cos(a),-.135+.369*sin(a),11.385),.073,LIT,8)
def western(sign,first,last):
    x,y=abs(CENT[0])*sign,CENT[1]
    east=sign>0
    start=1306 if east else 945
    if start>=last:return
    c=Course('Sagristia • '+('llevant' if east else 'ponent'),SG,first)
    g=c(start,(x,y,0.))
    g.box((0.,0.,4.17),(18.55,18.55,8.347),HNY)
    for u in [-1,1]:
        for v in [-1,1]:
            g.cyl(u*8.777,v*8.777,.0,13.712,.851,LIT,8,.416)
            g.cyl(u*8.777,v*8.777,13.553,16.453,.441,HNY,8,.061)
    windows=panels_glass('M')
    for i,a in enumerate(circle(12)):
        base=(x,y,0)
        g=c(start+6,base,a+pi/2)
        g.box((0,-8.574,8.931),(5.2,1.581,5.394),HNY)
        x0=2.551;y0=-9.598
        g.rod((x0,y0+.412,7.52),(x0,y0+.487,13.454),.429,LIT,10,.314)
        ringfv(g,0.,y0+.104,10.263,1.913,.152,HNY,24,1.178)
        vdisc(g,0.,y0+.176,10.263,1.847,windows,36,1.18)
        for ang in circle(4):g.rod((1.812*cos(ang),y0,10.263+2.084*sin(ang)),(0.,y0,10.263),.067,'Steel',7)
        for s in [-1,1]:
            g.beam((s*2.381,y0+.28,9.84),(s*.49,y0+.266,14.311),.496,.537,LIT)
        rows=[11.67,14.619,17.542,20.416,23.12,25.686,28.064,30.32,32.15]
        # The later sacristy and returns are projections. Construct ring by ring.
        stage=[1313,1315,1317,1319,1321,1323,1325,1327] if east else [967,969,975,980,984,991,994,998]
        for j,at0 in enumerate(stage):
            b=rows[j];t=rows[j+1]
            g=c(at0+i%3*.49,base,a+pi/2)
            glacis(g,i,x,y,[b],[t],j)
    # Four fruits, Lamb medallion, folded ceramic fin and bronze crown.
    g=c(1331 if east else 1016,(x,y,0.))
    g.cyl(0,0,31.66,34.86,1.914,HNY,12,1.334)
    gold=mat('Anyell • fulla d’or','d0a84e',.224,.771)
    for a in circle(4,.293):
        for s in [-1,1]:
            p=V(polar(0,0,31.358,1.473,a))
            q=V(polar(0,0,37.237,2.249,a+s*pi/4))
            g.beam(p,q,.317,.415,LIT)
            g.prism([tuple(p),tuple(q),polar(0,0,36.544,.237,a)],(.0,.0,-.196),LIT)
        p=V(polar(0,0,34.682,1.893,a));u=V((cos(a),sin(a),0))
        g.rod(p-u*.875,p,.918,'a75b45',18)
        g.rod(p,p+u*.092,.756,'2f3741',22)
        for k in range(8):
            g.sphere(p+u*.142+V((-sin(a)*.343*cos(k),cos(a)*.343*cos(k),.311*sin(k))),(.163,.157,.175),gold,9,5)
    g.cyl(.0,.0,34.297,40.87,.172,gold,10,.098)
    g.cyl(.0,.0,36.223,39.496,1.073,LIT,8,.113)
    for b in range(3):
        for j,a in enumerate(circle(12) if b==0 else []):
            p=polar(0,0,40.679,1.017,a)
            q=polar(0,0,42.841 if j%2 else 42.537,1.353,a+.087)
            g.rod(p,q,.067,'Bronze',6,.039)
            g.sphere(q,(.1,.109,.142),gold,7,5)
        g.hoop(0,0,40.719+.221*b,1.036+.042*b,.06,'Bronze',24,6)
    c.build()
def walk(first,last,side):
    # Street return before the angled corners of the square enclosure.
    s=side;ang=-pi/2 if side==-1 else pi/2
    c=Course('Claustre • Sagristia',SG,first)
    x=40.773*s
    def bay(p,a,j,fr):
        g=c(fr,p,a,drop=.083)
        cloister_bay(g,5.721,j)
        g.box((0.,2.724,7.84),(5.701,5.833,.381),HNY)
        g.box((.0,2.748,8.061),(5.741,5.454,.143),'Terracotta')
        g.box((.0,5.178,4.019),(5.777,.516,8.126),EARLY)
    t=1302 if s>0 else 994
    for i in range(6):bay((x,19.914+5.687*i,.0),ang,i,t+i*1.23)
    for i in range(5):bay((s*(36.102-i*5.687),52.243,.0),pi,i,t+6+i*1.322)
    c.build()
def sacristies(first,last):
    for sign in (-1,1):
        western(sign,first,last)
        walk(first,last,sign)


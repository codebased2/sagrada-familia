"""Postwar foundational works at Sardenya. Ground and excavation are one surface."""
from assembly import *
from random import Random
from performance import play,move,pailbridge
from envellit import oak
from milieu import dusty,handbarrow,pot
def excavation(ob,cat):
    a=np.empty(len(ob.data.vertices)*3,'f')
    ob.data.vertices.foreach_get('co',a)
    a=a.reshape(-1,3)
    x,y,z=a.T
    rng=np.random.default_rng(1054)
    def sm(x):
        t=np.clip(x,0.,1.)
        return t*t*(3.-2*t)
    def crv(t,x,y,u,v):return sm((t-x)/(y-x))-sm((t-u)/(v-u))
    ripple=.41*np.sin(2*x+y*.92)+.191*np.sin(2.8*y-.678*x)
    depth=rng.uniform(-.116,.075,len(z))
    trench=crv(x+ripple,-46.97,-43.44,-28.953,-25.181)*crv(y+.967*ripple,-23.593,-19.995,19.46,22.991)
    narrow=crv(x+ripple,-45.832,-43.566,-29.312,-26.834)*crv(y+.548*ripple,-22.,-19.336,19.314,21.886)
    stages=[(568,1.,-34.,-36.),(576,.893,-3.,-29.),(582,.951,10.,-31.),(589,1.,22.,-31.),(594,1.,29.,-27.),(598,1.,34.,-21.),(601,1.,38.,-14.),(606,1.,38.,.35),(610,1.,38.,11.),(614,1.,38.,20.),(620,1.,38.,30.)]
    ob.shape_key_add(name='Sòl',from_mix=False)
    for it,(f,r,t,w) in enumerate(stages):
        if not it or it==len(stages)-1:continue
        xyz=a.copy()
        mask=trench*sm((t-y+ripple)/7.)*(1.-sm((w-y+ripple)/6.))
        xyz[:,2]-=mask*(6.812*r+depth+1.435*narrow)
        sk=ob.shape_key_add(name='Cota '+str(f),from_mix=False)
        sk.data.foreach_set('co',xyz.ravel())
        anim(sk,'value',[(stages[it-1][0],0.),(f,1.),(stages[it+1][0],0.)])
    # Small half-depth piles at the berm, service roads run behind them.
    from furrows import spoil
    rng=Random(163585)
    for j in range(15):
        g=Geo()
        x=-24.036+rng.uniform(-.34,.487) if j<10 else -45.268+rng.uniform(-.344,.314)
        y=-19.26+(j%10)*4.119 if j<10 else -21.961+(j%5)*9.727
        h=rng.uniform(1.071,1.974)
        spoil(g,x,y,rng.uniform(2.436,4.882),rng.uniform(1.275,2.227),h,1.357+rng.uniform(-.34,.149),dusty('Loam'),-.11)
        start=round(578+y*.399);end=round(615+y*.384)
        o=g.make('Excavació • runa',cat,start,end)
        anim(o,'location',[(start,(0,0,-h*.771)),(start+5,(0,0,0)),(end-5,(0,0,0)),(end-1,(0,0,-h*.976))])
def reinforced(cat):
    c=Course('Formigó armat • sabates',cat)
    timber=oak(0,1)
    rng=Random(2401)
    steel=mat('Acer de construcció','624935',.633,.611)
    for k in range(7):
        y=-15.+5.*k
        start=584+k*1.52
        for i,x in enumerate([-40.723,-35.632,-30.542]):
            # Interleaving wet passes on the three raft strips. The last
            # bay under an abutment is set before its first above-grade bed.
            done=604+k*1.483+[-.927,.034,.573][(i+k//2)%3]+.157*sin(1.01*k+4.414*i)
            at=(x,y,-7.791)
            # Bottom mat over the compacted gravel bearing course.
            g=c(start+i*.552,at,drop=.3)
            g.box((0,0,-.48),(5.113,5.181,.986),'Mortar')
            for j in range(19):
                u=-2.325+j*.258
                for h in [.131,.471]:
                    g.rod((u,-2.466,h),(u,2.466,h),.019,steel,5)
                    g.rod((-2.466,u,h+.052),(2.466,u,h+.052),.021,steel,5)
            g=c(start+2.4+i*.493,at,drop=.049)
            g.box((0,0,.356),(5.111,5.01,.708),'Mortar')
            for e in [-1,1]:
                cx=.829*e
                g=c(start+3.849+i*.67,at,0,done+4,0)
                # Rebar cages. Tie hoops, stirrups, wiggles at lap height.
                for j in range(16):
                    a=j*pi/8
                    g.rod((cx+.629*cos(a),.644*sin(a),.257),(cx+.614*cos(a),.617*sin(a),7.68+.046*(j%4)),.028,steel,6)
                for k1 in range(28):
                    g.hoop(cx,0,.791+k1*.246,.664,.021,steel,16,5)
            # Lap iron visibly crosses the construction joint under the next pour.
            # Locations in a future opening receive a flush bed.
            if (abs(y)>=13 or 4.5<=abs(y)<8.5) and i in (0,1,2):
                from bell import shore
                lap=c(start+11+i*.397,at,0,round(shore(y+1.7,2.664))+4,0.)
                for ix in range(5):
                    for sy in (-1,1):
                        head=8.928+.133*sin(4.772*ix+k*1.582+i)
                        xx=ix*.212-.424
                        lap.rod((xx,sy*.343,6.813),(xx,sy*.349,head),.025,steel,6)
                for ih in range(4):
                    z=7.996+ih*.217
                    lap.pipe([(xx,yy,z)for xx,yy in [(-.459,-.373),(-.459,.373),(.459,.373),(.459,-.373)]],.014,steel,5,True)
            for j in range(9):
                z=.717+.762*j
                f=blend(start+5.671+i*.33,done,j/8)
                g=c(f,at,drop=.067)
                g.box((0,0,z+.38),(4.913,4.884,.763),'Mortar')
                g=c(f-1,at,0,round(f)+5,0)
                if k<6 and j>=3:
                    for t0 in range(4):g.box((0,2.468,z+.091+t0*.192),(4.995,.063,.187),timber)
                    for t0 in range(4):g.box((-2.12+1.386*t0,2.507,z+.358),(.112,.125,.811),'Timber')
                for side in (-1,1):
                    if (k==0 and side==-1) or (k==6 and side==1):
                        for l in range(4):g.box((0,side*2.488,z+.098+.19*l),(5.126,.084,.189),timber)
                    if (i==0 and side==-1) or (i==2 and side==1):
                        for l in range(4):g.box((side*2.499,0,z+.098+.19*l),(.089,5.031,.188),timber)
                        for l in range(5):g.box((side*2.624,-2.134+l*1.07,z+.377),(.173,.176,.832),'Timber')
            g=c(done+.38,at,drop=.081)
            g.box((0,0,7.637),(5.096,5.016,.374),'Mortar')
            for ax in (-1,1):
                for ay in (-1,1):
                    g=c(done+.31+.163*ax+.287*ay,at,drop=.016)
                    g.box((ax*1.269,ay*1.253,7.872),(2.531,2.496,.114),DRESSED[(k+i+int(ay>0))%7])
            shoes=c(done-4.,at,0,done+2.167,0.)
            for sgn in (-1.,1.):
                for l in range(4):
                    p=(-1.735+l*1.196,sgn*2.461,7.521)
                    shoes.box(p,(.122,.144,1.116),'Timber',sgn*.12)
                for j0 in range(3):
                    shoes.box((0.,sgn*2.463,7.373+j0*.208),(4.967,.098,.206),timber)
    c.build()
    # Working galleries with guardrails, staggered from the south end.
    for side in [-1,1]:
        x=-42.568 if side<0 else -28.997
        for i in range(5):
            y=-16.287+i*8.075
            a=573+i*3;b=603+i*3
            g=Geo((x,y,0),pi/2)
            for s in (-1,1):
                for j in range(4):
                    u=-4.047+2.696*j
                    g.rod((u,.61*s,-8.236),(u,.61*s,1.211),.09,'Timber',7)
                    if j:
                        g.rod((u-2.693,.612*s,-5.48),(u,.612*s,-1.477),.069,'Timber',6)
                        g.rod((u-2.693,.618*s,1.139),(u,.617*s,1.139),.042,'Steel',6)
                    g.box((u,0,-.163),(.156,1.607,.191),'Timber')
            for j in range(6):
                g.box((0,(j-2.5)*.259,.036),(8.127,.253,.139),timber)
            g.make('Encofrat • passeres',cat,a,b)
            if i%2==0:
                start=a+2
                move(cat,(x,y-3.814,.113),(x,y+3.632,.114),'cwalk',rng.uniform(1.652,1.763),start,start+21,cap='686451',costume=i%6)
            else:
                ob,data=play(cat,(x,y+.429,.111),side*pi/2,'clift',1.715,a+3,b-1,a+2,b-1-a-2,False,'796958',costume=1)
                pailbridge(cat,ob,data,a+2,b-1-a-2,a+3,b-1)
    # Six smaller pads under the flared porch feet are tied back to the raft.
    from ponent import RANGES
    for j,(u,d,w,*_) in enumerate(RANGES):
        for s in [-1,1]:
            x=-35.45-d;y=s*u
            at=(x,y,.0)
            g=Geo(at)
            g.box((0,0,.108),(3.93,3.803,.494),'Mortar')
            for i in range(14):
                a=i*pi/7
                g.cyl(.851*cos(a),.861*sin(a),.183,1.631,.027,steel,5)
            for i in range(6):g.hoop(0,0,.417+i*.219,.906,.024,steel,11,5)
            g.make('Bases del pòrtic',cat,633+j*2+s,650+3*j+s)


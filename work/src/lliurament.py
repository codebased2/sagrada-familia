"""Lifting across the four shafts after the first course is received.
Line and attachment share half-frame constraints throughout the hand-off."""
from assembly import *
from envellit import oak
from performance import play
from pescant import height
from farga import patinated
from random import Random
def fall(cat,crew):
    iron=patinated('Pavó i òxid');wood=oak(0);dark=oak(1,-1)
    path=[
      # raw frame, outboard pulley x/y position, elevation of shoe, yaw
      (416.,39.367,14.692,37.219,-.23),(419.,39.285,14.425,40.673,-.198),
      (421.5,39.249,13.239,46.907,-.071),(424.,39.093,11.629,53.722,.073),
      (426.,38.924,9.462,57.47,.082),(427.5,38.573,8.161,59.241,.025),
      (428.5,38.142,7.513,59.771,-.018),(430.,37.974,7.447,59.442,-.004),
      (431.,37.969,7.449,59.301,0.),(432.,37.967,7.451,59.252,0.),
      (433.,37.973,7.453,59.137,0.),(434.,37.988,7.513,59.432,.011),
      (436.,38.352,8.151,62.837,.081),(439.,38.897,6.548,65.427,.137),
      (442.,39.023,2.224,54.299,-.113),(446.,39.188,-3.316,41.246,-.286),
      (449.,39.231,-3.649,40.67,-.27),(451.,39.185,-3.586,45.221,-.222),
      (454.,39.063,-3.716,55.333,-.073),(458.,38.826,-5.308,69.76,.086),
      (461.,38.264,-6.835,76.281,.042),(463.,37.814,-7.46,80.216,.003),
      (464.,37.607,-7.532,80.974,-.024),(465.,37.451,-7.517,80.764,-.011),
      (466.,37.447,-7.521,80.541,.0),(467.,37.447,-7.521,80.467,.0),
      (468.,37.451,-7.518,80.331,.0),(469.,37.448,-7.504,80.593,-.011),
      (471.,37.587,-7.239,81.976,-.061),(474.,38.614,-4.734,78.398,-.028),
      (478.,38.85,.886,60.114,.055),(481.,38.919,3.247,52.174,.082),
      (484.,39.008,3.181,51.484,.091),(488.,38.753,3.67,63.358,.067),
      (492.,38.497,4.873,80.551,-.129),(495.,38.173,6.813,90.162,-.044),
      (497.,37.357,7.494,91.911,.008),(498.,37.182,7.496,91.538,.009),
      (499.,37.163,7.493,91.291,0.),(500.,37.159,7.488,91.234,0.),
      (501.,37.157,7.481,91.122,0.),(502.,37.156,7.489,91.336,.018),
      (505.,37.436,7.201,93.871,.163),(508.,37.792,4.87,93.884,.171),
      (514.,37.433,1.41,100.837,.18)]
    # Carry to Simó first, away from the outboard runner on Barnabas,
    # then across the bridge to Jude. No reversal while the stone is slung.
    path=[(t,x+.678*(1.-ease((t-432.)/32.)), -y if t>=424 else -11.627 if t==421.5 else -11.804 if t==419 else -11.941,z,-ag) for t,x,y,z,ag in path]
    t0=418;t1=513
    def at(t):
        return [prop(t,[(p[0],p[i]) for p in path]) for i in range(1,5)]
    # Rollers run on the broad upper ties. The pulley and its carriage
    # slide in the second, transverse direction for the final reach.
    g=Geo()
    for side in [-1.,1.]:
        y=side*.422
        g.box((-1.009,y,.32),(6.222,.136,.142),dark)
        for x in [-1.507,1.507]:
            g.rod((x-.193,y,.657),(x+.185,y,.657),.157,iron,14)
            for e in [-1.,1.]:
                g.rod((x+e*.131,y,.657),(x+e*.151,y,.657),.176,iron,10)
                g.box((x+e*.169,y,.465),(.072,.107,.432),iron)
        for k in range(4):
            x1=-1.973+k*1.211
            g.box((x1,y,.307),(.257,.177,.291),iron)
    g.beam((-.361,0,.281),(6.64,0,.274),.644,.198,wood)
    g.beam((-.18,0,.603),(2.331,0,1.414),.144,.136,wood)
    g.rod((2.332,0,1.427),(6.561,0,.359),.031,'Cable',7)
    carriage=g.make('Carro dels carreus',cat,t0,t1)
    g=Geo()
    for s in [-1.,1.]:
        g.rod((-.194,.246*s,.163),(.121,.112*s,-.169),.052,iron,6)
        g.box((-1.567,.258*s,.136),(3.479,.113,.137),wood)
    g.rod((0,-.156,0),(0,.156,0),.154,iron,12)
    out=g.make('Extrem suspès',cat,t0,t1)
    g=Geo()
    for d in [-.086,.086]:g.cyl(d,0,-1.,.0,.019,'Rope',7)
    lines=g.make('Dues caigudes',cat,t0,t1)
    g=Geo()
    g.rod((0,-.116,0),(0,.117,.0),.109,iron,12)
    g.rod((0.,0.,.032),(0.,0.,-.329),.036,iron,8)
    g.pipe([(0,0,-.314),(-.026,0,-.379),(-.004,0,-.441),(.074,0,-.459),(.118,0,-.424),(.116,0,-.381)],.022,iron,8)
    hook=g.make('Ganxo sense càrrega',cat,t0,t1)
    ran=range((t0-1)*2,(t1+1)*2)
    p0=[];p1=[];p2=[];p3=[]
    for i in ran:
        t=i*.5;x,y,z,beta=at(t)
        top=height(t)+5.123
        p0.append((t,(33.52,y,top)))
        p1.append((t,(x,y,top)))
        p2.append((t,(x,y,z+1.836)))
        p3.append((t,top-z-1.836))
    anim(carriage,'location',p0);anim(out,'location',p1);anim(hook,'location',p2);anim(lines,'location',p1);anim(lines,'scale',p3,index=2)
    rng=Random(190721)
    for j,(a,b,d) in enumerate([(418,432,451),(449,467,486),(484,500,515)]):
        x,y,z,ag=at(b)
        # Deck hangers and ledger braces bear on the built portion of the shaft.
        g=Geo((x,y,z))
        for s in [-1.,1.]:
            g.beam((-3.361,.733*s,-.171),(.821,.733*s,-.177),.226,.191,wood)
            g.beam((-2.113,.734*s,-2.384),(.406,.731*s,-.214),.179,.194,dark)
            g.rod((-2.313,.741*s,-2.541),(-2.31,.741*s,.0),.088,wood,7)
            g.cyl(.769,.761*s,-.306,1.431,.067,wood,7)
            g.rod((.769,.761*s,1.197),(-2.314,.761*s,1.188),.029,'Rope',6)
        g.make('Replà • retranca',cat,b-7,d+3)
        g=Geo((x,y,z))
        for k in range(6):g.box((-1.197,(k-2.5)*.251,-.049),(4.10,.247,.092),wood)
        g.make('Replà • taulons',cat,b-6,d+2)
        g=Geo()
        for s in [-1,1]:
            g.box((s*.315,0,.064),(.159,1.12,.126),wood)
            g.roughblock(s*.245,0,.419,.475,.966,.563,.041,rng.choice([CUT,EARLY,REL]),.009,.016*s)
        tray=g.make('Carreus • lliurament',cat,a,d)
        g=Geo()
        for s in [-1,1]:
            for t in [-1.,1.]:
                g.rod((.029*s,.011*t,1.419),(.489*s,.494*t,.703),.022,'Rope',8)
                g.rod((.489*s,.494*t,.703),(.351*s,.537*t,.068),.029,'Rope',8)
            g.rod((.35*s,-.543,.065),(.35*s,.539,.065),.026,'Rope',7)
        ringfv(g,.026,0,1.436,.053,.018,'Rope',14,1.284)
        sling=g.make('Suspensió i repòs',cat,a,d,parent=tray)
        sling.shape_key_add(name='Ferm',from_mix=False)
        sk=sling.shape_key_add(name='Reposar',from_mix=False)
        coords=np.array(g.v,'f');wt=np.clip((coords[:,2]-.696)/.68,0.,1.)
        coords[:,0]-=.216*wt;coords[:,2]-=.693*wt
        sk.data.foreach_set('co',coords.ravel())
        anim(sk,'value',[(b-1,0.),(b,.034),(b+1,.152),(b+2,.346),(b+4,1.)])
        tr=[];ry=[]
        for it in range((a-1)*2,(d+1)*2):
            t=it*.5;u,v,w,m=at(min(t,b))
            tr.append((t,(u-.916*ease((t-b-5.)/8.),v,w)))
            ry.append((t,m))
        anim(tray,'location',tr);anim(tray,'rotation_euler',ry,index=2)
        person,_=play(crew,(x-1.061,y-.027,z+.002),pi*.47,'cguide',1.716,b-5,d-3,b-6,12,False,'68584c',costume=2+j)
        anim(person,'location',[(b-5,(x-1.23,y-.033,z)),(b+2,(x-.89,y-.023,z)),(b+12,(x-1.864,y-.046,z))])


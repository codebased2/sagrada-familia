"""Connection to Sant Pau, metro entries, and both geometries of Marina's new paving."""
from barris import *
def falques(g,x,y,a):
    # Tall early-modern iron standard and cantilevered bowed arms. Relocated onto the
    # promenade in the 1980s. At long range the scale and paired globes carry the motif.
    g.frame(station(x,y,.216),a)
    g.lathe(0,0,[(0,.356),(.105,.367),(.243,.287),(.581,.213),(.916,.248),(1.072,.181),(1.129,.141),(5.78,.089),(6.013,.192),(6.224,.087),(6.568,.051)],'34413b',9)
    for s in (-1.,1.):
        g.pipe([(0,0,5.271),(.37*s,0,5.76),(.937*s,0,5.776),(1.387*s,0,5.127),(1.278*s,0,4.994)],.041,'35423b',7)
        g.pipe([(0,0,4.09),(.37*s,0,4.877),(.816*s,0,5.529),(1.166*s,0,5.542)],.048,'304039',6)
        for i in range(5):
            g.rod((.164*s*i,0,5.263+.097*i),((.209+.186*i)*s,0,4.6+.212*i),.021,'Wrought',5)
        g.cyl(1.276*s,0,4.873,5.109,.247,'37413c',9,.079)
        g.sphere((1.276*s,0,4.619),(.239,.232,.299),'e8e2cd',9,6)
    g.frame()
def santpau(era):
    rng=Random(1927)
    old=era=='historic'
    g=Geo();new=Geo()
    street=fr(1927);walk=fr(1985);mm='Paving'
    # First three blocks lie between the temple and the hospital. The entrance to the route
    # is a street in 1927. The plane trees and the broad median belong to the later promenade.
    for b in range(4):
        x0,y0=[(75.016,65.37),(204.3,202.174),(335.414,337.106),(465.23,472.1)][b]
        x1,y1=[(204.3,202.174),(335.414,337.106),(465.23,472.1),(596.093,607.739)][b]
        length=hypot(x1-x0,y1-y0)
        head=atan2(y1-y0,x1-x0)
        def point(t,u=0.,h=0.):
            x=x0+t*cos(head)-u*sin(head);y=y0+t*sin(head)+u*cos(head)
            return station(x,y,h)
        end=length-12.689
        for j in range(38):
            for k in [-1.,1.]:
                a=blend(.0,length,j/38);c=blend(.0,length,(j+1)/38)
                g.panel([point(a,.01*k,.119),point(c,.01*k,.119),point(c,k*7.269,.125),point(a,k*7.269,.121)],'Street' if not old else 'Llamborda')
                if j<3 or j>34:continue
                g.panel([point(a,k*7.249,.184),point(c,k*7.249,.184),point(c,k*10.423,.188),point(a,k*10.423,.188)],mm)
                g.beam(point(a,k*7.217,.149),point(c,k*7.217,.149),.273,.168,mm)
                if era=='late':
                    new.panel([point(a,.0,.196),point(a,k*4.242,.198),point(c,k*4.242,.195),point(c,.0,.196)],mm)
                    new.beam(point(a,k*4.238,.161),point(c,k*4.238,.161),.247,.17,'a59a87')
                    if j%5==0:
                        x,y,z=point(a,k*3.456)
                        bench(new,x,y,head)
        for j in range(15):
            z=blend(21.,length-22.,j/14.)
            if era=='late':
                if j%6==0:
                    x,y,_=point(z)
                    falques(new,x,y,head+pi/2)
                for side in [-1.,1.]:
                    if rng.random()<.201:continue
                    x,y,_=point(z,3.234*side)
                    arbor(GAU,x,y,rng.uniform(7.366,11.779),rng.choice([1,1,2]),walk+j//4,1441,rng,107)
            if j%2:
                for side in [-1.,1.]:
                    x,y,_=point(z,8.413*side)
                    arbor(GAU,x,y,rng.uniform(5.923,10.101),rng.choice([0,2,3]),street+j//4,1441,rng,92)
        for lo,hi,names in [(498,527,['1920s-vintage-touring-car']),(576,644,['blue-vintage-panel-van','1950s-classic-sedan']),(644,721,['1970s-compact-hatchback','classic-mini-city-car']),(721,844,['1970s-compact-hatchback','1990s-family-sedan']),(1013,1441,['gray-station-wagon','red-hot-hatchback','compact-cargo-van'])]:
            if hi<=576 and not old or lo>526 and old or era=='early' and lo>710 or era=='late' and hi<704:continue
            for side in [-1,1]:
                for j in range(max(1,round((hi-lo)/59))):
                    f=lo+rng.randint(0,12)+j*51
                    if f>=hi-7:continue
                    e=min(f+rng.randint(38,63),hi)
                    def p(t):return point((.5+(t-.5)*side)*length,-side*(5.692 if f>=walk else 2.054),.137)
                    car=travel(GAU,rng.choice(names),p(0.),p(1.),f,e,rng.uniform(3.34,4.52))
                    anim(car,'location',[(blend(f,e,i/16),p(i/16)) for i in range(17)])
        if b<2 and era=='late':
            for j in range(32):
                d=rng.uniform(13.124,144.867)
                start=rng.choice([rng.randrange(749,839),rng.randrange(1036,1439)])
                t=rng.uniform(-2.062,2.062)
                transit(GAU,point(d,t,.197),point(d+rng.uniform(7.34,16.127),t,.197),start,start+rng.randint(37,62),rng.choice([VEST,'man-in-trench-coat','gardener-character','tailor-character']),rng.uniform(1.53,1.855))
    g.make('El Poblet • diagonal a Sant Pau',GAU,street)
    new.make('Avinguda • passeig central',GAU,walk)
def metro(era):
    if era=='historic':return
    for j,(x,y,a,yr) in enumerate([(-53.6,55.34,.016,1970),(68.9,55.814,pi+.016,1970),(-72.7,-53.488,pi*.5+.012,1995),(60.21,70.917,pi+.011,1995)]):
        if yr>=1995 and era=='early':continue
        f=fr(yr)
        cat=GAU
        g=Geo(station(x,y,.153),a)
        g.box((0,0,.047),(6.264,2.761,.086),'272c2e')
        for s in [-1,1]:
            g.box((0,1.452*s,.185),(6.691,.183,.317),'b9ad96')
            for k in range(19):g.cyl(-3.+k*.338,1.44*s,.22,1.163,.029,'3e423b',6)
            g.rod((-3.265,s*1.444,1.21),(3.336,s*1.445,1.21),.061,'424340',6)
            g.cyl(3.231,s*1.438,.083,1.273,.094,'363c38',7)
        for k in range(7):
            g.box((2.893-.335*k,0,.105-.0049*k),(.283,2.621,.022),['908673','746c61','5a554a','4a453e','373531','31312d','292924'][k])
        g.rod((-3.174,-1.471,1.209),(-3.174,1.478,1.209),.057,'42433e',6)
        g.cyl(3.275,-1.441,.04,3.673,.076,'373d39',7)
        g.box((3.269,-1.409,3.812),(.878,.147,.874),'c32322')
        from bell import initial
        initial(g,'M',3.269,-1.496,3.812,.494,'e2e2d9',.032,0,.986)
        g.make('Metro • accés '+str(yr),cat,f)
        g=Geo(station(x,y,.153),a)
        g.box((0,0,.61),(9.174,3.781,1.363),'856845')
        for s in [-1.,1.]:
            for k in range(17):
                g.box((-4.184+.51*k,1.937*s,.682),(.452,.112,1.523),'c7bb9f' if k%2 else '905245')
        g.make('Excavació del pas',cat,f-10,f)
def marina(era):
    if era!='late':return
    g=Geo();rng=Random(2026)
    light=pbr('Marina • granit gris','ab9e89','granite_tile',3.63,.617,.009,.697,.38,.001)
    # Existing route, followed by replacement in the centenary year. Traffic past the
    # Nativity ceases before the present-day sequences. The works are in progress in February.
    parcel(g,67.8,-52.48,82.,51.922,light,.208,2.,2.3)
    g.make('Marina • vianants',EST,1013,1214)
    for j in range(5):
        g=Geo();x0=56.331+6.115*j
        parcel(g,x0,-52.7,x0+6.13,51.73,light,.213+j*.002,.41,2.878)
        g.make('Marina • nova esplanada',EST,1209+j*6)
        g=Geo()
        for k in range(16):
            y=-49.+6.47*k
            for side in [0,1]:
                u=x0+side*6.11
                unroll(g,u,y,u,y+6.246,.814,.119,1.447,'ae9f85')
                for t in [0.,3.03,5.991]:
                    z=level(u,y+t)
                    g.cyl(u,y+t,z+.034,z+1.683,.044,'Wrought',5)
        g.make('Marina • tanca de les obres',EST,1195+j*5,1209+j*6)
    g=Geo()
    # Circular pale strips meeting the pedestrian radial lines. Mask by road edges.
    for j in range(15):
        r=56.31+j*2.861
        a0=min(.756,asin(min(.963,51./r)))
        for i in range(122):
            a=blend(-a0,a0,i/122);b=blend(-a0,a0,(i+1)/122)
            if not 56.45<r*cos(.5*(a+b))<86.871:continue
            unroll(g,r*cos(a),r*sin(a),r*cos(b),r*sin(b),.235,.129 if j%3 else .214,.017,'cfc5af')
    for s in (-1.,1.):
        for u in [.0,.177,.346,.541,.731,.879]:
            x1=min(86.855,50.951/max(.001,tan(u)))
            if x1<56.46 or s<0 and not u:continue
            unroll(g,56.462,56.462*tan(u)*s,x1,x1*tan(u)*s,.239,.149,.024,'c0b59d')
        for j in range(10):
            y=s*(j*4.769+3.637)
            x=83.327-7.11*(y/51.)**2
            g.frame(station(x,y,.209),.008-.152*s)
            g.box((0.,0.,.294),(1.167,1.742,.562),'a69a89')
            g.box((0.,0.,.547),(1.203,1.763,.059),'b5ab94')
            g.frame()
        for j in range(5):
            x=58.67+j*5.368
            y=s*(41.856+j*2.173)
            if j%2:bench(g,x,y,.652*s)
            else:globe(g,x,y,6.47)
    g.make('Marina • paviment radial',EST,1245)
def connectors(era):
    santpau(era)
    metro(era)
    marina(era)


"""Cut spoil, hollows, sills, scrub verges and intersecting wheel marks."""
from assembly import *
def rough_field(x,y,base=1):
    # Multi-scale windrows. Domain warp breaks the grid between field and road.
    u=x+.571*np.sin(.557*y)+.193*np.cos(.49*(x+y))
    v=y+.604*np.cos(.418*x)-.27*np.sin(.678*(x+y))
    return (np.sin(.31*u+.21*v)+.57*np.cos(.621*u-.61*v)+.343*np.sin(1.86*v-.841*u)+.213*np.cos(3.24*u+1.769*v))*.478*base
def berms(g,angles,edge,outer):
    rng=np.random.default_rng(8781)
    v=np.linspace(0,1,161)[:,None]
    a=np.array(angles)[None,:]
    r=np.array(edge)[None,:]
    R=np.array(outer)[None,:]
    # Follow irregular edge inwards, density biased towards the excavation.
    d=r+(R-r)*v**1.321
    x=np.cos(a)*d;y=Y0+np.sin(a)*d
    z=.079*rough_field(x,y)+.019*rng.normal(size=x.shape)
    rows=np.zeros_like(z)
    for xx,yy,u,v,angle,h in [(5.4,48.9,12.6,2.53,.069,1.67),(-18.1,46.7,5.8,3.535,.26,1.317),(-29.79,31.5,8.1,3.94,-.907,1.14),(-31.16,24.53,5.52,4.21,.42,.517),(30.41,26.18,9.455,3.44,1.342,1.24),(29.,37.17,11.417,4.17,2.119,1.632),(36.696,31.16,5.11,2.11,.744,.537),(23.861,.79,6.11,3.18,.39,.67),(-24.391,-1.98,9.43,4.33,-.731,1.073),(12.37,-13.67,10.745,5.131,.246,1.54),(39.723,-15.271,8.76,4.53,1.453,1.134)]:
        dx=x-xx;dy=y-yy
        u0=(dx*cos(angle)+dy*sin(angle))/u
        v0=(dy*cos(angle)-dx*sin(angle))/v
        rr=np.sqrt((u0+.087*np.sin(5*v0))**2+(v0+.17*np.cos(5*u0))**2)
        f=np.maximum(0.,1.-rr+.121*rough_field(x+43,y+27))
        rows=np.maximum(rows,h*np.minimum(f**.824, .84+.07*np.sin(16*u0+.58)))
    z+=rows*(1+.171*rough_field(x+415.,y+131.))
    wear=np.zeros_like(z)
    def track(s,w,density):
        nonlocal z
        t=np.abs(s)
        wear[:]=np.maximum(wear,np.where(t<w,1.,0.))
        z*=1.-.819*np.exp(-.57*(t/w)**4)
        for a in (-.887,.881):
            z+=density*(.011*np.exp(-((s-a)/.58)**2)-.071*np.exp(-((s-a)/.17)**2))
    track(x-47.4-.39*np.sin(y*.194),2.58,1.)
    track(x+46.8+.714*np.sin(y*.15),2.82,1.)
    track(y+7.31+.39*np.sin(x*.289),2.93,.814)
    track(y+20.38+1.58*np.sin(x*.061),2.26,.68)
    z*=(np.minimum(d-r,1)*np.minimum(R-d,1))
    z[0]=.016
    z[-1]=-.061
    from milieu import dusty
    kinds=[dusty(c) for c in ('Site soil','Loam','Quarry floor')]
    n=len(angles)
    noise=rough_field(x,y)
    start=g.verts(np.stack([x,y,z],axis=2).reshape(-1,3).tolist())
    for i in range(1,len(x)):
        a=start+(i-1)*n
        b=a+n
        for j in range(n):
            k=(j+1)%n
            v=noise[i,j]
            m=kinds[0]
            if rows[i,j]>.18:m=kinds[1]
            elif wear[i,j] and v<.63:m=kinds[2] if v<.241 else kinds[0]
            g.fc((a+j,b+j,b+k,a+k),m,True)
def spoil(g,x,y,L,W,h,rot,m,level0=0):
    rng=Random(round(x*2023-y*421))
    n=max(16,min(40,int(16+L*2)))
    g.frame((x,y,level0),rot)
    phi=rng.random()*T
    psi=rng.random()*T
    # Overlapping loads tipped from different directions, compacted along one flank.
    bumps=[(rng.uniform(-.37,.43),rng.uniform(-.326,.321),rng.uniform(.427,.714),rng.uniform(.389,.689),rng.uniform(.517,.927)) for i in range(rng.randint(2,5))]
    rings=[]
    for i in range(12):
        f=1-i*.0891
        row=[]
        for a in circle(n):
            r=f*(1.013+.173*sin(a*3+psi)+.07*cos(a*5-phi)+rng.uniform(-.066,.067))
            u=r*cos(a);v=r*sin(a)
            hh=max([.44*(1-r)]+[H*(1-min(1.,hypot((u-uu)/su,(v-vv)/sv)))**.88 for uu,vv,su,sv,H in bumps])
            hh=hh+.065*cos(17*u-psi)*sin(9*v+phi)+rng.uniform(-.059,.062)
            z=hh*(1-ease((f-.625)/.36))-.076*ease((f-.738)/.256)
            row.append((u*L,v*W,z*h-.012))
        rings.append(row)
    g.strip(rings,m,True,False,True)
    g.panel(rings[-1],m)
    g.frame()
def braids(cat):
    from groves import grow,garden_mat
    rng=Random(21804)
    g=Geo()
    for i in range(52):
        x=rng.uniform(-118,134);y=rng.uniform(59,148)
        if y<66 or abs(x)<35 and y<78:continue
        n=rng.randint(3,9)
        for j in range(n):
            u=x+j*rng.uniform(1.534,3.022);v=y+.764*rng.random()
            if i%5==1:
                grow(cat,u,v,level(u,v)-.234,rng.uniform(2.541,6.84),rng.choice([1,2,2,3,4]),1,314+i,True,rng.random()*T,rng.uniform(.718,1.117),rng.uniform(.814,1.223))
            elif i%4==1 and i%3:
                g.roughblock(u,v,level(u,v)+.503,3.196,.31,1.226,.073,EARLY,.087)
            else:
                grow(cat,u,v,level(u,v)-.27,rng.uniform(1.69,3.412),rng.choice([0,1,2,3]),1,318+i,True,rng.random()*T,1.073+rng.random()*.961,.83+rng.random()*.857)
    g.make('Almond groves past the path',cat,1,358)
    # Peripheral weeds and scrub along compacted routes. Grass patches are slivers with a curved keel.
    g=Geo()
    for i in range(953):
        if i<325:
            x=rng.uniform(-76.5,71.334);y=rng.uniform(52.59,84.141)
        elif i<623:
            x=rng.choice([-1,1])*rng.uniform(53.17,81.512);y=rng.uniform(-56.569,51.488)
        elif i<705:
            x=rng.uniform(-53.,48.);y=rng.uniform(-64.91,-45.512)
        else:x=rng.uniform(-168,175);y=rng.uniform(81.,212.)
        ht=rng.uniform(.217,.774)
        d=rng.uniform(.58,3.839)
        col=rng.choice([0,1,2,2,4,6,7])
        for j in range(56):
            xx=x+rng.gauss(0,d*.54);yy=y+rng.gauss(0,d*.201)
            a=rng.random()*T;h=ht*rng.uniform(.27,1.11)
            z=level(xx,yy)-.109;w=ht*.124
            u=w*cos(a);v=w*sin(a)
            p=(xx-u,yy-v,z);q=(xx+u,yy+v,z)
            b=(xx+u*1.801-v*2.412,yy+v*1.923+u*2.853,z+h)
            g.panel([p,q,b],garden_mat(col if j%3 else rng.randrange(7),j%4==0))
    g.make('Dried grass and fennel',cat,1,361)
    # Early garden path running parallel to Provença, with a soft outer limit.
    g=Geo()
    for v0 in [56.799,61.467]:
        for i in range(132):
            u=-139.13+2.17*i;v=v0+.677*sin(.079*u)
            g.frame((u,v,level(u,v)-.048),.052*cos(.079*u))
            g.roughblock(0,0,.021,2.22,3.66+rng.uniform(0,.994),.151,.055,'Quarry floor',.017)
            for j in range(8):
                x=rng.uniform(-1.1,1.1)
                yy=rng.choice([-1,1])*rng.uniform(1.73,2.214)
                g.sphere((x,yy,.097),(.224,.257,.092),rng.choice(['a49574','85774d','a67e60']),5,3,.27)
    g.make('Old lanes',cat,1,397)
    for i in range(13):
        x=rng.choice([-1,1])*rng.uniform(43.93,92.137)
        y=rng.uniform(-58.292,-32.471)
        grow(cat,x,y,level(x,y)-.014,rng.uniform(8.286,13.519),rng.choice([0,1,3]),1,rng.randrange(299,410),False,rng.random()*T,1.+rng.random()*.41,1.+rng.random()*.24)
    for i in range(14):
        x=rng.uniform(-41,36);y=rng.uniform(-54.172,-27.189)
        grow(cat,x,y,-.021,rng.uniform(3.974,8.42),rng.choice([0,1,2,3,4]),1,rng.randrange(243,318),False,rng.random()*T)


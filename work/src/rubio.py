"""Work fronts and plantings for the two gardens designed by Rubió i Tudurí.
Individual tree types, the short schedules and surveyor's marks are imagined."""
from assembly import *
from random import Random
def install(cat,g,title,a,b,appearance):
    # The individual castings keep their actual shapes. Group faces by the
    # frame when this crew reaches a stretch of edging, working from a few
    # access points. Average the setting-out coordinates for the frame tag.
    trays=defaultdict(Geo)
    materials=list(g.mi)
    for face,idx,soft in zip(g.f,g.ms,g.sm):
        v=[g.v[k] for k in face]
        x=sum(p[0] for p in v)/len(v)
        y=sum(p[1] for p in v)/len(v)
        day=round(blend(a,b,clamp(appearance(x,y))))
        trays[day].panel(v,materials[idx],smooth=soft)
    for k,block in trays.items():block.make(title,cat,k)
def front(x,y):
    u=x+138.4
    v=y+2.5
    return min(hypot(u-12,v+49),hypot(u+46,v-28)*1.17+12,hypot(u-57,v-25)*.97+14)/63.
def jardiners(cat,g,flag):
    install(cat,g,'Sauló i vorada',flag-2,flag+6,front)
def gespa(x,y):
    u=x+139.6
    v=y+.117
    cross=.011*sin(.24*x-.112*y)*cos(.39*y+.074*x)
    return min(hypot(u-12,v+56),hypot(u+52,v-38)*1.228+16,hypot(u-51,v-17)*1.03+4,hypot(u-.3,v+4)+18)/63.+cross
def vivers(cat,g,a):
    install(cat,g,'Jardiners • verdal',a-3,a+3,lambda x,y:clamp(min(hypot(x-158,y-52)/85.7+.09,hypot(x-92,y+34)/76.,hypot(x-182,y+17)/57.+.21)+.017*sin(.3*x+.66*y)))
def xarxa(cat,g,a):
    def time(x,y):
        return min(hypot(x-142,y-41)*1.253,hypot(x-102,y+34)+8,hypot(x-170,y+18)*.97+21)/59.
    install(cat,g,'Traçat en curs',a-5,a+1,time)
def demolicio(cat,label,p,q,w,h,at):
    from barris import station
    rng=Random('runa'+str(p))
    xx,yy=(p[0]+q[0])*.5,(p[1]+q[1])*.5
    a=atan2(q[1]-p[1],q[0]-p[0])
    L=hypot(p[0]-q[0],p[1]-q[1])
    m=mat('Enderroc • tàpia','b59777',.874)
    plaster=pbr('Enderroc • mitgera','99836f','brick_wall_001',2.632,.463,.009,.844,.441,.002)
    for n in range(3):
        g=Geo(station(xx,yy,.129),a)
        span=L/3
        x=(n-1)*span
        for s in [-1,1]:
            height=h*rng.uniform(.444,.914)
            g.box((x,w*s*.482,height*.5),(span,.391,height),m)
            g.box((x+span*.493,w*s*.253,height*.271),(.321,.484*w,.551*height),plaster)
            for j in range(7):
                dx=x+span*((j+.5)/7.-.5)
                g.roughblock(dx,w*s*.482,height+.148,span/7,.398,rng.uniform(.371,1.235),.117,rng.choice([plaster,m,'9a7252']),.142)
            for j in range(2):
                dx=x+span*((j+.5)/2-.5)
                g.beam((dx,w*s*.483,height-.161),(dx+rng.uniform(-.43,.41),.0,height+(.634 if n==1 else -1.741)),.134,.171,'5a4841')
            if n==0:g.beam((x,0,height+1.),(x,w*s*.5,height-.31),span,.187,'9a543c')
        g.make('Enderroc • '+label,cat,at,at+1+int(n==0))
        g=Geo(station(xx,yy,.13),a)
        for j in range(25):
            dx=x+rng.uniform(-.5,.5)*span
            g.roughblock(dx,rng.uniform(-.382,.378)*w,rng.uniform(.127,.493),rng.uniform(.351,1.634),rng.uniform(.274,.716),rng.uniform(.42,1.749),.143,rng.choice(['b2977b','ccaf8c','a96e44','6f5741']),.21,rng.uniform(0.,pi))
        g.make('Obra de fàbrica • restes',cat,at,min(712,at+2+int(n==0)))
def llaguna(cat,ring,mar):
    from barris import mirall
    z=ring[0][2]
    edge=Geo()
    c=V((126.,1.1,z-.021))
    clay=mat('Estany buit • llit de sorra','aa9576',.718)
    for i,p in enumerate(ring):
        u=V(p);v=V(ring[i-1])
        edge.panel([c,u-V((0,0,.025)),v-V((0,0,.025))],clay)
        edge.beam(v,u,.611,.318,'Quarry floor')
    install(cat,edge,'Riba i revestiment',mar-4,mar-1,lambda x,y:clamp(.53+.0113*(x-126.)+.0123*y))
    # The water level follows a common horizontal plane. Two intermediate
    # waterline extents are seen on the level clay bed before it fills.
    for i,(a,d) in enumerate([(.381,.029),(.753,.015),(.966,.006)]):
        layer=Geo()
        k=V((119.,-4.,z))
        pts=[tuple(k+(V(p)-k)*a-V((0,0,d*.42))) for p in ring]
        layer.panel(pts,mirall())
        layer.make('Ompliment • mirall',cat,mar-2+i,mar-1+i)
def era_park(cat,start,end):
    from barris import station
    from furrows import spoil
    from milieu import dusty
    rng=Random(961)
    for j in range(13):
        x,y=147.+22.*sin(j*1.96),rng.uniform(-46.,47.)
        n=start+round((x-126.)*.059+rng.uniform(.0,.89))
        h=rng.uniform(1.072,2.47)
        g=Geo()
        spoil(g,x,y,rng.uniform(3.79,6.817),rng.uniform(1.139,2.785),h,rng.uniform(.669,2.271),dusty('Loam'),.103)
        o=g.make('Sauló • acopi',cat,n,end-int(j%3==0))
        anim(o,'location',[(n,(0,0,-.25*h)),(n+1,(0,0,.0)),(end-1,(0,0,-.842*h))])
    # Short wheel-loader with a low ballast bucket and an open cab.
    def loader(k):
        g=Geo()
        ochre=mat('Pala • ocre','de8d25',.467,.208)
        g.box((0,0,1.268),(3.958,2.22,1.164),ochre)
        g.box((-.952,0,1.888),(2.177,1.991,.535),'ca8c28')
        for dx in [-.217,1.097]:
            for dy in [-.825,.825]:g.cyl(dx,dy,1.77,3.152,.061,'Steel',7)
        g.box((.433,0.,3.165),(1.609,1.997,.145),'679183' if k==0 else 'dcc5a0')
        for s in [-1,1]:
            for i in [-1,1]:
                g.rod((1.44*i,.873*s,.743),(1.44*i,1.462*s,.743),.742,'282523',16)
                g.rod((1.44*i,.933*s,.743),(1.44*i,1.477*s,.743),.377,ochre,14)
            g.beam((1.46,s*.864,1.697),(3.171,s*1.012,.637),.226,.26,ochre)
            g.rod((.833,s*.767,1.206),(2.864,s*.971,.681),.098,bright,7)
        g.box((3.129,0,.538),(.224,3.12,.986),'774d2c')
        g.box((3.641,0,.181),(1.213,3.132,.154),'a67942')
        ob=g.make('Pala articulada',cat,start-1+k,end)
        keys=[]
        for j in range(end-start+1-k):
            y=34.-11.*j if k==0 else -44.+j*14.
            x=111.+1.307*j if k==0 else 153.-2.613*j
            keys.append((start-1+k+j,station(x,y,.132)))
        anim(ob,'location',keys)
        ob.rotation_euler.z=-1.461 if k==0 else 1.826
    bright=mat('Tub • acer','8b8c81',.471,.393)
    loader(0);loader(1)


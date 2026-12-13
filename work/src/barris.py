"""The two flanking Barcelona blocks, registered against plànol 1668, SACE
and annual orthos. Geometry follows two independent timelines. Workshop use,
sports markings, paving colours and individual plantings are interpretations."""
from assembly import *
from groves import grow,garden_mat
from milieu import dusty
from eixos import roadbase,site_xy
from math import floor
OEST='01 • Barcelona/10   Plaça Sagrada Família'
EST='01 • Barcelona/11   Plaça Gaudí'
ROIG='01 • Barcelona/12   Foneria i fusters'
RAIL='01 • Barcelona/13   Tramvia d’Horta'
GAU='01 • Barcelona/14   Avinguda de Gaudí'

def station(x,y,h=0.):
    return x,y,level(x,y)+h
def unroll(g,x1,y1,x2,y2,z,w,d,m,q=3.):
    count=max(1,round(hypot(x2-x1,y2-y1)/q))
    p=station(x1,y1,z)
    for i in range(count):
        p2=station(blend(x1,x2,(i+1)/count),blend(y1,y2,(i+1)/count),z)
        g.beam(p,p2,w,d,m)
        p=p2

def parcel(g,x0,y0,x1,y1,m,h=.11,cut=11.1,dx=4.29):
    # 45 degree xamfrans leave the intersecting corner paving visible.
    n=max(2,round((x1-x0)/dx));ny=max(2,round((y1-y0)/dx))
    for j in range(ny+1):
        y=blend(y0,y1,j/ny)
        rc=max(0.,cut-min(y-y0,y1-y))
        a=g.verts([station(blend(x0+rc,x1-rc,i/n),y,h) for i in range(n+1)])
        if j:
            for k in range(n):g.fc((a-n-1+k,a-n+k,a+1+k,a+k),m,True)
def perimeter(g,x0,y0,x1,y1,cut,stone,lamp=False):
    xy=[(x0+cut,y0),(x1-cut,y0),(x1,y0+cut),(x1,y1-cut),(x1-cut,y1),(x0+cut,y1),(x0,y1-cut),(x0,y0+cut)]
    for p,q in zip(xy,xy[1:]+xy[:1]):
        unroll(g,*p,*q,.199,.304,.236,stone)
        if lamp and dist2(p,q)>39.5:
            for t in [.125,.386,.659,.883]:
                x,y=blend(p[0],q[0],t),blend(p[1],q[1],t)
                globe(g,x,y,4.662)
def dist2(p,q):return hypot(q[0]-p[0],q[1]-p[1])
def globe(g,x,y,h):
    z=level(x,y);g.cyl(x,y,z+.09,z+.77,.161,'Wrought',9,.121)
    g.cyl(x,y,z+.69,z+h-.131,.085,'344140',9,.059)
    g.cyl(x,y,z+h-.228,z+h-.161,.157,'Wrought',8,.215)
    g.sphere((x,y,z+h+.103),(.269,.269,.316),'e7dfc5',10,6)
    g.cyl(x,y,z+h+.347,z+h+.475,.187,'Wrought',8,.042)
def path(g,knots,stone,z=.191,haunch=False):
    pts=np.asarray(knots,dtype=float)
    row=[];n=len(knots)
    for i in range(n-1):
        a=pts[i];b=pts[i+1];u=(b-pts[max(0,i-1)])*(.5 if i else 1.);v=(pts[min(i+2,n-1)]-a)*(.5 if i+2<n else 1.)
        count=max(2,int(dist2(a,b)/1.607))
        for j in range(count):
            t=j/count
            p=a+(b-a)*(3-2*t)*t*t+u*t*(1-t)**2-v*t*t*(1-t)
            row.append(p)
    row.append(pts[-1]);last=None
    for i,(x,y,w) in enumerate(row):
        delta=row[min(len(row)-1,i+1)]-row[max(0,i-1)]
        scale2=w*.5/hypot(*delta[:2]);nx,ny=-scale2*delta[1],scale2*delta[0]
        xs=[station(x+nx*r,y+ny*r,z+.017*(1-r*r)) for r in [-1.,-.5,0,.5,1.]]
        a=g.verts(xs)
        if last is not None:
            for k in range(4):g.fc((last+k,a+k,a+1+k,last+k+1),stone,True)
            for k in [0,4]:
                b=g.v[last+k];d=g.v[a+k]
                g.beam(b,d,.17,.122,'958674')
                if haunch and i%2:
                    p,q=V(b),V(d)
                    g.pipe([p.lerp(q,r/6)+V((0,0,.412*sin(pi*r/6))) for r in range(7)],.014,'344635',4)
        last=a
    return row
def distance2(paths,x,y):return min(hypot(x-u,y-v)-w*.5 for p in paths for u,v,w in p)
def bench(g,x,y,a):
    g.frame(station(x,y,.171),a)
    for j in range(6):
        g.box((0,-.246+j*.093,.456),(1.816,.071,.059),'Timber')
    for j in range(4):
        g.box((0,.231+j*.016,.577+j*.094),(1.816,.047,.075),'724828')
    for u in [-.741,.741]:
        for v in [-.165,.165]:
            g.rod((u,v,.006),(u,0,.406),.041,'Wrought',7,.035)
        g.rod((u,.043,.412),(u,.311,.92),.034,'Wrought',6)
        g.beam((u,-.253,.409),(u,.289,.409),.081,.059,'Wrought')
    g.frame()
def lawn(i):
    return pbr('Rasa %d'%i,['68683f','524f32','676737','4e5229','74633f'][i%5],'aerial_grass_rock',11.749+i,.749,.081,.723,.58,.008)
def arbor(cat,x,y,h,k,a,last,rng,age,scale=1.):
    ob=grow(cat,x,y,level(x,y)-.096,h,k,a,last,far=hypot(x,y)>198,rotation=rng.random()*T,scalex=rng.uniform(.784,1.266)*scale,scaley=rng.uniform(.876,1.184)*scale)
    if age:
        size=V(ob.scale)
        anim(ob,'scale',[(a-1,size*.206),(a+10,size*.431),(a+age*.42,size*.697),(a+age,size)])
    return ob
def gardenwest(era):
    from rubio import jardiners,gespa
    rng=Random(1929)
    # Local sports field before the square. Worn beaten earth and whitewashed goal frames.
    if era=='historic':
        g=Geo()
        earth=dusty('Quarry floor')
        parcel(g,-191.4,-58.53,-83.67,51.73,earth,.121)
        for s in [-1.,1.]:
            x=-138.221+s*43.453
            for side in [-1,1]:
                y=-2.6+side*28.951
                unroll(g,x,y,-138.221,y,.151,.111,.032,'c6b490')
                yy=-2.6+side*3.66;z=level(x,yy)
                g.cyl(x,yy,z+.104,z+2.578,.081,'d1baa1',7)
                unroll(g,x,yy,x,-2.6,2.575,.131,.123,'d1baa1',8)
                unroll(g,x,-2.6,x,y,.153,.113,.042,'c6b490')
        unroll(g,-138.221,-31.5,-138.221,26.4,.151,.111,.032,'c6b490')
        g.pipe([station(-138.221+9.15*u,-2.6+9.15*v,.158) for u,v in loop(32)],.056,'c6b490',5,True)
        g.make('Camp de joc • before the garden',OEST,fr(1917),fr(1928.18))
    flag=fr(1928.55);paving=pbr('Sauló de la plaça','b9a07c','gravel_ground_01',3.89,.52,.014,.81,.628,.005)
    g=Geo()
    parcel(g,-196.,-58.43,-82.44,51.737,dusty('Site soil'),.111)
    g.make('Ram de terra • terra remoguda',OEST,fr(1928.18),flag+12)
    perimeter(gg:=Geo(),-196.,-58.43,-82.44,51.73,11.1,'Paving',True)
    from rubio import install,front
    install(OEST,gg,'Plaça • vorera i fanals',flag-3,flag+3,front)
    # Keep the corners clipped on every pass. Roll the new lawns out in
    # separate beds with cut edges along the walking lines.
    grass=defaultdict(Geo)
    for j in range(44):
        for i in range(38):
            pts=[]
            for ii,jj in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]:
                y=blend(-58.43,51.737,jj/44.)
                cut=max(0.,11.1-min(51.737-y,y+58.43))
                x=blend(-196.+cut,-82.44-cut,ii/38.)
                pts.append(station(x,y,.135))
            day=flag+round(2.36+clamp(gespa(x,y))*8.043+sin(.73*i+.581*j)*.514)
            grass[day].panel(pts,lawn(0 if i<24 or j>25 else 2))
    for f,gg in grass.items():gg.make('Jardiners • terres i gespa',OEST,f)
    walks=[
      [(-145,-57.61,14.68),(-139.44,-41.73,16.669),(-126.19,-23.16,16.54),(-105.22,-6.12,14.97),(-82.16,6.92,15.263)],
      [(-122.09,-19.263,7.53),(-132,-15,6.76),(-154.26,7.477,5.42),(-184.228,39.41,5.293),(-187.97,44.16,5.64)],
      [(-143.511,-4.516,5.147),(-162.03,-5.875,4.42),(-196.15,-5.58,4.607)],
      [(-141.22,-5.53,5.327),(-141.46,20.093,4.41),(-142.6,51.88,4.521)],
      [(-112.79,48.01,2.316),(-104.36,45.104,2.411),(-90.725,31.586,3.033),(-86.24,9.717,3.52)],
      [(-187.7,-40.46,4.31),(-168.214,-29.872,3.11),(-154.,-23.367,2.554),(-131.723,-15.861,3.015)]]
    paths=[]
    for i,(q,k) in enumerate(zip(walks,[1,1,1,1,0,0])):
        g=Geo();paths.append(path(g,q,paving,.205+.006*i,k==1))
        jardiners(OEST,g,flag+int(i>2))
    g=Geo()
    for n,p in enumerate(paths[:4]):
        for j in range(5,len(p)-3,9):
            x,y,w=p[j];u,v,_=p[j-1];a=atan2(y-v,x-u)
            sign=(-1)**((j+n)//7)
            if n==0 or j%2:bench(g,x-sign*sin(a)*(w*.5-.373),y+sign*cos(a)*(w*.5-.373),a+(pi if sign<0 else 0))
            if j%2==0:globe(g,x+sign*sin(a)*(w*.5+.42),y-sign*cos(a)*(w*.5+.42),4.07)
    install(OEST,g,'Plaça • mobiliari',flag+4,flag+11,front)
    # Pale circle by the Mallorca entrance, late benches and round play areas.
    for x,y,r,year in [(-146.,-48.98,9.391,1957),(-110.105,26.619,13.817,1974),(-177.21,-23.111,9.569,1983)]:
        g=Geo()
        p=[]
        for u,v in loop(48):
            p.append(station(x+r*u,y+r*v,.306))
        for a,b in zip(p,p[1:]+p[:1]):g.panel((a,b,station(x,y,.294)),paving)
        g.pipe(p,.146,'Paving',6,True)
        for j in range(0,len(p),6):
            u,v,_=p[j];bench(g,u,v,pi*j/24.-pi/2)
        g.make('Plaça • sauló',OEST,fr(year))
    occupied=[]
    for i in range(615):
        x=rng.uniform(-191.6,-86.7);y=rng.uniform(-54.11,48.172)
        if abs(x+139.6)+abs(y+3.4)>92:continue
        if hypot(x+146,y+49)<11.36 or hypot(x+110,y-26.6)<13.83 or hypot(x+177.21,y+23.111)<9.917:continue
        if distance2(paths,x,y)<1.73:continue
        cyp=hypot(.91*(x+106.14),y+37.2)<17.21 and y<x+83.
        if any(hypot(x-u,y-v)<(2.64 if cyp else 5.57) for u,v in occupied):continue
        occupied.append((x,y))
        k=4 if cyp else rng.choice([0,1,2,2,3,3,3,3])
        arbor(OEST,x,y,rng.uniform(10.93,17.19) if cyp else rng.uniform(7.29,15.12),k,flag+rng.randint(2,11),1441,rng,97 if cyp else 137)
    note('Plaça de la Sagrada Família',len(occupied),'trees')


def roofing(cat,label,p,q,w,h,when,gone,lit=True,vent=True,scale=1.):
    """Independent shed bays registered to plan rather than facing the orthogonal grid."""
    x,y=(p[0]+q[0])*.5,(p[1]+q[1])*.5
    rng=Random((label+str(p)+str(q)))
    length=dist2(p,q);a=atan2(q[1]-p[1],q[0]-p[0])
    z=level(x,y);g=Geo((x,y,z),a)
    sx=length*.5;sy=w*.5
    finish=rng.choice(['a4866a','ae8369','bd9b7d','a8886e','aa7559'])
    clay=pbr('Taller · maó vist','905340','brick_wall_001',2.21,.612,.027,.716,.66,.003)
    top=rng.choice(['805345','8c4733','905043','a7684f','87432f','a7563d'])
    tile=pbr('Teulat '+top,top,'church_bricks_03',3.485,.254,.021,.659,.66,.001)
    span=rng.uniform(.319,.445)*sy
    g.box((0,0,h*.5-1.63),(length,w,h+3.26),finish)
    g.box((0,0,.094),(length+.059,w+.068,1.305),clay)
    g.box((0,0,h-.219),(length+.281,w+.34,.324),'Ochre')
    post=rng.choice(['343635','1e2426','303534','392f2c'])
    for side in (-1,1):
        px=side*sx;py=side*sy
        g.panel([(px,-sy,h-.347),(px,sy,h-.347),(px,0,h+span)],clay)
        g.beam((0,0,h+span),(0,py*1.041,h+.026),length+.436,.201,tile)
        g.rod((-sx-.219,1.041*py,h+.018),(sx+.219,1.041*py,h+.018),.102,'5c574c',6)
        if length<66:
            n=round(length/.338)
            for j in range(n):
                xx=blend(-sx-.104,sx+.104,j/n)
                g.rod((xx,0,h+span+.094),(xx,py*1.04,h+.112),.056,'af7153',5)
        for xx in [-sx+.419,sx-.419]:
            g.rod((xx,py*1.009,-.672),(xx,py*1.009,h-.228),.094,'5b594c',6)
        # Brick reveals and narrow industrial glazing, with top lights once electrified.
        bays=max(2,round(length/4.095));pitch=length/bays
        for i in range(bays):
            xx=-sx+pitch*(i+.5)
            g.box((xx-.463*pitch,py,h*.5-.159),(.384,.352,h+.316),clay)
            if not lit or (i%3==1 and side<0):continue
            g.box((xx,py+side*.071,h-1.462),(pitch*.701,.104,1.64),post)
            for f in range(5):
                g.box((xx+(f-2)*pitch*.135,py+side*.135,h-1.466),(.049,.033,1.648),'585449')
            for zz in (h-1.215,h-.574,h-2.313):
                g.box((xx,py+side*.102,zz),(pitch*.733,.191,.084),'8c7660')
            if vent and i%2 and h>5.07:
                g.beam((xx,py*.617,h+.421+span*.455),(xx,py*.194,h+.276+span*.82),pitch*.861,.144,'615f56')
                for df in (-.389,0,.389):
                    g.rod((xx+df*pitch,py*.632,h+.507+span*.471),(xx+df*pitch,py*.209,h+.351+span*.829),.058,'8c897d',5)
        if lit:
            g.box((px,0,1.679),(.256,min(w*.39,3.718),3.594),post)
            for k in range(-4,5):g.box((px+side*.139,k*w*.036,1.669),(.078,.048,3.44),'4e453b')
            g.box((px+side*.086,0,3.537),(.23,w*.443,.187),'945d46')
            if vent:
                g.rod((px,0,h+.581),(px+side*.105,0,h+.581),.583,post,14)
                for i in range(-3,4):
                    g.box((px+side*.136,0,h+.573+i*.132),(.148,1.116-.057*abs(i),.076),'856752')
    g.rod((-sx-.216,0,h+span+.11),(sx+.216,0,h+span+.11),.167,'9e5d47',8)
    if vent and length>=21:
        for xx in (-.63*sx,-.274*sx,.445*sx):
            g.cyl(xx,.161*sy,h-.11,h+span+.906,.26,'686459',8)
            g.cyl(xx,.161*sy,h+span+.906,h+span+1.123,.455,'5a5148',8,.256)
    g.make(label,cat,when,gone)
    if cat==ROIG and 705<=gone<=708 and x>83.:
        from rubio import demolicio
        demolicio(cat,label,p,q,w,h,gone)
def chimney(cat,x,y,start,end):
    g=Geo(station(x,y));height=31.75
    fired=pbr('Barcelona · maó de la bòbila','904b33','brick_wall_001',2.476,.458,.028,.746,.72,.003)
    g.box((0,0,2.534),(4.819,4.819,5.81),fired)
    g.box((0,0,5.325),(5.296,5.296,.446),'b07e61')
    g.lathe(0,0,[(4.77,2.291),(6.21,2.081),(6.583,1.944),(height-1.058,.952),(height-.892,1.131),(height-.301,1.134),(height-.261,1.192),(height,1.198),(height,.747),(height-7.,.64)],fired,24)
    g.cyl(0,0,height-2.41,height-2.39,.921,'272321',16)
    for i in range(12):
        z=7.88+2.007*i
        r=blend(1.964,.985,(z-6.583)/(height-7.641))
        g.hoop(0,0,z,r,.071,'473d33' if i%3 else 'a97255',24)
    for j in range(72):
        z=6.704+.338*j;r=blend(1.964,.985,(z-6.583)/(height-7.641))
        g.pipe([(r-.082,-.198,z),(r+.184,-.198,z),(r+.184,.198,z),(r-.082,.198,z)],.023,'Wrought',5)
    g.make('El Poblet • xemeneia industrial',cat,start,end)
def eastworks(era):
    start=fr(1899)
    # The site is cleared over several seasons, through the start of the subsequent shot.
    if era=='late':start=1
    g=Geo();parcel(g,84.74,-56.17,178.4,54.742,dusty('Site soil'),.103)
    perimeter(g,84.74,-56.17,178.4,54.742,10.527,'Terracotta')
    for x1,y1,x2,y2 in [(85,-43,85,-16),(85,-3,85,39),(85,39,102,54),(103,54,164,54),(94,-56,123,-56),(142,-56,174,-56),(175,-56,175,-13)]:
        unroll(g,x1,y1,x2,y2,1.031,.438,2.062,'a98669')
        unroll(g,x1,y1,x2,y2,2.074,.538,.211,'95462f')
    g.make('Carrer de la Marina • recinte industrial',ROIG,start,710)
    # Skewed former parcel edge can be followed from CAT1668 to the 1975 orthophoto.
    for j in range(4):
        s=1.-(j+1)/4.;t=1.-j/4.
        p=(116+22*s,53.197-108.746*s);q=(116+22*t,53.197-108.746*t)
        roofing(ROIG,'Tallers • nau esbiaixada',p,q,10.781,5.62+.49*(j%3),fr(1906+3*j),708-j,True,j%2==0)
    roofing(ROIG,'Fusteria a Marina',(85.39,-10.226),(121.349,-10.121),10.87,4.697,fr(1901),706)
    for i in range(4):
        x=128.2+i*12.18
        roofing(ROIG,'Foneria • crugies en paral·lel',(x,54.886),(x,26.719 if i!=2 else 32.291),12.135,7.146+.422*(i%2),fr(1902+i*1.388),705+i,True,True)
    chimney(ROIG,149.68,24.922,fr(1904),705)
    roofing(ROIG,'Caldera i cobert',(133.941,19.228),(146.771,19.115),8.507,6.72,fr(1904),706)
    roofing(ROIG,'Fusta',(162.633,-41.533),(162.769,-9.175),11.142,5.52,fr(1944),708)
    roofing(ROIG,'Magatzem',(152.978,-51.238),(175.896,-51.182),8.99,4.431,fr(1955),707)
    rng=Random(1963)
    for n in range(5):
        g=Geo()
        for i in range(8):
            x=93.741+5.59*n+rng.uniform(-.791,.786);y=-49.01+i*4.175+rng.uniform(-.291,.35)
            if rng.random()<.189:continue
            g.frame(station(x,y,.196),rng.uniform(-.227,.071))
            for k in range(rng.randrange(5,14)):
                h=.122+.134*k
                for w in [-1.,1.]:
                    g.box((rng.uniform(-.168,.128),w*.428,h),(rng.uniform(3.586,4.898),.837,.119),rng.choice(['a77856','8a6a51','69452e','c3a378','b8895a','ad8560']))
            for u in [-.817,1.214]:g.box((u,0,h+.061),(.041,1.783,.042),'5c4c3c')
        g.make('Els fusters • pati de fusta',ROIG,fr(1911+2*n),704+n)
    g=Geo()
    for i in range(100):
        x=rng.uniform(91.,161.);y=rng.uniform(-43.,45.)
        for k in range(rng.randint(3,8)):
            xx=x+rng.uniform(-3.,3.);yy=y+rng.uniform(-2.18,2.28)
            g.roughblock(xx,yy,level(xx,yy)+rng.uniform(.218,.314),rng.uniform(.346,1.526),rng.uniform(.191,1.),rng.uniform(.19,.795),.063,rng.choice(['Terracotta','Quarry floor','7a6252','716653']),.091,rng.random()*pi)
    if era=='late':g.make('Demolició • retirada de runa',ROIG,706,711)
    # A row of gabled workshops faces the future Glory front, opposite Mallorca.
    if era!='late':
        for i in range(5):
            x=-10.+9.791*i
            roofing(ROIG,'Tallers davant del carrer de Mallorca',(x,-80.406),(x+.735,-104.603-2.44*(i%2)),9.756,6.829+.172*(i%3),fr(1918+1.02*i),650-i if i<4 else fr(1972-.77*(i%2)))
    if era=='late':
        for i in range(5):
            x=94+i*14.77
            g=Geo()
            parcel(g,x,-49.479,x+14.771,47.275,dusty('Quarry floor'),.146,1.06)
            g.make('Plaça en obres • terres',EST,706+i,713)
    note('Tallers, foneria, xemeneia')

def mirall():
    water=mat('Llac de la plaça Gaudí • tramuntana','324e46',.121,.072)
    t=water.node_tree;bs=t.nodes.get('Principled BSDF')
    bs.inputs['IOR'].default_value=1.336
    bs.inputs['Coat Weight'].default_value=.205;bs.inputs['Coat Roughness'].default_value=.116
    v=nd(t,'ShaderNodeTexCoord',-1024,255).outputs['Object']
    d=nd(t,'ShaderNodeVectorMath',-848,167);d.operation='ADD';edge(t,v,d.inputs[0])
    anim(d.inputs[1],'default_value',[(704,(0.,0.,0.)),(1441,(8.114,2.735,1.436))])
    wave=nd(t,'ShaderNodeVectorMath',-713,46);wave.operation='MULTIPLY';wave.inputs[1].default_value=(1.634,.614,1.23)
    edge(t,d.outputs[0],wave.inputs[0])
    broad=noise(t,wave.outputs[0],.093,-531,516,5,.493,.361)
    col=ramp(t,broad,[(.25,'20382e'),(.503,'415443'),(.724,'606837')],-178,457)
    edge(t,col,bs.inputs['Base Color'])
    n=noise(t,wave.outputs[0],2.901,-526,-95,5,.53)
    b=nd(t,'ShaderNodeBump',-166,-148);b.inputs['Strength'].default_value=.246;b.inputs['Distance'].default_value=.038
    edge(t,n,b.inputs['Height']);edge(t,b.outputs['Normal'],bs.inputs['Normal'])
    return water
def lake(era):
    if era!='late':return
    from rubio import vivers,xarxa,llaguna,era_park
    mar=fr(1981.716);rng=Random(1981)
    era_park(EST,mar-6,mar)
    g=Geo()
    parcel(g,85.881,-54.27,178.36,54.679,lawn(3),.146,11.179)
    vivers(EST,g,mar-1)
    g=Geo()
    perimeter(g,85.881,-54.27,178.36,54.679,11.179,'Paving',True)
    bank=pbr('Plaça Gaudí • sauló','c9ae88','dry_ground_rocks',6.21,.632,.017,.82,.629,.007)
    walks=[
      [(86,-27,6.34),(104,-35,7.86),(129,-37,6.75),(148,-28,5.47),(158,-7,5.32),(157,16,4.84),(145,29.64,5.05),(124,33.462,6.291),(104,28,5.89),(86,20,6.173)],
      [(90,42.4,5.81),(102,38.18,5.18),(121,34.39,6.54)],
      [(147,29,5.87),(159,41.2,4.615),(175,41.07,4.211)],
      [(162,47.5,4.617),(155,32.412,3.981),(160,18.128,4.751),(175,16.974,4.427)],
      [(175,-20.17,5.738),(166.4,-22.7,5.22),(157.5,-13.17,4.916)],
      [(133,-36.2,4.848),(149.4,-42.31,5.923),(164,-44.447,4.761)],
      [(92,-24.51,4.362),(95.522,-9.,2.75),(96.159,13.13,3.196),(92.,20.16,4.397)]]
    paths=[path(g,q,bank,.222+.008*i,True if i==0 else False) for i,q in enumerate(walks)]
    xarxa(EST,g,mar-1)
    g=Geo()
    for j,p in enumerate(paths[0][3:-2:5]):
        x,y,w=p
        a=atan2(y,x-126.)-pi/2
        bench(g,x+sin(-a)*1.86,y+cos(a)*1.86,a)
        if j%2==0:globe(g,x-1.417,y-.563,4.25)
    g.make('Plaça de Gaudí • passeig',EST,mar-1)
    # The pond surface is a level reflector. Never drape water over the DEM.
    g=Geo()
    z=roadbase(126.,0.)+.2138
    ring=[]
    for a in circle(160):
        r=25.336-2.197*sin(2*a-.4)+.863*cos(3*a)+.377*cos(7*a)
        x=max(102.166+1.063*cos(1.547*a),126.19+r*cos(a))
        y=1.136+1.031*r*sin(a)
        ring.append((x,y,z))
    llaguna(EST,ring,mar)
    l=Geo();l.panel(ring,mirall());l.make('Estany • aigua',EST,mar+1)
    g.pipe(ring,.297,'736651',8,True)
    for i,(x,y,zz) in enumerate(ring):
        if i%4==2 or i>=74 and i<93:continue
        for j in range(rng.randrange(2,7)):
            u=(x-126)/25.;v=y/25.;a=atan2(v,u)
            d=rng.uniform(.26,1.391)
            m=rng.choice(['726856','82705c','99907d','7f7971','Quarry floor'])
            g.roughblock(x+d*u,y+d*v,zz-.049,.649,rng.uniform(.628,1.271),rng.uniform(.309,.756),.068,m,.089,a+.21)
    xarxa(EST,g,mar-1)
    trees=[]
    for j in range(643):
        x=rng.uniform(87.661,176.386);y=rng.uniform(-53.03,53.132)
        if abs(x-131)+abs(y)>86.43 or hypot(x-126.,y)<28.433 or x<103 and abs(y)<13.87:continue
        if distance2(paths,x,y)<1.033:continue
        if any(hypot(x-u,y-v)<4.561 for u,v in trees):continue
        trees.append((x,y))
        k=rng.choice([0,0,1,2,2,3,3,3,3,4])
        arbor(EST,x,y,rng.uniform(6.15,15.46),k,mar+rng.randint(-1,5),1441,rng,91)
    note('Plaça Gaudí',len(trees),'trees')

def horta(q,dx=0.,z=.097):
    x,y=site_xy(1,-1,q,dx)
    return station(x,y,z)
def doble(era):
    if era=='late':return
    old=era=='historic';first=fr(1901) if old else 576
    stop=527 if old else fr(1971)
    half=.5 if old else .7175
    g=Geo()
    for offset in (1.34,-1.34):
        for u in [-half,half]:
            l=offset+u
            for x in range(-336,599,5):
                g.beam(horta(x,l,.095),horta(x+5,l,.095),.166,.018,'463c32')
                g.beam(horta(x,l,.104),horta(x+5,l,.104),.073,.024,'Steel')
    g.make('Mallorca • via mètrica' if old else 'Mallorca • via ampla',RAIL,first,stop if old else stop+11)
    g=Geo()
    begin=-335.143;interval=23.798
    for j in range(39):
        s=begin+interval*j
        for side in [-1,1]:
            x,y,z=horta(s,6.772*side,.132)
            g.cyl(x,y,z,z+.737,.164,'Wrought',8,.126)
            g.cyl(x,y,z+.513,z+6.334,.108,'39413b',8,.069)
            g.cyl(x,y,z+6.331,z+6.373,.105,'9a895e',7)
            a=horta(s,6.776*side,6.241);b=horta(s,1.34*side,5.876)
            g.rod(a,b,.022,'Cable',5)
            g.rod(b,horta(s,0.,5.86),.021,'Cable',5)
            g.rod(b,horta(s,1.34*side,5.621),.022,'Cable',5)
            g.pipe([horta(s+interval*i/9,1.34*side,5.631-.193*sin(i*pi/9)) for i in range(10)],.019,'Cable',5)
            g.cyl(x,y,z+5.913,z+6.018,.125,'b2a695',6)
    g.make('Mallorca • línia aèria',RAIL,first,stop)
    # Based on the open platforms and clerestory seen in the Horta photographs.
    def caixa(start,end,s0,s1,heading,passenger=False):
        rng=Random(start*11+int(passenger))
        g=Geo()
        roof='7b6954' if old else 'ada292';saloon='486336' if old and start<424 else '702919' if old else '8d3121'
        cream='d1bf95' if old else 'ddd1ad'
        timber='674128' if old else '6d3527'
        length=7.027 if old else 9.426
        w=1.016 if old else 1.124
        cab=length*.5-1.188
        g.box((0,0,.472),(length-.189,w*1.821,.275),'302d25')
        g.box((0,0,.799),(length+.276,w*1.97,.289),'4a3629')
        g.box((0,0,1.238),(cab*2,w*2,.762),saloon)
        g.box((0,0,2.115),(cab*2,w*1.967,1.055),'2a302e')
        g.box((0,0,2.814),(cab*2,w*2,.344),cream)
        for side in [-1.,1.]:
            y=side*w
            x=side*(length*.486)
            g.box((x*.991,0,1.197),(.161,1.672*w,.973),saloon)
            if not old:g.box((x,0,2.163),(.138,1.652*w,1.103),'32413e')
            for v in [-1.,1.]:
                g.rod((x,v*w*.779,1.349),(x,v*w*.779,2.922),.064,timber,6)
                g.rod((x*.987,v*w*.781,1.576),(x*.674,v*w*.981,1.576),.029,'Steel',5)
                g.box((x-side*.421,v*w*.923,.631),(1.079,.464,.083),'Slate')
            g.box((x,0,2.788),(.126,1.674*w,.268),cream)
            g.rod((x,0,1.243),(x+side*.167,0,1.243),.179,'b69460',10)
            g.rod((x+side*.165,0,1.243),(x+side*.183,0,1.243),.137,'e7d0a0',10)
            g.box((0,y,1.562),(cab*2.06,.077,.093),cream)
            g.box((0,y,2.669),(cab*2.039,.068,.089),cream)
            g.box((0,y,.971),(cab*2.041,.071,.041),'bc8c45')
            g.box((side*(cab+.583),0,.859),(1.115,w*2,.071),'Timber')
            n=6 if old else 8
            for j in range(n+1):
                xx=blend(-cab,cab,j/n)
                g.box((xx,y,2.096),(.094,.121,1.164),cream)
                if j<n and rng.random()<.702:
                    g.sphere((xx+cab/n,y*.984,2.08),(.126,.062,.151),rng.choice(['614636','957362','3b322a']),7,4)
                    g.box((xx+cab/n,y*.996,1.826),(.363,.047,.315),rng.choice(['4d554c','635648','403a30','292f32']))
            for ix in [-1.,1.]:
                k=ix*(1.341 if old else 2.16)
                g.rod((k,0,.334),(k,side*(half+.085),.334),.308,'302a26',16)
                g.box((k,side*(half+.124),.386),(.374,.179,.276),'544d40')
            # Rounded longitudinal roof with deck lights, underframe, trolley pole and contact shoe.
            g.beam((0,0,3.164),(0,y*1.091,2.974),length+.378,.147,roof)
            g.rod((-.5*length-.097,y*1.072,2.926),(.5*length+.097,y*1.072,2.926),.046,timber,6)
        g.box((0,0,3.251),(length*.669,1.09,.336),'4b443b')
        g.box((0,0,3.442),(length*.704,1.261,.074),roof)
        if not passenger:
            g.cyl(.557,0,3.447,3.754,.183,'Slate',9,.121)
            g.rod((.545,0,3.745),(-3.365,0,5.397),.044,'Wrought',7)
            g.rod((-3.385,-.098,5.382),(-3.385,.097,5.382),.114,'Wrought',9)
        if not old:
            g.rod((-length*.49,0,.556),(-length*.5-.814,0,.556),.076,'Wrought',6)
        o=g.make('Horta • cotxe motor' if not passenger else 'Horta • remolc',RAIL,start,end)
        o.rotation_euler.z=.0159+(pi if heading<0 else 0)
        lane=-heading*1.34
        cent=lambda t:blend(s0,s1,t)-(length+1.043)*heading*int(passenger)
        anim(o,'location',[(blend(start,end,t/24),horta(cent(t/24),lane,.113)) for t in range(25)])
        anim(o,'rotation_euler',[(blend(start,end,t/24),-atan2(horta(cent(t/24)+3*heading,lane)[2]-horta(cent(t/24)-3*heading,lane)[2],6.)) for t in range(25)],index=1)
    trips=[(336,391,-155,214),(377,437,186,-171),(423,511,-241,191),(471,541,208,-124),(505,558,-51,263)] if old else [(563,638,178,-259),(597,682,-239,221),(636,672,-156,98)]
    for a,b,p,q in trips:
        if a<first-17 or a>stop:continue
        b=min(b,stop)
        for passenger in ([0] if old else [0,1]):caixa(a,b,p,q,1 if p<q else -1,passenger)
    note('Mallorca • vapors, cotxes i tramvies')
def places(era):
    gardenwest(era)
    eastworks(era)
    from rovell import pati
    pati(era)
    lake(era)
    doble(era)
    from eixample import connectors
    connectors(era)


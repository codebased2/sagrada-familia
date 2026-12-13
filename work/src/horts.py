"""The approach to El Poblet. A winter row as in the 1906 plate W109758743.
Details of the field boundaries and the activities in each parcel are inferred."""
from assembly import *
from groves import garden_mat,grow
from envellit import oak
CAT='01 • Barcelona/16   Abans de les illes'
def elm(g,x,y,h,rng):
    bark=rng.choice(['615241','72654f','674f3c'])
    z=level(x,y)+.101
    g.frame((x,y,z),rng.random()*T)
    g.rod((0.,0.,-.217),(.013,.0,h*.62),.106,bark,9,.071)
    for j in range(4):
        a=T*j/4+rng.random()*.371
        d=rng.uniform(.789,1.593)
        p=V((.014,.0,h*.566))
        mid=V(polar(0,0,h*.74,d*.584,a-.141))
        tip=V(polar(0,0,h*rng.uniform(.861,1.066),d,a))
        g.pipe([p,mid,tip],[.061,.046,.015],bark,6)
        for k in range(4):
            base=mid.lerp(tip,k/4.)
            dir=V(polar(0,0,rng.uniform(.266,.647),rng.uniform(.212,.461),a+(-1 if k%2 else 1)*rng.uniform(.715,2.067)))
            g.rod(base,base+dir,.017,bark,5,.004)
            for s in (-1,1):
                g.rod(base+.65*dir,base+dir+V((.084,.145*s,.221)),.008,bark,5,.0017)
        if j<2:
            g.rod((.141*(-1)**j,.041,.01),(.143*(-1)**j,.037,1.967),.026,'Timber',6)
            for z1 in [1.194,1.763]:
                g.rod((.141*(-1)**j,.04,z1),(.0,.0,z1),.022,'Rope',5)
    g.frame()
def abans():
    r=Random(6091)
    g=Geo()
    for i in range(13):
        y=-45.516+i*7.441
        x=67.955-y*.0159+r.uniform(-.172,.266)
        if abs(y) <4.5:continue
        elm(g,x,y,r.uniform(5.756,7.961),r)
        for s in [-1,1]:
            yy=y+s*.721
            g.box((x,yy,level(x,yy)+.201),(1.462,.111,.08),'8c8170',.016)
    g.make('Plàtans · poda de la tardor',CAT,365,398)
    from placeta import riera
    riera()
    from marges import rows,passatge
    passatge(CAT)
    slots=json.loads((P/'horts.json').read_text())
    herbs=[garden_mat(i,True) for i in [0,3,5,6,2]]
    earth=[pbr('Solc '+str(i),a,'gravel_ground_01',4.61, .385,.023,.869,.488,.002) for i,a in enumerate(['796142','887251','8f7b5d','987e59','7e784c','67593f','724d39'])]
    seeds=defaultdict(Geo)
    for index,(x,y,w,h,ang,end) in enumerate(slots):
        if index in [132,133,134]:
            d={132:9.319,133:5.74,134:4.316}[index]
            x+=d*.5;w-=d
        last=min(496,fr(end)-r.randint(4,11))
        if last<275:continue
        last=last//4*4;g=seeds[last]
        near=hypot(x,y)<206
        def pt(u,v,z=0.):
            X=x+u*cos(ang)-v*sin(ang)
            Y=y+u*sin(ang)+v*cos(ang)
            return (X,Y,level(X,Y)+z)
        def strip(u1,v1,u2,v2,z,h0,l,mat,n):
            for j in range(n):
                a=j/n;b=(j+1)/n
                g.beam(pt(blend(u1,u2,a),blend(v1,v2,a),z),pt(blend(u1,u2,b),blend(v1,v2,b),z),l,h0,mat)
        m0=r.choice(earth)
        for k in range(8):
            for j in range(8):
                a=w*(j/8-.5);b=w*((j+1)/8-.5);v=h*(k/8-.5);u=h*((k+1)/8-.5)
                g.panel([pt(a,v,.036),pt(b,v,.036),pt(b,u,.036),pt(a,u,.036)],m0)
        green=r.random()<.657
        row=r.choice(herbs) if green else r.choice(earth)
        edge=r.choice(herbs)
        d=r.randint(12,22)
        if near:rows(g,pt,w,h,index,green,near)
        for k in range(d):
            u=w*((k+.5)/d-.5)
            if k%7==1:continue
            if k%4==0 and r.random()<.256:continue
            l=r.uniform(.497,.769) if green else .371
            if not near:strip(u,-.449*h+r.random(),u,.482*h-r.random(),.126 if green else .077,r.uniform(.127,.322) if green else .119,l,row,7)
        # Walls and narrow irrigation channels define the plots left between new frontages.
        if r.random()>.471:
            wall=r.choice(['b99878','a49378','84705c','9e8876'])
            h0=r.uniform(.54,1.25)
            strip(w*.478,-h*.491,w*.478,h*.491,h0*.48,h0+.229,.326,wall,6)
            strip(w*.478,-h*.491,w*.478,h*.491,h0+.099,.097,.377,'95745e',6)
            if near:strip(-w*.471,h*.483,w*.48,h*.483,.229,.375,.21,wall,7)
        elif r.random()<.663:
            for j in range(9):
                u=-w*.45+w*.116*j
                g.rod(pt(u,-h*.483,-.13),pt(u+.05,-h*.484,1.21),.044,'Timber',6)
            strip(-w*.45,-h*.483,w*.478,-h*.483,.774,.059,.052,'Timber',4)
        if r.random()<.518:
            x1,y1,z1=pt(w*.333,h*.356)
            grow(CAT,x1,y1,z1-.176,r.uniform(4.197,7.794),r.choice([1,3,3,4,4]),270,last,True,r.random()*T)
    for end,g in seeds.items():g.make('Feixes i horts • darrera collita',CAT,269,end)
    note('Cultivated parcels',len(slots))
def textura():
    # Set down a little more transfer dirt and tar in the carriageway. Avoid a
    # clipped square of aerial imagery in yards where no plan survives.
    m=D.materials.get('Urbanització • 1945–46')
    if not m:return
    nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
    col=p.inputs['Base Color'].links[0].from_socket
    co=nd(nt,'ShaderNodeTexCoord',-1371,1080).outputs['Object']
    lot=noise(nt,co,.13,-1101,966,5,.612,.338)
    fill=ramp(nt,lot,[(.219,'544639'),(.377,'695d4a'),(.557,'8b7562'),(.723,'5c5841')],-778,1097)
    v=mix(nt,col,fill,'MIX',.617,-208,978)
    b=mix(nt,v,(.488,.441,.413,1.),'MULTIPLY',.41,23,876)
    edge(nt,b,p.inputs['Base Color'])


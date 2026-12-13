"""The 2.19–5.34 km ring of Barcelona. Cartographic massing from cadastral
polygons, ICGC elevation and roof orthophotography. Nearby special silhouettes
replace simplified storey counts. Details below a few metres are illustrative.
The coordinates are in our local church axes on ETRS89 / UTM zone 31N.
"""
from barcelona import level,place,image_mat,P
from common import *
from random import Random
HOR='01 • Barcelona/20   Des del Fòrum fins a Montjuïc'
GLORIES='2440201DF3824A'
ARTS='2921302DF3822B'
MAPFRE='3023206DF3832C'
VELA='2204319DF3820C'
@lru_cache(None)
def steel():return mat('Metall • reflex de la mar','ced1cc',.243,.517)
def skyglass(name,key):
    m=mat(name,key,.197,.284)
    ps=m.node_tree.nodes['Principled BSDF']
    ps.inputs['Coat Weight'].default_value=.407
    ps.inputs['Coat Roughness'].default_value=.128
    ps.inputs['IOR'].default_value=1.52
    return m
def port():
    """SOM's expressed frame against the blue Mediterranean, and Mapfre."""
    mirror=[skyglass('Port • blau '+str(i),s) for i,s in enumerate(['446579','41535b','4c7482','587583','3d5f6a','45575d','647f84','688189','486b74'])]
    col=steel()
    for j,(x,y,w,h,floors,key) in enumerate([(25.503,-2603.411,36.993,154.,44,'Hotel Arts'),(161.411,-2598.087,33.97,154.,40,'Torre Mapfre')]):
        g=Geo((x,y,level(x,y)),.0132)
        g.box((.0,.0,h*.497),(w-.317,w-.318,h+.911),mirror[3])
        h0=h-2.731
        r=w*.5
        rng=Random(j+1992)
        for angle in circle(4):
            def side(u,v,d=0.):return (u*cos(angle)+(r+d)*sin(angle),u*sin(angle)-(r+d)*cos(angle),v)
            for i in range(floors):
                z0=i*h0/floors
                z1=z0+h0/floors
                for a in range(7):
                    u=(a/7.-.5)*w;v=u+w/7.
                    g.panel([side(u,z0),side(v,z0),side(v,z1),side(u,z1)],rng.choice(mirror if not j else mirror[3:]))
                g.beam(side(-r,z0),side(r,z0),.417,.311 if not j else .63,col if not j else 'abb5b9')
            for i in range(13):
                u=(i-6)*w/12
                g.rod(side(u,.0,.11),side(u,h0,.11),.126 if i%3 else .318,col,6)
            if not j:
                for i in range(4):
                    z0=i*h0/4.;z1=z0+h0/4.
                    for s in [-1.,1.]:
                        g.rod(side(s*r,z0,.74),side(-s*r,z1,.74),.495,col,7)
                        g.rod(side(.5*s*r,z0,.65),side(.5*s*r,z1,.65),.366,col,8)
                    g.beam(side(-r,z0,.74),side(r,z0,.74),.576,.712,col)
                g.rod(side(r,.0,1.169),side(r,h-.051,1.169),.791,col,8)
            else:
                for u in [-r,r]:
                    g.beam(side(u,.0,.417),side(u,h0,.417),1.146,1.894,'adac9e')
        if j:g.cyl(.0,.0,h0,h,16.4,'d3cdc6',22)
        else:g.box((.0,.0,h-1.371),(w-3.,w-3.,2.643),'727e87')
        g.make(key,HOR)
def nou():
    # The 2004 cadastral stack approximates only the occupied volume. The
    # upper glass lantern and its oval profile reach 144 m.
    x=905.566;y=-887.576
    rng=Random(3761)
    g=Geo((x,y,level(x,y)),.758)
    colors=['88332b','bd5e42','873d34','985247','a7684c','bd7056','80716f','64858d','708997','638699','365266','284e77','35649a','4b6485','556b80','6689a4','94aec4']
    pal=[mat('Glòries • fons '+str(i),c,.317,.249) for i,c in enumerate(colors)]
    glass=[skyglass('Glòries • finestra '+str(i),s) for i,s in enumerate(['243852','42556b','51697c','6f8998','677a86','24364e'])]
    rails=mat('Glòries • alumini','8198a6',.232,.427)
    def pt(h,a,d=.0):
        fac=sqrt(max(.0,1.-max(.0,(h-.2)/143.82)**4.73))
        fac=min(fac,1.-.158*max(.0,h-58.)/85.)
        return ((20.702*fac+d)*cos(a),(17.831*fac+d)*sin(a),h)
    n=107
    for j in range(108):
        z0=j*1.334-1.6;z1=z0+1.334
        for i in range(n):
            a=T*i/n; b=T*(i+1)/n
            t=.093*j+3.1*sin(1.311*a+.673*j)+3.72*sin(a*3.008-.119*j)+.48
            k=int(clamp(round(t+rng.gauss(1.3,1.411)+.077*j),0,len(pal)-1))
            m=pal[k] if rng.random()>.42 else rng.choice(glass)
            if z0>119.:m=rng.choice(glass)
            g.panel([pt(z0,a),pt(z0,b),pt(z1,b),pt(z1,a)],m)
            if i%3==0 and z1<132:g.rod(pt(z0,a,.196),pt(z1+.046,a,.196),.052,rails,5)
            if j%2 or z1>138.876:continue
            # Tight horizontal blades catch alternating cool and warm light.
            z2=z0+.227
            g.panel([pt(z0,a,.188),pt(z0,b,.188),pt(z2,b,.319),pt(z2,a,.319)],rails)
    for j in range(11):
        z0=142.472+.137*j;z1=z0+.131
        for a in circle(54):
            b=a+T/54
            g.panel([pt(z0,a),pt(z0,b),pt(z1,b),pt(z1,a)],rng.choice(glass))
    g.cyl(.0,.0,143.741,143.984,1.917,rails,24,.813)
    g.make('Torre Glòries • Jean Nouvel',HOR)
def vela():
    g=Geo((-1765.74,-3716.42,level(-1765.,-3716.)),.49)
    front=skyglass('Barceloneta • reflex','708c98')
    side=skyglass('Barceloneta • ombra','44636e')
    for i in range(28):
        t=i/28.;t1=(i+1)/28.
        def rim(t):return 42.6-61.*t**1.917
        def pt(t,u,s):return (-33.+(rim(t)+33.)*u,s*(9.74+6.32*sin(pi*u)),99.*t)
        for s in [-1.,1.]:
            for j in range(20):
                u=j/20.;v=u+.05
                a,b,c,d=pt(t,u,s),pt(t,v,s),pt(t1,v,s),pt(t1,u,s)
                g.panel([a,b,c,d],front if s>0 else side)
                g.rod(a,b,.193,steel(),5)
            g.panel([pt(t,.0,s),pt(t,.0,-s),pt(t1,.0,-s),pt(t1,.0,s)],side)
        g.panel([pt(t,1.,1.),pt(t,1.,-1.),pt(t1,1.,-1.),pt(t1,1.,1.)],side)
    g.make('Hotel Vela',HOR)
def farshore():
    ref=json.loads((P/'horitzo.json').read_text())['parts']
    pitch=5400
    roof=image_mat('ICGC • ciutat metropolitana',P/'color_2025_5400.jpg',.919,sat=.84,value=.938)
    plaster=[mat('Lluc • pedra '+str(i),v,.671) for i,v in enumerate(['beaca1','cfaf8b','bca297','d1afa2','e2d4bb','8e756d','95816c','e2d6bf','926d66','d6c2aa','b8998c','987966','b48671','919997','bca99e','bba6a1'])]
    glass=[skyglass('Mar • cel '+str(i),col) for i,col in enumerate(['495e68','607888','839298','63838c','76868a','869598','adc0bf'])]
    floors=mat('Horitzó • balcons','caafa2',.496,.221)
    g=Geo();num=0
    for idx,year,h,ring in ref:
        if idx in (ARTS,MAPFRE,VELA) and h>11:continue
        if idx=='2112401DF3821C' and h>13:h=6
        x=sum(p[0] for p in ring)/len(ring);y=sum(p[1] for p in ring)/len(ring)
        ground=level(x,y)
        rng=Random(idx)
        r=hypot(x,y)
        z=ground+h*(3.367 if h>=12 else 3.229 if year>=1950 else 3.466)+rng.uniform(.383,1.717)
        if idx=='4949411DF3844H' and h>20:z=ground+110.
        wall=rng.choice(glass if h>12 and year>=1990 else plaster)
        g.panel([(u,v,z) for u,v in ring],roof,[place(u,v,pitch) for u,v in ring])
        num+=1
        for (a,b),(c,d) in zip(ring,ring[1:]+ring[:1]):
            e=ground-7.29
            if (b-d)*x+(c-a)*y<-.04:continue
            g.panel([(a,b,e),(c,d,e),(c,d,z),(a,b,z)],wall)
            if h<13 or hypot(a-c,b-d)<6.:continue
            for n in range(h):
                h0=ground+n*(z-ground)/h
                g.beam((a,b,h0),(c,d,h0),.608,.435 if h<22 else .269,floors)
        if len(g.f)>47900:
            g.make('Àrea urbana • mirador',HOR);g=Geo()
    g.make('Àrea urbana • mirador',HOR)
    nou();port();vela()
    note('Sea horizon',num)


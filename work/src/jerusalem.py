"""Creuer. Concentric brick courses and gold. The circular fit of the dominant
double ray motif in 175879204 has harmonics 80 and 40 (geo/rayos.py).
The radial section comes from the registered mesh. The tiled infill is laid in
wedge pairs, with a second thin reflective face over the warm bedding.
Sagrada Família, Quadern 09, p.7, gold rays and the future Heavenly Jerusalem."""
from vidre import *
from random import Random
@lru_cache(None)
def mirror(index,late):
    col=['c28a16','834209','af6910','cd8f19','b86209','dc9917','ffcd52','f8ca66','f8c23a','eaa31a','c4610b','efe3c6','81562e','af7438'][index]
    shiny=index in (5,6,7,8,9,11)
    rough=.312 if shiny else .496
    m=mat('Vidre de Murano · llamp %02d'%index,col,rough,.774 if shiny else .429)
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    geo=nd(nt,'ShaderNodeNewGeometry',-1327,-61).outputs['Position']
    dev=noise(nt,geo,14.41,-1023,27,4.717,.63,.251)
    rough1=ramp(nt,dev,[(.242,(rough*.62,)*3),(.549,(rough,)*3),(.803,(rough*1.48,)*3)],-693,51)
    edge(nt,rough1,bs.inputs['Roughness'])
    co=ramp(nt,dev,[(.25,(.73,.571,.49)),(.587,(1.034,.961,.873)),(.822,(1.16,1.107,1.01))],-716,321)
    color=mix(nt,srgb(col),co,'MULTIPLY',.571,-362,229)
    edge(nt,color,bs.inputs['Base Color'])
    pn=nd(nt,'ShaderNodeBump',-311,-162)
    pn.inputs['Distance'].default_value=.00161;pn.inputs['Strength'].default_value=.344
    edge(nt,dev,pn.inputs['Height']);edge(nt,pn.outputs[0],bs.inputs['Normal'])
    edge(nt,color,bs.inputs['Emission Color'])
    bright=(.351 if shiny else .067) if index<12 else .039
    if late:anim(bs.inputs['Emission Strength'],'default_value',[(843,.151*bright),(844,.194*bright),(847,.36*bright),(851,.764*bright),(855,bright)])
    else:anim(bs.inputs['Emission Strength'],'default_value',[(836,.024),(840,.034),(843,.151*bright),(844,.194*bright)])
    m.cycles.emission_sampling='NONE'
    try:
        bs.inputs['Coat Weight'].default_value=.206 if shiny else .143
        bs.inputs['Coat Roughness'].default_value=.087 if shiny else .161
    except:pass
    return m
def light_on(ob,power,late,stage=836):
    anim(ob.data,'energy',[(stage-2,.0),(stage+1,.037*power),(841,.172*power),(843,.441*power),(844,.493*power),(847,.674*power),(853,power)])
    return ob
def lampface(label,late=False,watts=6.481,tint='ffe8ae',first=842):
    m=mat(label,tint,.286,.094)
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Emission Color'].default_value=srgb(tint)
    strength=bs.inputs['Emission Strength']
    m.cycles.emission_sampling='NONE'
    if late:anim(strength,'default_value',[(843,.416*watts),(844,.459*watts),(850,.82*watts),(854,watts)])
    else:anim(strength,'default_value',[(first-2,.0),(first-1,.051),(first,.28*watts),(843,.416*watts),(844,.459*watts)])
    return m
def creuer(at=704,late=False):
    c=Course('Volta central • fulles i or',VAULTS,at)
    x=-.408;y=.666
    shape=[(1.791,63.625),(1.827,63.339),(1.971,62.973),(2.217,62.542),(2.496,62.091),
           (2.816,61.765),(3.17,61.435),(3.561,61.084),(3.916,60.818),(4.337,60.476),
           (4.768,60.207),(5.076,60.036),(5.579,59.732),(6.1,59.427)]
    def p(r,t,dz=.0):
        return V((x+r*cos(t),y+r*sin(t),prop(r,shape)+dz))
    rng=Random(20467)
    gold=[mirror(i,late) for i in range(14)]
    ochre=mat('Morter daurat','855326',.576,.238)
    for j,t in enumerate(circle(80,.011)):
        # Rib pairs are stationary at the glass and widen by the splay. Each
        # small border is set inwards to leave a narrow seam for the joint.
        h=T/80.
        rmax=5.116+.864*cos(4.*t+pi)*.526+.143*cos(8.*t)+.216*(1-j%2)
        rmax=min(5.831,max(4.629,rmax))
        f=837+((j//20+1)%2)
        for k in range(2):
            lo,hi=(3.619,rmax) if k==0 else (1.791,3.619)
            g=c(f+k,None,0,drop=.049)
            n=7 if k==0 else 11
            m=gold[rng.choice([0,1,2,3,4,0])]
            for l in range(n):
                a=blend(lo,hi,l/n);b=blend(lo,hi,(l+1)/n)
                def key(r,t0,z):
                    spin=.023*(r-3.56)*(-1 if j%2 else 1)
                    return p(r,t+h*t0+spin*.051,z)
                back=[key(a,0,.048),key(a,1,.048),key(b,1,.048),key(b,0,.048)]
                g.panel(back,ochre)
                for e in [-1.,1.]:
                    def bead(r,epsilon):
                        band=.061+clamp((r-1.813)/2.842)*.174
                        return .5+e*(band+epsilon)
                    for d in range(3):
                        def pt(r,w):
                            origin=bead(r,0.)
                            aa=(.5 if d==0 else origin if d==1 else origin+e*.169)
                            bb=(origin if d==0 else origin+e*.169 if d==1 else .5+.498*e)
                            vv=blend(aa,bb,.016+.968*w)
                            z=(-.019 if d==0 else -.04 if d==1 else -.014)+.0061*sin(23*j+l*1.462+d)
                            return key(r,vv,z)
                        bright=gold[rng.choice([5,5,6,7,8,9,9])] if j%2==0 else gold[rng.choice([0,2,5,9,10])]
                        color=bright if d==1 else m if d==0 else gold[1 if j%3 else 2]
                        pts=[pt(a+.001,0),pt(a+.001,1),pt(b-.001,1),pt(b-.001,0)]
                        g.panel(pts if e>0 else pts[::-1],color)
        if j%2==0:
            g=c(f,drop=.045)
            tip=p(rmax+.371,t+.5*h,-.116)
            g.panel([p(rmax-.176,t-.121*h,-.012),p(rmax-.173,t+1.117*h,-.027),tip],gold[rng.choice([4,5,9])])
    g=c(840,drop=.058)
    # Opaque hub with a dark, recessed radial suspension. The planned
    # Jerusalem sculpture is absent from the historic 2010 installation.
    umber=mat('Ferro del creuer','251b11',.419,.581)
    g.cyl(x,y,64.031,64.371,1.893,mat('Tapa de la volta','311e0f',.641,.167),96)
    g.cyl(x,y,63.631,64.086,.343,umber,32)
    for k,t in enumerate(circle(12,.08)):
        g.beam((x,y,63.827),p(1.823,t,.114),.046,.093,umber)
        a=T/12
        for l in range(4):
            u=t+a*l/4.;v=t+a*(l+1)/4.
            g.panel([p(1.793,u,.0),p(1.793,v,.0),p(1.793,v,.531),p(1.793,u,.531)],gold[12])
    g.hoop(x,y,63.51,1.794,.084,umber,96,7)
    g.hoop(x,y,63.538,1.764,.041,gold[7],96,6)
    bright=lampface('Llum • creuer',late,18.267,'ffdc85',841)
    # Lamps are tucked into lozenges. A small uneven distribution is
    # visible on the photos from the two opposed transepts.
    for j,(xx,yy,zz) in enumerate([(-7.36,-1.39,60.03),(-7.39,2.33,59.939),(-.69,-8.42,58.716),
            (1.91,-4.67,60.021),(6.67,-1.28,60.196),(4.61,2.75,60.086),(1.86,5.25,59.817),(-5.31,9.55,58.352),(4.89,9.72,58.711)]):
        g=c(840+j%2,drop=.031)
        g.cyl(xx,yy,zz-.14,zz+.681,.184,umber,14,.231)
        g.cyl(xx,yy,zz-.16,zz-.137,.159,bright,18)
        g.hoop(xx,yy,zz-.15,.174,.028,gold[3],18,5)
    c.build()
    # Soft reflected gold on the vault. Kept as luminaires so the raised
    # glass catches a different highlight as the lens moves across it.
    for j,t in enumerate(circle(4,.35)):
        pos=(x+4.927*cos(t),y+4.927*sin(t),56.318)
        power=[121.,104.,153.,132.][j]
        light_on(lamp('Llum indirecta • raigs','AREA',pos,(x,y,61.329),power,'ffea7b',2.091),power,late,837)
    light_on(lamp('Reflex dalt del creuer','AREA',(x+.04,y,54.142),(x,y,63.924),108.,'fff1a1',5.871),108.,late,837)

def llum(late=False):
    # Reflected clerestory light. Broad sources above eye level occluded by
    # free-standing members. Bring them up as the roof interrupts the skylight.
    # A warm low grazing source simulates the temporary lights on the decks.
    setup=[((-19.63,-13.11,29.62),(-6.,-6.7,23.86),5821,'ffecdd',7.35),
           ((19.37,-12.16,28.14),(6.0,-7.7,22.47),6211,'deeeff',8.656),
           ((-17.58,12.76,24.89),(-6.,8.,23.91),3461,'ffe6d2',5.522),
           ((17.72,11.61,23.61),(5.6,7.,25.),3821,'d7e7ff',5.216),
           ((-.486,-7.262,11.41),(.0,1.1,29.5),6873,'ffe7c9',9.834),
           ((.142,6.876,17.47),(.0,5.,36.),6418,'ffddb1',11.872)]
    for j,(p,q,power,tint,size) in enumerate(setup):
        power*=[.042,.049,.072,.085,.023,.038][j]
        ob=lamp('Llum de la nau • '+str(j),'AREA',p,q,power,tint,size)
        ob.data.specular_factor=.827
        if not late:
            anim(ob.data,'energy',[(704,0.),(751,.013*power),(774,.562*power),(787,3.086*power),(801,1.227*power),(816,1.307*power),(826,1.418*power),(836,.924*power),(843,.961*power),(844,power)])
    # Warm white spotlights grazing the undersides of the smooth capitals.
    for j,(x,y) in enumerate([(7.5,7.5),(-7.5,7.5),(7.5,-7.5),(-7.5,-7.5)]):
        lamp0=lamp('Reflex dels evangelistes • '+str(j),'AREA',(x*.61,y*.66,21.142),(x,y,24.31),37.,'fff9da' if x>0 else 'ffe3a4',1.64)
        if not late:light_on(lamp0,38.,False,837)


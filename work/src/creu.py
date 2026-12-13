"""Seven crane loads. Double twist sections change from an octagonal connection
at the core to square ends. Surface definition is the intersection of two sets
of counter-rotating planes. Positive Z through the nave, X towards Nativity.
Lengths in metres, sloping windows inspected at each sectional change. The steel
members, interior linings, courses of enamelled tile, seals, folded corners and
each side of the glass are separate surfaces. Not a fabrication drawing.
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from cimboris import *
from itertools import product
from random import Random
XCAT=CT+'/20   Creu'
JEWELS=CT+'/21   Ceràmica i inscripcions'
FORT=CT+'/22   Bastides i xarxes'
MAQUINA=CT+'/23   Grua central darrere de la Glòria'
LAMP=CT+'/24   Enllumenat'
# Z155.50 + the lower 7.25 + the 4.85 knuckle + upper 4.9, span 13.5.
ZPOINT=155.50
HUBMID=165.175
HALF=2.425
HALFSPAN=6.75
RADIUS=1.792
DIA=RADIUS/sqrt(2.)
XX=V((1,0,0));YY=V((0,1,0));ZZ=V((0,0,1));ZERO=V((0,0,0))
# (outward, right, up, length)
AXES={'foot':(-ZZ,XX,-YY,7.25),'apex':(ZZ,XX,YY,4.90),'N':(XX,YY,ZZ,4.325),
    'P':(-XX,-YY,ZZ,4.325),'G':(-YY,XX,ZZ,4.325),'M':(YY,-XX,ZZ,4.325)}
MASS={'foot':24.,'N':11.3,'P':11.3,'G':12.8,'M':12.8}
NOMS={'foot':'Braç inferior • 7,25 m','N':'Naixement','P':'Passió','M':'Absis','G':'Glòria','apex':'Braç superior • 4,90 m','core':'Nucli • sis cares'}
SCHEDULE={'foot':1231,'core':1232,'N':1232,'P':1232,'M':1232,'G':1245,'apex':1270}
KEYS_GLOW=[(1200,0.),(1273,0.),(1279,.0),(1286,.021),(1288,.078),(1290,.571),(1292,.987),(1295,1.),(1296,.0),(1368,.0),(1369,1.),(1379,.979),(1387,.673),(1391,.167),(1395,.017),(1398,.0),(1440,.0)]
def timed(node,power=1.,color='ffdfaa',floor=.0):
    node.inputs['Emission Color'].default_value=srgb(color)
    anim(node.inputs['Emission Strength'],'default_value',[(f,power*v+floor) for f,v in KEYS_GLOW])
@lru_cache(None)
def enamel():
    tiles=[]
    for j,s in enumerate(['e9e6e1','e4e2df','e8e6e2','e6e4df','eceae5','e5e2df','e8e6e1']):
        m=mat('Creu • esmalt blanc %d'%(j+1),s,.267+.056*cos(j*.644),.049)
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        bs.inputs['Coat Weight'].default_value=.294+.127*cos(1.74*j)
        bs.inputs['Coat Roughness'].default_value=.239+.041*cos(j*1.616)
        co=nd(nt,'ShaderNodeTexCoord',-1083,-133).outputs['Object']
        pot=noise(nt,co,29.773,-854,-21,2,.601,.423)
        orange=ramp(nt,pot,[(.283,(.107,.107,.107)),(.723,(.347,.347,.347))],-626,-147)
        edge(nt,orange,bs.inputs['Roughness'])
        n=nd(nt,'ShaderNodeBump',-297,-291)
        n.inputs['Distance'].default_value=.001013
        n.inputs['Strength'].default_value=.371
        edge(nt,pot,n.inputs['Height']);edge(nt,n.outputs['Normal'],bs.inputs['Normal'])
        timed(bs,.924+.103*sin(j),'ffde9f')
        tiles.append(m)
    lining=pbr('Torre • ònix interior','d3ab84','granite_tile',3.837,.316,.002,.417,.15,.0002)
    timed(lining.node_tree.nodes.get('Principled BSDF'),3.471,'ffda83')
    joints=mat('Creu • junt de ciment','e1ddd4',.698,.022)
    nickel=mat('Creu • acer doblegat','898886',.283,.764)
    gasket=mat('Creu • neoprè negre','292624',.47,.088)
    glass=[]
    for j,s in enumerate(['b5c2d1','a3b7c7','97abb7','bfc7d2']):
        m=mat('Creu • vidre corbat '+str(j+1),s,.027+j*.009,.402)
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        bs.inputs['IOR'].default_value=1.521
        bs.inputs['Transmission Weight'].default_value=.517
        bs.inputs['Coat Weight'].default_value=.816
        bs.inputs['Coat Roughness'].default_value=.068
        timed(bs,1.707+.164*j,'ffcf79',.004+.001*j)
        glass.append(m)
    haze=mat('Creu • reflector de coure','e9b367',.316,.42)
    timed(haze.node_tree.nodes.get('Principled BSDF'),3.861,'ffdb92')
    return tiles,lining,joints,nickel,gasket,glass,haze
@lru_cache(None)
def filet():
    m=mat('Creu • cantells arrodonits','f1f0ee',.389,.041)
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Coat Weight'].default_value=.324
    bs.inputs['Coat Roughness'].default_value=.184
    timed(bs,.914,'ffdfad')
    return m

def enameled(g,quad,normal,rng,du,dv,scale=1.,phase=0):
    # Ruled sheet, sampled on a triangular lattice. Alternately a tip and
    # a full tile touch the edge of each course. Edge cut pieces share the
    # same bedding surface as the full modules. A glossier rim stands 5 mm
    # out from the inset and the thumb-rounded corners avoid needle highlights.
    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()
    a,b,c,d=quad
    n=normal.normalized()
    p=lambda u,v: a.lerp(b,u).lerp(d.lerp(c,u),v)
    if (b-a).cross(d-a).dot(n)<0:quad=quad[::-1]
    g.prism([x-.018*n for x in reversed(quad)],-n*.098,mortar)
    if du<1 or dv<1:return
    def die(j):
        return [0.]+[(i+.5)/du for i in range(du)]+[1.] if ((j+phase)%2 and du>=2) else [i/du for i in range(du+1)]
    hot=filet()
    for j in range(dv):
        L=die(j);R=die(j+1)
        lower=[p(u,j/dv) for u in L];upper=[p(u,(j+1)/dv) for u in R]
        i=k=0
        while i<len(L)-1 or k<len(R)-1:
            if k==len(R)-1 or i<len(L)-1 and L[i+1]<=R[k+1]:
                tri=[lower[i],lower[i+1],upper[k]];i+=1
            else:
                tri=[lower[i],upper[k+1],upper[k]];k+=1
            normal1=(tri[1]-tri[0]).cross(tri[2]-tri[0])
            if normal1.dot(n)<0:tri.reverse();normal1.negate()
            if normal1.length<1.e-7:continue
            normal1.normalize()
            mid=sum(tri,ZERO)/3
            r=min((pt-mid).length for pt in tri)
            tile=rng.choice(tiles)
            if r<.031:
                g.panel(tri,tile)
                continue
            # The outermost strips meet along the median, with a slim
            # recessed white joint and relief along the inner bevel.
            outer=g.verts(tri)
            for h in range(3):
                q=tri[h]
                g.panel([q,tri[h-1],tri[h-1]-.023*n,q-.023*n],mortar)
            scale=min(1.23,.137/r)
            corners=[]
            for h in range(3):
                q=tri[h]
                u=q.lerp(tri[h-1],.047*scale)
                v=q.lerp(tri[(h+1)%3],.047*scale)
                corners.extend([u,q.lerp(mid,.016*scale),v])
            h=.00447+rng.uniform(-.00069,.00076)
            pos=[]
            for u,z in ((.037*scale,.00064),(.069*scale,h),(.119*scale,h-.0004),(.159*scale,.00184)):
                loop=g.verts([x.lerp(mid,u)+normal1*z for x in corners])
                if pos:
                    for t in range(9):
                        tt=(t+1)%9
                        g.fc((pos[-1]+t,pos[-1]+tt,loop+tt,loop+t),hot if len(pos)<3 else tile)
                else:
                    for f in range(3):
                        y=3*f;pr=(y+8)%9
                        g.fc((outer+(f+2)%3,outer+f,loop+y,loop+pr),mortar)
                        g.fc((outer+f,loop+y+2,loop+y+1,loop+y),mortar)
                pos.append(loop)
            g.fc(tuple(range(loop,loop+9)),tile)
def fillets(g):
    # A smooth concave fillet between each pair of the six axial octagons.
    # The eight spherical corners are unwound into triangular patches.
    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()
    rng=Random(1216)
    def arc(A,B,C,t,u):
        angle=pi*.5*t
        H=HALF
        r=H-blend(RADIUS,DIA,abs(u))
        return (A+B)*H-(A*sin(angle)+B*cos(angle))*r+C*(DIA*u)
    for A,B,C in [(XX,YY,ZZ),(YY,ZZ,XX),(ZZ,XX,YY)]:
        for s1,s2 in product([-1.,1.],repeat=2):
            a,b=A*s1,B*s2
            for s3 in [-1.,1.]:
                c=C*s3
                for j in range(9):
                    t0=j/9;t1=(j+1)/9
                    q=[arc(a,b,c,t,u) for t,u in [(t0,0.),(t0,1.),(t1,1.),(t1,0.)]]
                    ang=(t0+t1)*pi*.25
                    normal=a*sin(ang)+b*cos(ang)+c*.412
                    enameled(g,q,normal,rng,6,1,phase=j)
    for s,t,q in product([-1.,1.],repeat=3):
        A,B,C=s*XX,t*YY,q*ZZ
        center=(A+B+C)*DIA
        # Sample the three boundary arcs and bridge them to a shallow raised corner.
        # All shared boundary samples coincide exactly with the preceding fillet.
        P=(A+B+C)*(HALF-(HALF-DIA)*sqrt(2./3.))
        for a,b,c in [(A,B,C),(B,C,A),(C,A,B)]:
            for j in range(9):
                l,r=arc(a,b,c,j/9,1.),arc(a,b,c,(j+1)/9,1.)
                for i in range(6):
                    p0,p1=i/6.,(i+1)/6.
                    def stem(v,m):
                        z=v.lerp(P,m)
                        return (A+B+C)*HALF-( ((A+B+C)*HALF-z).normalized()*((HALF-DIA)*sqrt(2.)) )
                    u0,u1,v1,v0=stem(l,p0),stem(r,p0),stem(r,p1),stem(l,p1)
                    normal=(A+B+C)*HALF-(u0+u1+v1+v0)*.25
                    if i<5:enameled(g,[u0,u1,v1,v0],normal,rng,1,1)
                    else:g.panel([u0,u1,P],rng.choice(tiles))
    # The six mating outlines remain open. The steel is seen before final grouting.
    for k,(A,X,Y,h) in AXES.items():
        for angle in circle(8):
            def at(r,d,q):return A*d+r*(X*cos(q)+Y*sin(q))
            a=angle;b=a+pi/4
            g.rod(at(RADIUS-.123,HALF-.079,a),at(RADIUS-.123,HALF-.079,b),.082,nickel,9)
            g.rod(at(RADIUS-.018,HALF-.005,a),at(RADIUS-.018,HALF-.005,b),.03,tiles[3],7)
            g.rod(at(RADIUS-.214,HALF-.071,a),at(RADIUS-.214,HALF-.071,b),.063,nickel,7)
            for s in [.173,.413,.793]:
                p=at(RADIUS-.167,HALF-.111,a).lerp(at(RADIUS-.167,HALF-.111,b),s)
                g.rod(p,p+A*.191,.029,nickel,6)
    g.rod((.0,.0,-1.854),(.0,.0,1.823),.23,haze,14,.114)
    # Temporary internal stair, bracing and bridle at the hub.
    for j in range(25):
        b=.372+j*.209
        h=-2.331+.178*j
        g.sector(0,0,b,b+.234,.216,1.003,h,h+.053,nickel,2)
        p=V(polar(0.,0.,h,.972,b))
        q=V(polar(0.,0.,h+.178,.972,b+.209))
        g.rod(p+ZZ*.817,q+ZZ*.817,.016,nickel,8)
        if j%3==0:g.rod(p,p+ZZ*.844,.017,nickel,7)
    for a in circle(8,.3927):
        for z in (-1.144,.591):
            p=V(polar(0.,0.,z,1.546,a))
            q=V(polar(0.,0.,z+1.193,1.539,a+.785398))
            g.rod(p,q,.026,nickel,7)
            g.rod(p,p+ZZ*1.193,.049,nickel,8)
def dimensions(k,t):
    # Intersection of opposite-handed twists of two square sections.
    # Radius alternates between the axes and the 45 degree arrises.
    base=RADIUS*cos(pi/8)
    end=2.249
    spin=(1.-t)*pi/8
    scale=base+(end-base)*t**1.423
    return scale/cos(spin),scale/(cos(spin)+sin(spin))
def brachium(g,k,sides=(0,1,2,3),lo=0.,hi=1.):
    A,X,Y,H=AXES[k];foot=k=='foot';up=k=='apex'
    if not up and not foot:
        # The four side end squares stand on a corner. The 45° rotation is a
        # symmetry of the inner octagon. The original bearing remains unchanged.
        X,Y=(X+Y)/sqrt(2.),(Y-X)/sqrt(2.)
    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()
    rng=Random(16023+'NPGM'.find(k)+12*foot)
    steps=5 if foot else 3
    # Each half of a window occupies one ruled sheet. The ridge and the two
    # jambs are independent. The window widens toward the square outer end.
    for i in sides:
        a=i*pi/2
        B=cos(a)*X+sin(a)*Y
        C=-sin(a)*X+cos(a)*Y
        for s in [-1.,1.]:
            def pt(u,t,d=.0):
                R,L=dimensions(k,t)
                x=blend(R,L,u);y=L*u*s
                # Notch cut in the lower arm fits the diamond crown. Folded end
                # planes elsewhere resolve to four projecting corners.
                notch=1.403*(1.-u) if foot else (.421*(1.-u) if not up else .119*(1.-u))
                return A*(HALF+t*H-notch*max(0.,(t-.691)/.309)**1.43)+B*(x-d)+C*y
            if not foot and not up:
                from finestra import facet
                facet(g,k,A,B,C,s,pt,rng)
                continue
            def window(t):
                return min(.769,.719*t**.991)+.002
            profile=sorted(set([0.,1.,.691]+[j/(steps*5) for j in range(steps*5+1)]))
            for j,(t,v) in enumerate(zip(profile,profile[1:])):
                norm=B+C*(s*(.34*(1.-t)))
                q=[pt(window(t),t),pt(1.,t),pt(1.,v),pt(window(v),v)]
                enameled(g,q,norm,rng,5,1,phase=j)
                g.panel([pt(window(t),t,.167),pt(window(v),v,.167),pt(1.,v,.175),pt(1.,t,.175)],lining)
                g.rod(pt(1.,t,.024),pt(1.,v,.024),.039,tiles[1],8)
                e0=pt(window(t),t,.016);e1=pt(window(v),v,.016)
                g.rod(e0,e1,.032,nickel,9);g.rod(e0+B*.024,e1+B*.021,.019,gasket,8)
                g.rod(pt(window(t),t,.141),pt(window(v),v,.141),.079,nickel,9)
                if s>0:g.rod(pt(0.,t,.018),pt(0.,v,.018),.021,gasket,8)
                if not j%2:g.rod(e0+B*.004,e0+B*.043,.013,nickel,6)
            # Glazing panels, pressed outward in shallow pyramids. The lead of a
            # window is split between the half-facets at the axial ridge.
            for j in range(steps):
                v0=j/steps;v1=(j+1)/steps
                def P(u,t,z=.039):return pt(u*window(t),t,z)
                for t in (v0,v1):
                    g.rod(P(.0,t,.027),P(1.,t,.027),.024,gasket,8)
                    g.rod(P(.0,t,.088),P(1.,t,.088),.037,nickel,8)
                # Follow the stepped windowlight to the tip profile.
                poly=[P(.0,v0),P(1.,v0),P(1.,blend(v0,v1,.5)),P(1.,v1),P(.0,v1),P(.0,blend(v0,v1,.5))]
                centre=P(.496,blend(v0,v1,.517),.04-.097*v1)
                for p,q in zip(poly,poly[1:]+poly[:1]):
                    n0=(q-p).cross(centre-p)
                    g.panel([p,q,centre] if n0.dot(B)>0 else [q,p,centre],rng.choice(glass))
                if j in (1,3) and foot:
                    g.rod(P(0.,v0,.391),P(.981,v1,.359),.046,nickel,6)
            # Main steel member and a warm return behind the glazing.
            for j in range(9):
                t0=j*.10465;t1=(j+1)*.10465
                g.beam(pt(.81,t0,.258),pt(.81,t1,.258),.134,.157,nickel)
                g.beam(pt(.774,t0,.338),pt(.774,t1,.338),.09,.143,haze)
                if j in [1,4,8]:
                    g.beam(pt(.926,t1,.263),pt(.194,t1,.531),.042,.076,nickel)
            if not foot:
                for u in [.1,.951]:
                    q=pt(u,.947,.211)
                    g.rod(q,q-A*.216,.063,nickel,9)
        if not foot:
            # Star-shaped axial light at each outward-facing end; a line with a
            # shallow concave cusp joins the centre of the pane to each corner.
            for s in [-1.,1.]:
                n=B
                for j in range(8):
                    def end(u,v):
                        R,L=dimensions(k,1.)
                        w=1.-u
                        recess=.544 if up else .881
                        e=(.119 if up else .421)
                        rim=pt(u,1.,.0)
                        z=HALF+H-.175-e*w+.019*sin(pi*u)
                        if up:z=HALF+H-.014-.063*u
                        if up:
                            curve=A*z+(B+C*s*u)*(recess*(.373+.627*w*w))
                        else:
                            # Lozenges in the four enamel facets enclose a
                            # concave luminaire with points on the cardinal axes.
                            armature=.423+.224*u**3.447
                            curve=A*(HALF+H-.096+.041*u)+(B+C*s*u)*armature
                        return rim.lerp(curve,v)
                    t0=j/8;t1=(j+1.)/8
                    p,q,r,t=[end(u,v) for u,v in [(t0,0.),(t1,0.),(t1,1.),(t0,1.)]]
                    enameled(g,[p,q,r,t],A+B*.187,rng,1,7)
                    center=A*(HALF+H-(.004 if up else .074))
                    g.panel([t,r,center],glass[1]);g.rod(t,r,.014,nickel,8)
                    g.panel([v-A*.103 for v in (t,r,center)],haze)
                    if j==0:g.rod(t,center,.017,nickel,8)
                    if j==7:
                        g.rod(q,r,.038,tiles[3],8)
                        g.rod(r,center,.018,nickel,8)
    if not foot:
        # LED luminaires behind a perforated disc at the extremities. Red
        # aviation lights and graphite leads are individually attached.
        if not up:
            c=A*(HALF+H-.041)
            lens=mat('Projector • llentilla','a3bdcf',.081,.334)
            if not lens.get('connected'):
                timed(lens.node_tree.nodes['Principled BSDF'],4.551,'fff7dc')
                lens['connected']=1
            plate=c-.036*A
            g.rod(plate-.077*A,plate,.451,gasket,42)
            for j,rad in [(1,.0),(6,.104),(12,.207),(18,.314),(22,.401)]:
                for b in circle(j,.228):
                    p=plate+(X*cos(b)+Y*sin(b))*rad
                    g.rod(p,p+A*.017,.041,lining,9)
                    g.rod(p+A*.016,p+A*.025,.036,lens,10)
            q=A*(HALF+H-.319)+ZZ*3.039
        else:q=XX*1.809+YY*1.776+ZZ*(HALF+H-.032)
        g.rod(q,q+ZZ*.101,.11,nickel,14)
        g.rod(q+ZZ*.084,q+ZZ*.229,.162,gasket,18)
        g.rod(q+ZZ*.118,q+ZZ*.19,.166,glass[3],18)
        g.rod(q+ZZ*.218,q+ZZ*.258,.177,nickel,18)
        g.rod(q+XX*.206+YY*.083,q+XX*.206+YY*.083+ZZ*.704,.009,nickel,8)
        if up:
            for l in (-1.,1.):
                for r in (-1.,1.):
                    p=V((2.087*l,2.084*r,7.238))
                    g.box(p,(.226,.218,.117),nickel)
                    g.rod(p-.047*ZZ,p+ZZ*.107,.049,gasket,10)
            # Stainless steel underside, diaphragm and drilled ventilation row.
            for i,b in enumerate(circle(8)):
                a=b+T/8.
                def ring(H,r,t):return ZZ*H+r*(XX*cos(t)+YY*sin(t))
                polygon=[ring(HALF,0.,a),ring(HALF,1.737,a),ring(HALF,1.737,b)]
                g.panel(polygon,nickel)
                for j in range(1,14):
                    t=j/14.
                    for m in range(j):
                        p=polygon[0].lerp(polygon[1].lerp(polygon[2],(m+.5)/j),t)
                        g.rod(p,p-ZZ*.007,.029,gasket,7)
            for s in (-1.,1.):
                for z in np.arange(HALF,HALF+4.024,.247):
                    g.rod((-1.077,s*.004,z),(-.557,s*.004,z),.019,nickel,8)
                g.cyl(-.803+s*.247,.0,HALF,HALF+4.18,.026,nickel,8)
    # Internal ladder and service ring for the upright shaft.
    if foot:
        for j in range(28):
            z=-2.584-j*.222
            g.box((.0,1.249,z),(.56,.134,.057),nickel)
        for s in [-1.,1.]:
            g.box((s*.271,1.249,-5.649),(.057,.181,6.427),nickel)
def flange(g,k):
    # Mating frame and radial web, visible against the open joint during a lift.
    # Bolt plates, inspection slots, diagonal struts and ring of lifting sockets.
    A,X,Y,H=AXES[k];D=HALF+.054
    _,_,mortar,nickel,gasket,glass,_=enamel()
    steel=mat('Vora interior • acer rectificat','adacac',.223,.636)
    def p(a,r,d=0.):return (D+d)*A+r*(X*cos(a)+Y*sin(a))
    if k=='G':
        from descarrega import flange_g
        flange_g(g,A,X,Y,D,H,p)
    for j,a in enumerate(circle(8)):
        b=a+T/8.
        if k=='G':continue
        g.beam(p(a,1.69),p(b,1.69),.195,.149,nickel)
        for s in (-1.,1.):
            g.beam(p(a,1.699,s*.065),p(b,1.699,s*.065),.188,.021,steel)
        g.beam(p(a,.294),p(a,1.618),.082,.067,steel)
        g.beam(p(a,.298),p(b,.298),.118,.114,nickel)
        g.beam(p(a,.251,.004),p(a,.437,.004),.148,.112,nickel)
        for r in (.26,.368,1.508,1.575):
            g.rod(p(a,r,-.061),p(a,r,-.079),.031,steel,6)
        for u in (.098,.267,.454,.63,.779,.901):
            q=p(a,1.707,-.071).lerp(p(b,1.707,-.071),u)
            g.rod(q,q-A*.022,.027,gasket,8)
            if u in (.098,.63,.901):g.rod(q-.023*A,q-.034*A,.023,steel,6)
        g.beam(p(a,1.542),p(a,1.692,.473),.056,.052,nickel)
        if j%2:
            g.beam(p(a,1.529,.115),p(a,1.766,H-.244),.129,.117,nickel)
            g.beam(p(a,.365,.122),p(a,1.713,H-1.814),.063,.064,nickel)
    for s in (-1.,1.):
        p0=A*(D+.209)+X*(.582*s)+Y*1.561
        p1=A*(HALF+H-.914)+X*(.26*s)+Y*2.654
        for v in [p0,p1]:
            g.beam(v-.077*A,v+.077*A,.119,.112,nickel)
            g.rod(v-Y*.177,v+Y*.157,.059,steel,8)
def piece(k,origin=ZERO):
    g=Geo(tuple(origin))
    if k=='core':fillets(g)
    else:brachium(g,k)
    if k in ('N','P','M','G'):flange(g,k)
    return g


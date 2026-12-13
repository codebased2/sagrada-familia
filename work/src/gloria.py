"""Una hipòtesi per a la Glòria.
The Foundation's Feb 2026 SF08 pp 2–4 and the two museum models are
the main constraints. See qa/gloria/elevation.png for the rectified crop.
Coordinates in m. Forecourt and art are a speculative architectural study.
No proposed demolitions of the next block are modelled.
"""
from sagristia import cloister_bay
from mallorca import *
from bell import carved,smalt,CASES,campaniles,bellsize,lift
from creu import timed,XX,YY,ZZ
from random import Random
from assembly import rib,Course,ringfv,vdisc,ellipse_rose
BAPT=PROP+'/02   Baptisteri i capelles'
PORCH=PROP+'/03   Nàrtex'
ART=PROP+'/04   Portes i vitralls'
GIFT=PROP+'/05   Set dons i nou cors'
CG=PROP+'/06   Construcció'
# x, z of the corner at the foot, height of the waist, height over broad tip,
# r at the springing, r at the waist. Heights from the temple setting-out plane.
FRONT=[(0.,22.826,44.892,49.667,2.714,1.197),
 (7.616,21.254,40.613,44.273,2.311,.976),
 (12.705,19.292,38.739,42.271,2.225,.912),
 (17.632,18.907,34.392,37.688,2.073,.854)]
REAR=[(0.,26.516,67.79,79.91,2.981,1.918),
 (4.147,25.82,54.416,59.493,2.316,1.087),
 (9.532,24.314,49.,53.711,2.274,1.031),
 (14.81,22.644,44.319,48.386,2.204,.919),
 (19.141,21.311,39.978,43.741,2.112,.842)]
COLUMNS=[-19.402,-14.799,-9.719,-4.771,4.771,9.719,14.799,19.402]
@lru_cache(None)
def penedes():
    group=[]
    for i,s in enumerate(['dabf96','d7c1a4','d2b899','d8c3a8','ddc9ae','c8b69e','c5b199','cfb89b','d8c5a8']):
        m=pbr('Glòria • pedra '+str(i+1),s,['grey_plaster_02','sandstone_cracks','rock_face_03'][i%3],2.648+.487*(i%5),
             [.366,.197,.171][i%3],.00208,.681,.142,.000371)
        group.append(m)
    night=[]
    for i,s in enumerate(['212d35','253848','152c2d','483b2e','272e3d','413825']):
        m=mat('Nàrtex • vitrall '+str(i),s,.177,.317)
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Coat Weight'].default_value=.49
        timed(bs,.453+.41*sin(3.61*i)**2,['f28348','ffba72','617fb5','f4c877','ee7939','eb9765'][i])
        night.append(m)
    return group,night
def railbed(g,dia,x,y,z,n=10):
    gold=smalt('c99340');pale=smalt('eee8dc')
    for a in circle(n):
        p=V(polar(x,y,z,dia,a));q=V(polar(x,y,z,dia,a+T/n))
        g.rod(p-.041*ZZ,p+.397*ZZ,.051,HNY,7,.027)
        g.rod(p+.317*ZZ,q+.317*ZZ,.034,gold,6)
        g.rod(p+.141*ZZ,q+.141*ZZ,.023,pale,6)
def lantern(c,x,y,z,waist,end,rad,bottleneck,delay,order=0,chapel=False):
    """An open, flared ruled surface, two skins with splayed diamond openings.
    The lower cut is elliptical. The building stone courses converge on a neck
    carrying a conical lantern. Pierced windows backed by recessed coloured panes.
    """
    rind,light=penedes()
    rng=Random(439+int(x*108+z*41))
    gold=smalt('d3b879',.061);milk=smalt('f7f0e5',.062)
    base=(x,y,0.)
    levels=[.0,.129,.247,.333,.461,.579,.643,.756,.811,.858,.907,.951,.999,1.]
    levels1=[.0,.062,.148,.251,.377,.484,.547,.599,.659,.719,.778,.804,.854,.894,.921,.96,1.]
    hi=waist-z
    n=12 if chapel or hi>=28 else 8
    c0=(.927 if chapel else 1.038)
    steps=levels1 if hi>=28 else levels
    if hi<28:steps=steps[:-2]+[1.]
    def height(t):return blend(z,waist,t)
    def r(t):
        # Circular sections of a hyperboloid. A secondary flare at the neck.
        A=rad**2-bottleneck**2
        return sqrt(bottleneck**2+A*(1.-t)**2.612)+max(0.,(t-.825)/.175)**2*bottleneck*.138
    def reach(t,a):
        # Lower hem falls between the branches. Shorter at the central apex.
        if chapel:return .637+.677*sin(a*4.+pi/4.)**2
        return rad*(.111+.944*cos(a)**2+.684*.5*(1.+sin(a)))
    def P(u,t,d=.0):
        b=-pi/2+T*u/n
        R=r(t)+d
        z0=height(t)+reach(t,b)*max(0.,1.-t*3.31)**2
        return V((R*cos(b),c0*R*sin(b),z0))
    def parts(i,t):
        # Triangular light wells, tall and narrow below, diamonds above.
        if hi>=28 and i in [3,4,5,6,7,8,9]:
            k=i-3
            return [.0,.23,.281,.247,.174,.118,.071,.0][k:k+2]
        if hi>=28 and 11<=i<=14:
            return [0.,.241,.011,.23,.0][i-11:i-9]
        if hi<28 and 3<=i<=7:
            return [.0,.148,.229,.151,.062,.0][i-3:i-1]
        if hi<28 and 8<=i<=11:
            return [.0,.19,.009,.225,.0][i-8:i-6]
        return [.0,.0]
    def schedule(t):
        if chapel:return prop(height(t),delay)
        return delay+(waist-z)*t*.52+(.776 if order>0 else .0)
    for i,(a,b) in enumerate(zip(steps,steps[1:])):
        left,right=parts(i,a)
        for j in range(n):
            g=c(schedule(b)+.341*sin(j*5.129+i),base,drop=.111)
            if left+right>0. and (not chapel or j%2 or a>.714):
                # Two true masonry returns around an inset pane.
                for side in (-1.,1.):
                    e0=.5*side
                    strip=[[P(j+f,t,d) for f,d in
                       ((e0,-.248),(e0,.0),(rr*side,.0),(rr*side,-.247))]
                       for t,rr in [(a,left),(b,right)]]
                    g.strip(strip,rng.choice(rind))
                    g.rod(P(j+left*side,a,.011),P(j+right*side,b,.011),.057 if not chapel else .088,rind[3],7)
                    if j%2:g.rod(P(j+left*side,a,-.056),P(j+right*side,b,-.056),.039,gold,8)
                pts=[P(j-left,a,-.227),P(j-right,b,-.227),P(j+right,b,-.227),P(j+left,a,-.227)]
                if left<=.0001:pts=pts[:3]
                if right<=.0001:pts.pop(1)
                g.panel(pts,light[(i+j)%len(light)])
                if a<.624:g.rod(P(j,a,-.211),P(j,b,-.211),.026,'Bronze',6)
            else:
                az=j-.5;az1=j+.5
                qn=max(1,round((b-a)*hi/.711))
                for l in range(qn):
                    t0=blend(a,b,l/qn);t1=blend(a,b,(l+1)/qn)
                    loop=[[P(t,w,v) for w,v in [(t0,-.233),(t1,-.233),(t1,.0),(t0,.0)]] for t in [az,j,az1]]
                    g.strip(loop,rng.choice(rind))
                    if l<qn-1:g.rod(P(az,t1),P(az1,t1),.012,rind[6],5)
                if i==0:
                    g.pipe([P(j+u*.125,a,.0) for u in range(-4,5)],.116,LIT,9)
                    g.pipe([P(j+u*.125,a,-.118)-ZZ*.053 for u in range(-4,5)],.032,gold,7)
                if a<.777 and i%2:
                    for e in [j-.357,j+.357]:
                        p=P(e,(a+b)*.5,.019)
                        g.rod(p,p+(p-V((0,0,p.z))).normalized()*.037,.051,'Bronze',8)
            # Structural ribs between the triangular light wells
            g.rod(P(j+.5,a),P(j+.5,b),.113 if chapel else .062 if a<.45 else .043,rind[4],7)
    # Conical cap, with an enamel ridge at each quarter point.
    def R(theta,t):
        return V(polar(.0,.0,blend(waist,end,t),blend(r(1.),.016,t),theta))
    for j,a in enumerate(circle(n)):
        for i in range(3):
            t=i/3;v=(i+1)/3
            g=c(schedule(1.)+.423+i*.626+.354*sin(j),base,drop=.221)
            b=a+T/n
            g.panel([R(a,t),R(b,t),R(b,v),R(a,v)],milk if i==2 and j%2 else rng.choice(rind[:5]))
            g.rod(R(a,t),R(a,v),.039 if not chapel else .072,gold if j%3==0 else LIT,6)
            if not i:g.rod(R(a,t),R(b,t),.069,HNY,6)
        if j==0:
            g=c(schedule(1.)+2.119,base)
            g.rod((0.,0.,end-.34),(0.,0.,end+.054),.131,gold,10,.014)
def pillar(g,p,q,low,high,steps,m,a=.0,twist=.0):
    """A fluted asymmetrical star-turn shaft set between two branch points."""
    outward=(V(q)-V(p)).normalized()
    U=outward.cross(V((1.,.0,.0))).normalized()
    W=outward.cross(U)
    def layer(t):
        c=V(p).lerp(V(q),t)
        r=blend(low,high,t)
        return [c+(W*sin(w)+U*cos(w))*r*(1 if j%2 else .892) for j,w in enumerate(circle(2*steps,a+twist*t))]
    g.strip([layer(u) for u in [0.,.51,1.]],m)
def skylights(first,last):
    c=Course('Creació • cors dels àngels',GIFT,first)
    for group,arr in enumerate([REAR,FRONT]):
        for j,(x,z,waist,top,r,b) in enumerate(arr):
            for s in ((1.,-1.) if j else (1.,)):
                y=-59.227 if group==0 else -63.787
                # Lintel, masonry and the final conical crowns follow the columns.
                delay=1333.126-abs(x)*.15+group*1.931+sin(x*s*11.369)*.483
                lantern(c,x*s,y,z,waist,top,r,b,delay,j)
    c.build()

DECK=3.322
def portico(first,last):
    # The gallery is carried across the curb of Mallorca, leaving the
    # opposing houses and the next block intact. Artwork is illustrative.
    stone,glass=penedes()
    bronze=mat('Nàrtex • bronze verd','344544',.391,.662)
    bronze2=mat('Nàrtex • bronze gastat','8f8972',.319,.744)
    bronze3=mat('Nàrtex • bronze en relleu','55635c',.427,.517)
    smoke=mat('Nàrtex • llinda ombrívola','463a30',.812)
    rng=Random(1819)
    # Abutment and edge beams behind the first line of the street.
    c=Course('Nàrtex • peu de la plaça',PORCH,first)
    for j in range(11):
        x=(j-5)*4.071
        g=c(1314+j*.313,(x,.0,.0))
        # Retaining wall and vertical bearing
        g.box((.0,-54.361,.398),(4.069,5.43,5.813),stone[6])
        g.box((.0,-57.11,1.18),(3.857,1.19,3.668),stone[3])
        g.box((.0,-58.287,.031),(1.661,1.657,5.669),stone[5])
        g.box((.0,-57.741,2.972),(4.09,3.154,.669),stone[7])
        g=c(1316+j*.412,(x,.0,.0))
        g.box((.0,-62.906,DECK-.454),(1.364,9.041,.566),HNY)
        g.beam((0.,-58.041,.731),(0.,-62.617,DECK-.542),1.31,.626,GLO)
        for q in range(6):
            y=-59.868-q*1.396
            b=c(1317+j*.357+.268*q,(x,y,.0),drop=.214)
            b.box((.0,.0,DECK-.243),(4.076,1.396,.462),stone[3])
            for u in range(3):
                b.box(((u-1)*1.357,.0,DECK-.019),(1.353,1.39,.051),rng.choice(stone))
    for i in range(24):
        p=(i-11.5)*1.836
        edge=c(1321+.136*i)
        edge.box((p,-67.474,DECK-.311),(1.833,.355,.707),stone[6])
        edge.box((p,-67.699,DECK-.172),(1.832,.119,.093),BONE)
        for q in range(4):
            x=p+(q-1.5)*.459
            edge.cyl(x,-67.31,DECK+.011,DECK+1.133,.041,bronze,7,.024)
        edge.beam((p-.921,-67.31,DECK+1.132),(p+.921,-67.31,DECK+1.132),.084,.062,bronze2)
    # Cloister connects to the ends of the elevated porch
    for s in (-1.,1.):
        g=c(1321+s)
        for i in range(20):
            x=s*(22.453+i*.326)
            h=DECK+.062-DECK*(i+1)/20
            g.box((x,-60.121,h-.489),(.326,6.759,.978),stone[2])
            g.box((x,-60.121,h-.041),(.359,6.826,.087),LIT)
        g.beam((22.289*s,-60.091,DECK-.279),(28.887*s,-60.091,-.391),6.767,.519,HNY)
    c.build()
    # Doors and their deep bronze-lined embrasures are inset behind the
    # eight columns. Seven petitions. The central one is 5 by 4.7 metres.
    art=Course('Fusta i bronze • set peticions',ART,first)
    qs=['SANTIFICAT','SIGUI','EL VOSTRE','PARE NOSTRE','NOM','VINGUI','A NOSALTRES']
    for i,(a,b) in enumerate(zip(COLUMNS,COLUMNS[1:])):
        x=(a+b)*.5;w=b-a
        W=5. if i==3 else w*.597
        place=(x,-56.637-.86*cos(x*.14),DECK)
        g=art(1317.333+i*.341,place)
        g.box((.0,1.319,12.678),(w+.018,2.542,25.966),stone[6])
        for j in range(7):
            for sign in (-1.,1.):
                g.roughblock(sign*(W+w)*.245,.319,.414+.761*j,(w-W)*.498,2.089,.758,.023,rng.choice(stone),.002)
                g.cyl(sign*(W*.5+.103),-.686,.0,6.147,.151,HNY,12,.091)
        g.box((.0,-.431,5.327),(w,.833,.848),stone[4])
        g.box((.0,-.816,4.777),(W+.361,.214,.156),BONE)
        g.box((.0,-.011,2.347),(W+.032,.115,4.747),smoke)
        g=art(1351.+(i*7%11)*.881,place,drop=.215)
        for s in (-1.,1.):
            g.box((s*(W*.25+.008),-.18,2.377),(W*.5-.024,.141,4.697),bronze)
            for layer in range(34):
                z=.071+layer*.136
                if not 13<=layer<=16 or i!=3:
                    for k in range(4):
                        g.box((s*W*(k+.524)*.123,-.276,z),(.092*W,.069,.042 if layer%3 else .072),bronze3)
            g.rod((s*.138,-.366,.827),(s*.138,-.371,1.71),.044,bronze2,7)
        if i==3:
            words=['PARE NOSTRE','QUE ESTEU','EN EL CEL','SANTIFICAT','SIGUI EL','VOSTRE NOM','VINGUI','A NOSALTRES','EL VOSTRE','REGNE']
            for j,w0 in enumerate(words):
                carved(g,w0,0.,-.384,4.376-j*.382,.313,bronze2,.101,.073,.648)
            for s,w0 in zip((-1.,1.),'AG'):
                carved(g,w0,s*.162,-.451,1.386,.216,smalt('d2ac62'),.123)
        else:
            carved(g,qs[i],0.,-.339,3.972,.189,bronze2,.072,.119,.861)
        # Relief and the pointed crown to each entrance.
        g=art(1321.8+i*.157,place)
        for s in (-1.,1.):
            rib(g,(s*w*.472,-.224,4.934),(.0,-.941,9.977),.391,GLO,segments=7,rise=.216)
            g.beam((s*w*.484,-.248,4.981),(s*w*.39,-.091,9.481),.378,.454,HNY)
        g.box((0.,-.206,7.423),(w*.649,.427,3.286),smoke)
        for h in range(5):
            for j in range(5-h):
                t=(j-(4-h)*.5)*.488
                g.cyl(t,-.494,6.247+h*.418,6.462+h*.404,.231,stone[(j+h)%9],7,.043)
        for z0 in [10.121,16.653,22.694]:
            m=2.248 if i==3 else 1.28
            ringfv(g,.0,.021,z0,m,.212,LIT,22,1.117)
            vdisc(g,.0,-.071,z0,m-.093,glass[i%6],20,1.112)
            for h in circle(7):
                g.rod((.0,-.143,z0),(m*cos(h),-.143,z0+1.107*m*sin(h)),.037,bronze,6)
                ringfv(g,.411*m*cos(h),-.143,z0+.466*m*sin(h),m*.153,.036,HNY,12)
        if i>=1:
            for h in range(11):
                g.roughblock(-w*.5,-.171,1.13+2.31*h,1.131,1.462,2.31,.069,stone[(i+h+3)%9],.007)
    art.build()
    # Eight paired branching piers. The rear supports are under the
    # half-bells. Both sets fan out at 16 m to carry the two rows of skylights.
    c=Course('Benaventurances • pòrtic',PORCH,first)
    for i,x in enumerate(COLUMNS):
        for rear,y in [(True,-58.632),(False,-64.119)]:
            off=(1316.641 if rear else 1318.553)+.418*i+.113*cos(i*3.77)
            h=15.454+.374*abs(3.5-i) if not rear else 19.731
            xy=(x*.943 if rear else x,y)
            r=.764 if i in (3,4) else .637
            for j in range(14):
                t=j/14;u=(j+1)/14
                za=blend(DECK,h,t);zb=blend(DECK,h,u)
                g=c(off+t*5.63,(*xy,.0))
                for k in range(1 if j else 2):
                    phi=pi*t*.523
                    pillar(g,(0,0,za),(0,0,zb+.0007),r*(1.-t*.069),r*(1.-u*.069),8,
                        rng.choice(stone[:6]),phi,pi*(u-t)*.523)
                    if j==0:g.cyl(0.,0.,DECK,DECK+.418,r*1.226,LIT,16,r*1.097)
                    break
            g=c(off+5.39,(*xy,.0))
            g.lathe(0.,0.,[(h-.841,r*.934),(h-.349,r*1.189),(h+.031,r*1.193),(h+.476,r*.927)],GLO,16)
            for j in [i-1,i]:
                if j not in range(7):
                    target=V((x*1.086,y-.027,22.712 if not rear else 29.741))
                else:
                    X=(COLUMNS[j]+COLUMNS[j+1])*.5
                    target=V((X+(.69 if j==i-1 else -.69),y+.044,29.721 if rear else FRONT[abs(j-3)][1]+1.191))
                for k in range(4):
                    a=k/4;b=(k+1)/4
                    p=V((*xy,h-.147))
                    g=c(off+5.332+2.819*b)
                    pillar(g,p.lerp(target,a),p.lerp(target,b),.531-.127*a,.531-.127*b,7,rng.choice(stone[:6]),.11*a,.213)
            if rear:
                q=V((*xy,h-.062))
                u=V((xy[0],y-.618,30.81))
                g=c(off+7.639)
                pillar(g,q,u,.634,.751,12,GLO)
                g.box((xy[0],y+1.617,29.594),(3.787,4.091,.712),HNY)
                g.beam((xy[0],y,24.237),(xy[0],-55.638,29.741),.818,.744,LIT)
            else:
                g=c(off+8.337)
                r=V((*xy,h-.172))
                xx=V((xy[0]*.981,-59.418,25.818))
                pillar(g,r,xx,.483,.471,8,stone[5],.211,.64)
                # Ribbed web over each aisle.
                if i<7:
                    x1=COLUMNS[i+1];z=FRONT[abs(i-3)][1]+1.173
                    y1=-58.942
                    for j in range(9):
                        t=j/9;v=(j+1)/9
                        def pt(t,k):
                            return V((blend(x,x1,t),blend(y,y1,k),blend(z,27.662,k)+sin(t*pi)*.621))
                        for k in range(5):
                            g.prism([pt(t,k/5),pt(v,k/5),pt(v,(k+1)/5),pt(t,(k+1)/5)],V((.0,.0,-.243)),rng.choice(stone))
                        g.rod(pt(t,.244),pt(v,.244),.137,BONE,7)
        # distribution course at the front, clear of the road
        if i<7:
            g=c(1324.621+.429*i)
            g.beam((x,-58.528,29.47),(COLUMNS[i+1],-58.528,29.47),1.241,.762,GLO)
    c.build()

def angelito(g,x,y,z,S,body,accent):
    # Small folded figure under the crown. Shallow robe with sculpted fluting.
    def P(a,b,c):return V((x+a*S,y+b*S,z+c*S))
    g.strip([[P(cos(a)*w,sin(a)*.72*w+d,h) for a in circle(14)]
             for h,w,d in [(0.,.316,.024),(.422,.213,-.011),(.981,.152,.0),(1.279,.208,-.053),(1.421,.274,-.051),(1.515,.211,-.037),(1.611,.094,-.017)]],
             body,smooth=True)
    for j in range(11):
        a=-pi*.975+j*.297
        g.pipe([P(cos(a)*w,sin(a)*.76*w+d,h) for h,w,d in [(0.,.322,.0),(.517,.191,.0),(.83,.174,-.042),(1.164,.171,-.039)]],.021*S,body,6)
    g.sphere(P(.0,-.046,1.714),(.132*S,.142*S,.181*S),body,12,7,.01)
    g.sphere(P(.0,-.023,1.79),(.155*S,.141*S,.146*S),accent,12,7,.033*S)
    g.rod(P(.0,-.183,1.75),P(-.02,-.209,1.689),.022*S,body,6,.023*S)
    for s in [-1.,1.]:
        for i in range(6):
            q=P((.554+.067*i)*s,.159,1.788-i*.202);p=P(s*.076,.091,1.214)
            h=P((.469+.027*i)*s,.082,1.768-i*.178)
            g.prism([p,h,q,P((.412+.052*i)*s,.086,1.414-i*.174)],YY*(S*.091),accent if i%2 else body)
            g.rod(p,q,.028*S,body,7,.013*S)
        q=P(.301*s,-.084,1.119)
        g.rod(P(.212*s,-.076,1.433),q,.094*S,body,8,.071*S)
        g.rod(q,P(.048*s,-.273,1.429),.079*S,body,8,.062*S)
        g.sphere(P(.049*s,-.293,1.46),.064*S,body,7,5)
def diadem(c,x,y,z,s,at):
    g=c(at,(x,y,z))
    gold=smalt('cbb67d');milk=smalt('fae9cb')
    for j,a in enumerate(circle(12)):
        def p(r,h,phi=a):return V(polar(.0,.0,h*s,r*s,phi))
        def curve(u):return p(.969*(1.-u*u)+.45*sin(pi*u),u*1.666)
        g.pipe([curve(i/13) for i in range(14)],s*.057,gold,7)
        q=p(.993,.348)
        g.rod(p(.881,-.027),q,.055*s,gold,7,.083*s)
        g.sphere(q,s*.106,milk,8,5)
        g.sphere(curve(.647),s*.086,milk,7,5)
        g.beam(p(.934,.047),p(.934,.047,a+pi/6),.139*s,.183*s,gold)
        for i in range(3):
            r=.046*i
            g.rod(p(.941,.096+r),p(.941,.096+r,a+pi/6),.029*s,HNY,7)
    g=c(at+1,(x,y,z))
    g.sphere((0.,0.,1.756*s),.207*s,gold,13,6)
    g.rod(ZZ*1.79*s,ZZ*2.545*s,.094*s,gold,9,.061*s)
    for a in circle(4):
        p=V(polar(.0,.0,2.226*s,.368*s,a))
        g.rod(ZZ*2.226*s,p,.081*s,gold,9,.067*s)
        g.sphere(p,s*.084,milk,8,4)
def chapel(first,last,sign):
    """Two larger structures on Mallorca echo the earlier Assumption dome.
    The north chapel is set into the Provença cloister between two doors."""
    mino=not sign
    if (mino and last<1173) or (not mino and last<1301):return
    x,y=(0.,47.291) if mino else (30.181*sign,-47.693)
    # Extrapolated heights of the lateral pavilions from SF08 p4.
    name={-1:'Baptisteri',0:'Assumpta',1:'Penitència i Sagrament'}[sign]
    s=1. if mino else 1.434
    c=Course(name,BAPT,first)
    body,lit=penedes()
    rng=Random(817+int(sign))
    t0=1174 if mino else 1306+(sign+1)*.911
    # Slab and tribune contemporary with the last lift of the cross.
    delay=[(.0,t0),(4.,1201 if mino else t0+4),(7.47,1241 if mino else t0+7),
         (8.,1283 if mino else t0+9),(9.411,1307 if mino else t0+14),
         (15.,1314 if mino else t0+19),(27.884,1324 if mino else t0+26)]
    def stage(h):return prop(h,delay)
    g=c(t0,(x,y,.0))
    g.box((.0,.0,-.481),(10.597*s,10.597*s,1.171),HNY)
    for j,a in enumerate(circle(4)):
        # Two north doors, one to the north-east and the other to the north-west
        for i in range(11):
            h=(i+.5)*.742
            g=c(stage(h)+.431*sin(i*12+j),(x,y,.0),a)
            for k in range(8):
                v=(k-3.5)*1.252
                if i<6 and ((k in (1,2,5,6) and j==2 and mino) or (k in (3,4) and j==0 and not mino)):continue
                g.roughblock(v*s,-4.581*s,h,(1.247*s),.823*s,.736,.028,rng.choice(body),.004)
        g=c(stage(5.443),(x,y,.0),a)
        for v in ((-2.514,2.514) if mino and j==2 else (0.,)):
            g.lancet(v*s,-5.087*s,.039,2.469*s,4.998,lit[0],GLO,.198,.217,.049)
            if (mino and j==2) or (not mino and j==0):
                for q in (-1.,1.):
                    g.box(((v+.565*q)*s,-5.204*s,1.644),(1.123*s,.137,3.388),'Bronze')
                    for h in [.422,2.788]:g.box(((v+.575*q)*s,-5.288*s,h),(1.012*s,.07,.047),body[2])
                    g.cyl((v+.14*q)*s,-5.416*s,.873,1.476,.047,'Brass',7)
        for h in range(6):
            g=c(stage(1.146+h*1.37),(x,y,.0),a)
            u=4.653*s
            pillar(g,(u,-u,h*1.36),(u,-u,(h+1)*1.36),.631*s,.647*s,9,GLO)
        g=c(stage(8.),(x,y,.0),a)
        g.box((.0,.0,7.912),(10.11*s,10.*s,.284),GLO)
        g.beam((-4.919*s,-5.144*s,8.243),(4.919*s,-5.144*s,8.243),.391,.174,body[4])
        for k in range(3):
            u=(k-1)*3.226
            g=c(stage(9.361)+.473*k,(x,y,.0),a)
            g.panel([((u-1.752)*s,-4.969*s,8.11),((u+1.752)*s,-4.969*s,8.11),(u*s,-4.981*s,12.91*s)],rng.choice(body))
            for q in [-1.,1.]:
                g.beam(((u+q*1.751)*s,-5.033*s,7.867),(u*s,-5.081*s,12.919*s),.236*s,.277*s,LIT)
            for row in range(4):
                for ii in range(4-row):
                    px=(u+.644*(ii-(3-row)*.5))*s;h=8.581+row*.741*s
                    ringfv(g,px,-5.032*s,h,.294*s,.053*s,BONE,16,1.162)
                    vdisc(g,px,-5.027*s,h,.253*s,lit[(ii+k)%6],16,1.16)
            g.cyl(u*s,-5.096*s,12.613*s,13.464*s,.119*s,LIT,9,.042*s)
            if k!=1:
                g=c(stage(14.113),(x,y,.0),a)
                g.rod((u*s,-4.713*s,11.673*s),(u*s,-4.193*s,16.776*s),.927*s,LIT,6,.171*s)
                angelito(g,u*s,-4.124*s,16.633*s,.712*s,LIT,HNY)
        # Pairs of statues presiding over the principal faces.
        g=c(stage(13.136),(x,y,.0),a+pi/4)
        g.beam((.0,-6.388*s,6.347),(.0,-5.278*s,15.913*s),1.641*s,1.589*s,GLO)
        for q in (-1.,1.):
            g.beam((2.392*q*s,-5.481*s,8.114),(.0,-5.408*s,17.37*s),.414*s,.436*s,HNY)
            g.beam((1.151*q*s,-5.694*s,11.127*s),(.0,-5.679*s,19.012*s),.297*s,.485*s,BONE)
        g.cyl(0.,-5.414*s,16.41*s,19.557*s,.609*s,LIT,10,.211*s)
        angelito(g,0.,-5.418*s,19.332*s,.883*s,GLO,body[2])
    # Cloak. The conical top of the small lateral lanterns is replaced by
    # a crown and cross on the chapel.
    a=1.17 if mino else 1.288
    timing=[(h*s,v) for h,v in delay]
    lantern(c,x,y,8.011,27.117*s,27.381*s,5.931*s,a*s,timing,0,True)
    diadem(c,x,y,27.256*s,s,stage(27.984)+1.719)
    c.build()
def chapels(first,last):
    for s in [-1.,.0,1.]:chapel(first,last,s)
    if last<1302:return
    c=Course('Claustre de la Glòria',BAPT,first)
    for sign in (-1,1):
        for j in range(6):
            g=c(1303.781+j*1.422+.43*sign,(40.724*sign,-19.977-j*5.91,.0),sign*pi/2)
            cloister_bay(g,5.916,j)
            g.box((.0,2.871,3.851),(5.93,5.329,7.742),HNY)
            g.box((.0,2.743,7.979),(5.949,5.67,.147),'Terracotta')
        for j in range(3):
            g=c(1311.32+j*1.434,(sign*(25.073+j*5.914),-56.745,.0))
            cloister_bay(g,5.916,j)
            g.box((.0,2.168,4.003),(5.929,4.311,8.011),HNY)
            g.box((.0,2.098,8.007),(5.941,4.507,.141),'Terracotta')
        g=c(1339.323+sign,(sign*34.726,-58.311,.0))
        g.lathe(.0,.0,[(-.118,1.416),(2.773,1.582),(3.619,1.366),(6.913,.891),(10.896,.446),(16.778,.291),
                           (18.794,.164),(19.517,.053)],HNY,9)
        for j,t in enumerate(circle(6)):
            p=V(polar(.0,.0,6.61,1.026,t))
            q=V(polar(.0,.0,18.521,.094,t))
            g.rod(p,q,.101,LIT,8,.051)
            g.rod(p-ZZ*3.,p,.189,GLO,7,.102)
            g.rod(q,q+ZZ*.33,.093,smalt('ca9744'),7)
        g.sphere((.0,.0,19.56),.151,'Gold',9,5)
    c.build()


def joints(first,last):
    stone,glasses=penedes()
    rng=Random(1121)
    c=Course('Murs • diafragmes',PORCH,first)
    # As the construction screen of the nave comes down, retain the in situ
    # interior side of each belfry. Four half shells, never four solid drums.
    for k,(name,x,y,h) in enumerate(CASES['G'][2]):
        g=c(1294,(x,y,.0))
        rx,ry=bellsize('G',k,30.)
        for n in range(18):
            z=n*1.668
            for j in range(10):
                a=j*T/20;b=a+T/20
                def shell(t,dr,Z):return V(((rx+dr)*cos(t),(ry+dr)*sin(t),Z))
                g.strip([[shell(a,t,v) for t,v in [(-1.046,z),(-1.046,z+1.662),(.0,z+1.662),(.0,z)]] for a in (a,b)],rng.choice(stone))
                if j in [0,9]:
                    u=a if not j else b
                    g.rod(shell(u,-.217,z),shell(u,-.217,z+1.674),.437,stone[3],9)
        g=c(1319,(x,y,.0))
        for t in (-1.,1.):
            g.beam((t*rx,-.25,25.413),(t*rx*.575,-3.103,29.872),.781,1.02,HNY)
        g.box((.0,-.336,29.511),(rx*1.598,ry*1.465,.718),GLO)
    for i in range(17):
        x=(i-8)*2.59
        hi=57.181 if abs(x)<5 else 48.291 if abs(x)<9.5 else 32.677
        g=c(1315.718-.094*i,(x,-52.41,.0))
        g.box((.0,1.026,14.979),(2.598,3.342,30.292),HNY)
        for j in range(13):
            h=blend(29.931,hi,j/13.)
            q=blend(29.931,hi,(j+1)/13.)
            g.roughblock(.0,.728,(h+q)*.5,2.591,3.097,(q-h)-.011,.037,rng.choice(stone),.003)
        if abs(x)<8.:
            g.lancet(.0,-1.079,31.371,1.487,14.541,glasses[i%6],LIT,.228,.327,.057)
            g.lancet(.0,-1.035,47.681,1.406,7.861,glasses[i%6],GLO,.136,.367,.033)
            for h in np.arange(32.394,55.018,2.326):
                g.box((.0,-1.134,h),(1.496,.274,.132),BONE)
    # Stair landings and bridges between the adjacent shafts. The rises
    # follow the shared lifts of the two towers below.
    for sign in [-1,1]:
        k=0 if sign<0 else 3
        kk=1 if sign<0 else 2
        for h in [33.32,47.116,62.312,75.427]:
            rr,ro=bellsize('G',k,h);r1,r2=bellsize('G',kk,h)
            u=7.515+r1-.435;v=16.541-rr+.427;w=v-u
            g=c(max(lift('G',k,h+1.),lift('G',kk,h+1.))+.871,((u+v)*.5*sign,-55.877,h),drop=.173)
            g.box((.0,.0,.211),(w,2.116,.438),stone[4])
            for t in [-1.,1.]:
                g.box((.0,t,.65),(w,.177,.539),stone[5])
                g.box((.0,t,1.639),(w,.157,.149),GLO)
                for i in range(9):g.cyl(w*(i/8-.5),t,.811,1.638,.046,'Bronze',6)
                for r in [-1.,1.]:
                    g.beam((.493*w*r,.893*t,-1.429),(.061*w*r,.893*t,.114),.417,.51,HNY)
                    g.beam((.441*w*r,1.041*t,1.188),(.0,1.041*t,2.347),.106,.134,LIT)
    # Rising relief between the inner towers, two levels of windows then
    # a truss behind the highest of the nine skylights.
    for z,r,n in [(35.817,3.359,8),(45.512,3.404,10),(55.272,3.77,12),(64.311,3.652,16)]:
        g=c(1319.+.5*(z-29.),(.0,-55.78,z))
        g.rod((.0,-.01,.0),(.0,1.839,.0),r+.384,stone[n%9],28)
        vdisc(g,0.,-.041,.0,r,glasses[n%6],32)
        ringfv(g,.0,-.398,.0,r,.321,HNY,40)
        for a in circle(n):
            p=V((r*cos(a),-.294,r*sin(a)))
            g.rod(p,V((.0,-.091,.0)),.085,stone[2],6)
            g.rod(p*.42,p*.733,.111,BONE,7)
            ringfv(g,r*cos(a)*.733,-.403,r*sin(a)*.733,r*.127,.049,GLO,15)
        for t in [-1.,1.]:
            g.cyl(3.393*t,.124,-4.821,4.824,.314,LIT,9)
            g.beam((t*3.622,.0,-4.783),(.0,.0,-3.31),1.338,.517,GLO)
            g.beam((.0,.0,3.291),(t*3.934,.0,4.813),1.216,.641,HNY)
    for i,s in enumerate([-1.,1.]):
        for j in range(6):
            # return to the side cloister
            u=21.384*s;y=-54.316+j*1.207
            g=c(1319.+.736*j,(u,y,.0),s*pi/2)
            hi=37.861-1.633*j
            pillar(g,(.0,.0,.011),(.0,.0,hi),.948,.473,10,HNY,.0,.691)
            g.cyl(0.,0.,hi-.459,hi+2.681,.469,BONE,8,.025)
            g.beam((.0,.0,6.996),(1.281*s,.0,25.881),.423,.627,LIT)
            g.box((.0,.468,14.785),(1.273,2.839,29.943),HNY)
            if j in [1,3,5]:
                g.lancet(.0,-.99,12.08,1.074,10.014,glasses[j],GLO,.155,.219,.063)
    # The branching supports of the two outermost angular lanterns.
    for s in [-1.,1.]:
        g=c(1327.378+s*.971)
        pillar(g,(21.087*s,-64.119,22.338),(22.411*s,-59.117,23.789),.496,.349,9,stone[2])
        pillar(g,(19.431*s,-64.121,16.82),(21.861*s,-59.091,23.619),.336,.497,8,rng.choice(stone))
        g.prism([(19.122*s,-63.141,19.399),(21.323*s,-64.123,22.329),(22.514*s,-59.057,23.731),(18.446*s,-58.511,22.32)],ZZ*-.527,stone[1])
        g.rod((21.878*s,-59.536,22.723),(22.021*s,-59.192,34.817),.691,stone[1],9,.36)
        g.rod((22.021*s,-59.192,34.734),(22.008*s,-59.389,39.319),.536,LIT,7,.036)
        g.beam((21.944*s,-59.122,23.249),(21.647*s,-54.121,31.971),.861,.794,HNY)
    c.build()


"""Shaft-lifting dogs. Prior to the next lift, keep the feet fixed in their sockets and slacken the rope."""
from common import *
from cordage import rigged,strand_tones
from farga import patinated
def binding(g,p,r,wire,n,seed):
    # Device whipping is a continuous spiral with one diagonal end and two locking turns.
    rng=random.Random(431+seed)
    x,y,z=p
    steps=16*n
    pts=[]
    for j in range(steps+1):
        t=j/steps
        a=j*T*n/steps+.57*seed
        rr=r*(1+.039*sin(.341*j)-.047*t+.042*cos(a*3+.71))
        pts.append((x+rr*cos(a),y+rr*sin(a),z+wire*1.814*n*t+.124*wire*sin(a*2.01)))
    rigged(g,pts,wire,macro=False,seed=seed*724+21,flatten=False)
    yarn=strand_tones()
    for j in (0,1):
        q0=V(pts[j*steps]);d=wire*(1 if j==0 else -1);q=q0-V(p)
        a=atan2(q.y,q.x)
        g.pipe([q0,(x+(r+wire)*cos(a+.22),y+(r+wire)*sin(a+.22),q0.z+.69*d),(x+(r+wire)*cos(a+.45),y+(r+wire)*sin(a+.45),q0.z+3*d),(x+(r+wire)*cos(a+.588),y+(r+wire)*sin(a+.588),q0.z+5*d),(x+r*cos(a+.47),y+r*sin(a+.47),q0.z+6*d)],wire*.818,yarn[2+j],7)
    for i in range(122):
        o=V(pts[rng.randrange(len(pts))])
        d=(o-V(p));d.z=0;d.normalize()
        h=d.orthogonal().normalized()
        a=o+wire*d*.85
        b=a+h*rng.uniform(-.007,.012)+V((0,0,.0041))+d*.00201
        g.pipe([a,b,b+h*.0041+V((-.0006,.002,.0012))],[.00027,.00014,.000042],rng.choice(yarn),3)
def clevis(g,p,a,j,m):
    x,y,_=p
    wr=patinated('Pern • fregat',1)
    # Rounded tongue enters the mortise. Retaining pin and two ears secure a low profile shackle.
    def q(u,v,z):return (x+v*cos(a)-u*sin(a),y+v*sin(a)+u*cos(a),z)
    g.roughblock(x,y,.455,.064,.104,.074,.007,m,.0013,a)
    g.cyl(x,y,.463,.477,.057,m,24,.051)
    for side in (-1,1):
        g.rod(q(side*.034,0,.474),q(side*.031,.011,.529),.0145,m,14,.0159)
        g.rod(q(side*.019,.01,.527),q(side*.045,.01,.527),.021,m,18)
        g.rod(q(side*.048,.01,.528),q(side*.058,.01,.528),.014,wr,6)
    g.rod(q(-.052,.01,.528),q(.052,.01,.528),.012,wr,20)
    # Hemp eye fitted around the shackle. The pin remains visible.
    g.pipe([q(.0,.01+.025*cos(t),.531+.024*sin(t)) for t in circle(25)],.0128,strand_tones()[2],9,True)
    binding(g,q(0,.002,.552),.0238,.00714,4,j+3)
def ease_load(o,contact):
    o.shape_key_add(name='Tensió')
    v=np.empty((len(o.data.vertices),3),dtype='f');o.data.vertices.foreach_get('co',v.ravel())
    x,y,z=v.T
    u=np.clip((z-.619)/(1.533-.619),0.,1.)
    phase=np.sin(pi*u)
    for k,(amount,frames) in enumerate([(.119,[(0,0),(1,.657),(2,1),(3,.968),(4,1.),(5,.672),(6,.01),(7,0)]),(.0,[(5,.0),(6,.33),(7,.22),(9,0.)])]):
        key=o.shape_key_add(name=['Sense càrrega','Alliberat'][k])
        # Shortening set by hook displacement. Bow in a plane perpendicular to the line.
        q=v.copy()
        q[:,2]-=amount*u
        r=.227 if not k else .484
        q[:,0]+=(np.sign(x)*r*.698+np.sign(y)*.054)*phase
        q[:,1]+=(np.sign(y)*r*.647-np.sign(x)*.047)*phase
        q[:,2]-=phase*.091 if not k else phase*.154
        key.data.foreach_set('co',q.ravel())
        anim(key,'value',[(contact+t,h) for t,h in frames])
def putty(cat,x,y,z):
    g=Geo((x,y,z));rng=random.Random(4752)
    wet=pbr('Beurada','9b968b','gravel_ground_01',.327,.66,.013,.661,.648,.0022)
    # Partially trowelled, with bulges, sharp ridges and an uneven, depressed outer perimeter.
    loops=[]
    for i in range(589):
        a=T*i/589
        r=.832+.02*cos(15*a)+.038*cos(8*a)+.034*cos(4*a)+.015*sin(21*a+1.423)+.009*cos(63*a)+rng.uniform(-.007,.006)
        h=.027+.006*cos(31*a+.013)+.005*sin(27*a)+rng.uniform(-.004,.005)
        row=[]
        for j,(dr,dz) in enumerate([(.0,-.019),(.0,.031),(.71,.039),(.734,.032),(r-.104,h*1.317),(r-.038,h*.618),(r-.026,.76*h),(r-.013,h*.62),(r,h*.482),(r+.006,.002),(r-.005,-.006),(r-.018,-.008),(.66,-.019)]):
            row.append((dr*cos(a),dr*sin(a),dz))
        loops.append(row)
    g.strip(loops+[loops[0]],wet,True,False,True)
    g.cyl(0,0,.0,.041,.714,wet,106)
    for j in range(379):
        a=rng.random()*T
        r=.861+.04*cos(8*a)+.035*cos(4*a)+rng.uniform(-.036,.021)
        s=rng.uniform(.003,.017)
        g.sphere((r*cos(a),r*sin(a),.004),(s,s*.683,s*.796),wet,8,4,.436,a)
    o=g.make('Beurada d’assentament',cat,61,166)
    # Geo bakes coordinates, so contract the wet bedding in world space.
    o.shape_key_add(name='Lliscat')
    key=o.shape_key_add(name='Pressió del tambor')
    p=np.array(g.v,dtype='f');p[:,2]=z+(p[:,2]-z)*.202
    p[:,:2]=(p[:,:2]-np.array([x,y]))*1.044+np.array([x,y])
    key.data.foreach_set('co',p.ravel())
    anim(key,'value',[(86,0.),(88,0.),(89,.92),(92,1.)])

def wrap(g,x,y,z,sign,slope,phase):
    # hemp follows the squared section of the real post, using twisted strands.
    rng=random.Random(int(round(x*17013+z*119.)))
    tone=strand_tones()
    path=[];rad=[]
    N=391
    H=.166+rng.uniform(-.012,.019)
    n=rng.choice([4.679,4.701,5.054,5.098])
    for i in range(N):
        v=i/(N-1);a=T*n*v+phase
        u=(abs(cos(a))**4.64+abs(sin(a))**4.64)**(-1/4.64)
        ox=.117*cos(a)*u;oy=.129*sin(a)*u
        h=H*(v-.5)+.004*cos(3*a+.33)-.006*cos(a-.93)
        oa=V((ox,oy,0.)).normalized()
        path.append(V((x+ox+h*slope,y+oy,z+h))+oa*(.002*cos(17.36*a)) )
        rad.append(oa)
    g.pipe(path,.0117,tone[4],7)
    for j in range(3):
        pts=[]
        for i,p in enumerate(path):
            a=i*.873+j*T/3
            pts.append(p+(.00841*cos(a))*rad[i]+V((0,0,.00841*sin(a))))
        g.pipe(pts,.00799,rng.choice(tone),6)
    # Diagonal locking turns and short loose fibres retain the irregular silhouette.
    face=V((x,y-.148,z))
    for s in (-1,1):
        g.pipe([face+V(u) for u in [(-.061*s,.033,.11),(-.049*s,-.003,.092),(.019*s,-.007,.001),(.057*s,-.014,-.068),(.068*s,.024,-.091),(.052*s,.041,-.119)]],.0152,rng.choice(tone),7)
    g.pipe([face+V(u) for u in [(.023,.007,-.012),(.065,-.023,-.035),(.072,-.038,-.067),(.107,-.037,-.183)]],[.016,.017,.016,.009],tone[2],6)
    for i in range(51):
        j=rng.randrange(len(path));root=path[j]+.0147*rad[j]
        g.pipe([root,root+rad[j]*.0067+V((rng.random()*.012,.0,-.023))],[.000417,.000161],rng.choice(tone),3)
def pilaster(g,r,z1,z2,tone,first):
    # One exterior outline per shaft, eliminating coplanar cylinder caps.
    edge=.0074
    steps=152
    profile=[]
    for i in range(steps):
        a=T*i/steps
        n=round(a/(pi/4))
        b=(a-n*pi/4)
        u=r*(.379 if n%2==0 else .209)
        l=.946*r*cos(b)+sqrt(max(u*u-(.946*r*sin(b))**2,0.))
        q=max(r,l)
        profile.append((q*cos(a),q*sin(a)))
    outer=[]
    for h,d in [(z1,-edge),(z1+edge,.0),(z2-.011,0.),(z2-.004,-edge)]:
        outer.append([(x*(1.+d/r),y*(1.+d/r),h) for x,y in profile])
    g.strip(outer,tone,smooth=False)
    if first:
        for j in range(8):
            x,y=r*.946*cos(j*pi/4),r*.946*sin(j*pi/4)
            d=r*(.379 if j%2==0 else .209)
            g.lathe(x,y,[(z1-.002,d*1.46),(z1+.049,d*1.48),(z1+.14,d*1.121),(z1+.176,d*1.308),(z1+.218,d*1.299),(z1+.251,d*.998)],tone,24)


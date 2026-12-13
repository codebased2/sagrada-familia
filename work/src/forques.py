"""Bearing trees of the nave. Sections through the registered interior cloud
at 12, 16.5, 18.6, 22, 26, 28, 32, 36 and 40 m, see geo/diag.py.
The radius is constant to the offset of the tangents, and not through their tips.
Local +X points into the aisle. Local +/- Y follows the nave."""
from vidre import *
from instants import fust
from random import Random
@lru_cache(32)
def branchstone(m):
    # The ribs are paler than their polished foot.
    return m if m in (LIT,BONE,PAS) else BONE
def carving(g,p,q,r,s,m,n,phase,turn=.396,lo=0.,hi=1.,waist=.037,base=1.,tip=1.,pale=0):
    # Intergenerational members follow a restricted double helix. A small,
    # sharp crease on the edge of each flute prevents a soft tubular highlight.
    p=V(p);q=V(q)
    d=q-p;axis=d.normalized()
    w=axis.cross(V((0,1.,0.)))
    if w.length<.01:w=axis.cross(V((1.,0.,0.)))
    w.normalize();v=axis.cross(w).normalized()
    rings=[]
    for a0 in (0.,.078,.191,.316,.453,.611,.744,.871,.948,1.):
        t=blend(lo,hi,a0)
        f=max(1.-t*3.,0.)**2*(base-1)+max(3.*t-2.,0.)**2*(tip-1)
        b=blend(r,s,t)*(1.-waist*sin(pi*t)+f)
        c=p+t*d
        points=[]
        for k in range(n):
            a=T*k/n+phase+turn*t
            for dt,offset in [(-.468,.013),(-.321,.018),(-.101,-.032),(.114,-.032),(.327,.022)]:
                theta=a+dt*T/n
                radius=b*(1+offset-.034*abs(cos(.5*T*t)))
                points.append(tuple(c+radius*(w*cos(theta)+v*sin(theta))))
        rings.append(points)
    g.strip(rings,m)
def collar(g,p,r,h,m,axis=0,n=6):
    x,y,z=p
    levels=[(-.938,.877),(-.753,.98),(-.567,1.076),(-.311,1.167),(-.131,1.213),(.011,1.205),(.333,1.132),(.584,1.047),(.831,.931),(.94,.806)]
    arr=[]
    for v,w in levels:
        ring=[]
        for a in circle(8*n,axis):
            b=w*r*(1.+.032*cos(n*(a-axis))*sin(pi*(v+1.)*.5))
            ring.append((x+b*cos(a),y+b*sin(a),z+v*h))
        arr.append(ring)
    g.strip(arr,m,True,True,True)
def escut(g,a,r,hh,vert,m,ornament=1):
    """Elliptic prismatic boss cut into a smooth capital."""
    bronze=mat('Cercles de llautó patinat','8e7858',.364,.443)
    matte=mat('Junt del medalló','5a564c',.497,.195)
    # Stored in the capital frame. The local normal is horizontal.
    def pt(dx,dz,depth):
        x=r*depth;y=r*dx
        return (x*cos(a)-y*sin(a),x*sin(a)+y*cos(a),vert+hh*dz)
    rings=[]
    for size,d in [(1.16,1.156),(1.113,1.484),(1.065,1.558),(.991,1.574),(.944,1.632),(.904,1.587),(.863,1.61),(.621,1.643),(.272,1.632),(.063,1.602)]:
        rings.append([pt(.774*size*cos(b),.916*size*sin(b),d) for b in circle(48)])
    for i in range(1,len(rings)):
        stone=m if i<4 or i>=6 else (bronze if i==5 else matte)
        g.strip([rings[i-1],rings[i]],stone,True,False,True)
    g.panel(rings[-1],bronze)
    if ornament:
        g.pipe(rings[4],.015,bronze,6,True)
        path=[pt(.646*cos(b),.777*sin(b),1.623) for b in circle(48)]
        g.pipe(path,.019,matte,6,True)
        for j,b in enumerate(circle(12)):
            g.rod(pt(.594*cos(b),.714*sin(b),1.623),pt(.579*cos(b),.704*sin(b),1.642),.013,bronze,6)
        g.sphere(pt(0,0,1.642),(.042,.042,.042),bronze,10,6)
def corolla(c,x,y,z,n,m,f,sign,construction):
    from porfir import ivori,lit
    if n==12:m=ivori()
    r=.0875*n
    g=c(f,(x,y,z),drop=.083)
    if n==6:
        collar(g,(0.,0.,.649),r,1.039,m,n=6)
        return
    # Ellipsoids on the four main axes. The top feathers into the fork.
    height=2.091*r
    center=height*1.011
    layers=[]
    for k,a in enumerate(np.linspace(-1.143,1.152,25)):
        level=center+height*sin(a)
        radius=r*(.537+.901*cos(a))
        layers.append([(cos(b)*radius*(1+.052*cos(4*b)),sin(b)*radius*(1+.052*cos(4*b)),level) for b in circle(56)])
    if construction and n==12:
        from collarets import falsework
        falsework(c,x,y,z,r,f,height)
        for tier in range(4):
            g=c(f-1.519+tier*.711,(x,y,z),drop=.041)
            g.strip(layers[tier*6:tier*6+7],m,True,True,True)
    else:g.strip(layers,m,True,True,True)
    for j,a in enumerate(circle(4)):
        if construction and n>=8:g=c(f+.552+.281*((j+(sign<0))%4),(x,y,z),drop=.041)
        escut(g,a,r,r*1.102,center,m)
    g=c(f+.378,(x,y,z),drop=.033)
    for a in circle(4,pi*.25):
        p=polar(0,0,.189,r*.903,a)
        q=polar(0,0,center,r*1.335,a)
        u=polar(0,0,center*1.796,r*.916,a)
        g.rod(p,q,r*.104,m,10,r*.167)
        g.rod(q,u,r*.162,m,10,r*.087)
    # Thin lead dressings at the stone interfaces. 
    for zz in [-.745,.727]:
        g.pipe([p for p in layers[4 if zz<0 else 20]],.0087,'8d8172',5,True)
    for k in range(3):
        g.hoop(0,0,.054+k*.038,r*(.979+.014*k),.024,m,40,5)
    if n==12:
        # Illuminated Evangelist emblems are a later fit-out.
        angle=atan2(-y,-x)+pi/2 if y<0 else (.08 if x<0 else -.08)
        g=c(839+sign,(x,y,z+center),angle)
        if y>0:
            key='lion' if x<0 else 'ox'
            ringfv(g,0,-1.723*r,0,.928*r,.067,'Brass',44,1.226)
            patch(c,839+sign,(x,y,z+center),angle,key,0,-r*1.798,-r*1.116,r*1.791,r*2.211,.082,123,.008,.088,rounding=True)
            lit(key,construction)
        else:
            ringfv(g,0,-1.573*r,0,.773*r,.044,'Brass',38,1.168)
            vdisc(g,0,-1.577*r,0,.76*r,mat('Aureola del creuer','c3a275',.337,.279,1.445),32,1.163)
            bishop_star(g,0,-1.691*r,0,r*.613,'Brass','Gold',.67,8)
def tree(c,x,y,z,n,m,f,sign,construction):
    if construction and n==8 and x<0 and abs(y+45.)<.001:f+=6.7
    corolla(c,x,y,z,n,m,f+11.114,sign,construction)
    if construction and n==8 and x<0 and abs(y+45.)<.001:f+=4.2
    r=.0875*n
    stone=branchstone(m)
    def pt(dx,dy,z):return (x+sign*dx,y+dy,z)
    if n==6:
        # A compact hexagonal shaft continues through the choir. Only above
        # that opening do four stems fan out to the side vaults.
        p=pt(0,0,z+.241);q=pt(0,0,21.81)
        for k in range(3):
            g=c(f+12.4+1.62*k)
            carving(g,p,q,.559,.561,stone,8,.222,.426,k/3.,(k+1)/3.,.071,1.146,1.112)
        g=c(f+15.713)
        collar(g,q,.551,1.141,stone)
        for k,(u,v) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            end=pt(u*1.549,v*1.571,29.286)
            g=c(f+16.15+k*.738)
            carving(g,pt(u*.193,v*.178,22.214),end,.412,.351,stone,7,.131*k,.368,.0,1.,.153,1.234,1.547)
        return
    if n==8:
        # At 18.6 m, two limbs lie in the transverse plane. The inner limb
        # continues beyond the side vault and divides near the clerestory.
        g=c(f+12.046)
        p=pt(-.432,0.,17.014);q=pt(-2.347,0.,34.86)
        for k in range(4):
            g=c(f+12.472+k*1.618)
            carving(g,p,q,.659,.563,stone,9,.173,-.549,k*.25,(k+1)*.25,.063,1.181,1.068)
        g=c(f+17.844)
        collar(g,q,.529,1.139,stone,n=8)
        for k,side in enumerate([-1,1]):
            g=c(f+19.371+.753*k)
            start=pt(-2.315,.17*side,34.671)
            end=pt(-3.381,1.665*side,43.993)
            carving(g,start,end,.428,.428,stone,7,.134*side,.471,.0,1.,.126,1.201,1.391)
            g=c(f+21.197+.581*k)
            carving(g,pt(-2.401,.422*side,35.644),pt(-1.312,2.946*side,43.106),.271,.25,stone,7,.175,.371,.0,1.,.129,1.211,1.476)
        q=pt(.816,0.,22.666)
        g=c(f+12.506)
        carving(g,pt(.467,0.,17.016),q,.621,.614,stone,8,.421,.366,0.,1.,.073,1.13,1.041)
        g=c(f+14.141)
        collar(g,q,.614,1.218,stone,n=8)
        for k,(u,v) in enumerate([(1,-1),(-1,-1),(-1,1),(1,1)]):
            # The outside thrust of each pair passes across the wall plane.
            g=c(f+15.344+k*.891)
            carving(g,pt(.80+u*.173,v*.163,22.673),pt(1.303+u*.643,v*1.836,29.617),.388,.38,stone,7,.337,.456,0.,1.,.086,1.214,1.316)
        return
    from nervis import angels
    stone=pbr('Pedra del creuer • calcària de motlle','bfc2c1' if n==12 else 'cec8bf','grey_plaster_02',4.861,.191,.0038,.537,.099,.00089)
    angels(c,x,y,n,f,carving,collar,stone)

"""Forest of columns. Opposed helicoids intersect at the surface of the shaft."""
from vidre import *
from instants import fust,volta
from forques import tree
STONES={6:HNY,8:'Granite • quartz',10:'Basalt',12:'Porphyry'}
def pointstar(g,x,y,z,r,h,n,m0,m1,axis=0):
    pts=[(x+cos(a)*r*(1 if i%2==0 else .518),y+sin(a)*r*(1 if i%2==0 else .518),z) for i,a in enumerate(circle(2*n,axis))]
    for i,p in enumerate(pts):
        q=pts[i-1]
        g.panel([p,q,(x,y,z-h)],m0 if i%2 else m1)
def section(n,z):
    # Faulí, opposing twists. Diameter at the apothem = 0.175 n metres.
    r=n*.0875
    base=n
    rotation=pi/(2*n*n)
    phase=0
    while z>n+1e-6 and base<8*n:
        z-=n;phase+=pi/(2*base)
        n*=.5;base*=2
    angle=rotation*z
    points=[]
    for a in circle(int(n*base/float(n))*8 if base<32 else int(base)*3):
        period=T/base
        d=min(abs((a-phase-angle+period*.5)%period-period*.5),abs((a-phase+angle+period*.5)%period-period*.5))
        rr=r/cos(d)
        points.append((a,rr))
    return points
@lru_cache(300)
def exact_section(n,t):
    # Cut a polygon with the two contra-rotating families of tangent planes.
    # The intervals n, n/2, n/4 end with 2n, 4n and 8n faces.
    # The starting star has re-entrant flutes. Rotate both families through
    # a quarter pitch, keeping the smaller radius at each azimuth. At the
    # doubling heights the former crests and valleys coincide exactly.
    # First maximum is at pi/n. The arris depth was fitted by eye.
    z=n*1.75*t
    order=n;phase=0;velocity=pi/(2*n*n)
    base=.0875*n
    outer=base*{6:1.266,7:1.203,8:1.166,10:1.112,12:1.087}.get(n,1.12)
    while z>n*n/order+.000001 and order<4*n:
        outer=2.*base*outer*cos(pi/(2*order))/(base+outer)
        z-=n*n/order;phase+=pi/(2*order);order*=2
    angle=velocity*z
    npt=16*n
    pts=[]
    for a in circle(npt):
        pitch=T/order
        da=min(abs((a-phase-angle+pitch*.5)%pitch-.5*pitch),abs((a-phase+angle+pitch*.5)%pitch-.5*pitch))
        r=sin(pitch*.5)/(sin(pitch*.5-da)/base+sin(da)/outer)
        pts.append((cos(a)*r,sin(a)*r))
    return pts
def double_twist(g,x,y,z,n,t0=0,t1=1,detail=20):
    h=1.75*n;m=STONES[n]
    rings=[]
    for i in range(detail+1):
        t=blend(t0,t1,i/detail)
        outline=exact_section(n,round(t,7))
        sc0=(1.-.0231*ease(t))
        rings.append([(x+u*sc0,y+v*sc0,z+h*t) for u,v in outline])
    g.strip(rings,m)
def eye(g,base,angle,n,r):
    g.frame(base,angle)
    ringfv(g,0,-r*.971,0,r*.661,r*.063,'Brass',32,1.254)
    ringfv(g,0,-r*.953,0,r*.74,.044,'Gold',36,1.229)
    g.rod((0,-r*.712,0),(0,-r,0),r*.634,'Gold',24)
    vdisc(g,0,-r*1.06,0,r*.596,mat('Aureola','ffd08c',.295,.148,1.69),20,1.297)
    for j in range(18):
        a=j*T/18
        p=(.665*r*cos(a),-r*1.022,.836*r*sin(a))
        g.sphere(p,(.032*r,.051*r,.052*r),mat('Incandescència','fff1af',.2,.18,4.676),6,4)
    if n:
        bishop_star(g,0,-r*1.077,0,r*.491,smalt('ba672b'),smalt('873b2a'),.281,n)
def capital(c,x,y,z,n,frame,cat,sign):
    r=.0875*n;m=STONES[n]
    g=c(frame,(x,y,z))
    # Smooth ellipsoid trimmed with angular counterforts.
    g.lathe(0,0,[(-.218,r*.992),(.111,r*1.039),(.273,r*1.198),(.31,r*1.264),(.405,r*1.274),(.461,r*1.243)],m,32,smooth=True)
    hh=r*3.111
    g.sphere((0,0,hh*.543),(r*1.474,r*1.471,hh*.548),m,24,15)
    for i,a in enumerate(circle(n)):
        tip=polar(0,0,hh*.919,r*1.071,a)
        g.rod(polar(0,0,.232,r*.939,a),polar(0,0,hh*.473,r*1.335,a),.104,m,7,.164)
        g.rod(polar(0,0,hh*.45,r*1.335,a),tip,.16,m,7,.082)
    for k in range(3):
        g.hoop(0,0,hh*.841+.084*k,r*(1.273-.018*k),.052,m,28,7)
    g.cyl(0,0,hh*.875,hh*1.307,r*1.23,m,18,r*.721)
    if n==12:
        angle=atan2(-y,-x)+pi/2
        # Two portraits visible looking up the nave through the crossing.
        if y>0:angle=.209*(1 if x<0 else -1)
        key='lion' if x<0 else 'ox'
        eye(g,(x,y,z+hh*.535),angle,0 if y>0 else 8,r*1.479)
        if y>0:
            pt=points2(x,y,angle,(0,-r*1.571,z+hh*.535))
            patch(c,frame,(x,y,z+hh*.535),angle,key,0,-r*1.642,-r*1.077,r*1.779,r*2.167,.109,56,.002,.043,rounding=True)
    elif n==10:
        eye(g,(x,y,z+hh*.575),atan2(-y,-x)+pi/2,6,r*1.36)
    elif n==8:
        g.frame((x,y,z+hh*.521),-sign*pi*.5)
        ringfv(g,0,-r*1.361,0,.437,.048,'Brass',20,1.223)
        vdisc(g,0,-r*1.412,0,.389,mat('Claror de pedra','ffefc7',.218,.224,2.394),16,1.232)
        bishop_star(g,0,-r*1.463,0,.268,'Brass','Gold',pi/8,8)
def branch(g,p,q,r,s,m,n=10,side=1):
    x=V(p);y=V(q);d=y-x;axis=d.normalized()
    u=axis.orthogonal().normalized();v=axis.cross(u)
    f=[0.,.019,.14,.35,.62,.847,.974,1.]
    rings=[]
    for t in f:
        r0=blend(r,s,t)*(.823+.213*cos(T*t))
        pt=x+t*d
        rings.append([tuple(pt+r0*(cos(a)*u+sin(a)*v)) for a in circle(n,t*side*.193)])
    g.strip(rings,m)
def forest(frame=0,construction=False):
    from porfir import loadstone,section_bed
    loadstone()
    c=Course('Columnes • doble gir',COLUMNS,frame)
    count=0
    for sign in [-1,1]:
        for j,y in enumerate([-45.,-37.5,-30.,-22.5,-15.,-7.5,7.5,15.]):
            for u in [7.5,15.]:
                x=u*sign
                if j in (5,6) and u==7.5:n=12
                elif j>=4:n=10
                else:n=8 if u==7.5 else 6
                if n==10 and j in (4,7) and u==15:continue
                count+=1
                r=n*.0875;h=n*1.75
                m=STONES[n]
                f=fust(j,u,sign)
                g=c(f,(x,y,0),drop=.078)
                g.lathe(0,0,[(-.111,r*1.484),(.076,r*1.477),(.119,r*1.297),(.365,r*1.291),(n*.1-.186,r*1.163),(n*.1-.132,r*1.238),(n*.1-.061,r*1.195),(n*.1+.01,r*(1.301 if n==6 else 1.172))],m,n*2,pi/n)
                start=n*.1
                for k in range(7):
                    g=c(f+1+k*1.386,(x,y,0),drop=.174)
                    double_twist(g,0,0,start,n,k/7,(k+1)/7,9)
                    # Chamfer the real setting beds at the exact intersection radius.
                    t=(k+1)/7
                    section_bed(g,n,t,start,exact_section(n,round(t,7)),h)
                top=start+h
                tree(c,x,y,top,n,m,f,sign,construction)
                if construction:
                    # Reinforcement never disappears until the concrete shell reaches it.
                    for k in range(4):
                        g=c(f+k*2.32-1,(x,y,n*.1+h*k/4),struck=round(f+4+k*2.37),drop=.0)
                        for a in circle(n):
                            g.cyl(r*.774*cos(a),r*.774*sin(a),0,h/4+2.031,.025,'Wrought',5)
                        for i in range(9):g.hoop(0,0,.593*i+.31,.829*r,.019,'Wrought',n,5)
                c.build()
    note('Pilars •',count)
def flower(g,x,y,z,r,h,m,glass,n=12,aspect=1.,detail=True):
    # Warped annuli ruled from the two lines of each one-sheet hyperboloid.
    # Below, the perimeter crosses into paired points of the surrounding vault.
    def point(a,t):
        d=r*(.126+sqrt(.024+(t*.861)**2))
        e=t**2.13
        d+=r*e*(.079*cos(a*n)-.131)
        dZ=z-(t**1.353)*h+.178*h*e*cos(n*a)
        return (x+d*cos(a),y+d*sin(a)*aspect,dZ)
    seq=[0.,.071,.157,.243,.361,.463,.586,.715,.829,.943,1.]
    k=n*4
    rings=[[point(a,t) for a in circle(k)] for t in seq]
    g.strip(rings,m,True,False,True)
    g.pipe(rings[0],r*.026,'Brass' if glass=='Gold' else m,7,True)
    if glass:
        g.panel(rings[0][::-1],glass)
        for i,a in enumerate(circle(n)):
            p=point(a,0.)
            g.rod((x,y,z+.01),p,r*.0059,'Gold' if glass=='Gold' else 'Bronze',5)
    if detail:
        for i,a in enumerate(circle(n)):
            p=point(a,.957)
            b=a+pi/n
            for sign in [-1,1]:
                path=[point(a+sign*.294*(1-t),t) for t in seq]
                g.pipe(path,[r*(.009+.019*t) for t in seq],LIT if m!='Gold' else m,5)
            ch=[point(b+pi*j/(n*3),.992) for j in [-1,0,1]]
            g.rod(ch[1],(x+(p[0]-x)*.638,y+(p[1]-y)*.644,p[2]+h*.051),r*.052,m,7,r*.019)
    return rings[-1]
def ceiling_bay(c,when,x,y,z,L,W,num=8,incandescent=False,full=True,stock=LIT):
    r=min(L,W)*.28
    glass=lampglass('Claraboies',tint='fff6d3',power=5.173)
    annular=mat('Tessel·les d’or','e3a333',.265,.382,.177) if incandescent else stock
    g=c(when,(x,y,z))
    edge=flower(g,0,0,0,r,.993*r,annular,glass,num,W/L if L!=W else 1.,full)
    # The cusp at the rim of one hyperboloid is shared by two neighboring caps.
    def edgepoint(a):
        dx,dy=cos(a),sin(a)
        t=1/max(abs(dx),abs(dy),.0001)
        return (dx*L*t*.502,dy*W*t*.502,-r*(1.381-.165*cos(4*a)))
    n=len(edge)
    for j,p in enumerate(edge):
        a=T*j/n
        q=edge[j-1]
        u=edgepoint(a-T/n);v=edgepoint(a)
        mid=tuple((V(u)+V(v)+V(p)+V(q))*.25-V((0,0,.275*r)))
        for x1,x2 in [(p,q),(q,u),(u,v),(v,p)]:
            g.panel([x1,x2,mid],stock if j%5 else PAS)
        if j%4==0:g.rod(p,v,.071*min(2,r),stock,7,.135*min(2,r))
    # Satellite cones illuminate the folds between four square bays.
    if full:
        for k,a in enumerate(circle(4,pi/4)):
            xx=L*.316*(1 if cos(a)>0 else -1);yy=W*.316*(1 if sin(a)>0 else -1)
            g=c(when+1+(k%2),(x,y,z))
            rr=.283*r
            flower(g,xx,yy,-1.362*r,rr,rr*.891,stock,glass,6,1,False)
            g.hoop(xx,yy,-1.579*r,rr*.838,.032,'Brass',18,5)
            for j,b in enumerate(circle(8)):
                g.rod((xx,yy,-r*1.357),polar(xx,yy,-r*1.603,rr*.567,b),.014,'Brass',5)
def canopy(frame=0,full=True):
    c=Course('Hiperboloides • voltes',VAULTS,frame)
    for j,y in enumerate(NAVE_Y):
        for s in [-1,1]:
            for i,x in enumerate([11.25,18.75]):
                ceiling_bay(c,volta(j,s,i),(x*s),y,30,7.5,7.5,8,False,full)
            ceiling_bay(c,volta(j,s,2),3.75*s,y,45,7.5,7.5,12,False,full)
            # Clerestory. Foliated voussoirs taper into the higher vault.
            g=c(772+j*2+s,(s*7.647,y,0),-s*pi/2)
            for k in range(6):
                x=(k-2.5)*1.221
                g.rod((x,-.139,27.086),(x*.988,.36,38.462),.323,LIT,8,.128)
                glass=lampglass('Finestres altes',tint='d6e3ee' if (k+j)%3 else 'fff6cf',power=3.482)
                g.lancet(x,.17,30.32,.872,7.312,glass,PAS,.108,.199)
                g.box((x,.486,29.614),(1.247,.749,1.672),LIT)
                g.cyl(x,.26,36.836,42.526,.561,LIT,8,.387)
            g.box((0,.459,40.087),(7.68,.821,3.932),LIT)
            g.arch(0,-.144,34.14,3.607,8.577,LIT,.384,.535,22,.112)
            for i in range(4):
                ellipse_rose(g,(i-1.5)*1.546,-.131,37.224,.57,.671,8,glass,PAS,.101)
        c.build()
    for u in [-1,1]:
        for v in [-1,1]:
            x=3.75*u;y=3.75*v
            ceiling_bay(c,836+2*u+v,x,y,60.,7.5,7.5,12,True,full)
            for j in range(3):
                x=(11.25+j*7.5)*u
                ceiling_bay(c,815+j*2+u+v,x,3.75*v,45,7.5,7.5,8,False,full)
                ceiling_bay(c,811+j*2+u+v,x,11.25*v,30,7.5,7.5,8,False,full)
            ceiling_bay(c,814+v+u,3.75*u,11.25*v,45,7.5,7.5,12,False,full)
        c.build()
    g=c(838)
    g.hoop(0,0,55.416,5.311,.176,'Brass',48,7)
    for i,a in enumerate(circle(16)):
        p=polar(0,0,41.418,7.437,a)
        q=polar(0,0,55.693,7.448,a)
        branch(g,p,q,.408,.316,LIT,9)
        ringfv(g,0,0,56.833,1.117,.069,'Gold',18) if False else None
        g.rod(q,polar(0,0,57.411,4.916,a),.202,BONE,7)
        g.rod(q,polar(0,0,57.413,4.896,a+.371),.14,LIT,7)
    c.build()


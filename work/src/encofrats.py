"""Independent steel bents, centring and radial Catalan vault guides.
Earlier aisle vaults are cast on a continuous board. The nave between ribs
and the larger shells use narrow guides for tile courses, with work galleries
under the spring points and removable radial trusses through the centre."""
from bastidors import *
from farga import patinated

def joist(g,p,q,metal,h=.339,w=.151):
    g.beam(p,q,.022,h-.042,metal)
    for delta in [-1,1]:
        d=V((0.,0.,(h/2-.011)*delta))
        g.beam(V(p)+d,V(q)+d,w,.023,metal)
def warren(g,p,q,m,br,h=.811,dx=1.132,w=.073):
    p=V(p);q=V(q)
    L=(q-p).length
    n=max(1,round(L/dx));lo=V((0,0,-h))
    for t in [0.,1.]:
        g.beam(p+lo*t,q+lo*t,w*1.76,w*1.57,m)
    for i in range(n+1):
        v=p.lerp(q,i/n)
        g.rod(v,v+lo,w*.52,br,6)
        if i==n:continue
        t=float(i%2);u=p.lerp(q,(i+1)/n)
        g.rod(v+t*lo,u+(1.-t)*lo,w*.55,m,6)
        g.box(v+lo*t,(.196,.151,.193),br)
def straps(g,p,q,wood,ochre,zinc):
    p=V(p);q=V(q)
    L=(q-p).length
    length=max(1,round(L/1.941))
    for j in range(length+1):
        v=p.lerp(q,j/length)
        g.cyl(*v.xy,v.z-.217,v.z+1.134,.033,ochre,6)
        g.cyl(*v.xy,v.z+.572,v.z+.629,.054,zinc,6)
    for h in [.541,1.064]:
        d=V((0,0,h));g.rod(p+d,q+d,.027,zinc,6)
    g.beam(p+V((0,0,.117)),q+V((0,0,.117)),.052,.213,wood)
def deck(c,x0,x1,y,z,L,reach,a,b,kind,rng):
    orange,gold,zinc,light,red,green=tubes()
    colour=rng.choice([green,orange,red,orange])
    # X-pair aligned with the protruding ears of the bents. Y-bearers carry the
    # crown. Date is location of first pour/join, all formwork is earlier.
    half=1.114 if kind==0 else .963
    for s in [-1.,1.]:
        g=c(a-6+(s>0),None,0,b+3-(s>0),.128)
        y0=y+s*half
        warren(g,(x0-.19,y0,z-.293),(x1+.19,y0,z-.293),colour,zinc,.783 if kind==0 else 1.142)
        for x in [x0,x1]:
            # Jack and shoe at top of the Cuplock soldier.
            g.box((x,y0,z-1.513),(.431,.404,.111),gold)
            g.cyl(x,y0,z-1.578,z-.922,.068,zinc,8)
            g.cyl(x,y0,z-1.472,z-1.358,.147,green,8)
            g.rod((x-.236,y0,z-1.398),(x+.247,y0,z-1.398),.033,light,6)
            g.box((x,y0,z-1.071),(.431,.306,.167),green)
    W=x1-x0
    n=round(W/1.231)
    for j in range(n+1):
        u=j/n;x=x0+u*W
        t=1.-abs(2.*u-1.)
        k=round(a-3.262+1.86*t)+.214*(j%3)
        g=c(k,None,0,b+1-round(t),.039)
        joist(g,(x,y-L/2,z-.139),(x,y+L/2,z-.139),gold,.24)
        if j==n:continue
        pitch=W/n
        if kind==0 or j in (0,n-1) or (j+1)%5==0:
            for l in range(4):
                xp=x+pitch*(l+.5)/4
                m=board(rng.choice([0,1,2,4,4,1,2]))
                g.box((xp,y,z+.019),(pitch/4-.011,L-.026,.071),m)
                if l in [0,3]:
                    for s in [-1.,1.]:
                        g.box((xp,y+s*.907,z-.031),(.173,.195,.089),zinc)
        else:
            for s in [-1,1]:
                g.box((x+pitch*.5,y+s*L*.37,z+.019),(pitch-.017,L*.251,.071),board(2 if j%2 else 4))
        if j in (0,n-1):
            g=c(k+1,None,0,b-round(t),0.)
            xp=x if not j else x+pitch
            straps(g,(xp,y-L*.5,z+.049),(xp,y+L*.5,z+.049),board(4),colour,light)
        if kind==0:
            lo=z+.061
            # Only the outer two course jacks reach the underside of white concrete.
            for m in [-1.,1.]:
                yy=y+m*L*.312
                h=reach-.23- .361*abs(2*u-1.)
                g.rod((x,yy,lo),(x,yy,z+h*.78),.045,orange,7)
                g.cyl(x,yy,z+h*.714,z+h,.029,zinc,6)
                g.box((x,yy,z+h),(.262,.292,.045),zinc)
                g.beam((x,yy-.877,z+h+.064),(x,yy+.877,z+h+.064),.115,.114,board(1))
                g.box((x+pitch*.47,yy,z+h+.164),(pitch-.021,1.789,.069),board(2 if j%2==0 else 1))
        if j==1 and n>=4:
            # Hand line in the shadow of the sprung stage.
            path=[]
            for s in range(25):
                t=s/24.
                path.append((x0-.01+t*W,y-half-.099,z-.592-abs(sin(pi*t*2.))*(.67+.198*sin(5*t))))
            g.pipe(path,.014,'Cable',5)
            g.rod((path[6][0],path[6][1],path[6][2]),(path[6][0],path[6][1],path[6][2]-.267),.03,'Cable',6)
            g.cyl(path[6][0],path[6][1],path[6][2]-.537,path[6][2]-.214,.088,orange,9,.055)

def longitudinals(c,x,y0,y1,z,a,b,colour):
    orange,gold,zinc,light,red,green=tubes()
    if y0>y1:y0,y1=y1,y0
    g=c(a,None,0,b,.097)
    for s in [-1.,1.]:
        dx=x+.454*s
        warren(g,(dx,y0,z-.202),(dx,y1,z-.202),colour,zinc,.606,1.47,.063)
        g.box((x+.23*s,(y0+y1)*.5,z-.038),(.441,y1-y0,.076),board(0 if s>0 else 4))
        straps(g,(dx,y0,z),(dx,y1,z),board(1),orange,zinc)
def radial(c,x,y,z,r,zedge,rcore,ztop,n,start,land,release,seed,upper=False):
    """Fanned ribs between crown working ring and rim. There is a continuous
    load path before any roof surface is timed in. Guides are struck from
    the aperture out, leaving rib ends in place while the centre is struck."""
    rng=Random(seed)
    orange,gold,zinc,light,red,green=tubes()
    pale=board(0);dark=board(4)
    rise=zedge-z
    # Rim girders and radial bearers are set before the first planking.
    # Two triangular bridle trusses span the rectangular working stage.
    ring=c(start-1.186,None,0,release+2,0.)
    def post(t,radius,k):return V((x+radius*cos(t),y+radius*sin(t),z+k))
    if not upper:
        for s in (-1.,1.):
            x0=4.883*(1 if x>0 else -1) if abs(x)<8 else x+1.131*s
            y0=y+1.874 if abs(x)<8 else y
            base=V((x0,y0,39.683))
            seat=V((x+r*.791*s,y,z-.182))
            ring.beam(base,seat,.143,.119,red)
            ring.rod(base-V((0.,0.,.661)),seat,.073,green,7)
            ring.beam(base,(x+s*.76*r,y+.623*r,z-.144),.101,.091,gold)
        g=c(start-2,None,0,release+2,0.)
        for sign in [-1,1]:
            warren(g,(x+sign*r*.59,y-r*.819,z-.226),(x+sign*r*.59,y+r*.815,z-.226),green,light,.53,1.287,.064)
    for j,a in enumerate(circle(n,pi/n)):
        u=a+T/n
        if upper:
            phase=(j*7)%n
            ring=c(start-1.186,None,0,release+11+(j%8)//2,.0)
        ring.rod(post(a,r,-.56),post(u,r,-.56),.063,green,7)
        ring.rod(post(a,r,-.141),post(u,r,-.141),.06,orange,7)
        ring.rod(post(a,r,-.56),post(a,r,-.022),.052,zinc,6)
        ring.rod(post(a,r,-.56),post(u,r,-.141),.045,zinc,6)
        if upper:ring=c(start-1.186,None,0,release+3+j%8,.0)
        ring.rod(post(a,r,-.56),post(a,rcore,-.166),.058,green,7)
        ring.rod(post(a,rcore,-.166),post(u,rcore,-.166),.048,red,7)
    for i,a in enumerate(circle(n,pi/n)):
        plus=a+T/n
        # Construct opposite pairs, leave alternate slots open for daylight and handling.
        sl=i%(n//2)
        f=lambda delta:round(start+delta+sl*1.291/(n//2))
        end=release-1+i%8 if upper else round(release-(1.-(i%5)/4)*1.447)
        def pos(radius,h,t=a):
            return V((x+radius*cos(t),y+radius*sin(t),h))
        g=c(f(0.),None,0,end+2,.091)
        oo=pos(r,z);op=pos(r,z,plus)
        warren(g,oo,op,green if i%4==0 else orange,light,.626,1.164,.048)
        if i%2:
            # Inner and outer boards on the walkway around the trusses.
            for j in range(4):
                rr=r+.304-j*.247
                g.beam(pos(rr,z+.116),pos(rr,z+.116,plus),.239,.088,pale if j%3 else dark)
            straps(g,pos(r+.466,z+.141),pos(r+.466,z+.141,plus),pale,red,zinc)
        g=c(f(1.21),None,0,end+1,.116)
        yo=pos(r-.41,zedge)
        toe=pos(rcore,z+.022)
        g.rod(oo,yo,.064,orange,7)
        g.rod(oo,pos(r-.412,zedge,plus),.033,zinc,7)
        g.rod(pos(r-.408,zedge),pos(r-.408,zedge,plus),.053,light,7)
        joist(g,oo,toe,gold,.267,.156)
        g.rod(oo,pos(rcore,z+.02,plus),.031,light,6)
        g=c(f(2.11),None,0,end,.072)
        g.rod(toe,pos(rcore,z+.022,plus),.077,red,7)
        q=pos(rcore,ztop)
        g.rod(toe,q,.067,orange,8)
        g.rod(oo,pos(rcore,ztop-.576),.047,green,7)
        g.rod(pos(rcore,z+.034,plus),q,.032,zinc,6)
        g.rod(q,pos(rcore,ztop,plus),.038,orange,7)
        g=c(min(land-2,f(3.547)),None,0,end-1,.091)
        # Radiating and tangent ribs approximate the hyperboloid guide.
        v=pos(rcore,ztop,a+.467)
        g.beam(yo,v,.143,.119,pale)
        g.beam(yo,pos(rcore,ztop,a-.467),.086,.12,dark)
        for j in range(3):
            t=.076+j*.264
            p=yo.lerp(v,t)
            g.rod(p,p-V((0,0,max(.32,p.z-z))),.033,zinc,7)
            g.rod(p-V((0,0,.027)),yo.lerp(v,t+.271),.043,green,7)
            if j==0 or (upper and i%3==2):
                a0=pos(r-.414,zedge,plus).lerp(pos(rcore,ztop,plus+.467),t)
                g.beam(p,a0,.093,.139,dark)

def vaults(cat):
    orange,gold,zinc,light,red,green=tubes()
    rng=Random(1093)
    c=Course('Voltes laterals • plataformes',cat)
    for j,y in enumerate(NAVE_Y):
        yc=y+1.859
        for s in [-1,1]:
            f=round(volta(j,s,0))
            lo,hi=sorted([9.426*s,16.914*s])
            g=c(f-8,None,0,f+8,.069)
            for ux in [lo,hi]:
                for yy2 in [-1.,1.]:
                    g.beam((ux,yc+yy2*1.184,25.193),(ux,y+2.266+yy2*1.127,23.69),.095,.096,orange)
                    warren(g,(ux,y-.367,25.112),(ux,y+3.613,25.112),red,light,.49,1.17,.054)
            deck(c,lo,hi,yc,26.723,4.612,2.237,f,f+4,0,rng)
            if j>0:longitudinals(c,16.88*s,yc-7.512,yc,26.719,f-8,f+7,green)
    c.build()
    c=Course('Voltes centrals • taules i cintres',cat)
    for s in [-1.,1.]:
        # Additional bents at the Glory end and the first basalt pair.
        if s>0:trek(cat,4.886,-43.005,40.646,734,762,786,2.061,2.127,near=False,k=1,work=False)
        trek(cat,4.887*s,-13.017,40.646,763,780,801,2.061,2.127,near=True,k=1,work=True)
    for j,y in enumerate(NAVE_Y):
        f=round(volta(j,0,2))
        for sign in [-1,1]:
            g=c(f-7,None,0,f+8,.059)
            for step in [-1.,1.]:
                xx=sign*4.883
                g.rod((xx,y+step*1.133+1.874,38.94),(xx+.741*sign,y+step*1.311+1.934,40.598),.09,zinc,8)
            warren(g,(xx,y-3.276,39.608),(xx,y+1.992,39.608),green,zinc,.814,1.24,.054)
            for j2 in range(2):
                tp=y-3.276+j2*2.671
                g.rod((xx,tp,39.584),(xx-.79*sign,tp,40.461),.077,orange,7)
        deck(c,-4.883,4.883,y+1.874,40.324,3.601,2.366,f,f+4,1,rng)
        if j>0:
            for s in [-1.,1.]:
                longitudinals(c,4.883*s,y+1.887-7.5,y+1.884,40.329,f-7,f+6,red)
        # Venetian glass anchors, tile and grout are carried up between the two ranks.
        for s in [-1,1]:
            radial(c,3.606*s,y,40.488,3.237,42.883,.839,44.762,10,f-4+(s>0),f,f+3+(s>0),22+j)
    c.build()
    # From the transept into the crossing and over the apse.
    c=Course('Creuer • cindris metàl·lics',cat)
    for s in [-1,1]:
        for j in range(2):
            xc=(17.888+j*7.5)*s
            at=round(816+2.35*j+.75*s)
            for v in [-1,1]:
                radial(c,xc,3.697*v,39.852,3.419,42.938,.811,44.367,10,at-6,at,at+6+(v>0),22+j)
    for sign in [-1.,1.]:
        # Full crossing beams at the corner shoring pylons.
        longitudinal_y=7.516*sign
        for t in [-1.,1.]:
            g=c(819+(t>0)+(sign>0),None,0,842,.087)
            for dx in ([0.] if t>0 else [.636]):
                b1=(sign*(6.857+dx),-7.499,51.144);b2=(sign*(6.857+dx),7.499,51.144)
                warren(g,b1,b2,red,light,1.46,1.33,.092)
            for dy in [.756]:
                warren(g,(-7.494,longitudinal_y+sign*(dy-(t>0)*.586),51.267),
                    (7.491,longitudinal_y+sign*(dy-(t>0)*.586),51.267),orange,zinc,1.312,1.2,.096)
            for j in (range(7) if t>0 else []):
                x=sign*(7.352-1.111*j)
                g.box((x,longitudinal_y+.371*sign,51.367),(1.076,1.526,.094),board(2 if j%3 else 1))
            for k in [-1.,1.]:
                h=(sign*(6.854 if t>0 else 7.494),k*7.511,51.157)
                g.rod(h,(sign*9.712,k*7.524,49.916),.111,zinc,7)
                g.rod(h,(sign*9.712,k*7.524,51.931),.111,green,7)
                g.rod(h,(sign*7.491,k*10.073,49.803),.124,orange,7)
        if sign<0:
            transit(cat,(-6.237,-7.661,51.42),(5.999,-7.661,51.42),824,837,WORK,1.742,'walk',period=9)
        g=c(823+(sign>0),None,0,842,.063)
        for j in range(6):
            u=sign*(.719+1.083*j)
            joist(g,(u,-7.679,51.201),(u,7.679,51.201),gold,.353,.241)
        for j in range(6):
            for v in [-1.,1.]:
                x=sign*(1.696+.383*j);y=6.343*v
                g.box((x,y,51.478),(.371,1.957,.073),board(2 if j%2 else 4))
    final_apex(c)
    c.build()
def final_apex(c):
    orange,gold,zinc,light,red,green=tubes()
    # Continuity at the join. Both the remaining crossing and the higher
    # apse formwork are struck by the same crew, over successive sectors.
    radial(c,0,0,51.533,7.21,57.973,1.816,62.171,22,825,837,840,506,True)
    # South-to-north ring around the presbytery.
    for s in [-1.,1.]:
        for j in range(3):
            z=47.217
            p=(s*6.559,15.904+j*7.273,z)
            q=(s*6.559,15.904+(j+1)*7.273,z)
            gg=c(825+j+s,None,0,863+j+int(s>0),.114)
            warren(gg,p,q,green,light,1.17,1.253,.078)
            if j<2:
                gg.rod(p,(p[0]*.693,p[1]+1.416,58.534),.064,orange,6)
                gg.rod((p[0]*.693,p[1]+1.416,58.534),(p[0],p[1]+2.714,z),.046,zinc,6)
    radial(c,0,23.5,58.211,6.859,62.862,1.33,70.788,16,832,842,848,296,True)

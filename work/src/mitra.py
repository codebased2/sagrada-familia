"""Scalloped supports, Venetian glass bands and paired episcopal crowns.
Read the side silhouette and spacing from the June 2022 ICGC returns and the
forms on the outer and inner drums from Wjh31's Sf_gp and Falk2's L06 193.
Dimensions are metres relative to the highest measured point."""
from bell import *
from campanes import gres
@lru_cache(None)
def glass():
    ivory=smalt('e7e5d9',.052);gold=smalt('e3b039',.044);red=smalt('ac372f',.046)
    black=smalt('27231e',.043);honey=smalt('b68330',.039);pearl=smalt('dad6bd',.049)
    cream=smalt('f8f5e8',.053);clay=smalt('ba513e',.059)
    for m in [ivory,gold,red,black,honey,pearl,cream,clay]:
        p=m.node_tree.nodes.get('Principled BSDF')
        p.inputs['Metallic'].default_value=.424 if m in (honey,gold) else .053
        p.inputs['Coat Weight'].default_value=.258
        p.inputs['Coat Roughness'].default_value=.229
        p.inputs['Roughness'].default_value=.36 if m in (ivory,pearl,cream) else .294
    return ivory,gold,red,black,honey,pearl,cream,clay
def ceilaxy(g,base,ang,label,code):
    ivory,gold,red,ink,honey,pearl,cream,clay=glass()
    # Tilts in section are essential. The tips are two mitre leaves opening from the same collar.
    g.frame(base,ang)
    g.lathe(0.,0.,[(-4.972,.544),(-4.785,.708),(-4.482,.786),(-4.27,.817),(-3.98,.731),(-3.746,.509),(-3.34,.429)],honey,24,0,True)
    for i,a in enumerate(circle(18)):
        g.pipe([polar(0,0,z,r,a) for z,r in [(-4.923,.609),(-4.734,.712),(-4.291,.8),(-3.943,.709),(-3.596,.327)]],.032,gold,5)
    for face in (0,1):
        g.frame(base,ang+face*pi)
        # A narrow incised V at the shoulder, and the split ball at the base of the terminal.
        def pt(x,h,relief=0.,r=0.):
            y=-.618-.319*h-relief+.081*r*r
            return (x,y,-2.016+h)
        def contour(a,r,depth):
            v=sin(a);u=cos(a)
            dx=(1.624+.093*cos(4*a)-.053*v)*u
            dz=(1.538+.056*cos(4*a))*v
            return pt(dx*r,dz*r,depth,r)
        g.strip([[contour(a,r,d) for a in circle(72)] for r,d in [(.021,-.221),(.735,-.224),(.981,-.159),(1.014,.028),(.975,.189),(.768,.226),(.916*.5,.271),(.001,.284)]],red,smooth=True)
        for r,th,depth,tone in [(1.003,.045,.09,honey),(.965,.041,.206,clay)]:
            g.pipe([contour(a,r,depth) for a in circle(72)],th,tone,6,True)
        # Each high point has a larger bead with three smaller balls on the descending arc.
        for j,a in enumerate(circle(16,pi/2)):
            radius=.334 if j%4==0 else .213 if j%2 else .246
            c=V(contour(a,1.03+radius*.371,.013))
            g.sphere(c,(radius*1.023,radius*.95,radius),pearl if j%2 and j%3 else ivory,14,9,.012)
            g.rod(contour(a,.978,.023),c,.126 if j%4 else .182,honey,9)
        # Flared arms on a red tessellated cushion, not a radiating wheel.
        for j in range(4):
            u,v=cos(pi*.5*j),sin(pi*.5*j)
            end=1.658 if j==3 else 1.348
            def p(t,b,d):return pt(u*t-v*b,v*t+u*b,d)
            outline=[]
            for t,w,d in [(.041,.123,.401),(.294,.17,.416),(.748,.321,.472),(1.019,.443,.528),(end-.087,.414,.456),(end,.289,.348)]:
                if j==3:w=.146+.029*sin(t*1.83);d=.464
                outline.append([p(t,-w,.215),p(t,-w*.986,.279),p(t,-w*.691,d-.027),p(t,0,d+.087),p(t,w*.691,d-.027),p(t,w*.986,.279),p(t,w,.215),p(t,0,.164)])
            g.strip(outline,gold,smooth=True)
            for s in (-1,1):
                if j!=3:g.pipe([p(t,w*s,.323) for t,w in [(.183,.147),(.755,.357),(1.071,.475),(end-.091,.432),(end,.277)]],.047,pearl,6)
            if j==3:
                g.pipe([p(t,0,.569) for t in [.08,.31,.67,1.058,1.512]],.066,ivory,9)
            elif code=='N' and j==1:
                c=[p(.696,0,.514),p(1.062,-.245,.553),p(1.326,0,.517),p(1.061,.242,.556)]
                g.pipe(c,.045,pearl,7,True)
        g.sphere(pt(0,0,.45),(.227,.121,.221),ivory,16,9)
        # Each initial belongs at the FOOT of the cross. It wraps over the crosier.
        g.frame(base,ang+face*pi)
        if code=='N':
            sym=label
            def upright(q):
                x,z=q
                return (x,-.857+.087*z*z,-4.019+.793*z)
            if sym=='S':
                stroke=[(.231*cos(i*T/19),.267+.362*sin(i*T/19)) for i in range(-1,16)]+[(.319*cos(pi+i*T/19),-.292-.39*sin(pi+i*T/19)) for i in range(-4,12)]
                g.pipe(list(map(upright,stroke)),.147,red,9)
            elif sym=='B':
                g.beam(upright((-.263,-.755)),upright((-.263,.753)),.192,.171,red)
                for b in [-.343,.298]:
                    ps=[(-.267,b+.351),(.023,b+.357),(.237,b+.305),(.307,b+.081),(.281,b-.174),(.131,b-.306),(-.261,b-.319)]
                    g.pipe(list(map(upright,ps)),.131,red,8)
            elif sym=='M':
                for x in [-.32,0,.32]:g.rod(upright((x,-.744)),upright((x,.575)),.105,red,7)
                for x0 in [-.16,.16]:g.pipe([upright((x0-.163*cos(a*pi/8),.491+.239*sin(a*pi/8))) for a in range(9)],.114,red,7)
            else:g.box((0,-.866,-4.021),(.291,.271,1.228),red)
        else:
            initial(g,label,0,-.934,-4.138,.936,red,.327,0,.894)
    g.frame(base,ang)
    for d in (-1.,1.):
        y=d*1.075
        g.cyl(0,y,-.227,.364,.014,'Steel',6,.005)
def band(g,base,ang,z0,z1,r0,r1,order,factor=1.):
    # A set of folded planes with metal staples along alternating ridges.
    g.frame(base,ang)
    low=[];high=[];mid=[]
    ivory,gold,red,ink,honey,pearl,cream,clay=glass()
    for j in range(4):
        a=-pi*.5+pi*.5*j
        u,v=cos(a),sin(a)
        def p(r,q,z):return (u*r-v*q,v*r+u*q,z)
        w0=r0*.771;w1=r1*.771
        u0,u1=r0*.768,r1*.768
        corners=[p(u0,-w0,z0),p(u0,w0,z0),p(u1,w1,z1),p(u1,-w1,z1)]
        a0,a1,b1,b0=corners
        zc=blend(z0,z1,factor*.502)
        center=p((r0+r1)*.552,0,zc)
        if order==0:
            v0=p(u0+.092,.0,z0+.091);v1=p(u1+.126,.0,z1-.013)
            left=p((r0+r1)*.447,-(w0+w1)*.44,zc);right=p((r0+r1)*.447,(w0+w1)*.44,zc)
            for c1,c2,q in [(v0,left,a0),(left,v1,b0),(v1,right,b1),(right,v0,a1)]:
                g.panel([c1,center,c2],ivory)
                g.panel([q,c1,c2],red)
                g.rod(c1,c2,.051,honey,6)
            for p1,p2,p3 in [(a0,b0,left),(a1,b1,right),(a0,a1,v0),(b1,b0,v1)]:g.panel([p1,p2,p3],clay)
            g.rod(v0,v1,.046,pearl,6)
        else:
            row=[(ivory,red,ivory,red),(gold,ivory,gold,ivory),(ivory,gold,ivory,gold),(cream,honey,gold,ivory)][order-1]
            for w,m in enumerate(row):
                p0=corners[w];p1=corners[(w+1)%4]
                g.panel([p0,p1,center],m)
                g.rod(p0,center,.025,pearl if w%2 else honey,5)
        g.rod(a0,b0,.058,honey,7)
        n=max(2,round((z1-z0)/.414))
        for j in range(n):
            t=j/n
            g.rod(vec(a0,b0,t),vec((1.128*a0[0],1.128*a0[1],a0[2]),(1.128*b0[0],1.128*b0[1],b0[2]),t),.076,ink,5,.095)
    for z,r in [(z0,r0),(z1,r1)]:
        g.panel([polar(0,0,z,r*1.084,a) for a in circle(4,pi/4)],honey)
def jewel(g,base,ang):
    ivory,gold,red,ink,honey,pearl,cream,clay=glass()
    g.frame(base,ang)
    # Bevelled aperture runs all the way through the ring. Split return in dark glass.
    for j in range(2):
        g.frame(base,ang+j*pi)
        def pt(y,r,a):
            u,v=cos(a),sin(a)
            return (r*u,y,-9.084+v*r*1.114)
        g.strip([[pt(y,r,a) for a in circle(32)] for y,r in [(0,.389),(-.644,.406),(-.968,.471),(-1.172,.534)]],ink,caps=False,smooth=True)
        g.strip([[pt(y,r,a) for a in circle(24)] for y,r in [(-1.176,.526),(-1.193,.583),(-1.02,.729),(-.616,.988),(-.096,1.152),(.063,1.164)]],gold,caps=False,smooth=True)
        for i,a in enumerate(circle(12)):
            g.rod(pt(-1.086,.496,a),pt(-1.018,.757,a),.042,honey,7)
            if i%2:
                p=pt(-.94,.826,a)
                g.sphere(p,(.077,.126,.084),ink,7,5)
        for s in [-1,1]:
            q=[(s*.731,-.796,-8.521),(s*1.221,-.48,-9.292),(s*.971,-.943,-9.746),(s*.461,-1.012,-9.692)]
            center=(s*.886,-1.083,-9.106)
            for i in range(4):g.panel([q[i],center,q[i-1]],gold if i%3 else pearl)
            g.rod(q[0],q[1],.046,ink,6)
            g.rod(q[1],q[2],.047,ink,6)
            g.sphere((s*1.037,-.369,-9.326),(.272,.396,.421),honey,14,9)
    g.frame(base,ang)
def tablet(g,char,h,w,rng,m):
    # Little diagonal tesserae, laid on a hexagonal stone capsule.
    ivory,gold,red,ink,honey,pearl,cream,clay=glass()
    rings=[]
    for rad,d in [(.842,.175),(1.064,-.027),(1.002,-.246),(.923,-.306)]:
        rings.append([(w*.566*u*rad,d-.076*v,h*.554*v*rad) for u,v in loop(6,pi/2)])
    g.strip(rings,m)
    back=smalt('50463e',.059)
    g.prism([(w*.46*u,-.322-.025*v,h*.522*v) for u,v in loop(6,pi/2)],(0,.123,0),back)
    dark=smalt('594e41',.058)
    initial(g,char,.0,-.346,.0,h*.693,dark,.174,0,.823)
    # Tile centres of a single Roman letter, measured directly within its outline.
    data=ALFA.get(char)
    if data is None:return
    fac=data[1]
    verts=[q for f in fac for q in f]
    xlo=min(x for x,z in verts);xhi=max(x for x,z in verts)
    zlo=min(z for x,z in verts);zhi=max(z for x,z in verts)
    def inside(x,z):
        for tri in fac:
            side=[(x-b[0])*(a[1]-b[1])-(z-b[1])*(a[0]-b[0]) for a,b in zip(tri,tri[-1:]+tri[:-1])]
            if max(side)<.00001 or min(side)>-.00001:return True
        return False
    unit=h*.091
    for j in range(-6,7):
        for i in range(-4,5):
            x=i*.115+(j%2)*.0575;z=j*.087
            if x<xlo or x>xhi or z<zlo or z>zhi:continue
            if not (inside(x,z) or inside(x+.039,z) or inside(x-.039,z)):continue
            x=x*w*.788;z=z*h*.811
            wx=unit*.497;wz=unit*.663
            d=-.389-.032*z+rng.uniform(-.005,.005)
            g.panel([(x-wx,d,z),(x,d+.006,z-wz),(x+wx,d,z),(x,d-.005,z+wz)],rng.choice([ivory,cream,cream,pearl]))
    # Keep the thin strokes continuous from a distance, with the white tile joints under the glaze.
    initial(g,char,0,-.369,.0,h*.684,ivory,.135,0,.851)
    x,z=rng.choice([(-.298,.118),(.321,.073),(.167,.374),(-.141,-.329)])
    g.rod((w*x,-.286,z*h),(w*x,-.372,z*h),.093*min(w,h),gold,6,.074*min(w,h))

@lru_cache(None)
def stones(code):
    if code=='N':return gres()
    return [PAS,PAS,BONE,HNY] if code=='P' else [GLO,LIT,HNY,PAS]
def finial(c,code,k):
    name,ang,where,n,body,trim,smoke=CASES[code]
    apostle,x,y,H=where[k]
    base=(x,y,H)
    def course(z,drift=0):
        return c(lift(code,k,H+z)+drift,base,ang,drop=.168)
    ivory,gold,red,ink,honey,pearl,cream,clay=glass()
    palette=stones(code);rng=Random(k*871+ord(code))
    start=-24.506;count=16
    # Porous outer skin on a six-fold zigzag core. The central words alternate between neighbours.
    def radius(z):
        return prop(z,[(-24.515,2.274),(-23.308,2.088),(-21.669,1.992),(-18.277,1.687),(-14.371,1.279)])
    rr=bellsize(code,k,H+start)
    def pt(a,z,off=0.):
        blend0=ease((z+24.59)*.91)
        rx=blend(rr[0]-.05,radius(z),blend0)+off;ry=blend(rr[1]-.05,radius(z),blend0)+off
        return (rx*cos(a),ry*sin(a),z)
    def cap(z,w=0.):
        return [pt(a,z,w) for a in circle(36,-pi*.5)]
    for j in range(count):
        z=blend(start,-14.507,j/count);zz=blend(start,-14.507,(j+1)/count)
        g=course(zz)
        g.strip([cap(z-.058,-.183),cap(zz+.061,-.184)],OCC if code=='N' else body)
        for i,a in enumerate(circle(6,-pi*.5)):
            def f(v,h,r=0.):return pt(a+v*pi/3,h,r)
            # Shadowed folded faces of six masonry spurs; converging stripes on either side.
            high=.296 if j not in (0,15) else .097
            p=[f(.124,z,-.013),f(.499,z-high,-.068),f(.876,z,-.013)]
            q=[f(.124,zz,.067),f(.499,zz-high,.014),f(.876,zz,.067)]
            for kk in (0,1):
                g.panel([p[kk],p[kk+1],q[kk+1],q[kk]],rng.choice(palette))
                g.rod(q[kk],q[kk+1],.061,rng.choice(palette),6,.047)
                fill=smalt('516059',.072) if code=='N' and j%2 else smalt('806143',.066)
                for d in range(4):
                    u=(d+.03)/4;v=(d+.947)/4
                    def inlay(q1,z1):return f(.124+.376*(kk+q1),z1-high*(1.-abs(kk+q1-1)),.061)
                    g.panel([inlay(u,zz-.181),inlay(v,zz-.181),inlay(v,zz-.084),inlay(u,zz-.084)],fill)
            for s in (-1,1):
                aa=s*.124;bb=s*.318
                g.panel([f(aa,z-.076,-.037),f(bb,z+.134,-.023),f(aa,zz+.21,.134),f(aa*.314,zz-.144,.06)],rng.choice(palette))
            m=rng.choice(palette)
            g.panel([f(-.126,z,.031),f(.126,z,.031),f(.126,zz,.018),f(-.126,zz,.018)],m)
    for j,a in enumerate(circle(6,-pi/2)):
        txt='HOSANNA' if (k+j)%2==0 else 'EXCELSIS'
        for i,letter in enumerate(txt):
            t=(i+.5)/len(txt)
            z=-15.203-7.667*t
            h=7.634/len(txt);w=min(1.026,h*.996) if i else 1.167
            g=course(z+h*.51)
            normal=pt(a,z,-.043)
            anchor=points2(x,y,ang,normal)
            g.frame((anchor[0],anchor[1],z+H),ang+a+pi*.5)
            tablet(g,letter,h if i else h*1.111,w,rng,rng.choice(palette))
            if not i:
                g.rod((0,.038,.485*h),(0,-.359,.518*h),.104,gold,6)
        g=course(-23.544)
        g.frame(base,ang)
        for side in (-1,1):
            u=a+pi/6*side
            if side>0:
                p=pt(u,-24.228,.142);q=pt(u,-23.512,.531)
                g.rod(p,q,.254,rng.choice(palette),5,.115)
                g.panel([pt(u-.253,-23.427,.024),pt(u+.256,-23.477,.024),q],rng.choice([honey,pearl,ink]))
            pos=pt(a+side*pi/12,-24.709,.117)
            center=points2(x,y,ang,pos)
            g.frame((center[0],center[1],H-24.674),ang+a+side*pi/12+pi/2)
            bishop_star(g,.0,-.093,.0,.36,pearl if side<0 else honey,ivory,.0,7)
            for t in circle(7,.234):
                g.sphere((.22*cos(t),-.094,.22*sin(t)),.089,ivory if (j+k)%2 else pearl,7,4)
            g.rod((0,.47,0),(0,-.097,0),.217,trim,8,.238)
            g.frame(base,ang)
    # A folded red and white sleeve, true perforated golden ring and two gilded bands.
    steps=[(-14.739,-13.221,1.384,1.239,0),(-13.273,-12.44,1.239,1.171,3),
           (-12.511,-10.591,1.162,1.091,1),(-10.653,-9.786,1.078,.963,2),
           (-8.313,-7.258,.967,1.007,4),(-7.294,-6.292,1.015,.963,2),(-6.312,-4.887,.963,.747,3)]
    for a,b,u,v,j in steps:
        band(course(b),base,ang,a,b,u,v,j)
    jewel(course(-8.577),base,ang)
    # Red letter of the apostle at the head of each staff. Saint Jude is identified by I.
    label='BSIM'[k] if code=='N' else 'JBTF'[k] if code=='P' else 'APPI'[k]
    if code=='G' and k==1:
        ceilaxy(c(1367,base,ang,drop=0),base,ang,label,code)
    else:ceilaxy(course(-.32),base,ang,label,code)


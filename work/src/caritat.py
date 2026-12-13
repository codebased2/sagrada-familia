"""A masonry return behind each ornamental gablet and the open triforium.
The widths are read off the 1906 plate W109758743. The lower edges of the outer
baldachins and the perforated bells come from the sight lines in the Sf_gp plate.
+Y on the workbench is towards the crossing. All dimensions in metres."""
from portal import *
def seat(c,frame,base,ang):
    rng=Random(1488)
    # The wall between the spiral drums narrows rapidly above each portal.
    for j in (-1,1):
        for i in range(43):
            z=20.05+i*.41
            g=c(lift('N',0,z+.411)+3.871+j*1.344,base,ang,drop=.109)
            w=1.968-.648*ease((z-20.)/7.)
            x=j*11.261
            dep=1.83+1.012*ease((z-19.)/4.)-.711*ease((z-23.)/15.)
            g.roughblock(x,1.29-dep*.5,z+.201,w*2,dep+3.02,.412,.024,rng.choice([NAT,REL,EARLY]),.014)
            for s in (-1,1):
                dx=x+s*w*.36
                g.roughblock(dx,-dep+.49,z+.204,w*.747,.974,.404,.021,rng.choice([NAT,NAT,EARLY]),.011,-s*.286)
            if i>=35:
                # The back is only solid to the first small stone bridge.
                g.roughblock(x,-1.58,z+.207,2.741,1.664,.412,.023,NAT,.011)
        # Bedding these shallow pointed returns also supports the ends of the overhanging hood.
        for j2 in range(17):
            p=j2/17;q=(j2+1)/17
            z=blend(17.61,26.092,p)
            g=c(lift('N',0,z)+6.744,base,ang)
            for s in (-1,1):
                def foot(t,l):
                    return (x+s*(1.992-1.743*t**1.328),-3.963-.989*t+l*.56,17.61+8.482*t)
                for k in range(3):g.rod(foot(p,k),foot(q,k),.424 if k else .334,rng.choice([DARK,REL,NAT]),10,.413)
    # A real soffit and pier returns either side of the empty Coronation niche.
    for s in (-1,1):
        for i in range(27):
            z=20.46+i*.527
            g=c(lift('N',0,z+.54)+6.2,base,ang)
            def xyz(h,d,e=0):
                k=ease((h-21.)/12.)
                return (s*(4.342-2.458*k+e+(.208*d)),.845-6.441*d+.133*k,h)
            poly=[xyz(z,0,-.31),xyz(z,0,.779),xyz(z,1,.779),xyz(z,1,-.31)]
            g.prism(poly,(0,0,.524),rng.choice([REL,NAT,EARLY,DARK]))
            for t in [.044,.705,.903,.977]:
                g.rod(xyz(z,t),xyz(z+.529,t),.326,rng.choice([NAT,CUT,REL]),10,.319)
        # Shallow cornice stripes on the outer arrises, with the sloping stones stepping into the voussoirs.
        for i in range(24):
            z=17.414+i*.642
            g=c(lift('N',0,z+.67)+6.,base,ang)
            g.roughblock(s*(5.074-1.906*ease((z-19.65)/13.)),.896,z+.324,2.106,5.754,.64,.034,rng.choice([EARLY,NAT,NAT,REL]),.017)
    # The front tracery is separate from the circular light in the transept wall.
    for k in range(9):
        g=c(312+.91*k,base,ang)
        y=2.37-.39*k
        g.arch(0,y,21.598,3.897,8.241,NAT if k%2 else REL,.435,.408,32,.613)
    for s in (-1,1):
        for i in range(29):
            z=20.416+i*.391
            g=c(311+i*.91+s*.23,base,ang)
            width=remap(z,25.41,31.25,1.236,2.673)
            g.roughblock(s*(4.215-width*.5),.087,z+.193,width,3.236,.393,.02,rng.choice([DARK,REL,NAT]),.01)
    for i in range(3):
        g=c(321+i*.773,base,ang)
        g.box((0,-1.244+.214*i,22.377+.337*i),(7.961,2.076,.329),NAT)
        g.box((0,-2.313+.216*i,22.444+.337*i),(7.809,.292,.123),REL)
    for j in range(7):
        x=(j-3)*.898
        g=c(325+j*.811,base,ang)
        y=-1.471;h=26.423-.286*abs(3-j)**1.59
        for k in range(3):
            dz=(h-23.27)/3
            g.cyl(x-.432,y,23.266+dz*k,23.275+(k+1)*dz,.105,EARLY,9)
        if j==6:g.cyl(x+.433,y,23.22,h,.109,EARLY,9)
        g.arch(x,y,h,.395,.673,NAT,.119,.471,14,.378)
        ringfv(g,x,y-.089,h+.833,.219,.078,REL,12)
        for s in (-1,1):g.rod((x+s*.417,y,h-.074),(x+s*.286,y,h+.916),.075,NAT,7)
    g=c(334,base,ang)
    for rr,rad,d in [(1.06,.147,-1.536),(.897,.073,-1.648),(.39,.084,-1.472)]:
        ringfv(g,0,d,28.242,rr,rad,CUT,36)
    for a in circle(7):
        ringfv(g,.597*cos(a),-1.532,28.242+.597*sin(a),.253,.069,NAT,14)
    for i in range(20):
        t=i/20;z=29.37+t*8.097
        g=c(lift('N',0,z+.405)+7.737,base,ang)
        dep=1.574+3.737*ease(t*2.539)
        width=3.283-.788*t
        for j in range(4):
            x=(j-1.5)*width*.5
            g.roughblock(x,1.543-dep*.5,z+.201,width*.5+.003,dep+4.238,.407,.025,rng.choice([EARLY,DARK,REL,NAT]),.024)
    # Rows of courses behind the tree arch and a set-back band.
    for j in range(9):
        g=c(503.4+j*1.279,base,ang)
        z=37.32+.428*j
        for k in range(6):
            x=(k-2.5)*1.647
            g.roughblock(x,1.322,z+.208,1.652,6.13,.427,.025,rng.choice([EARLY,NAT,REL]),.012)
    for i in range(4):
        g=c(513.47+i*.465,base,ang)
        g.arch(0,-1.825+i*.784,40.161,4.338,1.147,NAT,.286,.924,24,.08)
        g.box((0,-1.824+i*.783,41.812),(9.17,.966,.714),NAT)
        g.box((0,-1.824+i*.783,42.271),(9.54,1.153,.205),CUT)
    for j in range(4):canopy(c,base,ang,j)

def ornament(g,x,y,z,s,m,rng,petals=7):
    # Each leaf is cut with a crease that dies before the rolled tip.
    for j in range(petals):
        a=j*T/petals+rng.uniform(-.091,.081)
        r=rng.uniform(.89,1.15)*s
        turn=rng.uniform(-.372,.372)
        def vertex(lateral,h,d):
            return (x+r*(h*cos(a)-lateral*sin(a)),y-r*(.236+.583*h-.247*d),z+r*(h*sin(a)+lateral*cos(a)))
        levels=[(.087,.104,.016),(.26,.362,.14),(.37,.652,.259),(.26,.826,.054),(.03,1.,.156)]
        strips=[]
        for w,h,d in levels:
            u=turn*h**2
            strips.append([vertex(u+w*k,h,d+(1.-abs(k))*(-.137)) for k in (-1,-.6,-.116,.116,.6,1)]+[vertex(u+w*.91,h,d+.132),vertex(u,h,d+.094),vertex(u-w*.91,h,d+.132)])
        g.strip(strips,m,smooth=True)
    g.sphere((x,y-s*.583,z),(s*.224,s*.328,s*.236),m,8,6,.19)
def hollow(g,x,y,z,w,h,m):
    # Perforated arris. Draw the quarter bands around a hole and return the bore.
    # No black disks on top of the dressed surface.
    rings=[]
    for i,a in enumerate(circle(24)):
        co,si=cos(a),sin(a)
        u=max(abs(co),abs(si))
        h0=w*.512
        p=[(w*co/u,.0,h*si/u),(.828*w*co,-.061,.88*h*si),(.647*w*co,-.081,.625*w*si),(.558*w*co,-.067,.54*w*si),(.488*w*co,.133,.44*w*si),(.37*w*co,.354,.377*w*si)]
        rings.append([(x+u,y+v,z+k) for u,v,k in p])
    g.strip(rings+[rings[0]],m,closed=False,caps=False,smooth=True)
def canopy(c,base,ang,i):
    # Four central lines. The two on the taller towers are higher by a full storey.
    rng=Random(177+i);mid=i in (1,2);short=not mid
    x=[-14.912,-7.423,7.463,14.568][i]
    z=[33.305,38.103,38.012,33.475][i]
    d=[5.527,5.424,5.277,5.24][i]
    y=-d
    arm=1. if i<2 else -1.
    start=lift('N',i,z-11.711)+15.313
    def when(h,advance=0):
        return c(max(start,np.interp(z+h,[15,20,23,26,30,33,36,39,42],[303,313,319,330,344,359,375,389,404])+advance+.684*i),base,ang,drop=.084)
    # Two wreathed rails with lateral plaques beneath the small canopies.
    letters=['BARNABA','SIMON','JUDAS','MATHIAS'][i]
    for j in range(2):
        sign=1 if j else -1
        name='APOSTOL' if j else letters
        for k in range(11):
            zz=-13.81+k*.667
            g=when(zz+.676)
            center=x+sign*(.983+.014*sin(k*1.94))
            g.cyl(center,y+.296,z+zz,z+zz+.677,.249,REL if k%2==0 else NAT,8,.229)
            g.cyl(center,y+.134,z+zz,z+zz+.674,.118,CUT if k%4 else EARLY,9,.131)
            if k<len(name):
                letter=name[len(name)-k-1]
                u=center+.037*sin(.77*k)
                g.roughblock(u,y+.069,z+zz+.336,.403,.482,.657,.059,rng.choice([NAT,REL,EARLY]),.021,.092*sign)
                initial(g,letter,u,y-.246,z+zz+.333,.418,REL,.104)
            if k%3==0:
                ornament(g,center+.073*sign,y+.054,z+zz+.186,.158,CUT,rng,5)
    # Three nodding Gothic lace tiers, each pierced quatrefoil carried on colonnettes.
    for n in range(3):
        zz=-7.246+n*1.218
        g=when(zz+.614)
        for j in [-1,0,1]:
            xc=x+j*.311
            y0=y-.066+.151*abs(j)
            g.arch(xc,y0,z+zz+.763,.168,.358,NAT,.069,.32,8,.337)
            g.cyl(xc-.139,y0+.019,z+zz-.292,z+zz+.775,.063,EARLY,9,.076)
            for k in range(6):
                h=z+zz-.198+k*.175
                g.lathe(xc-.131,y0+.009,[(h-.046,.037),(h-.01,.071),(h+.062,.087),(h+.127,.061)],rng.choice([REL,CUT,EARLY]),7)
            ornament(g,xc,y0-.079,z+zz+.799,.206,EARLY,rng)
            if n==0:g.lathe(xc-.128,y0,[(z+zz-.592,.027),(z+zz-.468,.106),(z+zz-.39,.06),(z+zz-.28,.077)],REL,9)
        for k in range(16):
            a=T*k/16
            p=polar(x,y+.208,z+zz+.836,.498,a)
            g.rod((p[0],p[1],p[2]-.123),polar(x,y+.208,z+zz+1.054,.547,a),.088,REL,7,.114)
    for s in [-1,1]:
        g=when(-3.4)
        # Spiral terminal corbel flows into a folded and pierced sound lip.
        u=x+s*.762
        g.lathe(u,y+.014,[(z-4.798,.068),(z-4.691,.137),(z-4.442,.135),(z-4.25,.103),(z-4.077,.193),(z-4.,.227),(z-3.578,.297)],REL,12,smooth=True)
        for j in (-1,1):
            xc=u+j*.186
            yc=y-.194+.171*j*s
            g.rod((xc,yc+.296,z-3.969),(xc,yc+.237,z-2.289),.237,NAT,9)
            for h in (-3.573,-2.98,-2.48):
                hollow(g,xc,yc-.057,z+h,.199,.267,rng.choice([EARLY,NAT,CUT]))
            for k in range(3):
                dx=(k-1)*.19
                g.rod((xc+dx,yc+.026,z-3.62),(xc+dx,yc+.108,z-2.301),.053,REL,7,.043)
            g.sphere((xc,yc+.113,z-3.783),(.178,.227,.143),NAT,8,7,.063)
            pts=[(xc-.224,yc+.071,z-2.562),(xc,yc-.159,z-2.283),(xc+.239,yc+.083,z-2.565)]
            g.pipe(pts,.098,REL,8)
        for j in range(3):
            dx=.575+.229*j
            g.rod((x+s*dx,y+.168,z-2.567-.029*j),(x+s*(.21+.231*j),y-.095,z-1.934-.121*j),.163,NAT,9,.176)
            ornament(g,x+s*dx,y-.107,z-2.14-.12*j,.163,REL,rng)
    g=when(-1.174)
    for j in range(8):
        a=T*j/8
        levels=[(-2.613,.413),(-2.521,.452),(-2.268,.524),(-2.11,.387),(-1.743,.261),(-1.327,.193),(-.866,.106),(-.454,.127)]
        g.pipe([polar(x,y+.04,z+h,r,a) for h,r in levels],.041,CUT if j%2 else REL,7)
    g=when(.026)
    ornament(g,x,y-.006,z-.621,.48,NAT,rng,8)
    ornament(g,x,y-.072,z-.214,.24,CUT,rng,6)
    ornament(g,x,y-.457,z-2.331,.319,NAT,rng,9)
    # A shadow line behind each bracket joins it to the shaft.
    for s in (-1,1):
        for j in range(16):
            h=z-7.381+j*.456
            g=when(h-z+.44)
            g.cyl(x+s*.467,y+1.129,h,h+.45,.712 if j<=9 else .566,REL if j%2 else NAT,12)

def coronament(c,base,ang):
    rng=Random(239)
    # Grooved voussoirs radiate from the point of the Charity gable.
    for s in (-1,1):
        for j in range(9):
            t=j/9;u=(j+1)/9
            def curve(p,d=0.):
                return (s*(2.347-.739*p+.021*d),-4.983-.692*(1.-p)+.649*d,29.87+6.223*p)
            g=c(349.9+3.658*j+s,base,ang)
            for n in range(4):
                g.rod(curve(t,n),curve(u,n),.499-.038*n,REL if (j+n)%4==0 else NAT,10,.487-.038*n)
            if j%2==0:
                v=curve(u,0)
                ornament(g,*v,.338,REL,rng)
        # Tangent stone encasement around the apotheosis, level with the dated keystone.
        for j in range(7):
            t=j/7
            g=c((374.35+j*2.528 if j<4 else 513.025+j*.42),base,ang,drop=.132)
            x=s*(1.91-.365*t);y=-5.952+.343*t
            z=36.217+t*5.407
            g.rod((x,y,z),(x-s*.069,y+.088,z+.788),.536,rng.choice([NAT,EARLY,REL]),10,.571)
            for k in range(3):
                ornament(g,x+.184*s*k,y-.411+.103*k,z+.331+rng.uniform(-.291,.271),rng.uniform(.244,.413),rng.choice([EARLY,NAT,REL]),rng,5+k)
    # The monogram and crown are set to the registered dimensions of the upper face.
    from xiprer import tree
    tree(c,base,ang)
    # Raised inscriptions and sheaves below the eye on the Faith side.
    g=c(521,base,ang)
    u=11.147;d=-6.018
    # A continuous return down to the shoulders of the Faith gable and a
    # pair of high sheaves that interweave through the opening above the eye.
    for s in (-1,1):
        path=[(u+1.081*s,d+.22,28.786),(u+.917*s,d+.073,29.728),(u+.716*s,d+.111,30.872),(u+.434*s,d+.294,31.798),(u+.204*s,d+.422,32.59),(u-.063*s,d+.449,33.37),(u-.338*s,d+.544,34.393)]
        t=[.413,.366,.312,.225,.179,.14,.097]
        g.pipe(path,t,REL,8,smooth=False)
        for i in range(3):
            dx=.129*s*(i-1)
            g.pipe([(xx+dx,yy-.303+.031*i,zz)for xx,yy,zz in path],[.174,.113,.093,.081,.062,.049,.043],rng.choice([NAT,REL,EARLY]),7,smooth=False)
        for i in range(4):
            start=(u-.268*s,d+.347,33.784)
            tip=(u-s*(.287+.087*i),d+.161+.136*i,35.622+.167*i)
            g.rod(start,tip,.057,REL,6,.022)
            for j in range(12):
                p=vec(start,tip,.458+j*.044)
                q=p+V(((-1)**j*.097,.035*sin(j),.205))
                g.rod(p,q,.077,CUT,7,.016)
        # Back-swept primary sprigs. A crown around the base seats the bottom of the oblique staffs.
        for i in range(14):
            t=i/13
            p=(u+s*(1.362-.497*t),d+.086+.116*sin(i*.83),26.631+t*3.031)
            g.rod((p[0],p[1]+.213,p[2]-.456),p,.31,REL,9,.252)
            ornament(g,*p,rng.uniform(.18,.316),rng.choice([NAT,REL,EARLY]),rng,6)
        g.rod((u+.427*s,d+.037,30.312),(u+.687*s,d-.047,30.248),.093,REL,8)
        g.rod((u+.181*s,d+.143,29.219),(u+.357*s,d+.043,30.374),.069,NAT,7)
    g=c(529,base,ang)
    carved(g,'SALVA',-11.354,-6.951,27.665,.486,REL,.514,.063,.759)
    carved(g,'NOS',-11.28,-6.849,26.417,.596,REL,.417,.119,.815)
    g=c(521,base,ang)
    g.sphere((u,d-.081,30.224),(.596,.179,.216),NAT,18,10)
    ringfv(g,u,d-.267,30.224,.569,.059,CUT,22,.313)
    g.sphere((u,d-.283,30.224),(.106,.066,.107),DARK,11,8)


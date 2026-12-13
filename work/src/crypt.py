"""1883–89. Semicircular trench, ambulatory and the seven eastern chapels."""
from assembly import *
from pedrera import shifts,clear
from envellit import lime_rind,lathed,set_stone
from dressing import *
from furrows import berms
ci='03 • 1883 — 1889/01   El clot'
cj='03 • 1883 — 1889/02   Set capelles'
ck='03 • 1883 — 1889/03   Abans de tancar les voltes'
cl='03 • 1883 — 1889/04   Mestre de cases'
cm='03 • 1883 — 1889/05   El taller'
def trench():
    rng=Random(814)
    g=Geo()
    n=422
    angles=sorted(set(circle(n)+[atan2(y-Y0,x)%T for x in (-61.4,61.4) for y in (-69.4,53.4)]+[atan2(-18,x)%T for x in (-24.,24.)]))
    dirs2=[(cos(a),sin(a)) for a in angles]
    bottom=[];edge=[];outer=[]
    for a,(u,v) in zip(angles,dirs2):
        s=min(61.4/max(abs(u),.0001),((53.4-Y0) if v>0 else (69.4+Y0))/max(abs(v),.0001))
        r=(23.2 if v>=0 else min(23.2/max(abs(u),.001),16.18/max(-v,.001)))+.39*sin(a*5)+.18*cos(a*10)
        bottom.append(r);edge.append(r+3.09+.56*sin(a*9)+rng.uniform(-.188,.188));outer.append(s)
    def ring(radii,h,ripple=0,shake=0,seed=0):
        return [(u*(d+shake*sin(seed+15*a)),Y0+v*(d+shake*sin(seed+15*a)),h+ripple*((sin(13*a)+.6*sin(a*25-seed)+.27*cos(46*a))*.62+rng.uniform(-.25,.25))) for a,(u,v),d in zip(angles,dirs2,radii)]
    def sheet(g,sets,m):
        n=len(sets[0]);prev=None
        for row in sets:
            b=g.verts(row)
            if prev!=None:
                for j in range(n):
                    jj=(j+1)%n
                    g.fc((prev+j,b+j,b+jj,prev+jj),m,True)
            prev=b
    steps=[]
    for j in range(58):
        t=j/57;s=ease(.58*t+.21)
        rad=[blend(ra,rb,t**1.52)+.229*sin(t*18+a*3)+rng.uniform(-.129,.139)*sin(pi*t) if j!=57 else rb for a,ra,rb in zip(angles,bottom,edge)]
        steps.append(ring(rad,blend(-10.35,.016,t),.146*sin(pi*t),.32*sin(pi*t),s*6.32))
    sheet(g,steps,'Cut')
    from milieu import dusty
    g.cyl(0,Y0,-10.65,-10,31.58,dusty('Quarry floor'),72)
    berms(g,angles,edge,outer)
    g.make('Excavated strata • 10 m',ci,71,187)
    g=Geo()
    # Retaining boards, access steps, stakes, piles of rubble and loose dressing chips.
    for a in [.142,.213,.644,1.279,2.464,2.59,2.948,3.21,3.476,4.11,5.736,6.19]:
        r=23.31+.39*sin(a*5)+.18*cos(a*10)
        if sin(a)<0:r=min(23.18/max(abs(cos(a)),.02),16.18/max(-sin(a),.02))
        front(g,aps_xy(r,a,-10),a)
        for k in (-1,1):beam_wood(g,(k*1.499,.926,0),(k*1.499,-2.439,10.27),.195)
        for k in range(27):
            t=k/26.5
            g.roughblock(0,blend(.63,-2.59,t),t*10+.16,3.57,.134,.331,.012,'Formwork',.014)
        g.rod((-1.52,1.08,.081),(1.48,-1.48,7.61),.084,'Timber',7)
    g.frame()
    # Gangway along the southern lip. The interior of the crypt remains accessible.
    for x,y,s in [(21.36,17,1),(-21.33,17,-1)]:
        g.frame((x,y,-10),s*.153)
        for k in range(35):
            z=k*10.16/35
            g.box((0,k*.377,.132+z),(1.48,.402,.158),'Formwork')
            if k%5==0:
                for j in (-1,1):g.rod((j*.759,k*.377,.033),(j*.759,k*.377,z+1.08),.065,'Timber',7)
        for j in (-1,1):
            g.beam((j*.553,-.232,-.261),(j*.553,13.33,9.954),.15,.213,'Timber')
            g.rod((j*.757,0,1.018),(j*.757,13.21,11.24),.061,'Timber',7)
        g.box((s*2.1,12.943,9.88),(6.32,1.71,.147),'Formwork')
    g.frame()
    for i in range(116):
        a=rng.random()*pi;r=rng.uniform(20.1,22.75)
        x,y,z=aps_xy(r,a,-10.024)
        h=rng.uniform(.082,.53)
        g.sphere((x,y,z),(.36+rng.random()*.57,.43,h),'Loam',8,4,.386)
    for i in range(36):
        a=.19+i*1.132;u=cos(a);v=sin(a)
        x,y,z=aps_xy((27.748 if v>=0 else min(26.4/max(abs(u),.001),18.38/max(-v,.001)))+rng.uniform(.04,.991),a,.059)
        if y<49 and abs(x)>2.71:g.rod((x,y,-.141),(x+.043,y+.058,rng.uniform(.41,1.21)),.049,'Timber',7)
    g.make('Access, trench revetments and spoil',ci,71,187)
    g=Geo()
    for i in range(31):
        x,y=rng.uniform(-16.,15.6),rng.uniform(11.2,35.4)
        if abs(x)<2.2 or hypot(x,y-Y0)>18 or not clear(x+1.1,y):continue
        for j in range(rng.randrange(2,9)):
            k=j%3;r=j//3;xx=x+k*.742;yy=y+sin(k+j)*.14
            g.roughblock(xx,yy,-9.791+r*.419,rng.uniform(.48,.69),rng.uniform(.41,.77),.406,.029,rng.choice(DRESSED),.018,.053*sin(k*r))
        chips(g,x,y,-9.996,3,2.416,67,.135)
    chips(g,0,22,-9.994,38,26,3253,.086)
    g.make('Cut stone awaiting the masons',ci,71,128)
    # Fences and labourers' shelters match early photographs. No school until 1909.
    for x,y,w,d,h,aa in [(-43.4,14.8,15.39,7.8,3,-.16),(38.1,10.2,10.635,8.16,3.8,-1.52),(-24.34,-21.02,18.5,10.211,3.23,.156),(9.69,-39.34,16,12.71,3.29,.048)]:
        if x==38.1:
            shed(cm,x,y,w,d,h,71,186,aa)
            shed(cm,47.51,30.6,w,d,h,186,289,-1.394)
        else:shed(cm,x,y,w,d,h,71,289,aa)
    for x,y,a in [(-33,2,.14),(-28,1.1,0.),(-23,-.6,-.143),(-50.46,4.4,-.31),(35.6,22.5,-.08)]:benches(cm,x,y,71,268,a)
    g=Geo()
    for side in (-1,1):
        g.frame((59.9*side,-8,0),pi/2)
        for i in range(43):
            x=-52.+i*2.462
            if 11<i<15:continue
            g.rod((x,0,-.081),(x,.04,1.85),.092,'Timber',7)
            for j in range(4):g.box((x+1.26,0,.274+j*.349),(2.573,.084,.304),'Formwork')
        g.frame()
        for k in range(13):
            x=side*rng.uniform(32,49);y=rng.uniform(-32,32);w=rng.randint(3,5)
            if x>0 and x<38.1 and abs(y)<19.38:x=40.173+(x-32)*.84
            for j in range(rng.randint(6,28)): 
                z=.198+.407*(j//w)
                u=x+j%w*1.293
                v=y+.119*cos(.513*j)+.187*(j%w)
                g.roughblock(u,v,z,rng.uniform(1.151,1.268),rng.uniform(.683,.891),.401,.04,rng.choice(DRESSED+['Rough • 1',EARLY]),.023,rng.uniform(-.07,.07))
    for i in range(33):
        x=rng.uniform(-53,51);y=rng.uniform(-63,-11.41)
        for j in range(4):
            r=rng.uniform(.19,.97)
            mound(g,x+rng.uniform(-2.,2.),y+rng.uniform(-1.9,1.91),r*2,r*1.687,r*.64,j+.185,rng.choice(['Cut','Loam','Field']))
    g.make('Builder’s yard • timber enclosure',cm,71,270)
    # Plot once the foundations and the barrel of the crypt are closed.
    g=Geo()
    g.box((0,-8,-.218),(122.5,122.6,.441),dusty('Site soil'))
    g.make('Ground above crypt',ci,187,270)

def chapel_outline(j,z):
    a=(j+.5)*pi/7
    # At each inter-chapel angle the deep buttress intersects a shorter, three-sided bay.
    return [aps_xy(17.66,a-pi/14,z),aps_xy(19.98,a-.0729,z),aps_xy(19.98,a+.0729,z),aps_xy(17.66,a+pi/14,z)]
def pier(c,p,a,b,r=.541,h=5.55):
    x,y,z=p
    joint=85 if abs(x+1.8158)<.028 and y>30 else 98 if abs(x-7.352)<.03 else 89 if abs(x+7.352)<.03 else 0
    if joint:
        a=min(a,joint-20)
        b=joint+22
    g=c(a,p,0,drop=.112)
    if joint==89:
        limestone(g,(0,0,.302),(r*2.939,r*2.932,.611),lime_rind('Pòrtic • sòcol','b5997e',.791,1.32),.029,63)
        lathed('tor',cj,(x,y,z+.606),61,189)
        set_stone(cj,x,y,z+.861)
    else:
        g.roughblock(0,0,.303,r*2.94,r*2.94,.604,.026,EARLY,.015)
        g=c(a+1,p,0,drop=.106)
        g.cyl(0,0,.603,.865,r*1.52,CUT,36,r*1.16)
    for i in range(10):
        t=i/10;z1=.861+(h-1.526)*t
        z2=.861+(h-1.526)*(t+.1)
        tone=R.choice(DRESSED)
        if joint and i==0:continue
        if joint:
            b=max(joint+16,b)
            at=blend(joint+(11.12 if joint==89 else 9.1),b-2.48,(i-1)/8.)
        else:at=a+2.146+(b-a-5.146)*t
        g=c(at,p,drop=.213 if joint else .117)
        from tascos import pilaster
        pilaster(g,r,z1,z2,tone,not i)
    g=c(b-2,p)
    turned(g,0,0,h-.69,[(0,r*1.236),(.122,r*1.358),(.21,r*1.204),(.54,r*1.623),(.584,r*1.715),(.712,r*1.73)],CUT,12)
    for j in range(12):
        a0=j*pi/6
        x,y,_=polar(0,0,0,r*1.346,a0)
        g.sphere((x,y,h-.308),(.161,.093,.22),R.choice(DRESSED),7,4,.05,a0)
        g.rod((x*.76,y*.76,h-.494),(x*1.176,y*1.176,h-.137),.049,EARLY,6,.083)
    for i in range(3):
        g=c(b+i,p,drop=.062);rr=r*(2.76+.17*i)
        g.roughblock(0,0,h+.066+i*.108,rr,rr,.111,.013,CUT,.003)
def crypt_walls():
    rng=Random(25)
    c=Course('Crypt • drums and carved capitals',cj,frame=70,finish=189)
    for k in range(8):
        a=k*pi/7
        for j,r in enumerate([8.16,13.47]):
            # Earlier outer ring, later inner ambulatory.
            t=60+abs(k-3.51)*8.6 + rng.randrange(-3,5) + (8 if not j else 0)
            if k in (3,4) and j:t-=17
            pier(c,aps_xy(r,a,-10),round(t),round(t+30),.529 if j else .683,5.533 if j else 6.247)
    for sign in (-1,1):
        for xx in (8.16,13.47):pier(c,(sign*xx,18.69,-10),105+rng.randint(0,4),133,.55 if xx>10 else .68,5.67 if xx>10 else 6.249)
    c.build()
    c=Course('Seven radial chapels • backing and openings',cj,frame=70,finish=189)
    for k in range(8):
        a=k*pi/7
        start=round(41+abs(k-3.5)*9.)
        for j in range(22):
            z=-10+j*.443;g=c(start+2.195*j,aps_xy(15.839,a,z),a+pi/2,drop=.072)
            r=.946 if j<4 else .782
            slurry(g,0,0,.222,r*2.06,4.807,.443,None,.009,1.013)
            for side in (-1,1):
                if j>1:
                    g.cyl(side*.78,-1.183,0,.438,.228,CUT,12,smooth=False)
                    g.cyl(side*.77,1.423,0,.439,.238,CUT,12,smooth=False)
    for k in range(7):
        pts=chapel_outline(k,-10)
        for j in range(3):
            center,theta,span=along(pts[j],pts[j+1])
            t=round(46+11.15*abs(3-k)+rng.randint(-3,6))
            for i in range(22):
                g=c(t+i*2.22,center,theta,drop=.081)
                if i<8 or i>17:
                    slurry(g,0,0,.447*(i+.5),span+.113,1.09,.446,None,.015,1.13)
                else:
                    for s in (-1,1):
                        w=(span-.955)/2
                        slurry(g,s*(span-w)/2,0,.447*(i+.5),w+.071,1.11,.447,None,.013,1.241)
            # A complete opening takes several trades. Reveal the frame before the iron and the panes.
            for side in (-1,1):
                g=c(t+47+j*.87,center,theta)
                g.lancet(0,side*.524,3.57,.966,4.481,'Glass',CUT,.143,.272,.0)
                g=c(t+39+j*.671,center,theta)
                g.arch(0,side*.585,7.31,.631,.875,EARLY,.12,.212,12)
                g=c(t+43+j*.69,center,theta)
                for x in [-.29,.0,.29]:g.cyl(x,side*.622,3.61,7.363,.024,'Wrought',7)
                ringfv(g,0,side*.675,7.312,.246,.041,CUT,12)
                g.box((0,side*.491,3.487),(1.57,.517,.207),CUT)
            g=c(t+45,center,theta)
            g.roughblock(0,0,9.941,span+.122,1.254,.226,.026,CUT,.011)
        # Each chapel is roofed around centring in advance of the main chamber.
        t=round(105+abs(k-3)*10.3)
        a=(k+.5)*pi/7
        p1=aps_xy(13.47,a-pi/14,-4.11);p2=aps_xy(13.47,a+pi/14,-4.11)
        points=[p1]+[(x,y,-4.11) for x,y,z in pts]+[p2]
        radial_roof(c,points,aps_xy(16.34,a,-.854),t,6,k%2)
        if k==3:
            # Saint Joseph was used first, from 1885.
            g=c(110,aps_xy(18.286,a,-9.982),a+pi/2,drop=0)
            g.box((0,0,.59),(2.676,.875,1.18),'Marble')
            g.box((0,0,1.245),(2.924,1.044,.122),'Marble')
            g.cyl(0,0,1.298,2.52,.054,'Bronze',8)
            g.box((0,0,2.24),(.578,.062,.066),'Bronze')
    for j in (-1,1):
        x=j*17.361;y=18.634;t=85 if j==1 else 89
        for k in range(22):
            g=c(t+k*2.163,(x,y,-10),drop=.066)
            for n in range(10):
                a=n*T/10+(.314 if k%2 else .0)
                tone=rng.choice(DRESSED)
                for t in range(3):
                    u=a+t*.20934
                    w=3.851+.026*cos(k*.564+t*54.317+n*15.218)
                    g.sector(0,0,u,u+.20573,2.589,w,k*.451,(k+1)*.451-.0141,tone if t!=1 else DRESSED[(k*7+n)%len(DRESSED)],4)
                    g.sector(0,0,u-.003,u+.212,2.631,3.819,k*.451-.021,(k+1)*.451-.007,'Mortar',4)
            g.cyl(0,0,k*.451,(k+1)*.451,.441,EARLY,14)
        for k in range(58):
            start=pi*.43+k*2*pi/21.4
            g=c(t+1+.77*k,(x,y,-10),drop=.062)
            g.sector(0,0,start,start+.309,.38,2.656,k*.173-.151,k*.173+.016,EARLY,3)
            if k%2==0:g.cyl(1.08*cos(start),1.08*sin(start),k*.173,k*.173+.875,.027,'Wrought',7)
        g=c(118,(j*13.46,(Y0+18.75)/2,-10))
        infill(g,0,0,.03,7.87,1.18,4.68,EARLY)
        g=c(132,(j*13.46,(Y0+18.75)/2,-10));g.box((0,0,8.91),(1.12,4.92,2.18),EARLY)
    # Five chapels opposite the semicircle. Central projection behind the altar.
    for k in range(5):
        x=(k-2)*5.3;t=91+abs(k-2)*5
        for j in range(22):
            g=c(t+j*2.19,(x,13.36-(1.238 if not x else 0),-10),drop=.052)
            slurry(g,0,0,(j+.5)*.449,5.31,1.086,.449,None,.009,1.32)
            if k==0:slurry(g,-2.645,2.627,(j+.5)*.449,1.18,5.43,.449,EARLY,.013)
            if k==4:slurry(g,2.645,2.627,(j+.5)*.449,1.18,5.43,.449,EARLY,.013)
            if k>0:slurry(g,-2.57,1.885,(j+.5)*.449,.789,4.88,.449,None,.008)
        g=c(t+46,(x,14.233,-10))
        g.arch(0,1.261,5.98,2.136,3.341,CUT,.396,.73)
        for s in (-1,1):g.cyl(2.337*s,1.261,.14,6.115,.37,EARLY,10)
        points=[(x+i*2.68,15.996+j*2.59,-4.033) for i,j in ((1,-1),(1,1),(-1,1),(-1,-1))]
        radial_roof(c,points,(x,15.83,-.806),t+54,6,k%2)
    c.build()

def radial_roof(c,points,key,t,dt,flip,main=False):
    def face(g,points,axis,m):
        pts=[V(p) for p in points]
        if (pts[1]-pts[0]).cross(pts[-1]-pts[0]).dot(V(axis))<0:pts.reverse()
        g.prism(pts,axis,m)
    # Ribs rest on timber centring until a last keystone locks each bay.
    k=V(key);laid=t+dt
    outline=[V(p) for p in points]
    for index,left in enumerate(outline):
        right=outline[(index+1)%len(outline)]
        start=t+index%2+flip
        if main:start=t+[-12,-10,-8,-6,-9,-13,-7,-4,-2,0,-1,-5,-9][index%13]
        w0=(left+right)/2
        spring=V((w0.x,w0.y,w0.z+.742*(k.z-w0.z)))
        g=c(start-9,None,0,laid+5,0)
        from cindria import grade
        grade(c,start,laid,left,right,k,main,index)
        for side in (left,right):
            rib(g,side-V((0,0,.179)),spring-V((0,0,.179)),.091,'Formwork',segments=7)
        for ix in range(3):
            g=c(start-6+ix,drop=.064)
            for p in (left,right):
                rib(g,p,spring,.137 if not main else .221,CUT,ix/3,(ix+1)/3,6,radius2=.069)
        def xyz(u,v):
            p=left.lerp(right,u);z0=p.z
            p.z+=((1-(2*u-1)**2)**.638)*.724*(k.z-p.z)
            p0=p.lerp(k,(1-cos(1.16*v))/(1-cos(1.16)))
            p0.z=blend(p.z,k.z,sin(1.16*v)/sin(1.16))+.007
            return tuple(p0)
        pieces=23 if main else 6
        for j in range(pieces):
            v0=j/pieces;v1=(j+1)/pieces
            for i in range(9):
                g=c(start+round(j*dt/pieces)+(round(1.515*sin(i*.67+j*.16+index*1.163)+1.23*sin(index*3.671+.816*i)) if main else 0),drop=.053)
                u0=i/9;u1=(i+1)/9
                points2=[xyz(u0,v0),xyz(u1,v0),xyz(u1,v1)]
                if v1<1:points2.append(xyz(u0,v1))
                face(g,points2,(0,0,.237),R.choice(['Gres rosat','Gres fumat','Rajola','Gres fumat','Rajola','Rajola']) if (i+j)%9 else 'Ochre')
    g=c(laid+1,drop=.382)
    g.cyl(*key[:2],key[2]-.215,key[2]+.389,.349 if not main else .744,CUT,12)
    g.cyl(*key[:2],key[2]-.253,key[2]-.168,.446 if not main else .827,EARLY,16)
    low=key[2]+.216
    # Masonry haunches built from the edges towards the key.
    # The vault surface carries these wedges. Unequal working faces are visible until the paving is laid.
    for j,left in enumerate(outline):
        right=outline[(j+1)%len(outline)]
        offset=([-12,-10,-8,-6,-9,-13,-7,-4,-2,0,-1,-5,-9][j%13] if main else 0)
        span=(right-left).length
        n=max(3,round(span/(.389 if main else .796)))
        for ii in range(n):
            u=ii/n
            m=left.lerp(right,(ii+.5)/n)
            rise=(1-(2*(ii+.5)/n-1)**2)**.638
            hh=blend(m.z,key[2],.716*rise)
            a0=left.lerp(right,u);a1=left.lerp(right,u+1./n)
            g=c(t+offset+2+round(.79*dt*rise)+j%3,drop=.073)
            face(g,[(a0.x,a0.y,min(low-.223,hh-.11)),(a1.x,a1.y,min(low-.223,hh-.11)),(a1.x,a1.y,low+.023),(a0.x,a0.y,low+.023)],(k-m)*.067,R.choice(['Terracotta','Gres fumat','Rajola','Ochre']))
            stages=17 if main else 5
            for m1 in range(stages):
                f1=m1/stages;f2=(m1+1)/stages
                if f1>.738 and not main:continue
                pts=[p.lerp(k,f) for f,p in [(f1,a0),(f1,a1),(f2,a1),(f2,a0)]]
                baseheight=blend(hh,k.z,min(1.,(f1+.04)**.542))
                h=low-baseheight-.124
                if h>.08:
                    g=c(t+offset+1+round((dt+1)*(.63*f1+.37*rise))+j%3+(round(.82*sin(1.915*m1+ii*.619)) if main else 0),drop=.046)
                    face(g,[(p.x,p.y,baseheight+.04) for p in pts],(0.,0.,h+.124),R.choice(['Gres fumat','Ochre','Gres rosat','Rajola']))
                g=c(laid+1+round(f1*3.249)+j%2+round(offset*.577)+(round(.67*sin(ii*4.271+.639*j)+1.023*cos(.527*m1+1.36*j)) if main else 0),drop=.058)
                face(g,[(p.x,p.y,low-.029) for p in pts],(0.,0.,.168),R.choice([EARLY,'Mortar','Mortar','Ochre']))
        g=c(laid+5+j%2,drop=.06)
    if main:return
    g=c(laid+6,drop=.053)
    for i,p in enumerate(outline):
        q=outline[(i+1)%len(outline)]
        if main:g=c(laid+6-round(5.6*abs(i-10)/10),drop=.053)
        face(g,[(p.x,p.y,low+.111),(q.x,q.y,low+.111),(k.x,k.y,low+.111)],(0.,0.,.045),'Mortar')
def closure():
    c=Course('Counterthrust • ambulatory',ck,finish=189)
    for i in range(7):
        a=i*pi/7;b=a+pi/7;t=116+round(abs(i-3)*7.42)
        points=[aps_xy(r,d,h) for r,d,h in [(8.16,a,-3.416),(13.47,a,-4.11),(13.47,b,-4.11),(8.16,b,-3.416)]]
        radial_roof(c,points,aps_xy(10.52,(a+b)*.5,-.33),t,7,i%2)
    for i in (-1,1):
        points=[(x*i,y,h) for x,y,h in [(8.16,Y0,-3.416),(13.47,Y0,-4.11),(13.47,18.68,-4.11),(8.16,18.68,-3.416)]]
        radial_roof(c,points,(i*10.81,21.08,-.33),143,7,0)
    points=[aps_xy(8.16,a*pi/7,-3.416) for a in range(8)]
    points+=[(-8.16,18.69,-3.416),(-5.22,17.765,-3.613),(0,17.715,-3.68),(5.22,17.765,-3.618),(8.16,18.69,-3.416)]
    from cindria import cierres,finished
    cierres(cl,points)
    radial_roof(c,points,(0,23.5,.885),146,15,0,True)
    c.build()
    c=Course('Sanctuary above the keystone • steps and podia',ck)
    for r in range(12):
        dx=r*.312
        for i in range(18):
            g=c(168+r*.531+1.571*sin(i*.641+r*.123)+abs(8.5-i)*.387,drop=.037)
            g.box(((i-8.5)*.804,18.2+dx,.037+r*.119),(.794,.349,.148),CUT if i%3 else DRESSED[(i+r)%6])
    for j in range(16):
        for k in range(13):
            x=(j-7.5)*1.027;y=17.641+.688*k
            if k>8 and x*x+(y-23.5)**2>8.02**2:continue
            f=161.7+.261*abs(j-9)+.244*k+1.424*sin(j*1.234+.617*k)+.73*cos(.619*j-.38*k)
            g=c(f,drop=.081)
            height=min(1.402,.239+.117*k) if k<6 else 1.389
            g.box((x,y,(height-.619)*.5),(1.034,.689,height+.621),'Mortar')
            g=c(f+1.321,drop=.075)
            g.roughblock(x,y,height-.036,1.017,.676,.129,.011,DRESSED[(j*k+j+3*k)%7] if (j+k)%4 else EARLY,.007)
        for k in range(11):
            f=157.27+3.718*abs(7-j)/8+.357*k+1.995*sin(j*1.957+k*.317)+.631*cos(2.743*j-k)
            for i in (0,1):
                x=(j-7.5)*1.667+(i-.5)*.834
                g=c(f+.319*i,drop=.029)
                g.box((x,13.023+.556*k,-.427),(.832,.557,.944),EARLY)
                g.roughblock(x,13.023+.556*k,.051,.827,.551,.109,.009,DRESSED[(i+j+k)%7],.006)
    for side in (-1,1):
        for j in range(7):
            for k in range(10):
                g=c(154+side+.664*k+2.541*sin(j*.627+.876*k)+.465*j,drop=.066)
                g.box(((8.201+j*.773)*side,18.472+k*.702,-.383),(.771,.703,.923),EARLY)
                if k>=3:g.roughblock((8.201+j*.773)*side,18.472+k*.702,.186,.766,.692,.226,.012,DRESSED[(k*j+j+1)%7],.007)
    finished(c,cl)
    for j in range(11):
        for k in range(5):
            g=c(163+j*.721+k*.67,drop=.079)
            g.roughblock((j-5)*1.443,14.516+.651*k,.169,1.439,.638,.226,.008,R.choice(DRESSED),.001)
    c.build()
    roof_fit()
    for i in range(7):
        a=(i+.5)*pi/7
        g=Geo()
        x1=aps_xy(13.45,a-pi/14,.063);x2=aps_xy(13.45,a+pi/14,.063)
        pts=[x1]+chapel_outline(i,.063)+[x2]
        g.prism(pts,(0,0,-.714),EARLY)
        g.sector(0,Y0,a-pi/14-.003,a+pi/14+.003,7.881,13.58,-.746,.078,'Mortar',4)
        g.sector(0,Y0,a-pi/14,a+pi/14,13.3,13.56,.078,.19,CUT,6)
        g.make('Permanent cover • chapel '+str(i+1),ck,131+round(abs(i-3)*12.26))
def roof_fit():
    # A fenced walk along the finished cover. Leave the light well beyond the window line open.
    for i in range(7):
        g=Geo()
        a=pi*(i+.5)/7
        front(g,aps_xy(17.645,a,.068),a)
        for j in (-1,1):g.rod((2.4*j,0,.011),(2.4*j,.04,.979),.047,'Timber',7)
        for z in (.465,.926):g.rod((-2.7,0,z),(2.77,.04,z),.046,'Timber',7)
        for k in range(8):
            x=-2.3+.62*k
            g.roughblock(x,1.647,.19,.588,.614,.393,.011,R.choice(DRESSED),.004)
        g.make('Curb and guard rail',ck,143+round(abs(i-3)*10.15),199+abs(i-3)*2)
        if i%2:
            player(cl,g.local((1.2,.886,.035)),a+2.08,'tend',VEST,1.661,143+abs(i-3)*11,204,18,0,cap='554c3f')
    for i in range(2):
        a=173+i*5
        transit(cl,(-8.294,15.304+.882*i,.298),(8.168,15.306+.888*i,.292),a,201+i*4,[VEST,GREEN,SAPPER,'farmer-in-overalls'][i],1.69,'walk',period=8)
def ground_crew():
    rng=Random(281884)
    for x,y,z,L,H,az,dec,up in [(19.62,40.68,0,13.15,8.78,-2.41,1.547,108),(-20.61,40.66,0,12.16,8.474,-.932,1.495,128),(21.776,2.817,0,11.284,9.334,3.004,.431,189)]:
        derrick(cl,x,y,z,L,H,71,up,az,dec,False,47,lo=-3.986 if up<110 else (.897 if up>157 else -1.77),hi=4.282,tag='Grúa de fusta')
        for i in range(2):
            player(cl,(x+2.4*i-2.07,y+1.,z),.47-i*.935,'tend' if not i else 'watch',VEST,1.677+i*.083,71,up,19+i*6,0,cap='5d503e')
    shifts(cl)
    for j in range(7):
        a=pi/7*(j+.5)
        scaffold(cl,aps_xy(11.937,a,-10),a+pi/2,5.54,6.323,76+j*4,91+j*4,119+abs(j-3)*6,2.18,False,True)
        if j in [2,4,5,0]:scaffold(cl,aps_xy(17.17,a,-10),a+pi/2,4.8,6.23,72+abs(j-3)*8,79+abs(j-3)*8,102+abs(j-3)*8,2.14,False,True)
    for side in (-1,1):
        scaffold(cl,(side*6.215,14.68,-10),0,9.14,5.58,103,120,141,1.897,False,True)
    # cindria.cierres erects the centre from the crypt floor.
    for j in [-1,1]:
        g=Geo();ladder(g,3.37*j,32.527,-9.996,5.68+.16*j,-.29,.533)
        g.make('Escala de fusta',cl,91+j*5,127+4*j)
def crypt():
    for tag,col in [('Gres rosat','ae775e'),('Gres fumat','846452'),('Rajola','b07853')]:
        SURF[tag]=(col,'church_bricks_03',2.217,.517,.029,.804,.616,.005)
    R.seed(1883);trench();crypt_walls();closure();ground_crew();floorwork(cl);works(cm)


"""The polygonal apse, first built in 1890–93. Six main pinnacles and two stair towers."""
from crypt import *
from absidioles import fieldside,tracery,works
A1='04 • 1890 — 1893/01   Absis'
A2='04 • 1890 — 1893/02   Camp i jardí'
A3='04 • 1890 — 1893/03   Bastides'
A4='04 • 1890 — 1893/04   Cobertes'
def vine(g,a,b,r,body,seed=0):
    # Unfurled pairs of leaves, individually curled. Pass a vector oriented out of the masonry.
    a,b=V(a),V(b);d=b-a;e=d.normalized()
    u=e.orthogonal().normalized();v=e.cross(u).normalized()
    rings=[]
    for i,scale0 in enumerate([.24,.76,1.0,.912,.623,.018]):
        t=i*.2
        center=a+d*t+r*v*(.5-cos(pi*t)*.67)+r*.169*u*sin(t*pi+seed)
        rings.append([tuple(center+u*(x*scale0*r)+v*((y*.438-.28*abs(x))*scale0*r)) for x,y in loop(7)])
    g.strip(rings,body,smooth=True)
def crown_of_leaves(g,x,y,z,r,h,kind,main=True):
    # Alternating flowers inspired by grasses, cones and seed pods of the old fields.
    rng=Random(725+kind)
    if kind%4==1:
        turned(g,x,y,z,[(0,.337*r),(.27*h,.692*r),(.6*h,.734*r),(.892*h,.445*r),(h,.13*r)],REL,12)
        n=10 if main else 8
        for i in range(10):
            for j in range(n):
                v=(i+.33)/10.;a=(j+.33*i)*T/n;d=r*(.415+.382*sin(v*pi))
                cx,cy,cz=polar(x,y,z+h*v,d,a);rad=.227*r
                g.sphere((cx,cy,cz),(rad,rad*1.21,h*.061),CUT,5,4,.093,a)
    else:
        turned(g,x,y,z,[(0,.452*r),(.326*h,.546*r),(.721*h,.386*r),(.985*h,.096*r)],CUT,9)
        for k in range(6 if main else 4):
            t=k/(6.4 if main else 4.701)
            rad=r*(.63+.31*sin(pi*t)-.48*t)
            for j in range(6):
                a=(j+.389*k)*T/6
                p=polar(x,y,z+h*t,.39*rad,a)
                end=polar(x,y,z+min(h,h*(t+.28+rng.random()*.055)),rad,a+.032)
                if kind%4==2:
                    mid=V(end).lerp(V(p),.42)
                    g.sphere(mid,(rad*.388,rad*.412,h*.128),CUT,6,5,.067,a)
                else:vine(g,p,end,r*(.234 if kind%4==0 else .361),CUT,a)
    g.cyl(x,y,z-.17,z+.153,r*.593,CUT,8,r*.701,pi/8)
def gargoyle(g,x,y,z,k=0):
    # Stylised stone downspouts. Snails and amphibians descend the buttresses.
    m=REL
    g.roughblock(x,y,z,.419,1.043,.302,.081,CUT,.026)
    if k%3:
        g.sphere((x,y-.619,z-.307),(.247,.458,.629),m,9,6,.075)
        g.sphere((x,y-.978,z-.866),(.257,.318,.251),m,11,7,.046)
        for j in (-1,1):
            g.sphere((x+j*.202,y-1.175,z-.811),(.067,.089,.071),DARK,7,5)
            for dz in (-.56,-.174):
                path=[(x+j*.183,y-.692,z+dz),(x+j*.469,y-.762,z+dz+.14),(x+j*.464,y-.83,z+dz-.163)]
                g.pipe(path,[.117,.082,.03],m,6)
        g.pipe([(x,y-.438,z),(x+.194,y-.38,z+.467),(x-.117,y-.466,z+.713),(x+.13,y-.429,z+1.11)],[.132,.095,.057,.015],m,6)
    else:
        g.sphere((x,y-.45,z-.22),(.303,.574,.319),m,8,5,.03)
        for side in (-1,1):
            g.pipe([(x+side*.261,y-.54+.36*exp(-t*.135)*cos(t),z+.186+.37*exp(-t*.135)*sin(t)) for t in np.linspace(.1,3.89*pi,36)],.092,CUT,6)
            g.rod((x,y-.741,z-.302),(x+side*.213,y-1.21,z-.269),.041,m,6)
    g.rod((x,y-.552,z-.68),(x,y-.86,z-.856),.107,OCC,9)
def sprig_pinnacle(g,x,y,z,top,r,kind,major=False):
    # Square lower step, tapered shaft, diagonal arrises and a botanical tip.
    h=top-z;flower_h=h*(.213 if major else .196)
    n=4 if major else 6
    prof=[(0,r*1.105),(.25,r*1.26),(.51,r*1.036),(h*.413,r*.691),(h*.644,r*.456),(h-flower_h-.35,r*.282),(h-flower_h-.32,r*.459),(h-flower_h,r*.359)]
    turned(g,x,y,z,prof,EARLY,n,pi/n)
    for a in circle(n,pi/n):
        cc,ss=cos(a),sin(a)
        g.pipe([(x+cc*rad,y+ss*rad,z+v) for v,rad in prof[2:-1]],.071 if major else .043,CUT,5)
        if major:
            for i in range(4):
                dz=h*(.136+i*.151);rad=r*(1.056-.904*(dz/h))
                g.rod(polar(x,y,z+dz,rad*.979,a),polar(x,y,z+dz+.274,rad+.074,a),.103,CUT,6,.073)
    crown_of_leaves(g,x,y,top-flower_h,.512*r if major else .452*r,flower_h,kind,major)
def louvered_panel(g,x,y,z,w,h,m=EARLY,glass='Recess',n=3):
    if glass:
        g.lancet(x,y+.096,z,w,h,glass,m,.086,.19,.014)
    else:
        g.arch(x,y,z+h-.737*w,.5*w,.737*w,m,.093,.218,14)
        for s in (-1,1):g.cyl(x+s*.5*w,y,z,z+h-.711*w,.076,m,7)
    if n>0:
        for k in range(n-1):
            xx=x+w*((k+1)/n-.5)
            g.cyl(xx,y-.068,z,z+h-.462*w,.039,CUT,7)
def gothic_bay(c,center,theta,L,k,t,late=False):
    # The lower registers are open when the wall is built. Two trefoils/oculi form the upper gable.
    w=L*.785;r=w*.5;rise=w*.787;h=11.89
    tracery(c,center,theta,L,k,t)
    for j in range(19):
        z=j*.628
        g=c(t+j*.921,center,theta,drop=.058)
        if j<4:
            slurry(g,0.,0.,z+.313,L+.062,1.152,.629,None,.008,1.127)
            if j==3:g.roughblock(0,-.108,z+.674,L+.151,1.281,.156,.018,CUT,.005)
        else:
            for side in (-1,1):
                g.roughblock(side*(L+w)*.25,0,z+.314,(L-w)*.5+.046,.933,.628,.015,EARLY,.004)
            if z>h-rise:
                for side in (-1,1):
                    h0=clamp((z+.162-h+rise)/rise)
                    width=r*(1.-(1.-h0**2)**.642)
                    if width>.028:g.box((side*(r-.5*width),0,z+.313),(width,.542,.631),EARLY)
    g=c(t+7,center,theta)
    for side in (-1,1):
        for j in range(3):
            g.cyl(side*(r+.064*j),-.453-.115*j,2.48,7.264,.093-[.01,.02,-.01][j],CUT,7,smooth=True)
    g=c(t+11,center,theta)
    for i in range(3):
        x=(i-1)*w/3
        louvered_panel(g,x,-.359,2.612,w*.295,3.556,CUT,None,0)
    g.box((0,-.25,6.222),(w+.037,.611,.197),EARLY)
    g.box((0,-.301,6.375),(w+.092,.693,.112),CUT)
    g=c(t+16,center,theta)
    for i in range(3):
        x=(i-1)*w/3
        louvered_panel(g,x,-.371,6.474,w*.306,2.153,CUT,None,0)
    for side in (-1,1):
        for j in range(3):
            g.cyl(side*(r+.064*j),-.453-.115*j,7.182,h-rise,.079+j*.013,CUT,7)
    g=c(t+19,center,theta)
    for j in range(4):g.arch(0,-.353-j*.128,h-rise,r+j*.089,rise+j*.099,EARLY if j%2 else CUT,.102,.271,22,.792)
    for row in range(3):
        for i in range(3-row):
            x=(i-(2-row)*.5)*w*(.309 if row==0 else .373)
            zz=8.997+row*w*.313
            radius=w*(.139 if row==0 else .184)
            ellipse_rose(g,x,-.466,zz,radius,radius,7,'Glass',CUT,.063,False)
            ringfv(g,x,-.529,zz,radius*.862,.026,EARLY,18)
    for s in (-1,1):
        for i in range(12):
            a=(i+.256)*1.115/12.
            x=s*(r+.313)*(1.792*cos(a)-.792)
            z=h-rise+(rise+.351)*sin(a)/sin(1.115)
            g.rod((x,-.819,z),(x,-.962,z+.036),.057,CUT,5,.066)
    g=c(t+21,center,theta)
    g.box((0,0,12.481),(L+.017,.899,.664),EARLY)
    for zz,w0,d,h0 in [(12.316,.16,1.183,.19),(12.724,.271,1.439,.296),(12.971,.142,1.246,.212)]:
        g.roughblock(0,-.077,zz,L+w0,d,h0,.024,CUT,.006)
    for j in range(6):
        g=c(t+22+j,center,theta)
        for sign in (-1,1):
            g.box((sign*(L*.5-.114),0,13.243+j*.627),(.345,.867,.625),EARLY)
        g.box((0,0,13.243+j*.627),(.174,.787,.625),CUT)
    g=c(t+27,center,theta)
    for sign in (-1,1):
        xx=sign*L*.2173
        louvered_panel(g,xx,-.364,13.16,L*.286,2.983,CUT,None,0)
        ellipse_rose(g,xx,-.399,16.395,L*.126,L*.128,7,'Glass',CUT,.091,False)
        g.arch(xx,-.411,16.387,L*.173,L*.212,EARLY,.156,.539,16)
        g.arch(xx,-.577,16.358,L*.211,L*.246,CUT,.091,.367,18)
    ellipse_rose(g,0,-.422,17.593,L*.153,L*.147,9,'Glass',EARLY,.107,False)
    for j in range(3):
        g.arch(0,-.344-j*.113,16.271,L*.465+j*.075,2.879+j*.121,EARLY if j==1 else CUT,.116,.523,20)
    g=c(t+31,center,theta)
    for s in (-1,1):
        g.prism([(s*.033,-.34,19.134),(s*L*.45,-.34,16.841),(s*L*.47,-.34,20.53),(s*.026,-.34,21.74)],(0,.672,0),EARLY)
        g.pipe([(s*L*.43,-.718,17.64),(s*.373,-.831,18.204),(s*.141,-.792,19.156),(s*.171,-.862,21.379)],.067,CUT,6)
    g.roughblock(0,0,21.997,L+.191,1.36,.279,.034,EARLY,.012)
    g.box((0,.067,20.64),(L+.063,.774,2.543),EARLY)
    for side in (-1,1):
        g.cyl(side*.246,-.485,18.674,22.163,.129,CUT,8,.103)
        g.rod((side*.26,-.502,19.398),(side*.11,-.67,21.83),.07,CUT,6)
    g.roughblock(0,-.375,21.913,L+.03,.873,.327,.042,CUT,.012)
    g.roughblock(0,-.166,22.286,L+.215,1.317,.492,.042,EARLY,.014)
    g=c(t+33,center,theta)
    g.roughblock(0,-.065,23.891,L+.102,.951,2.976,.037,EARLY,.008)
    g.roughblock(0,-.016,25.416,L+.182,1.174,.366,.043,CUT,.014)
    for j in (-1,1):
        g.cyl(j*.219,-.527,22.164,25.743,.083,CUT,7)
    g.cyl(0,-.578,19.632,25.78,.178,CUT,8)
    crown_of_leaves(g,0,-.558,25.476,.306,1.248,k,False)
    if late:
        # Recess glazing deep behind the limestone filigree.
        g=c(799+int(k)%13,center,theta,drop=0.)
        g.box((0,.284,7.255),(w,.045,9.4),'Glass')
        g.box((0,.278,15.47),(w,.044,4.901),'Glass • pale')

def major_rib(c,a,k,t,high=True):
    center=aps_xy(17.221,a,0);angle=a+pi/2
    for i in range(28):
        z=i*1.337;w=1.79-remap(i,8,24,0,.366)
        g=c(t+round(i*1.683),center,angle,drop=.096)
        thickness=5.53-remap(z,11.4,29.18,0,2.978)-remap(z,30.,38.,0,1.008)
        for j in range(3):
            zz=z+.445*j+.2225
            g.roughblock(0,.184,zz,w,thickness,.444,.023,EARLY if (i+j)%3 else R.choice(DRESSED),.009)
            if z<28.4:
                for side in (-1,1):g.cyl(w*.459*side,.173-thickness*.427,zz-.221,zz+.221,.165,EARLY,9)
            if (j+i)%4==0 and z<12.38:
                g.box((0,-thickness*.5+.11,zz),(.598,.209,.407),R.choice(DRESSED))
        if i in (0,5,9,14,16,20,22,25,27):
            for dz,add in [(.956,.185),(1.116,.335),(1.247,.16)]:
                g.roughblock(0,.151,z+dz,w+add,thickness+add,.13,.019,CUT,.004)
        if i in (10,17):
            face=.101-thickness*.5
            g.cyl(0,face,z,z+4.13,.212,EARLY,10)
            for side in (-1,1):g.cyl(side*.314,face+.104,z,z+4.46,.079,CUT,7)
        if i==12:gargoyle(g,.004,.072-thickness*.5,z+.878,k)
        if i==23:
            y=.071-thickness*.5
            g.lancet(0,y,z-2.92,.829,3.196,'Recess',CUT,.12,.213,.09)
            g.sphere((0,y-.152,z-.713),.241,REL,11,6,.05)
            turned(g,0,y-.107,z-2.85,[(0,.298),(.39,.266),(1.67,.183),(1.915,.236)],REL,8)
    for row in range(4):
        g=c(t+37+2*row,center,angle,drop=.071)
        for s in (-1,1):
            z0=28.342+2.022*row
            y0=-1.338+.108*row
            # Slender engaged members that separate the rising lances.
            g.cyl(s*.497,y0,z0,z0+2.073,.095,CUT,7,.088)
            g.cyl(s*.493,y0,z0+1.96,z0+2.036,.147,EARLY,7,.169)
            g.pipe([(s*.478,y0,z0+.489),(s*.48,y0+.161,z0+1.22),(s*.55,y0+.581,z0+1.611)],.067,CUT,6)
            if row>=2:
                g.cyl(s*.563,y0+.29,z0-.884,z0+2.01,.287,EARLY,6,.171)
                g.cyl(s*.534,y0+.402,z0+1.81,z0+2.347,.233,CUT,6,.094)
    if high:
        g=c(t+47,center,angle,drop=.111)
        g.cyl(0,0,36.71,37.456,1.815,CUT,4,1.42,pi/4)
        for side in (-1,1):
            g.cyl(side*.892,-1.121,36.082,37.279,.182,CUT,9,.113)
            g.sphere((side*.892,-1.122,37.309),.213,REL,9,6,.042)
        # The pinnacle proper is built in lifts rather than stretching the finished shape.
        for j in range(7):
            z=37.2+j*1.467
            g=c(t+49+round(j*1.653),center,angle,drop=.193)
            r=1.491-j*.1499
            g.cyl(0,0,z,z+1.462,r,EARLY,4,r-.157,pi/4)
            g.cyl(0,0,z+.017,z+.147,r+.062,CUT,4,r+.02,pi/4)
            g.cyl(0,0,z+.745,z+.815,r-.056,EARLY,4,r-.09,pi/4)
            for s in (-1,1):
                if j in (1,3,4,5):
                    vine(g,(s*r*.61,-r*.644,z+.162),(s*r*.841,-r*.917,z+.585),.195,REL,j)
                    g.rod((s*r*.636,-r*.69,z+.163),(s*r*.786,-r*.801,z+.331),.064,CUT,7,.041)
            for a0 in circle(4,pi/4):
                p=polar(0,0,z,r,a0);q=polar(0,0,z+1.462,r-.155,a0)
                g.rod(p,q,.077,CUT,7,.062)
                if j%2==0:vine(g,V(p),V(p)+V((.069*cos(a0),.069*sin(a0),.384)),.095,REL,a0)
                # Deep returns and curled crockets on the inside too, where the
                # cornices read against sky prior to closure of the crossing.
                if j and j<6:
                    for side in [-1.,1.]:
                        b=a0+.117*side
                        p0=polar(.0,.0,z+.27,r-.037,b)
                        end=polar(.0,.0,z+.698+.141*sin(j+k),r+.189,b+.107*side)
                        vine(g,p0,end,.138,REL,j+a0)
                        g.sphere(end,(.071,.077,.087),CUT,7,5,.087)
                g.rod(polar(0.,0.,z+.941,r-.078,a0),polar(0.,0.,z+.975,r-.112,a0),.117,CUT,6,.109)
            if j==5 and k in [1,6]:
                g.roughblock(0,-.53,z+.136,.39,.898,.264,.041,CUT,.017)
                gargoyle(g,0,-.34,z+.069,k+1)
        g=c(t+60,center,angle,drop=.295)
        g.cyl(0,0,47.344,47.676,.588,CUT,8,.49)
        g.cyl(0,0,47.637,47.99,.447,EARLY,8,.369)
        crown_of_leaves(g,0,0,47.88,.512,2.4+(k%3)*.038,k,True)
def minor_rib(c,p,a,t,j):
    for i in range(12):
        z=i*1.845
        g=c(t+round(i*2.51),p,a+pi/2,drop=.081)
        d=2.276 if i<8 else 2.082
        for k in range(4):
            zz=z+.461*k
            g.roughblock(0,-.324,zz+.226,.891 if i<9 else .768,d,.458,.015,EARLY,.006)
            g.cyl(0,-d*.5-.341,zz,zz+.46,.165,CUT,7)
        if i in (1,5,6,8,10,11):
            g.roughblock(0,-.299,z+1.79,1.049,d+.241,.19,.024,CUT,.009)
        if i==8:
            for s in (-1,1):
                g.rod((.277*s,-1.257,z),(.241*s,-1.57,z+2.043),.079,CUT,6)
                vine(g,(s*.25,-1.51,z+1.49),(s*.367,-1.73,z+2.252),.125,REL)
        if i==10:gargoyle(g,0,-1.198,z+.6,j)
    g=c(t+32,p,a+pi/2)
    g.roughblock(0,-.24,22.994,.993,1.588,1.893,.073,EARLY,.013)
    g.cyl(0,-.54,23.655,24.42,.714,CUT,6,.579)
    g=c(t+37,p,a+pi/2,drop=.211)
    sprig_pinnacle(g,0,-.548,24.061,31.704,.741,j,False)
def chapel_roof(c,k,a,t):
    # Three pitches per polygonal bay. The early fabric ends at the ambulatory.
    p=[aps_xy(13.237,a-pi/14,26.994),*chapel_outline(k,22.065),aps_xy(13.237,a+pi/14,26.994)]
    key=aps_xy(15.783,a,26.963)
    for i in range(len(p)):
        g=c(t+i//2,drop=.069)
        u,v=p[i],p[(i+1)%len(p)]
        g.prism([u,v,key],(0,0,.212),'Mortar')
        g.rod(u,v,.173,CUT,7)
        g.rod(v,key,.134,EARLY,8)
        for l in range(7):
            dd=(l+1)/8
            g.rod(vec(u,key,dd)+V((0,0,.176)),vec(v,key,dd)+V((0,0,.176)),.037,'Terra • graphite',5)
        if i in (0,4):
            g.panel([u,v,(v[0],v[1],16.4),(u[0],u[1],16.4)],EARLY)
    g=c(t+5)
    g.sector(0,Y0,a-pi/14,a+pi/14,13.046,14.772,24.078,27.08,EARLY,6,.175)
    g.sector(0,Y0,a-pi/14,a+pi/14,12.99,14.93,26.932,27.374,CUT,6)
    for da in (-.137,0.,.137):
        x,y,_=aps_xy(14.131,a+da,27.13)
        g.cyl(x,y,27.12,28.182,.328,CUT,7,.219)
        turned(g,x,y,28.119,[(0,.214),(.39,.267),(.742,.114),(.91,.016)],REL,6)
    if k in (1,5):
        g=c(t+5,aps_xy(16.42,a,25.471),a+pi/2)
        g.box((0,0,.673),(1.422,1.992,1.433),EARLY)
        g.cyl(0,0,1.426,2.378,1.63,EARLY,4,.109,pi/4)
def stairs(c,side,t):
    x=side*18.718;y=18.892
    r=4.484;n=14
    for i in range(22):
        z=i*1.697
        for j in range(n):
            a=(j+.5)*T/n
            origin=polar(x,y,z,r,a)
            g=c(t+round(i*2.045)+(j%3)*.324,origin,a+pi/2,drop=.068)
            # Concentric newel and an octagonal turret of slit windows.
            w=2*r*tan(pi/n);dx=.474 if i%3!=2 and i>1 else 0
            for s in (-1,1):
                g.box((s*(w*.25+dx*.5),0,.848),(w/2-dx+.037,.968,1.697),EARLY)
                if dx:g.cyl(s*(dx+.025),-.481,0,1.697,.082,CUT,7)
            if dx:
                g.cyl(0,-.36,0,1.697,.084,CUT,7)
                g.box((0,.108,1.58),(1.02,.397,.214),EARLY)
                if i%3==1:g.arch(0,-.46,1.12,.471,.528,CUT,.078,.296,12)
            g.box((w*.497,-.417,.848),(.256,.624,1.697),CUT)
            if i%3==2:
                g.box((0,-.099,1.596),(w+.284,1.299,.239),CUT)
            if i%4==2:
                g.lancet(0,-.547,.169,.628,1.4,'Recess',CUT,.099,.272,.041)
        g=c(t+round(i*2.01),(x,y,z),drop=.025)
        g.cyl(0,0,0,1.697,.7,EARLY,12)
        for j in range(9):
            a=(i*9+j)*T/32
            g.sector(0,0,a,a+.21,.627,r-.276,j*.188,(j+1)*.188,EARLY,4)
    g=c(t+46,(x,y,0))
    g.cyl(0,0,37.13,38.258,4.982,CUT,14,4.796)
    g.cyl(0,0,38.258,39.271,4.795,EARLY,14,4.16)
    for i,a in enumerate(circle(7)):
        g=c(t+46.071+(i*3%7)*.584,(x,y,0),drop=.23)
        xx,yy,_=polar(0,0,38,4.488,a)
        g.cyl(xx,yy,37.316,38.636,.37,CUT,7)
        sprig_pinnacle(g,xx,yy,38.24,41.044,.464,0)
    g=c(t+51,(x,y,0))
    for j in range(4):
        g=c(t+48.39+j*.771,(x,y,0),drop=.118)
        g.cyl(0,0,39.171+j*.642,39.811+j*.642,4.261-j*.142,EARLY,14,4.118-j*.142)
    g=c(t+51.271,(x,y,0))
    g.cyl(0,0,41.324,42.741,3.966,CUT,14,3.648)
    for i,a in enumerate(circle(8)):
        at=t+50.04+((i*3+side)%8)*.782
        g=c(at,(x,y,0),drop=.186)
        px,py,_=polar(0,0,0,3.655,a)
        g.cyl(px,py,40.247,43.161,.478,CUT,7,.352)
        g=c(at+1.532,(x,y,0),drop=.371)
        sprig_pinnacle(g,px,py,42.232,46.835,.566,int(a*13))
    g=c(t+51,(x,y,0))
    g.lancet(0,-3.89,39.48,.683,1.78,'Glass',CUT)
    g=c(799+(1 if side==1 else 0),(x,y,0))
    turned(g,0,0,41.55,[(0,3.79),(.477,3.975),(.766,3.77),(4.023,2.914),(5.51,2.027),(7.415,1.664),(11.918,.584)],EARLY,14)
    for i,a in enumerate(circle(7)):
        g.rod(polar(0,0,41.831,3.719,a),polar(0,0,53.47,.613,a),.137,CUT,6)
    g=c(805+(1 if side==1 else 3),(x,y,0),drop=.122)
    crown_of_leaves(g,0,0,53.23,.961,3.375,3 if side==1 else 2,True)

def apse(dynamic=False,new=False):
    R.seed(1890)
    for name,col in [('Terra • graphite','917967'),('Terra • warm','c19069')]:mat(name,col)
    ready=0 if dynamic else (683 if not new else 705)
    c=Course('Tracery and springers',A1,ready)
    d=Course('Flanking turrets',A1,ready)
    e=Course('Buttresses • ramps • terminal shoots',A2,ready)
    f=Course('Slates and vents',A4,ready)
    for k in range(7):
        a=(k+.5)*pi/7;t=190+round(abs(k-3.279)*2.4)+k%2
        pts=chapel_outline(k,0)
        for j in range(3):
            mid,theta,width=along(pts[j],pts[j+1])
            gothic_bay(c,mid,theta,width,k*3+j,t+(j%2),new)
        for j in range(2):minor_rib(e,pts[1+j],a+(j-.5)*.694,t+1+(k+j)%3,2*k+j)
        if k>0:major_rib(e,k*pi/7,k,t+(k%2)*3)
        chapel_roof(f,k,a,t+34)
        if dynamic:
            arc=aps_xy(22.241,a,.04)
            scaffold(A3,arc,a+pi/2,9.356,22.31,t-8,t+14,t+20,2.658,False,True,True)
            if k>0:
                a2=k*pi/7
                scaffold(A3,aps_xy(15.411,a2,0),a2+pi/2,4.93,38.13,t-3,t+39,t+56,2.683,False,k%2==1)
                scaffold(A3,aps_xy(18.923,a2,23.642),a2+pi/2,3.455,21.22,t+33,t+54,t+55,2.572,False,k%2==0)
                g=Geo(aps_xy(17.221,a2,24.3),a2+pi/2)
                for yy in (-1,1):
                    g.box((0,yy*1.72,-.745),(4.156,1.48,.172),'Timber')
                    for xx in (-1,1):
                        g.beam((xx*.72,0,-3.4),(xx*1.88,yy*2.21,-.702),.144,.183,'Timber')
                # Twin struts transfer the high outboard loads back into the lower scaffold.
                for xx in (-1,1):
                    g.rod((2.21*xx,1.038,-.792),(2.21*xx,1.039,-7.91),.098,'Timber',7)
                    g.beam((2.21*xx,1.036,-7.72),(1.744*xx,-2.523,-.723),.172,.198,'Timber')
                    g.rod((2.21*xx,1.036,-6.284),(1.66*xx,-2.174,-2.037),.063,'Timber',6)
                    g.rod((2.21*xx,1.072,-6.21),(2.21*xx,2.659,-6.21),.125,'Timber',8)
                g.make('Corbels for the upper staging',A3,t+25,t+72)
        if new:
            g=f(795+k*4,drop=.17)
            for j in range(4):
                a0=a-pi/14+j*pi/28;a1=a0+pi/28
                g.sector(0,Y0,a0,a1,13.03,15.678,27.401,29.454,EARLY,2)
                for l in range(5):
                    t0=l/5;t1=(l+1)/5
                    r0=15.7-4.87*t0;r1=15.7-4.87*t1
                    z=29.251+4.997*t0
                    g.sector(0,Y0,a0,a1,r0-1.263,r0,z,z+1.078,LIT,3,r1-r0)
                g.rod(aps_xy(15.762,a0,29.56),aps_xy(10.85,a0,34.39),.122,CUT,8)
    for side in (-1,1):
        t=198 if side==1 else 201
        stairs(d,side,t)
        if dynamic:
            from escala import steps
            steps(d,t,side*18.718,18.892,side,A3)
            scaffold(A3,(side*23.908,18.263,.072),side*pi/2,10.35,39.67,t-5,t+39,t+47,2.669,False,True)
            scaffold(A3,(side*18.118,24.991,.0),pi,8.616,37.73,t-4,t+39,t+46,2.742)
        # End of the ambulatory and connection of the polygon to each stair.
        for j in range(14):
            g=c(t+2*j,(side*16.185,22.362,0))
            g.roughblock(0,0,j*1.592+.792,6.58,3.14,1.588,.045,EARLY,.007)
        g=c(t+33,(side*16.183,22.343,0))
        g.roughblock(0,0,23.737,6.282,3.451,3.219,.073,EARLY,.019)
    for cc in (c,d,e,f):cc.build()
    if dynamic:
        works(A3)
        fieldside(A3)
        # Successive timber lifts and diagonal braces at the height of each pinnacle.
        rng=Random(1892)
        for i in range(6):
            a=pi/7*(i+1);origin=aps_xy(17.275,a,0)
            offset=abs(2-i)*1.16
            for k in range(11):
                g=Geo(origin,a+pi/2)
                z=23.811+.019*i+k*2.543
                installed=max(217+round(abs(i+1-3.279)*2.4)+(i+1)%2,round(222+offset+1.531*k))
                struck=round(253.9+(i%3)*2.071+.73*(10-k))
                if i==4:struck=270
                if i==1:struck+=3
                for side in (-1,1):
                    for off in (-1,1):
                        x=side*(1.782+.024*cos(i));y=off*1.823
                        g.rod((x,y,z-.436),(x,y,z+2.851),.078,'Timber',8,.068)
                        g.cyl(x,y,z+.04,z+.245,.1,'Rope',8)
                    g.rod((1.81*side,-2.336,z),(1.797*side,2.411,z+.058),.079,'Timber',7)
                    y=1.837*side
                    g.rod((1.884,y,z),(-2.16,y,z+.063),.083,'Timber',6)
                    g.rod((-1.761,y,z+.221),(1.734,y,z+2.531),.056,'Timber',7)
                    if k%3==i%3 or k==10:
                        for j in range(4):
                            g.box((.01*j,side*(1.161+j*.269),z+.177),(4.193,.261,.088),'Formwork',.011*sin(j))
                        g.rod((-1.996,y,z+1.019),(1.892,y,z+1.064),.033,'Timber',7)
                g.make('High staging • braces',A3,installed,struck)
                if k%3==i%3 or k==10:
                    x=rng.uniform(-1.17,1.17)
                    player(A3,g.local((x,-1.514,z+.231)),a-pi*.5+rng.uniform(-.54,.54),'tend' if k%2 else 'stone',[VEST,GREEN,SAPPER][(k+i)%3],rng.uniform(1.641,1.785),installed+1,min(struck,installed+11),12+k)
            # Connecting the four lifting platforms over the polygon.
        for i in range(5):
            a=pi/7*(i+1);b=pi/7*(i+2)
            for j,z in enumerate((31.377,36.594,41.657,46.761)):
                p=aps_xy(17.48,a,z);q=aps_xy(17.48,b,z)
                origin,theta,L=along(p,q)
                g=Geo(origin,theta)
                for k in (-1,1):
                    g.rod((-L/2,k*.624,.081),(L/2,k*.624,.082),.096,'Timber',7)
                    for s in (-1,1):g.rod((s*.281*L,k*.631,-.011),(s*.281*L,k*.628,1.122),.056,'Timber',6)
                    g.rod((-.512*L,k*.637,1.082),(.511*L,k*.637,1.104),.047,'Timber',6)
                for k in range(5):
                    g.box((.03*k,(k-2)*.259,.222),(L+.139,.249,.078),'Formwork')
                g.rod((-L*.5,-.597,.05),(L*.5,-.584,-3.551),.067,'Timber',6)
                start=round(231+i*.896+j*3.281)
                end=round(252+i%2+j*.18)
                g.make('Upper walkways • pinacles',A3,start,end)
                if i%2==j%2 and j<3:
                    transit(A3,g.local((-L*.334,.047,.269)),g.local((.334*L,.042,.269)),start+1,end-1,VEST if j%2 else SAPPER,1.713,'walk',period=9)
def apse_engine():
    for i,j in enumerate([-1,1]):
        derrick(A3,j*6.441,26.67,1.84,14.01,16.14,188,219,pi*.5-.746*j,.86,False,24,3.19,12.29,'Timber hoist • apse')
        g=Geo((j*7.19,26.45,0),0)
        for k in range(5):
            g.box((0.,(k-2)*.68,1.678),(5.33,.646,.341),'Timber')
        g.make('Load spreading timbers',A3,185,220)
        scaffold(A3,(j*8.647,29.711,1.097),0,4.791,24.782,201,222,249,2.438,False,True)
        g=Geo((j*8.647,29.711,25.89),0)
        g.box((0,0,0),(4.832,4.372,.281),'Timber')
        for m in (-1,1):
            for n in (-1,1):
                g.rod((m*1.972,n*1.198,-25),(m*1.972,n*1.811,0),.157,'Timber',8)
                g.rod((m*1.979,n*1.861,-.12),(m*5.12,n*4.416,-23.64),.033,'Rope',5)
        g.make('Hoisting stages',A3,221,251)
        derrick(A3,j*8.647,29.711,25.943,10.408,15.13,221,251,pi*.5-.67*j,1.096,False,18,7.16,34.218,'Crossbeam • apse')
        for k in range(6):
            r=17.33;aa=(k+1)*pi/7
            g=Geo(aps_xy(r,aa,37.24),aa+pi/2)
            g.cyl(j*1.512,-.462,0,9.338,.108,'Timber',8)
            g.beam((j*1.512,-.462,7.495),(-.716*j,-.482,9.031),.133,.165,'Timber')
            g.rod((-.716*j,-.473,8.94),(-.716*j,-.479,2.089),.031,'Rope',6)
            g.make('Small winch on the pinnacle',A3,238+(k%4),252+k%4)
APSE_SUN=[
 (186,1,-31,19,5.833,'ffd190',1.19,.312),
 (200,1,-51,29,6.479,'ffe6bb',1.027,.361),
 (211,1,-22,19,5.731,'ffe9c3',1.49,.373),
 (223,1,-17,15,4.998,'ffdeb3',1.41,.326),
 (235,1,-27,23,5.312,'ffebd5',1.38,.361),
 (241,1,-66,51,4.02,'fff2d7',3.12,.47),
 (245,1,-132,57,3.047,'fff1d2',4.72,.513),
 (252,2,-218,31,6.235,'ffebcf',1.04,.384),
 (260,2,-234.9,22.762,6.394,'ffdbac',.92,.295),
 (269,0,-249,14.319,5.766,'ffce8c',1.036,.252)]
def apse_view():
    def arc(t):
        k=.33*t+.67*ease(.071+t*.894)
        a=blend(.213,1.266,k)
        r=blend(51.49,106.635,k)+8.624*sin(k*pi)
        z=6.815+8.761*k
        lift=exp(-((t-.637)/.169)**2)
        h=6.848+18.819*k+3.376*sin(k*pi)+2.744*lift
        # The bell-shaped apse becomes a landmark in the agricultural outskirts.
        # Pivot on the crossing, then rise high enough to show the construction on the east front.
        a-=.284*ease((t-.436)/.583)
        j=ease((t-.521)/.611)
        r+=52.341*j
        z+=63.987*j
        x=8.618*(1.-k)+10.776*j
        y=32.583+4.16*k-12.475*j
        h-=9.364*j
        focal=32.86-3.424*k-3.141*sin(pi*k)-1.437*sin(pi*k)**2-1.321*j-2.213*lift
        return ((r*cos(a),Y0+r*sin(a),z),(x,y,h),focal)
    camera('03   Les set capelles   •   1890 — 1893',186,269,arc,stop=5.43)


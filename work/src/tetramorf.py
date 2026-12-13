"""The four evangelists. The white reinforced-concrete wings, Gospel books,
open icosahedral collars, Thassos figures, lightning conductors and access decks.
Dimensions calibrated against exhibited plaster profiles and Foundation accounts.
Orientation uses the church plan (+x Nativity, +y apse).
"""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from cimboris import *
from itertools import combinations
from muntatge import batch
from performance import play
HEADS=CT+'/14   Tetramorf'
TILES=CT+'/15   Vèrtexs i llibres'
WINGS=CT+'/16   Ales'
DECK=CT+'/17   Estintolament'
# Axis is the normal of the selected diagonal bay. Sculpted figure looks down -Y.
def azimuth(k):
    x,y=XY[k]
    return atan2(y,x)+pi/2
@lru_cache(None)
def recesses(m,d,amount):
    # Cavity effect in the light concrete, strongest in tooling and joints.
    n=m.node_tree
    if n.nodes.get('Tall de les ales'):return m
    bs=n.nodes.get('Principled BSDF')
    occ=nd(n,'ShaderNodeAmbientOcclusion',474,918)
    occ.name='Tall de les ales';occ.inputs['Distance'].default_value=d;occ.samples=5
    occ.only_local=True
    base=bs.inputs['Base Color'].links[0].from_socket
    col=mix(n,base,occ.outputs['Color'],'MULTIPLY',amount,689,735)
    edge(n,col,bs.inputs['Base Color'])
    return m
@lru_cache(None)
def tassos():
    m=pbr('Marbre de Tassos','e8e7e4','grey_plaster_02',1.371,.298,.0054,.462,.23,.0011)
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Subsurface Weight'].default_value=.037
    bs.inputs['Subsurface Scale'].default_value=.007
    bs.inputs['Subsurface Radius'].default_value=(.701,.632,.544)
    bs.inputs['Coat Weight'].default_value=.038
    return recesses(m,.417,.549)
def head(g,k):
    q=np.load(BASE/'geometry'/'models'/'marbre'/('LeonG.npz' if k=='K' else k+'.npz'))
    p=q['p'];f=q['f']
    # On its solid seat, the projecting muzzle and the head clear the open book.
    lift={'A':.791,'K':.873,'L':.686,'J':.749}[k]
    p[:,2]+=lift*np.clip(p[:,2]/2.228,.0,1.)
    p[:,1]-=(.138 if k!='A' else .341)*np.clip(p[:,2]/2.79,.0,1.)
    if k=='K':
        # Tool ridges move the outer mane in the plane of the veining.
        x,y,z=p.T.copy()
        w=.0056*np.minimum(1.,np.maximum(.17,(np.abs(x)-.76)*3.68))
        w*=1.318
        w*=np.minimum(1.,.218+.012*np.abs(x)+.957*np.maximum(.0,1.78+y))
        # Diagonal chisel cuts on the rough planes.
        p[:,0]+=w*np.cos(56.47*x-51.431*z+21.113*y+1.689*np.sin(y*11.36-x*4.361))
        p[:,2]+=w*.78*np.sin(57.414*z+47.116*x+13.117*y+np.sin(11.91*y))
        p[:,0]+=.024*np.sin(.781*z+1.81*y) + .019*np.cos(2.267*z-.714*x)
        p[:,2]+=.056*x
        p[:,1]+=w*(np.sin(55.311*x+9.*y)*np.cos(33.835*z+7.117*x)+.541*np.cos(69.675*z-9.21*y))
    g.add(p.tolist(),f.tolist(),tassos(),True)
def studies(parts=False):
    sky=[(1,1,-14.8,40.39,6.427,'ffe1bf',.923,.286)]
    for i,k in enumerate('AKLJ'):
        x=i*24.
        g=Geo((x,0,0))
        head(g,k)
        g.make(PARTS[k],HEADS)
        if parts:
            study_parts(x,k)
    for i,k in enumerate('AKLJ'):
        x=i*24.
        for j in range(2):
            d=16.317 if not parts else 39.25
            a=-.071 if not j else 1.086
            p=(x+d*sin(a),-d*cos(a),4.51 if not parts else -10.12)
            q=(x,-.013,3.847 if not parts else .72)
            camera('Detall '+PARTS[k]+str(j),1+i*2+j,1+i*2+j,lambda t:(p,q,78.239 if not parts else 52.61),stop=8)
    sunlight(sky);atmosphere()
    sc.frame_start=1;sc.frame_end=8;sc.render.use_motion_blur=False
    sc.view_settings.exposure=-.14
    finish(option('take','MedinaA'),'1,3,5,7',1)

@lru_cache(None)
def colours():
    gold=tuple(mat('Boles d’or • '+s,s,.218,.712) for s in ('c59136','c9a65c','e2ac45','ab7538','eaba4d'))
    red=tuple(mat('Tessel·la • '+s,s,.268,.173) for s in ('76272a','853d31','952929','522231','7a3531','ab392c'))
    t=tuple(mat('Groc • '+s,s,.317,.234) for s in ('c88736','cf8733','c88937','d99240','c4752e','ca7940','d5944f'))
    ed=mat('Icosaedre • junt','a29988',.33,.49)
    gra=mat('Marbre • tall','d5d1ca',.45,.081)
    white=pbr('Ala • formigó armat','eae9e3','grey_plaster_02',1.394,.274,.004,.562,.213,.001)
    recesses(white,.302,.376)
    return gold,red,t,ed,gra,white
def tri_mosaic(g,p,q,r,base,pal,rng,step=.099,th=.012):
    # Offset outer and inner points around a triangular course.
    n=(q-p).cross(r-p).normalized()
    g.panel([p,q,r],base)
    k=max(1,round((q-p).length/step))
    mesh={}
    def at(i,j):
        if (i,j) in mesh:return mesh[i,j]
        du=0 if i*j==0 or i+j==k else rng.uniform(-.251,.251)
        dv=0 if i*j==0 or i+j==k else rng.uniform(-.239,.239)
        a=p+(q-p)*((i+du)/k)+(r-p)*((j+dv)/k)
        mesh[i,j]=a
        return a
    def add(a,b,c):
        q0=(a+b+c)/3.
        g.panel([s.lerp(q0,.052)+n*th*rng.uniform(.79,1.133) for s in [a,b,c]],rng.choice(pal))
    for i in range(k):
        for j in range(k-i):
            A=at(i+1,j);B=at(i,j+1);add(at(i,j),A,B)
            if i+j<k-1:add(B,A,at(i+1,j+1))
def icosa(g):
    # 2.706 m edge. Opposite lower triangles have a through opening.
    # A sweep around the two annuli seats each face against a bronze liner.
    gold,red,yellow,edgecol,grey,white=colours()
    rng=Random(7154)
    k=1.3536
    phi=(1.+sqrt(5.))/2
    P=[V(v)*k for s in [-1,1] for p in [-phi,phi] for v in [(s,p,0.),(p,0.,s),(0.,s,p)]]
    def near(p,q):return (p-q).length<2*k+.001
    for a,b in combinations(P,2):
        if near(a,b):g.rod(a,b,.059,edgecol,8)
    for a,b,c in combinations(P,3):
        if not (near(a,b) and near(a,c) and near(b,c)):continue
        m=(a+b+c)/3.;n=m.normalized()
        if (b-a).cross(c-a).dot(n)<0:b,c=c,b
        if abs(m.x)<.001 and m.z<0 and abs(m.y)>1.4:
            # Preserve a true aperture and an open view beyond the far wall.
            prev=None
            pts=[]
            for u,v in [(a,b),(b,c),(c,a)]:
                for j in range(18):
                    p=u.lerp(v,j/18.)
                    dv=p-m
                    d=V((dv.x,0,dv.z));q=m+dv*(.536/d.length)
                    pts.append((p,q))
            for j,(p,q) in enumerate(pts):
                u,v=pts[j-1]
                g.panel([u,p,q,v],rng.choice(yellow))
                g.rod(q,v,.024,edgecol,7)
                g.panel([v,q,(q.x,.0,q.z),(v.x,.0,v.z)],'Cable')
            continue
        tri_mosaic(g,a,b,c,edgecol,yellow,rng,.133)
        X=(a-m).normalized();Y=n.cross(X)
        for i in range(5):
            r0=i*.097;r1=r0+.096
            steps=5+5*i
            for j in range(steps):
                p0=T*j/steps;p1=T*(j+.991)/steps
                def pt(t,r):
                    return m+n*(.214-.732*r*r+.009*rng.random())+r*(X*cos(t)+Y*sin(t))
                g.panel([pt(p0,r0),pt(p0,r1),pt(p1,r1),pt(p1,r0)],rng.choice(gold))
        g.rod(m,m+n*.061,.496,gold[0],24,.476)
    for p in P:g.sphere(p,(.066,.066,.066),edgecol,8,6)
def polyline(g,func,path,wide,tiles,rng,depth=.011):
    # Broken red enamel tesserae on the exposed part of the books.
    for p,q in zip(path,path[1:]):
        a=V((p[0],p[1],0));b=V((q[0],q[1],0))
        n=(b-a).normalized();d=V((-n.y,n.x,0))*wide
        count=max(1,round((b-a).length/wide))
        for k in range(count):
            e=a.lerp(b,(k-.084)/count);f=a.lerp(b,(k+1.084)/count)
            for side in (-1,1):
                r=d*side
                v=[e,f,f+r,e+r]
                g.panel([func(z.x,z.y,depth+rng.uniform(.0,.0034)) for z in v],rng.choice(tiles))
    for x,y in path:
        v=[func(x+wide*u,y+wide*w,depth+.0021) for u,w in loop(11)]
        g.panel(v,rng.choice(tiles))
def scripture(letter):
    # Rounded late uncials of the Gospel abbreviations. Arc centres in a unit box.
    if letter=='M':
        return [[(.11,.05),(.111,.855),(.174,.944),(.321,.968),(.441,.929),(.498,.856),(.516,.036)],
          [(.498,.826),(.546,.932),(.658,.977),(.797,.95),(.873,.867),(.879,.021)]]
    if letter=='C':
        return [[(.892,.871),(.706,.941),(.524,.94),(.338,.869),(.179,.702),(.127,.544),( .129,.363),(.223,.221),(.411,.095),(.599,.049),(.764,.061),(.899,.135)]]
    if letter=='T':return [[(.083,.891),(.189,.947),(.886,.948)],[(.498,.922),(.511,.044)]]
    if letter=='L':return [[(.184,.939),(.163,.132),(.254,.065),(.842,.11)]]
    if letter=='J':return [[(.262,.961),(.732,.923),(.738,.277),(.629,.118),(.443,.062),(.261,.091),(.124,.246)]]
    if letter=='N':return [[(.149,.056),(.147,.946),(.83,.098),(.843,.969)]]
    if letter=='A':return [[(.079,.041),(.487,.969),(.903,.04)],[(.228,.388),(.766,.386)]]
    if letter=='E':return [[(.812,.94),(.131,.94),(.131,.06),(.847,.06)],[(.145,.541),(.739,.541)]]
    if letter=='U':return [[(.123,.954),(.127,.317),(.186,.179),(.31,.083),(.47,.047),(.692,.079),(.831,.209),(.869,.347),(.869,.963)]]
    return [[(.5,.947),(.5,.046)]]
def book(g,k):
    gold,red,y,ed,gr,white=colours()
    letter={'A':'MT','K':'MC','L':'LC','J':'JN'}[k]
    rng=Random(322)
    for idx,s in enumerate([-1.,1.]):
        def page(u,v,d=0):
            w=1.574+.673*v
            h=(2.664-.541*u)*v-.317*u-.019
            return V((s*(u*w+.028),-2.046+.952*u-.081*v-.097*sin(u*pi)-d,h))
        for j in range(5):
            for l in range(10):
                a=l/10.;b=(l+1.)/10.
                depth=-.078*j
                q=[page(k,r,dd) for dd in (depth,depth-.071) for k,r in ((a,.0),(b,.0),(b,1.),(a,1.))]
                g.add(q,faces_box,tassos() if j in (0,4) else gr)
            if j>0:g.rod(page(1.,.041,depth),page(1.,.933,depth),.023,ed,6)
        for j in range(7):
            p=page(j/7.,.99,.014)
            g.rod(p,page((j+1.)/7.,.99,.014),.033,white,6)
        def glyph(x,y,z):
            return page((x if s>0 else 1.-x)*.707+.146,.199+y*.601,z+.019)
        if k=='K':
            from cingos import mosaic
            mosaic(g,glyph,letter[idx])
        else:
            for curve in scripture(letter[idx]):polyline(g,glyph,curve,.087,red,rng,.024)
        # two folded V braces run back into the white concrete seat
        for u in [.112,.861]:
            g.beam(page(u,.037,-.29),(.787*s,-.233,.181),.376,.29,gr)
    g.rod((0.,-2.,-.057),(0.,-2.201,2.609),.049,gr,9)
def wing(g,sign):
    # Elliptical-hyperboloid envelope. The stepped trailing edge belongs to
    # successive courses, and each diamond spans two triangular facets on a ruled surface.
    white=colours()[-1];c=colours()[-2]
    # Normalised placement measured on the front model. From foot to lightning rod.
    rings=[(.0,.892,2.091),(.093,1.237,2.614),(.197,1.268,2.912),(.305,1.331,3.171),
        (.412,1.721,3.382),(.54,2.072,3.512),(.663,2.261,3.461),(.783,2.39,3.257),(.888,2.493,2.816),(1.,2.576,2.596)]
    def pt(i,u,s,back=0,accent=0.):
        y,l,r=rings[i];Y,L,R=rings[i+1];h=blend(y,Y,s)
        out=blend(r,R,s)+(.153 if 0<i<8 else .0)*s
        inner=blend(l,L,s)
        x=blend(inner,out,u)*1.073
        z=(9.-.074)*h+(.974*(1.-s) if not i else .0)*(1.-u)
        # diagonal rise on the lowest part where it meets the book
        v=.318+.94*h*h-.603*sin(h*pi)-.448*u*(1.-h)+1.853*(u-.51)*(.76-h)
        d=(.503*(1.-h)+.078+.116*sin(u*pi)*sin(h*pi))
        return V((sign*x,v+(back-.5)*d-accent,z))
    n=5
    for i in range(len(rings)-1):
        for j in range(n):
            a=j/n;b=(j+1)/n
            p,q,r,s=pt(i,a,0.),pt(i,b,0.),pt(i,b,1.),pt(i,a,1.)
            m=pt(i,(a+b)/2,.546-.096*(j%2),0,.057-.029*i/8.)
            for A,B in [(p,q),(q,r),(r,s),(s,p)]:g.panel([A,B,m],white, smooth=(j==0))
            g.panel([pt(i,a,.0,1),pt(i,b,.0,1),pt(i,b,1.,1),pt(i,a,1.,1)],white)
            for top in [0,1]:
                g.panel([pt(i,a,top),pt(i,b,top),pt(i,b,top,1),pt(i,a,top,1)],white)
        for side in [0.,1.]:
            g.panel([pt(i,side,0.),pt(i,side,1.),pt(i,side,1.,1),pt(i,side,0.,1)],white)
        g.rod(pt(i,.0,.0,.5),pt(i,.0,1.,.5),.116*(1.-i/11),white,7)
        if i>0:
            # Each feather projects just above its neighbour as on the real cast.
            for back in [0,1]:
                tri=[pt(i,1.,.0,back),pt(i,1.,1.,back),pt(i,1.,.821,back)+V((sign*.194,.033,.32))]
                g.prism(tri,V((0.,.113-.226*back,.0)),white)
    lightrod(g,sign,[pt(i,.0,.0,.0,.016) for i in range(9)]+[pt(8,.0,1.,.0,.016)])
    q=pt(8,.19,1.,.5)
    g.rod(q+V((0.,0.,-.621)),q+V((0.,0.,.269)),.0151,'Steel',7,.006)
    g.prism([(sign*.176,-.061,-.323),(sign*.916,-.279,3.269),(sign*1.851,-.347,3.091),(sign*2.177,-.388,.017)],(.0,.634,.0),white)
    g.beam((1.413*sign,.042,.108),(2.184*sign,-.119,3.727),.433,.592,white)
    g.beam((sign*.671,-.123,.343),(sign*1.322,-.316,2.867),.347,.421,c)
def study_parts(x,k):
    g=Geo((x,.0,.0))
    for s in (-1,1):wing(g,s)
    g.cyl(.0,.0,-1.01,.321,1.326,colours()[-1],9,1.261)
    book(g,k)
    g.make('Llibre i ales • '+k,WINGS)
    g=Geo((x,.0,-2.781));icosa(g);g.make('Icosaedre • '+k,TILES)

BASE_EV=126.
# Premount opening, first and second wing, Gospel, figure, then departure.
CAL={'L':(1121,1123,1125,1126,1127,1133),'K':(1128,1129,1131,1132,1141,1148),
    'A':(1145,1145,1145,1145,1145,1159),'J':(1145,1145,1145,1145,1154,1162)}
DROP=11.274
def lio():
    # Hook path for the last Thassos piece above the west transept. All
    # coordinates are in church axes after transformation from the lifting frame.
    x,y=XY['K'];a=azimuth('K')
    out=[]
    for f,u,d,h,b in [
        (1131,-7.114,-8.317,9.114,.241),(1133,-1.416,-2.291,6.842,.098),
        (1134,-.937,-1.473,5.992,.081),(1135,-.511,-.762,5.079,.056),
        (1136,-.279,-.332,4.067,.037),(1137,-.124,-.164,2.839,.021),
        (1138,-.048,-.067,1.753,.011),(1139,-.007,-.019,.854,.005),
        (1140,.0,-.002,.219,.001),(1141,.0,.0,.0,.0),(1142,.0,.0,-.207,.0),
        (1143,-.018,.031,-.336,-.006),(1144,-.036,.052,-.157,-.014)]:
        p=points2(x,y,a,(u,d,BASE_EV+DROP+h))
        out.append((f,*p,a+b))
    return out
def ashlars(g,k):
    """Chevron facets around the uppermost taper, script down the diagonal."""
    gold,red,y,ed,gr,white=colours()
    rng=Random(828)
    green=tuple(mat('Signes • '+s,s,.241,.298) for s in ['6a9385','c9d5b8','bad4cb','506d68','96bc93'])
    mosaic=tuple(mat('Aleluia • '+s,s,.267,.267) for s in ['d9d8c8','ede8da','d2d2b9','faf5e9'])
    edgecol=arris(k)[1]
    # Front and rear mosaic peaks over the transition from stone to gold.
    for a in circle(4,0.):
        def q(u,z,d=.0):
            R=prop(z,[(112.304,2.692),(116.94,2.285),(120.,1.953),(121.023,1.814),(122.923,1.489)])
            return V(points2(0.,0.,a,(u,-R-d,z-BASE_EV)))
        for s in [-1.,1.]:
            A=q(.0,121.485,.139);B=q(s*1.021,122.847,.03);C=q(s*.36,119.881,.116)
            tri_mosaic(g,A,B,C,ed,mosaic,rng,.12,.013)
            g.prism([A,B,C],V((-sin(a),cos(a),0))*.311,ed)
            for P,Q in [(A,B),(B,C),(C,A)]:g.rod(P,Q,.028,gr,7)
            for i in range(8):
                z=112.896+i*.817;d=.956-i*.061
                l=V(q(s*.369,z,.11));r=V(q(s*d,z-.477,.224))
                t=V(q(s*d,z+.417,.221))
                g.prism([l,r,t],V((-sin(a),cos(a),0))*.56,white)
                for j in range(5):
                    t0=l.lerp(r,(j+.281)/5);t1=l.lerp(t,(j+.281)/5)
                    g.rod(t0,t1,.043,rng.choice(green),6)
        g.beam(q(.0,112.164),q(.0,120.391),.699,.297,edgecol)
        for j,c in enumerate('ALLELUIA'):
            z=119.01-j*.731
            def letter(u,v,w):
                return q((.5-u)*.473,z+v*.592,.197+w)
            for curve in scripture(c):polyline(g,letter,curve,.103,mosaic,rng)
def workstage(k,first,last):
    start=CAL[k][0]-4;end=CAL[k][-1]
    if first>=end or last<start:return
    x,y=XY[k];a=azimuth(k)
    zinc,red,green,rail,tarp,white=batch()
    mesh=mat('Ales • Suro','b9aa97',.61,.09)
    rng=Random(22)
    # Cantilever on two triangular supports on each section. Guard rails are
    # removed from the highest working level down as the last clamp is released.
    for j,z in enumerate([118.163,120.496,122.741,124.981,127.084]):
        frame=start+j-1
        finish=end-j//2
        outer=4.529 if j<3 else 4.28 if j==3 else 4.534
        for i,b in enumerate(circle(12,pi/12)):
            if j==4 and i in (0,5,6,7,8,9,10,11):continue
            g=Geo((x,y,z),a)
            c=b+T/12
            clip=.006
            col=red if (i+2*j)%7==0 else zinc
            R=2.388 if j<4 else 2.653
            g.sector(.0,.0,b+clip,c-clip,R,outer,-.11,-.026,tarp,2)
            g.sector(.0,.0,b,c,outer-.059,outer+.03,-.127,.197,col,2)
            for r in (R+.042,outer-.059):
                def p(t,h,d=.0):return polar(.0,.0,h,r+d,t)
                g.rod(p(b,-2.396 if j else -1.29),p(b,1.208),.039,zinc,7)
                g.rod(p(b,-.117),p(c,-.117),.076,zinc,7)
                if r>3.:
                    for h in [.511,1.083]:g.rod(p(b,h),p(c,h),.021,rail,7)
                    if j and i%2==1:
                        g.rod(p(b,-2.14),p(c,-.084),.023,rail,7)
                        g.rod(p(c,-2.14),p(b,-.084),.023,rail,7)
                    # Screen of vertical wire backed by a top rail.
                    for d in range(1,8):
                        t=blend(b,c,d/8.)
                        g.rod(p(t,.197,-.131),p(t,1.069,-.131),.007,mesh,5)
                if not j:
                    g.rod(p(b,-.184),p(b,-2.359,1.933-r),.081,red,7)
            g.rod(polar(0.,0.,-.148,R,b),polar(0.,0.,-.148,outer,b),.061,zinc,6)
            if j<=3:gauze(g,b,c,z,j,outer)
            if i%3==0 and j in [2,3]:
                g.box(polar(0.,0.,.207,outer-.631,b+.143),(.712,.412,.419),red if i==3 else green,b+pi/2)
            # A drum is struck in four staggered sections. Clear access
            # below the last figure before taking down the lower decks.
            bay=(i+3+int(k=='A')*5)%12
            leave=end-j-(bay//4)
            if k=='J':leave=max(1157,leave)
            if k=='K':leave=max(1145,leave)
            if k=='L':leave=max(1128,leave)
            g.make(PARTS[k]+' • cistella %d.%d'%(j+1,i+1),DECK,frame,leave)
    for h,t,min0,role,off in [(124.981,-1.017,0,'wlook',.91),(124.981,-2.136,1,'vsignal',2.1),
        (127.084,1.384,2,'wduck',-1.154),(124.981,.171,0,'vsight',.338)]:
        # Stagger the actions on either side of the load.
        p0=polar(x,y,h-.027,3.491,a+t)
        # Bind each rigger to the individual bay under his boots. The
        # remaining crew reach the ladder before the coaming is lifted.
        bayidx=int(((t-pi/12)%T)/(T/12))
        bay=(bayidx+3+int(k=='A')*5)%12
        j=4 if h>126. else 3
        leave=end-j-bay//4
        if k=='J':leave=max(1157,leave)
        if k=='K':leave=max(1145,leave)
        if k=='L':leave=max(1128,leave)
        arrive=max(start+j,start+3+min0)
        if k=='K' and first==1133:
            from muntadors import crew
            sig=role=='vsignal'
            act={'wlook':'lift','vsignal':'signal','wduck':'duck','vsight':'look'}[role]
            slot={'wlook':13,'vsignal':16,'wduck':5,'vsight':19}[role]
            crew(V(p0),a+t-pi/2+off*.136,act,1.69+.13*sin(t),1133,1145,slot+59)
        elif leave>arrive:play(DECK,p0,a+t-pi/2+off*.136,role,1.69+.13*sin(t),arrive,leave,start+1.74*off,19.41+1.819*off)
def aux_lug(tag,k,at):
    if tag=='Ala':
        d=1. if at==CAL[k][2] else -1.
        return V((d*2.668,.15,12.006))
    if tag=='Evangeli':return V((.0,-1.702,9.927))
    if tag=='Icosaedre':return V((.0,.0,6.437))
    return V((.0,.0,9.571))
STEPS=(-2.284,-2.,-1.772,-1.234,-1.,-.764,-.223,.0)
def span(at):
    return 2 if at in [1123,1125,1131,1149,1151,1158] else 1
def tween(at,t,h):
    length=span(at)
    a=t-at
    off=prop(a,[(-2.284,.318),(-2.,.179),(-1.772,.083),(-1.234,.02),(-1.,.006),(-.764,.0),(.0,.0)])
    y=prop(a,[(-2.284,1.798),(-2.,1.384),(-1.772,1.091),(-1.234,.529),(-1.,.291),(-.764,.149),(-.223,.011),(.0,.0)])
    return V((off*(1. if at%2 else -1.),off*.731,h*y*(1.771 if length==2 else 2.781)))
def petites():
    # At compressed intervals there is room for only one hook per exposure.
    # Fix the meeting point in world space, including the uplift before contact.
    rows=[]
    for k in 'LKAJ':
        if k in 'AJ':continue
        x,y=XY[k];a=azimuth(k)
        for t,kind,h in zip(CAL[k][:5],['Icosaedre','Ala','Ala','Evangeli','Figura'],[.713,1.531,1.531,.776,1.297]):
            if (k,kind)==('K','Figura'):continue
            mid=aux_lug(kind,k,t)
            for tick in range(-span(t),0):
                for dt in (-.127,.0,.131):
                    v=Quaternion((0.,0.,1.),a)@mid
                    v+=V((x,y,BASE_EV+.767))+tween(t,t+tick+dt,h)
                    rows.append((t+tick+dt,*v,a))
    return sorted(rows)
def staged(g,tag,k,cat,at,first,rise=.521):
    x,y=XY[k];a=azimuth(k)
    # This cut skips July to 27 September, including Matthew's figure.
    if k in 'AJ':
        o=g.make(PARTS[k]+' • '+tag,cat,None if first>=1145 else 1145)
        o.location=(x,y,BASE_EV);o.rotation_euler.z=a
        return o
    life=span(at) if tag!='Al·leluia' else 1
    o=g.make(PARTS[k]+' • '+tag,cat,None if at<=first else at-life)
    o.location=(x,y,BASE_EV)
    o.rotation_euler.z=a
    if first<at:
        offset=V((x,y,BASE_EV))
        anim(o,'location',[(at+dt,offset+tween(at,at+dt,rise)) for dt in STEPS if dt>=-life-.3])
        if tag!='Al·leluia':
            # Pickup lugs follow the interfaces of each load instead of running
            # through the marble. Loose hook and fall momentarily visible.
            g=Geo()
            if tag=='Ala':
                sign0=1 if at==CAL[k][2] else -1
                exits=[(sign0*2.59,.897,8.296),(sign0*3.437,.147,5.357),(sign0*1.311,-.251,3.246)]
                mid=(sign0*2.668,.15,12.006)
            elif tag=='Evangeli':
                exits=[(s*1.49,-1.268,1.792) for s in [-1,1]]
                mid=(.0,-1.702,9.927)
            elif tag=='Icosaedre':
                exits=[polar(.0,.0,-1.191,1.187,r) for r in circle(3)]
                mid=(.0,.0,6.437)
            else:
                exits=[(s*.823,.041,3.414) for s in [-1.,1.]]
                mid=(.0,.0,9.571)
            line=mat('Ganxo • cinta de niló','c97034',.473)
            for p0 in exits:
                v=V(p0).lerp(V(mid),.561)
                g.rod(p0,v,.029,'Cable',7)
                g.beam(v,mid,.076,.032,line)
                g.sphere(v,(.052,.051,.068),'Steel',7,5)
            p1=aux_lug(tag,k,at)
            g.rod(p1,p1+V((.0,.0,.171)),.067,'Steel',8)
            g.sphere(p1+V((.0,.0,.049)),(.114,.081,.117),line,9,6)
            g.make('Útil de col·locació • '+tag,DECK,at-life,at,parent=o)
    return o
def lion(g,hook,first,last):
    # Sling, protective belt, hooks and softeners on the crown.
    x,y=XY['K'];a=azimuth('K')
    o=g.make('Marc • Lleó',HEADS,None if first>1141 else 1142)
    o.location=(x,y,BASE_EV);o.rotation_euler.z=a
    if first>1141:return
    from calci import planes
    planes(o,'LeonG')
    fly=o.copy();fly.animation_data_clear()
    group(DECK).objects.link(fly)
    fly.name='Marc • Maniobra del lleó';fly.parent=hook;fly.location=(0.,0.,-DROP);fly.rotation_euler.z=0.
    show(fly,1133,1142)
    from cingos import pulleys
    pulleys(hook)
def symbols(first,last,hook=None):
    for k in 'LKAJ':
        at,l,r,b,h,end=CAL[k]
        if at>last:continue
        g=Geo((0,0,-2.781));icosa(g)
        g.cyl(0,0,2.013,3.041,1.266,colours()[-1],8,1.295)
        staged(g,'Icosaedre',k,TILES,at,first,.713)
        g=Geo();ashlars(g,k)
        staged(g,'Al·leluia',k,TILES,at+1,first,.181)
        for s in [-1,1]:
            g=Geo();wing(g,s)
            staged(g,'Ala',k,WINGS,l if s<0 else r,first,1.531)
        g=Geo();book(g,k)
        staged(g,'Evangeli',k,TILES,b,first,.776)
        g=Geo();head(g,k)
        if k=='K':lion(g,hook,first,last)
        elif k=='J':
            from aliga import wingload
            wingload(g,hook,first,last)
        else:staged(g,'Figura',k,HEADS,h,first,1.297)
        workstage(k,first,last)
@lru_cache(None)
def protective():
    m=mat('Lona • xarxa de contenció','cdc5b5',.791,.018)
    nt=m.node_tree
    tex=nd(nt,'ShaderNodeTexCoord',-841,89)
    n=noise(nt,tex.outputs['Object'],3.41,-598,-177,4,.748)
    a=ramp(nt,n,[(.213,(.096,.096,.096)),(.543,(.198,.198,.198)),(.801,(.342,.342,.342))],-392,-117)
    bs=nt.nodes.get('Principled BSDF')
    edge(nt,a,bs.inputs['Alpha'])
    return m
def gauze(g,b,c,z,j,outer):
    # Sunlit scrim pulled round the scaffold, anchored at the top and base.
    # Limit alpha crossings by using a single slightly billowing surface.
    cloth=protective()
    rng=Random(int((b+1)*13572)+j)
    low=-1.236 if j==0 else -1.088
    high=1.236
    prev=None
    for i in range(7):
        v=i/6.
        line=[]
        for t in range(8):
            u=t/7.
            a=blend(b,c,u)
            r=outer+.009+(.136+.032*sin(a*27.-z))*sin(u*pi)*sin(v*pi+.183)
            r+=rng.uniform(-.037,.037)
            if j==1:r+=max(0.,1.-v)*.872
            if j==0:r+=.861*v
            line.append(V(polar(.0,.0,blend(low,high,v)-.137*sin(u*pi),r,a)))
        if i in (0,6):g.pipe(line,.014,'e5ddce',5)
        if prev:
            for t in range(7):
                g.panel([prev[t],prev[t+1],line[t+1],line[t]],cloth,smooth=True)
            g.rod(prev[0],line[0],.017,'dad2bf',6)
        prev=line
def lightrod(g,sign,curve):
    steel=mat('Parallamps • bronze','9e8269',.321,.644)
    for a,b in zip(curve,curve[1:]):
        g.rod(a,b,.0167,steel,7)
        for j in [.13,.591]:
            p=V(a).lerp(V(b),j)
            g.rod(p,p+V((.061*sign,.042,.0)),.027,'Steel',7)
            g.rod(p-V((0,0,.025)),p+V((0,0,.02)),.029,steel,8)
    p=curve[-1]
    g.rod(p,p+V((.0,.0,.427)),.0192,'Steel',8,.0076)


"""Jesucrist • upper spire and diamond seat, 142.50 to 155.50 m.
Relief and lettering from the December 2024 and 2025 panel photos and the
two April 2026 photographs by Rémih. Positions of unobserved panels,
hidden fastenings and construction days are interpreted."""
from creu import *
from tetramorf import colours,tri_mosaic
import json
PANELS=['A L T IS SI M U S','TU S O L U S','S A N C T U S','A L LE LU I A','A M E N','TU S O L U S','D O M I N U S','TU S O L U S']
def frame(a):
    A=V((cos(a),sin(a),0))
    B=V((-sin(a),cos(a),0))
    return A,B
@lru_cache(None)
def vitreous():
    clays=tuple(pbr('Clau • argila '+s,s,'sandstone_cracks',.757,.417,.012,.671,.241,.0021) for s in ('89735a','a17f60','967c65','806753','a27756','ac8969','8f765e'))
    palms=[]
    for j,s in enumerate(('4a6357','427064','567962','736544','a4915d','cbc196','4e5e52','354941')):
        m=mat('Palma • rajola '+str(j+1),s,.254,.139)
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Coat Weight'].default_value=.611;bs.inputs['Coat Roughness'].default_value=.097
        timed(bs,.084)
        palms.append(m)
    return clays,palms
@lru_cache(None)
def characters():
    return json.loads((BASE/'type/laudes.json').read_text())
def socket(g,i):
    # Socket for the steel foot. Red triangle tiles on a 4.498 x 4.498 m square.
    A,B=frame(i*pi/2)
    r=2.249
    tiles,lining,mortar,nickel,gasket,glass,haze=enamel()
    gold,red,_,ed,_,_=colours()
    rng=Random(24243+i)
    def pt(x,t,y=.0):return A*(r+y)+B*(r*x)+ZZ*(155.5+t*1.403)
    for s in [-1.,1.]:
        top=pt(.0,1.);l=pt(s,.0);q=pt(.0,.0)
        g.add([v-A*d for d in [.005,.192] for v in [q,l,top]],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],mortar)
        g.beam(l,top,.06,.057,nickel)
        g.beam(l-A*.138,top-A*.138,.141,.116,nickel)
        for j in range(2,13,3):
            t=l.lerp(top,j/14.)
            g.rod(t-.33*ZZ-.152*A,t-.093*ZZ-.152*A,.027,nickel,8)
            g.rod(t-.137*ZZ-.152*A,t-.085*ZZ-.152*A,.046,gasket,6)
        K=9
        for j in range(K):
            for u in range(K-j):
                for other in [0,1]:
                    if other and j+u+1>=K:continue
                    w=[(u,j),(u+1,j),(u,j+1)] if not other else [(u+1,j+1),(u,j+1),(u+1,j)]
                    p=[pt(x*s/K,y/K,.007) for x,y in w]
                    m=sum(p,ZERO)/3
                    g.panel([v.lerp(m,.039) for v in p],rng.choice(tiles))
                    if j+u<=K-3:
                        poly=[v.lerp(m,.33)+A*.004 for v in p]
                        if s<0:poly=poly[::-1]
                        tri_mosaic(g,*poly,mortar,red,rng,.064,.002)
    g.beam(pt(0.,.83,-.241),pt(0.,-.06,-.24),.165,.177,nickel)
    for l in [-1.,1.]:g.beam(pt(l,.0),pt(l,.0,-.48),.135,.115,nickel)
    # Flat service walkway and unfilled centre until the foot is seated.
    for j in range(18):
        u=j*.1111111-1.;v=(j+1)*.1111111-1.
        g.panel([pt(u,-.004,.186),pt(v,-.004,.186),pt(v,-.004,-1.339)-B*v*1.33,pt(u,-.004,-1.339)-B*u*1.33],nickel)
    g.beam(pt(-1.,-.017,-.077),pt(1.,-.017,-.077),.231,.169,gasket)
def top_r(z):
    return prop(z,[(141.,4.742),(142.5,4.56),(144.9,4.31),(146.85,3.937),(149.1,3.747),(152.84,3.121),(155.5,2.718)])
def blank(g,i,lo,hi,rng):
    # Gradual change in section from twelve ridges to the square foot.
    A,B=frame((i+.5)*T/12.)
    def p(u,z,d=0.):
        t=clamp((z-145.)/4.22)
        rx=top_r(z)+(.208-.149*t)*(abs(u)**1.783*2.-1.)
        return A*(rx*cos(u*pi/12)+d)+B*rx*sin(u*pi/12)+ZZ*z
    count=round((hi-lo)/.318)
    for j in range(count):
        z=blend(lo,hi,(j+.011)/count);z1=blend(lo,hi,(j+.99)/count)
        cols=[-1.,0.,1.] if j%2==0 else [-1.,-.44,.52,1.]
        for a,b in zip(cols,cols[1:]):
            e=.0034;d=rng.uniform(-.011,.019)
            q=[(a+e,z),(b-e,z),(b-e,z1),(a+e,z1)]
            g.add([p(u,w,h) for h in [d,-.527] for u,w in q],faces_box,rng.choice(stones()))
        g.panel([p(-1.,z-.03,-.323),p(1.,z-.03,-.323),p(1.,z1+.03,-.323),p(-1.,z1+.03,-.323)],'534b40')
    if lo<145.:
        for sign in [-1.,1.]:
            d=sign*.062
            z=hi-.548
            g.add([p(a,w,h) for h in [.0,.193] for a,w in [(sign,lo),(sign-d,lo),(sign-d*.21,z),(sign,hi)]],faces_box,rng.choice(arris('X')))
        q=[(-.178,lo),(.178,lo),(.064,lo+1.914),(-.064,lo+1.914)]
        g.add([p(u,w,d) for d in [-.04,.408] for u,w in q],faces_box,rng.choice(stones()))
        for side in [-1.,1.]:
            g.panel([p(.09*side,lo,.415),p(.151*side,lo,.417),p(.041*side,lo+1.88,.419)],'8f8277')
    if hi>155.:
        for j in range(5):
            l=j*.4-1.;r=l+.394
            g.panel([p(l,hi-.017),p(r,hi-.017),p(r,hi-.017,-.722),p(l,hi-.017,-.722)],rng.choice(stones()))
def palm(g,i,rng):
    A,B=frame((i+.5)*pi/4)
    gold,red,_,ed,marble,_=colours()
    clays,greens=vitreous()
    def point(u,z,d=.0):
        return A*(top_r(z)+d+.297)+B*u+ZZ*z
    def width(t):return .641*(max(.02,sin(pi*(.989*t+.006)))**.757)
    # A raised sawtooth edge in sandstone with thirteen pairs of glazed leaves.
    for j in range(16):
        t0=j/16;t1=(j+1)/16
        z0=blend(146.104,155.475,t0);z1=blend(146.104,155.475,t1)
        for s in [-1.,1.]:
            a=width(t0)*s;b=width(t1)*s
            q=[(0.,z0),(a,z0),(b,z1),(.0,z1)]
            g.add([point(u,z,h) for h in [-.632,.061] for u,z in q],faces_box,rng.choice(clays[2:5]))
            g.beam(point(a,z0,.12),point(b,z1,.12),.168,.148,rng.choice(stones()))
            if j in (0,15):continue
            d=a*.921
            leaf=[(.034*s,z0-.192,.134),(d,z0+.254,.154),(d*.957,z1-.048,.137),(.029*s,z0+.118,.159)]
            v=[point(*v) for v in leaf]
            tip=point(d*.391,z0+.174,.263)
            for n,(u,w) in enumerate(zip(v,v[1:]+v[:1])):
                poly=[u,w,tip]
                if (w-u).cross(tip-u).dot(A)<0:poly=poly[::-1]
                p=greens[:3] if n==0 else greens[3:6] if n==2 else greens[6:]
                tri_mosaic(g,*poly,ed,p,rng,.154,.007)
        g.rod(point(.0,z0,.17),point(.0,z1,.17),.046,rng.choice(red),9)
        if j in (0,15):continue
        z=z0+.112
        for n in range(6):
            a=n*T/6
            c=point(.0,z,.237)
            pt=c+B*(cos(a)*.111)+ZZ*(sin(a)*.129)
            g.sphere(pt,(.058,.052,.062),rng.choice(gold if n%3==i%3 else red),6,4)
        g.sphere(point(0.,z,.296),(.079,.073,.099),rng.choice(gold),8,5)
def inscription(g,i,rng):
    A,B=frame(i*pi/4)
    white,_,mortar,nickel,gasket,glass,haze=enamel()
    gold,red,_,ed,marble,_=colours()
    clays,greens=vitreous()
    rows=PANELS[i].split()
    top=155.568 if i%2==0 else 154.773
    bottom=147.876
    size=(top-bottom)/(len(rows)-.114)
    h=min(1.417,size)
    def P(u,z,d=.0):return A*(top_r(min(155.5,z))+.333+d)+B*u+ZZ*z
    def face(z,depth):return lambda x,y,d=.0:P(x,z+y,depth+d)
    for n,txt in enumerate(rows):
        z=top-size*n
        first=n==0
        H=h*.935
        hw=.519 if first else .472
        if len(txt)>1:hw=.531
        depth=.647-.157*n/len(rows) if not first else .587
        if i%2==0 and first:depth-=.082
        F=face(z,depth)
        # Ochre surround tapers back into the palmwork at the lower edge.
        outline=[(-.671*hw,-.511),(.671*hw,-.511),(hw,-.232),(hw,.235),(.643*hw,.502),(-.643*hw,.502),(-hw,.235),(-hw,-.232)]
        ll=[(x,y*H) for x,y in outline]
        m=[F(x,y) for x,y in ll]
        g.panel(m,rng.choice(clays))
        for j,((x,y),(u,v)) in enumerate(zip(ll,ll[1:]+ll[:1])):
            def back(x,y):return F(x*1.203,y*1.16+H*.114,-depth-(.173 if n==0 and not i%2 else .734))
            def slope(x,y):return F(x*1.069,y*1.049+H*.214,-.381)
            q=[F(x,y),slope(x,y),slope(u,v),F(u,v)]
            g.panel(q,rng.choice(clays))
            g.panel([slope(x,y),back(x,y),back(u,v),slope(u,v)],rng.choice(clays))
            g.beam(F(x,y),F(u,v),.024,.023,rng.choice(stones()))
        # Individually cut white ceramic pieces and mirrored centres.
        for column,t in enumerate(txt):
            x=(column-(len(txt)-1)*.5)*.474
            width=.703 if len(txt)==1 else .414
            if t=='I':width*=.764
            for poly in characters()[t]:
                shift=.012+rng.random()*.006
                p=[F(x+u*width,w*H*.696,shift) for u,w in poly]
                g.panel(p,rng.choice(white))
                for a,b in zip(p,p[1:]+p[:1]):
                    if (b-a).length>.063:g.panel([a,a-A*.018,b-A*.018,b],rng.choice(white))
            if t in 'ADOP':
                m=F(x,.05*H,.012)
                col=rng.choice(gold)
                g.rod(m,m+A*.027,.128*width,col,10,.104*width)
        if first:
            for j in [-1,0,1]:
                tip=F(j*.218,H*.467,.022)
                p=[tip+ZZ*.105,tip-B*.103,tip-ZZ*.113,tip+B*.103]
                for a,b in zip(p,p[1:]+p[:1]):
                    g.panel([tip+A*.037,a,b],rng.choice(gold if j else white))
        if n<len(rows)-1 and n in (1,2,4,6):
            for s in [-1.,1.]:
                m=F(s*.533,H*.077,.013)
                g.rod(m-A*.19,m,.095,rng.choice(gold),6,.081)
                g.sphere(m,(.064,.067,.107),rng.choice(gold),7,4)
    for s in [-1.,1.]:
        for j in range(4):
            u=blend(top+h*.649,top-h*.614,j/4.)
            v=blend(top+h*.649,top-h*.614,(j+1)/4.)
            def end(z):return P(s*(top+h*.649-z)*.684,z,.296)
            g.beam(end(u),end(v),.142,.158,rng.choice(clays))
def publish(g,tag,at,first,last,pickup=.244):
    if at>last+.61:return
    o=g.make(tag,JEWELS,None if at<first else round(at-.511))
    if not o:return
    if at>=first:
        if tag.startswith('Coronació'):
            show(o,round(at))
            return o
        anim(o,'location',[(at-1.,(.024,.037,pickup)),(at-.32,(.001,.0,.033)),(at,(.0,.0,.0))])
    return o
def terminal(first,last):
    note('Terminal • 142,5 → 155,5')
    x,y=XY['X']
    for l,(z0,z1) in enumerate([(142.5,146.431),(146.431,151.266),(151.266,155.5)]):
        for i in range(12):
            if first==1162 and l==1 and i==11:continue
            g=Geo((x,y,.0));rng=Random(14512+13*l+i)
            blank(g,i,z0,z1,rng)
            # Each pair follows the bearing course below. The one complete
            # lift is tracked separately on the 710 in peanca.upper.
            lod=[1200.86,1203.61,1210.866][l]+((i+5-l*2)%12)*[.197,.254,.163][l]+.171*cos(i*2.913+l)
            if i==11 and l==2:lod=1212.763
            publish(g,'Coronació %d.%d'%(l+1,i+1),lod,first,last,.084)
    for i in range(8):
        rng=Random(425+i)
        g=Geo((x,y,.0));palm(g,i,rng)
        publish(g,'Palma • '+str(i+1),1212.868+(i*5%8)*.218,first,last)
        g=Geo((x,y,.0));inscription(g,i,rng)
        publish(g,'Lloança • '+PANELS[i],1213.386+(i*5%8)*.264,first,last)
    for i in range(4):
        g=Geo((x,y,.0));socket(g,i)
        publish(g,'Encaix • '+str(i+1),1215.299+i*.577,first,last)


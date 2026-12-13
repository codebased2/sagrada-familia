"""Twelve campaniles. Section profiles interpolated from paired ICGC point clouds.
Each stringer, acoustic louvre and landing is free-standing, with a hollow centre.
"""
from apse import *
from functools import lru_cache
from pathlib import Path
ALFA=json.loads((BASE/'type/capital.json').read_text())
def initial(g,s,x,y,z,height,m,depth=.042,rake=0.,compress=1.0):
    glyph=ALFA.get(s.upper())
    if not glyph:return
    advance,faces,profiles=glyph
    def pt(uv,d):
        u,v=uv
        a=u*compress*cos(rake)-v*sin(rake)
        b=u*compress*sin(rake)+v*cos(rake)
        return (x+height*a,y+d,z+height*b)
    for face in faces:
        g.panel([pt(u,0) for u in face],m)
    if depth:
        for profile in profiles:
            for i,q in enumerate(profile):
                p=profile[i-1]
                g.panel([pt(p,0),pt(p,depth),pt(q,depth),pt(q,0)],m)
def carved(g,string,x,y,z,height,m,depth=.061,spacing=.12,compress=1.):
    widths=[ALFA.get(s.upper(),[.5])[0]*compress for s in string]
    x-=(sum(widths)+(len(string)-1)*spacing)*height*.5
    for w,s in zip(widths,string):
        initial(g,s,x+w*height*.5,y,z,height,m,depth,0,compress)
        x+=(w+spacing)*height
@lru_cache(None)
def smalt(col,width=.058):
    name='Smalti • '+col
    result=mat(name,col,.247,.16)
    nt=result.node_tree
    P=nt.nodes.get('Principled BSDF');P.location=(520,100)
    nt.nodes.get('Material Output').location=(970,150)
    P.inputs['Coat Weight'].default_value=.33
    P.inputs['Coat Roughness'].default_value=.155
    co=nd(nt,'ShaderNodeTexCoord',-1140,100).outputs['Object']
    def cell(feature,y):
        c=nd(nt,'ShaderNodeTexVoronoi',-910,y)
        c.feature=feature;c.inputs['Scale'].default_value=1/width
        c.inputs['Randomness'].default_value=.86
        edge(nt,co,c.inputs[0]);return c
    values=cell('F1',245).outputs['Color']
    grout=cell('DISTANCE_TO_EDGE',-226).outputs['Distance']
    colour=mix(nt,srgb(col),values,'MULTIPLY',.36,-281,273)
    h=ramp(nt,grout,[(.001,'353535'),(.022,'bababa'),(.058,'ffffff')],-524,-163)
    edge(nt,mix(nt,srgb('978577'),colour,'MIX',h,7,312),P.inputs['Base Color'])
    bump=nd(nt,'ShaderNodeBump',172,-76)
    bump.inputs['Strength'].default_value=.39;bump.inputs['Distance'].default_value=.0034
    edge(nt,h,bump.inputs['Height']);edge(nt,bump.outputs[0],P.inputs['Normal'])
    return result
CASES={
'N':('Naixement',pi/2,(('Bernabé',33.52,-14.91,98.45),('Simó',33.53,-7.5,107.08),('Judes Tadeu',33.53,7.5,107.08),('Maties',33.52,14.95,98.45)),12,NAT,CUT,OCC),
'P':('Passió',-pi/2,(('Jaume el Menor',-36.11,14.98,102.1),('Bartomeu',-35.45,7.5,112.16),('Tomàs',-35.45,-7.5,112.16),('Felip',-36.11,-14.98,102.1)),14,PAS,BONE,HNY),
'G':('Glòria',0,(('Andreu',-16.541,-55.961,107.947),('Pere',-7.515,-55.863,120.),('Pau',7.515,-55.863,120.),('Jaume el Major',16.541,-55.961,107.947)),20,GLO,LIT,HNY)
}
# Time of laying, in edit frames, interpolated between the documented levels.
def raft(y):
    # f604...613. Each 5 m band has to be closed under the first bed.
    return 604.+1.483*min(6,max(0,round((y+15.)/5.)))
def shore(y,z):
    # Hold the low courses until the pour and four chamfer blocks have set.
    return raft(y)+1.611+max(-.33,min(5.798,z*1.314))
def lift(code,k,z):
    h=CASES[code][2][k][3]
    if code=='N':
        base=[(-2,223),(0,266),(5,275),(12,286),(20,294),(27,304),(35,342),(41,369),(46,391),(49.344,397),(49.74,415.39),(50.87,418.84),(53.476,421.239),(60,428.314),(72,444)]
        tables=[
        [(77,451),(87,460),(94,468),(h,477)],
        [(78,466),(83,484),(88,494),(96,503),(h,511)],
        [(78,468),(82,483),(87,495),(99,505),(h,512)],
        [(77,465),(81,481),(92,494),(h,503)]]
        return [ -3.814,-2.718,4.076,4.631 ][k]*max(0,1.-abs(z-23.)/20.)+prop(z,base+tables[k])+[0,1.3,-.8,.53][k]*clamp((h-z)/20)
    if code=='P':
        # 1954 subgrade. The 1965 west view and 1966 SACE aerial give
        # the podium. In 1972-73 the centre belfries stand much higher
        # than the outer pair. Tips present by the February 1977 flight.
        rise=[(-8,578),(-3.2,595),(-1,603),(.01,608),(4.2,616),(10.3,626),(14.9,632),(17.96,637),(20.148,643)]
        if k in (1,2):
            seq=[(28.93,651),(37.21,658),(46.83,666),(59.68,672),(67.53,676),(76.77,681),(88.11,689),(98.66,694),(h,698.44)]
        else:
            seq=[(26.37,653),(31.7,662),(36.4,670),(40.99,675),(46.95,681),(62.37,685),(77.,689),(88.71,693),(h,696.41)]
        t=prop(z,rise+seq)+[.781,-.869,1.012,-.634][k]+.344*sin(.317*z+.769*k)
        if z<8:
            t=max(t,shore(CASES[code][2][k][2]+2.669,z))
        return t
    # Projected front elevation (SF08, p. 4). Inner half of each bell
    # tower continues into the walls of the nave. The exterior half is
    # carried by eight columns that rise to the 30 m vault of the porch.
    high=k in (1,2);bias=[-1.11,1.31,-.861,.721][k]
    return prop(z,[(-1,1019),(14,1089),(29.288,1291),(30.21,1324.34),
         (37.262,1327),(48.84,1332),(73.,1346 if high else 1344),
         (h-24.5,1353 if high else 1349),(h-9.,1359 if high else 1354),(h,1365 if high else 1360)])+bias
# Local X follows the elevation. Local Y is the normal to the transept.
profiles={
 'N':(
 [(27,3.715,3.98),(42,3.716,3.93),(47,3.697,3.79),(53,3.58,3.651),(59,3.346,3.428),(65,2.998,3.019),(71,2.537,2.572),(77,1.996,2.034),(83,1.38,1.49)],
 [(27,3.785,4.02),(42,3.81,3.99),(47,3.808,3.988),(53,3.751,3.941),(59,3.672,3.736),(65,3.501,3.566),(71,3.252,3.311),(77,2.808,2.873),(83,2.34,2.356),(89,1.672,1.723)]),
 'P':(
 [(26,3.714,5.03),(42,3.747,4.965),(47,3.722,4.901),(53,3.712,4.741),(59,3.53,4.47),(65,3.218,4.037),(71,2.753,3.417),(77,2.284,2.754),(83,1.754,2.119),(89,1.36,1.41)],
 [(26,3.764,5.1),(42,3.785,5.063),(47,3.774,4.914),(53,3.772,4.87),(59,3.764,4.862),(65,3.689,4.681),(71,3.458,4.423),(77,3.083,3.921),(83,2.49,3.214),(89,2.139,2.525),(95,1.611,1.881)]),
 'G':(
 [(26,3.744,4.41),(47,3.747,4.37),(59,3.67,4.02),(71,3.3,3.51),(77,2.931,3.15),(87,2.343,2.386),(95,1.709,1.747)],
 [(26,3.754,4.41),(47,3.748,4.37),(59,3.692,4.19),(71,3.425,3.84),(77,3.255,3.637),(87,2.63,2.956),(95,2.26,2.382),(104,1.64,1.745)])}
@lru_cache(5120)
def bellsize(code,k,z):
    seq=profiles[code][int(k in (1,2))]
    for (a,x,y),(b,s,t) in zip(seq,seq[1:]):
        if z<=b:
            f=clamp((z-a)/(b-a))
            return blend(x,s,f),blend(y,t,f)
    return seq[-1][1:]
def bellpoint(code,k,a,z,dr=0):
    rx,ry=bellsize(code,k,z)
    # Every other fluting runs along the ridgeline of the decagonal envelope.
    f=cos(pi*.1)/cos((a%(pi*.2))-pi*.1) if code=='G' else 1.
    return ((rx*f+dr)*cos(a),(ry*f+dr)*sin(a),z)
def campana_ring(g,code,k,z,zz,dr,dr2,m,depth=.48,n=48,shift=0):
    bands=[]
    for i in range(n+1):
        a=shift+T*i/n
        bands.append([bellpoint(code,k,a,z,dr-depth),bellpoint(code,k,a,zz,dr2-depth),bellpoint(code,k,a,zz,dr2),bellpoint(code,k,a,z,dr)])
    g.strip(bands,m,caps=False)
def bishop_star(g,x,y,z,r,m,m2,offset=0,count=5):
    corners=[(x+r*u*(1 if i%2==0 else .474),y,z+r*v*(1 if i%2==0 else .474)) for i,(u,v) in enumerate(loop(count*2,offset+pi/2))]
    for i,p in enumerate(corners):
        q=corners[i-1]
        g.panel([q,p,(x,y-.594*r,z)],m if i%2 else m2)
        g.panel([p,q,(x,y+.61*r,z)],m)
def crown(g,base,ang,letter,code):
    # Tiled circular summit with tetragonal cross and an initial worked into the foot.
    w=smalt('fff8e9');scarlet=smalt('b73b22');yellow=smalt('faaf1c');ruby=smalt('8e2721')
    g.frame(base,ang)
    g.lathe(0,0,[(-4.38,.43),(-4.19,.658),(-3.73,.744),(-3.27,.55),(-3.06,.34)],ruby,20)
    for j,a in enumerate(circle(10)):
        g.pipe([polar(0,0,z,r,a) for z,r in [(-4.33,.498),(-4.169,.639),(-3.789,.754),(-3.343,.607),(-3.074,.416)]],.113,scarlet if j%2==0 else yellow,6)
    g.frame(base,ang)
    g.rod((0,-.238,-1.899),(0,.238,-1.899),1.458,ruby,24)
    for i,s in enumerate((-1,1)):
        g.frame(base,ang+pi*i)
        for j,(u,v) in enumerate(loop(12,pi/12)):
            p=(1.49*u,-.319,-1.899+1.49*v)
            q=(.352*u,-.374,-1.899+.352*v)
            g.rod(p,q,.234,yellow if j%3!=1 else scarlet,7,.063)
            g.rod((1.277*u,-.125,-1.899+1.277*v),(1.526*u,-.09,-1.899+1.526*v),.19,'Brass',8)
            if i==0:
                g.sphere((1.66*u,0,-1.899+1.66*v),(.277,.295,.289),w,12,7,.016)
        g.box((0,-.508,-1.911),(.283,.246,3.116),yellow)
        g.box((0,-.491,-1.46),(2.074,.238,.29),yellow)
        g.box((0,-.675,-1.911),(.105,.112,3.19),w)
        g.box((0,-.666,-1.46),(2.025,.103,.095),w)
        g.sphere((0,-.553,-1.87),(.296,.158,.296),scarlet,9,5)
        initial(g,letter,0,-.746,-1.867,.363,w,.104,0,.88)
        if i==0:
            g.rod((0,0,-.607),(0,0,-.04),.131,yellow,7,.039)
            g.sphere((0,0,-.101),(.115,.115,.102),w,9,6)
    g.frame(base,ang)
def neomitres(g,base,ang,z,zz,r1,r2,m0,m1,m2,n=4,twist=0,rotate=False):
    # Folded faces and tessellated arrises, near-uniform silhouette.
    g.frame(base,ang)
    a=-pi/2-pi/n+twist
    b=a+(pi/n if rotate else 0)
    low=[polar(0,0,z,r1,t) for t in circle(n,a)]
    high=[polar(0,0,zz,r2,t) for t in circle(n,b)]
    mid=[polar(0,0,(z+zz)*.5,.548*(r1+r2),t) for t in circle(n,(a+b)*.5+pi/n)]
    for i,p in enumerate(low):
        k=(i+1)%n;m=mid[i]
        g.panel([p,low[k],m],m0)
        g.panel([m,high[k],high[i]],m1)
        g.panel([p,m,high[i]],m2)
        g.panel([m,low[k],high[k]],m0)
        g.rod(p,high[i],.042,'Brass',5)
        steps=max(3,int((zz-z)/.287))
        for j in range(steps):
            g.sphere(vec(p,high[i],(j+.5)/steps),(.079,.079,.092),smalt('333930') if j%3 else m1,6,4)
    g.panel(high,m1);g.panel(low[::-1],m2)

def finials(c,code,k):
    from mitra import finial
    return finial(c,code,k)
def initial_finial(c,code,k):
    name,ang,where,n,body,trim,smoke=CASES[code]
    apostle,x,y,H=where[k]
    base=(x,y,H)
    def batch(z,delay=0):
        return c(lift(code,k,H+z)+delay,base,ang,drop=.32)
    verm=smalt('c44731');gold=smalt('ffb515');silver=smalt('ebead9');dark=smalt('253530');white=smalt('fffbf3')
    umber=smalt('8a7854')
    # Hollow chevron neck from acoustic crest to hand of the crosier.
    z0=-24.5
    x0,y0=bellsize(code,k,H+z0)
    x0+=.005;y0+=.005
    def p(a,z,dr=0):
        f=ease(.87*clamp((z-z0)/10.46))
        return ((blend(x0,1.429,f)+dr)*cos(a),(blend(y0,1.429,f)+dr)*sin(a),z)
    for i in range(14):
        f=i/14;z=blend(z0,-14.04,f);zz=z+.75
        g=batch(zz)
        for j in range(24):
            a,b=j*T/24,(j+1)*T/24
            u,v=(.38 if j%2 else .04),(.04 if j%2 else .38)
            m=(smoke if i%3==0 else body) if j%4 in (0,3) else (trim if i%2==0 else umber)
            g.panel([p(a,z+u-.02,-.145),p(b,z+v-.02,-.145),p(b,zz+v,-.145),p(a,zz+u,-.145)],m)
            g.rod(p(a,z+u,-.1),p(b,z+v,-.1),.076,trim if j%2 else body,5)
        g.cyl(0,0,z-.08,zz+.09,min(x0,y0)*(1-f)*.775+1.087*f,smoke,20)
    for j,a in enumerate(circle(8,-pi/2)):
        txt='HOSANNA' if j%2==0 else 'INEXCELSIS'
        dz=8.643/len(txt)
        for idx,s in enumerate(txt):
            z=-14.63-(idx+.5)*dz
            w=.828 if j%2==0 else .704
            g=batch(z+.49)
            p1=points2(x,y,ang,p(a,z,-.07))
            g.frame((*p1[:2],p1[2]+H),ang+a+pi/2)
            g.strip([[(u*rad,d,v*dz*.622) for u,v in loop(6,pi/2)] for rad,d in [(.515,-.42),(.6,-.08),(.53,.276)]],smoke if code=='N' else body)
            ringfv(g,0,-.431,0,w*.588,.043,umber,6,dz/w*.858)
            initial(g,s,0,-.497,0,w*(.878 if j%2==0 else .813),white,.117,0,.864)
        g=batch(-23.43)
        g.frame((*points2(x,y,ang,p(a,-23.75,.074))[:2],H-23.75),ang+a+pi/2)
        bishop_star(g,0,-.131,0,.516,gold if j%2 else white,verm if j%2 else silver,.21*j)
        g.rod((0,.23,.06),(0,-.131,0),.247,trim,7,.229)
    # Slender polygonal stem. One transverse eye, with a deep shadow beneath the lining.
    neomitres(batch(-13.82),base,ang,-14.48,-13.17,1.37,1.278,dark,white,smoke,8)
    neomitres(batch(-11.59),base,ang,-13.28,-11.14,1.353,1.223,silver,dark,verm)
    neomitres(batch(-9.66),base,ang,-11.15,-9.422,1.223,1.154,verm,white,verm)
    g=batch(-8.81)
    for sign in (-1,1):
        g.frame(base,ang if sign==1 else ang+pi)
        ringfv(g,0,-.743,-8.835,.714,.266,gold,10,1.094)
        ringfv(g,0,-.391,-8.835,.664,.281,'Brass',10,1.109)
        ringfv(g,0,-.107,-8.835,.668,.307,'Brass',10,1.087)
        ringfv(g,0,-.944,-8.835,.472,.052,dark,12,1.165)
        vdisc(g,0,-.27,-8.835,.422,'Recess',12,1.184)
        for u,v in loop(10):
            g.sphere((u*.796,-.883,-8.835+v*.841),(.071,.085,.071),white,7,4)
    neomitres(batch(-7.14),base,ang,-8.202,-6.412,1.065,1.162,gold,white,gold)
    neomitres(batch(-5.13),base,ang,-6.452,-4.223,1.162,.807,white,gold,silver)
    crown(batch(-.1),base,ang,apostle[0],code)
def belfry(c,code,k,simple=False):
    name,ang,where,n,body,trim,smoke=CASES[code]
    apostle,x,y,H=where[k];base=(x,y,0)
    if code=='N':return finials(c,code,k)
    t=Random(917+ord(code)+k*41)
    def get(z,j=0,drop=.182):
        return c(lift(code,k,z)+(.053 if code=='G' else .588)*sin(j*T/n+.43*z),base,ang,drop=.083 if code=='G' else drop)
    start={'N':46.71,'P':47.32,'G':48.84}[code];top=H-24.5
    count=round((top-start)/(1.466 if code=="N" else 1.417))
    pitch=(top-start)/count;step=T/n
    alternate={'N':[NAT,NAT,CUT,EARLY,REL,NAT],'P':[PAS,PAS,HNY,LIT],'G':[GLO,LIT,PAS]}[code]
    # Section for cut vertical ribs. Chamfer both arrises along each side.
    def beamset(u,v,z,d=.0):
        return bellpoint(code,k,u+step*v,z,d)
    def foot(a,z,d,q):
        width=.226 if code=='N' else .232 if code=='P' else .193
        return [beamset(a,q*w*width,z,v*d) for w,v in [(-.846,-1),(.846,-1),(1,-.847),(1,-.076),(.838,0),(-.838,0),(-1,-.076),(-1,-.847)]]
    for i in range(count):
        z=start+i*pitch;zz=z+pitch
        d=.936-.239*i/count
        for j,a in enumerate(circle(n,-pi/2+step*.5)):
            g=get(zz,j)
            q=1-min(i/count,.5)*.088
            # Thin weathering joints are mesh setbacks, no transparent slits through the rib.
            blocks=2 if simple else 3
            for ii in range(blocks):
                z1=blend(z,zz,ii/blocks);z2=z1+pitch/blocks
                g=get(z2,j,.237) if not simple else g
                g.strip([foot(a,w,d,v*q) for w,v in ((z1,.964),(z1+.021,1),(z2-.014,1),(z2,.964))],t.choice(alternate))
            g=get(z+.99,j)
            w=-.194;off=t.uniform(-.03,.019)
            b0=z+.112+off
            p1=[(d0,b0+h) for d0,h in [(w-.035,0),(w+.038,.144),(-.847,.592),(-.896,.358)]]
            sections=[]
            for a1 in (.189,.5,.811):
                sections.append([beamset(a,a1,hi,deficit) for deficit,hi in p1])
            g.strip(sections,t.choice([REL,NAT,DARK,NAT] if code=="N" else alternate))
            g.rod(beamset(a,.211,b0+.145,w+.058),beamset(a,.793,b0+.145,w+.058),.041,body,6)
            if code=='N':
                for k1 in range(4):
                    d0=z+(k1+.023)*pitch*.25
                    d1=z+(k1+.991)*pitch*.25
                    d2=t.uniform(.016,.068)
                    g=get(d1+.052,j,.125) if not simple else g
                    g.strip([[beamset(a,offp,t1,dv) for offp,dv in [(-.162,-.063),(.164,-.063),(.159,d2),(-.163,d2)]] for t1 in (d0,d1)],t.choice([NAT,REL,EARLY,NAT,DARK]))
                if i>0 and i%3==0:
                    for s in [-1,1]:
                        g.rod(beamset(a,.172*s,z-.433,-.041),beamset(a,.175*s,z+.114,.079),.045,REL,6,.092)
            if not simple and i%2==0:
                # Metal ties on the inner reveals.
                g.rod(beamset(a,.012,z+.92,-d),beamset(a,.993,z+.92,-d),.028,'Wrought',5)
        # Dark inner stair spine and interrupted echo surface.
        get(zz).cyl(0,0,z,zz,.433,'Recess',12)
        if i>0 and i%6==0:
            g=get(zz)
            campana_ring(g,code,k,zz-.117,zz,-.59,-.59,smoke,.319,n*2)
    g=get(top)
    campana_ring(g,code,k,top-.233,top,.029,.006,trim,.86,n*2)
    if not simple:
        # Central well, tapered edge, twenty-four steps to a turn, occasional stone landings.
        steps=int((top-27.)/.204)
        prev=None
        for i in range(steps):
            z=27.11+i*.204;a=i*T/24
            g=get(z,0,.103)
            rx,ry=bellsize(code,k,z)
            outer=min(rx,ry)-.531
            inner=max(.61,outer-1.174)
            g.sector(0,0,a,a+T/24+.007,inner,outer,z-.171,z+.043,body,1)
            point=polar(0,0,z+.827,inner+.122,a)
            if i%2==0:g.rod(polar(0,0,z+.03,inner+.122,a),point,.023,'Wrought',5)
            if prev:g.rod(prev,point,.041,'Wrought',6)
            prev=point
    finials(c,code,k)

def seated(g,z,r,body,trim):
    # Architectural ornament. Folded cloth falls in vertical channels behind the open book.
    g.lathe(0,-r,[(z-1.31,.187),(z-.91,.462),(z-.28,.83),(z-.097,.92),(z,.897)],body,10,pi/10)
    g.box((0,-r+.244,z+.476),(1.225,.953,.952),body)
    g.strip([[(u*s,-r+d*v+o,z+h) for u,v in loop(14)] for h,s,d,o in [(.078,.642,.64,-.134),(.667,.549,.491,-.099),(.893,.615,.662,-.225),(1.227,.518,.443,-.052),(1.863,.688,.465,.027),(2.11,.647,.412,.042),(2.297,.303,.35,-.031)]],trim,smooth=True)
    for i in range(9):
        u=(i-4)*.123
        g.pipe([(u*1.166,-r-.543-.17*cos(2.56*u),z+.133),(u,-r-.532-.16*cos(3*u),z+.771),(u,-r-.676-.18*cos(3.1*u),z+.952),(u*.933,-r-.313-.143*cos(3.1*u),z+1.37)],.067 if i%2 else .084,trim,6)
    for s in (-1,1):
        g.sphere((.299*s,-r-.563,z+.177),(.162,.332,.135),trim,8,5,.085)
        g.rod((.54*s,-r,z+2),(.655*s,-r-.198,z+1.313),.203,trim,9,.163)
        g.rod((.655*s,-r-.198,z+1.313),(.321*s,-r-.744,z+1.61+.211*s),.17,trim,8,.121)
        g.sphere((s*.311,-r-.752,z+1.584+.213*s),(.122,.117,.17),trim,8,5,.13)
    g.sphere((0,-r-.15,z+2.519),(.32,.324,.408),body,11,8,.115)
    g.sphere((0,-r-.314,z+2.481),(.223,.194,.312),trim,10,7,.104)
    g.sphere((0,-r-.483,z+2.445),(.051,.093,.096),trim,7,5)
    for s in (-1,1):
        g.rod((.18*s,-r-.442,z+2.526),(.043*s,-r-.485,z+2.554),.041,trim,6)
        g.rod((.196*s,-r-.371,z+2.37),(.074*s,-r-.392,z+2.027),.106,body,8,.052)
    g.box((-.283,-r-.629,z+1.485),(.423,.141,.559),body,-.156)
def belllower(c,code,k,simple):
    name,ang,where,n,body,trim,smoke=CASES[code]
    apostle,x,y,H=where[k];base=(x,y,0)
    def get(z,j=0,delta=.14):
        shift=.056 if code=='G' else .076 if code=='P' and z<5. else .706
        return c(lift(code,k,z)+shift*sin(j*1.79+.317*z),base,ang,drop=.071 if code=='G' else delta)
    gallery={'N':(31.96,41.29,46.71),'P':(33.94,42.11,47.32),'G':(34.54,43.45,48.84)}
    z0,z1,z2=gallery[code]
    if code=='N':z0=(40.654 if k in (1,2) else 35.705)-31*.4123
    rx,ry=bellsize(code,k,z0)
    rng=Random(639+k*11+ord(code))
    # Sweep the plinth, then fold the four corners into the round gallery.
    def foo(a,z,dr):
        u,v=cos(a),sin(a)
        d=(1/max(abs(u),abs(v)) if code=='N' else 1.164/(abs(u)+abs(v)) if code=='P' else .96/cos((a%(.2*pi))-.1*pi))
        f=blend(d,1.,ease((z-z0+10)/9))
        return ((rx*f+dr)*u,(ry*f+dr)*v,z)
    def poly(start,end,dr,dr1,a,b,body,depth=.941,n=3):
        return [[foo(t,z,q) for z,q in [(start,dr-depth),(end,dr1-depth),(end,dr1),(start,dr)]] for t in (blend(a,b,i/n) for i in range(n+1))]
    count=round((z0+2)/.62)
    palette=[body,body,body,body,trim,EARLY if code=='N' else HNY]
    for i in range(count):
        za=blend(-2,z0,i/count);zb=blend(-2,z0,(i+1)/count)
        if code=='G' and zb<29.835:continue
        for j,a in enumerate(circle(16)):
            g=get(zb,j)
            is_door=False
            if code=='N' and za<6.394:
                u=foo(a+pi/16,zb,0)[0]+y
                is_door=abs(abs(u)-11.314)<1.984 or abs(u)<3.179
                if za>=5.171 and abs(u)>6:is_door=False
            if is_door:continue
            if code=='P' and j in (1,2,5,6) and i<42:
                # The two inward-facing facets of the diamond plinth. Vertical
                # lancets coupled below the gallery. SF186A1F275, 1989.
                k0=next((l for l in [7,17,27,37] if 0<=i-l<=4),-1)
                dr=rng.uniform(-.032,.027)
                opening=(j%4==1 or k0==37 or k0==7 or (k+j)%3!=0)
                if k0>=0 and opening:
                    mid=a+pi/16.
                    phi=.116 if k0!=7 else .147
                    widen=lambda t:phi*(1.-.59*max(0.,t-k0-4.))
                    l0=mid-widen(i);r0=mid+widen(i)
                    l1=mid-widen(i+1);r1=mid+widen(i+1)
                    for A,B in [(a,l0),(r0,a+pi/8)]:
                        A1=r1 if A==r0 else A
                        B1=l1 if B==l0 else B
                        cols=[[(u,v,zz) for u,v,zz in (foo(t0,za,-.872),foo(t1,zb-.009,-.872),foo(t1,zb-.009,dr+.023),foo(t0,za,dr))] for t0,t1 in [(A,A1),(B,B1)]]
                        g.strip(cols,rng.choice(palette))
                    # Deep reveals and inner screen.
                    g.panel([foo(l0,za,-.657),foo(l1,zb,-.641),foo(r1,zb,-.638),foo(r0,za,-.657)],'Recess')
                    if i==k0:
                        g.strip(poly(za-.149,za+.064,.117,.247,a+.013,a+pi/8-.013,trim,.486,3),trim)
                        g.strip(poly(za-.539,za-.192,.076,.091,a+.081,a+pi/8-.081,trim,.462,3),body)
                    if k0==37 and i==41:g.strip(poly(zb-.123,zb+.021,.137,.083,a+.04,a+pi/8-.04,trim,.35),trim)
                    continue
                if i in (6,16,26,36):
                    g.strip(poly(zb-.186,zb-.072,.171,.227,a,a+pi/8,trim,.414),trim)
                    g.strip(poly(zb-.411,zb-.196,.031,.178,a,a+pi/8,body,.411),body)
            is_slit=i%10 in (3,4,5,6,7) and j%4==0 and za>5
            dr=rng.uniform(-.023,.026)+(.247 if i<7 else .0)+(.123 if i%10==1 else 0)
            w0=.003+(.068 if is_slit else 0)
            if is_slit:
                g.strip(poly(za,zb,-.417,-.413,a,a+w0,'Recess',.415,1),'Recess')
            g.strip(poly(za,zb-.011,dr,dr+.014,a+w0,a+pi/8-.003,body,.89,2),rng.choice(palette))
            g.strip(poly(za-.014,zb,-.076,-.081,a+w0,a+pi/8,body,.65,1),smoke)
    for i,a in enumerate(circle(4,pi*.25 if code=='N' else 0)):
        if code=='G':continue
        for j in range(min(24,floor(z0/1.106))):
            za,zb=j*1.106,(j+1)*1.106
            if code=='N' and za<6.281 and ((i in (0,3)) if k in (0,2) else (i in (1,2))):continue
            g=get(zb,i)
            g.rod(foo(a,za,0),foo(a,zb,.02),.332 if j%6 else .41,body,8,.335 if j%5 else .391)
    if code=='N':
        from campanes import arcade
        return arcade(c,k,simple)
    # The apostle marks the corner-to-circle transition.
    seat=z0-(3.317 if code=='G' else 6.077 if k in (1,2) else 8.417)
    g=get(seat+2.31)
    seated(g,seat,ry+.072,body,trim)
    carved(g,apostle.split()[0].upper(),0,-ry-.973,seat-.213,.181,smalt('e7c688'),.092,.073,.922)
    for i in range(6):
        z=z0-1.61+i*.267;dr=[-.123,.0,.092,.235,.181,.36][i]
        g=get(z+.31)
        campana_ring(g,code,k,z,z+.246,dr,dr+.114,trim if i%3==0 else body,1.312,36)
    # Twelve or fourteen daylight slots, tapered arcade. Deep tunnel-shaped reveals.
    step=T/n
    for j,a in enumerate(circle(n,-pi/2+step*.5)):
        x1,y1=rx*cos(a),ry*sin(a)
        w=(.518 if n==12 else .442 if n==14 else .306)
        for i in range(8):
            za=blend(z0,z1,i/8);zb=blend(z0,z1,(i+1)/8)
            g=get(zb,j)
            g.rod((x1*.943,y1*.943,za-.023),(x1*.943,y1*.943,zb),w+.079 if i==0 else w,rng.choice(palette),22,w if i<7 else w+.114,smooth=False)
        g=get(z1+.246,j)
        aa=a+.5*step
        p=points2(x,y,ang,(cos(aa)*(rx-.306),sin(aa)*(ry-.306),0))
        g.frame(p,ang+aa+pi/2)
        wslot=max(.204,sqrt((rx*sin(aa))**2+(ry*cos(aa))**2)*sin(step/2)-w-.015)
        g.arch(0,0,z1-.502,wslot,.678,trim,.254,.868,10,.02)
        g.box((0,.008,z1+.383),(2*wslot+.477,.99,.516),body)
        if not simple:
            g.rod((-wslot,.16,z0+.725),(wslot,.16,z0+.725),.034,'Wrought',5)
    step=(z2-z1)/10
    for i in range(10):
        z=z1+i*step;dr=[.02,.148,.249,.123,.153,.156,.136,.141,.077,.017][i]
        g=get(z+step)
        campana_ring(g,code,k,z,z+step-.009,dr,dr+.041,trim if i in (1,2,8) else body,1.113,n*3)
    # Trisagion wraps the stone collar in three interleaving courses.
    for row in range(3):
        m=smalt((['efd184','e0be7c','f6dec0'] if code=='N' else ['f5c341','ac301d','e67428'])[row])
        for i,s in enumerate('SANCTUS·'*3):
            a=(i-3.277+row*1.2)*T/24-pi/2
            z=z1+1.008+row*1.281+.589*sin(a+.437*row)
            g=get(z+(.854 if code=='G' else .23),i)
            p=points2(x,y,ang,bellpoint(code,k,a,z,.23))
            g.frame(p,ang+a+pi/2)
            g.sphere((0,-.008,0),(.541,.14,.526),body,8,4,.126)
            initial(g,s,0,-.216,0,.691,m,.127,.159*cos(a),.948)
    for i,a in enumerate(circle(n)):
        g=get(z2+(.141 if code=='G' else -.15),i)
        g.sphere(bellpoint(code,k,a,z2-.066,.023),(.211,.253,.287),trim,6,5,.087)
def campaniles(code,frame=0,simple=False,lower=True,which=(0,1,2,3)):
    label,ang,where,n,body,trim,smoke=CASES[code]
    for k in which:
        apostle,x,y,h=where[k]
        cat='05 • '+label+'/01   '+apostle
        note('Campanar',apostle)
        c=Course(apostle+' · torre',cat,frame)
        if lower:belllower(c,code,k,simple);c.build()
        belfry(c,code,k,simple);c.build()


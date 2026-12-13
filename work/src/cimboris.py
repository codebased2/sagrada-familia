"""Six crossing and apse lanterns. Coordinates measured in geometry/survey/lanterns.csv.
Panel shapes derived from the exposed Mary panel in Ingenia 81, alternating M/W
built with actual voids. Each rib and each row of sandstone bedding is a cut solid.
All heights in metres. Courses between photograph dates are interpolated."""
from cranes import *
from random import Random
from functools import lru_cache
CT='08 • Cimboris'
OBRES=CT+'/08   Grua i cistelles'
LLETS=CT+'/07   Coronaments'
PARTS={'M':'Mare de Déu','X':'Jesucrist','A':'Mateu','J':'Joan','K':'Marc','L':'Lluc'}
ORDER='MXAJKL'
GR={k:CT+'/%02d   '%(i+1)+PARTS[k] for i,k in enumerate(ORDER)}
XY={'X':(.041,-.015),'M':(.121,23.555),'A':(-11.192,-11.189),'J':(11.276,-11.222),'K':(-11.123,11.273),'L':(11.367,11.188)}
EV='AJKL'
N={k:8 if k in EV else 12 if k=='X' else 14 for k in ORDER}
Z_M=(60.,63.75,67.45,71.03,74.53,77.90,81.14,84.21,87.21,90.09,92.83,95.42,97.87,100.21,102.39,104.50,106.52,108.53,110.62,112.83)
Z_E=(73.95,77.47,80.74,83.87,86.82,89.89,92.92,95.91,98.83,101.66,104.41,107.09,109.68,112.19,114.64,116.94,119.11,121.03)
Z_X=(85.,90.16,95.27,100.34,105.36,110.31,115.26,120.14,125.85,129.87,135.,139.50,142.50)
HEIGHT={k:Z_E if k in EV else Z_X if k=='X' else Z_M for k in ORDER}
# Low-level panel carrier in the foreground. Offsite fabrication, gap below spreader.
M_LIFT=6
M_FACE=2
TIME={'M':[1015.5,1018.,1021.,1023.,1025.,1027.,1044.,1052.6,1053.7,1054.8,1056.1,1057.3,1058.5,1059.8,1061.,1063.,1065.,1067.,1068.3],
   'X':[1048.7,1054.,1059.,1064.,1068.,1108.,1122.,1136.,1148.,1157.,1168.,1178.]}
for code,off in zip(EV,[3.84,4.19,.71,.011]):
    TIME[code]=[1018.+off,1023.+off,1032.+off,1042.+off,1047.+off,1052.+off,1056.+off,1059.+off,
        1062.+off,1064.+off,1068.+off if off<2 else 1109.+off,1107.+off*1.66,1110.+off*1.69,1113.+off*1.86,1115.+off*2.31,1117.+off*2.37,1119.+off*2.38]
TIME['X'][5:]=[1118.,1127.,1130.,1145.,1161.,1177.,1198.]
for k in EV: TIME[k]=[t+9. if t>=1107 else t for t in TIME[k]]
TIME['L'][11:]=[1076.,1086.,1100.,1116.,1117.,1119.]
TIME['K'][11:]=[1077.,1092.,1116.,1118.,1120.,1123.]
TIME['A'][10:]=[1114.,1117.,1122.,1128.,1131.,1138.,1144.]
TIME['J'][10:]=[1116.,1119.,1125.,1131.,1135.,1141.,1145.]
def phase(k,i):
    # Corners at zero on the two large towers. Angles in the church plan.
    return ((i if k in EV else i+.5)*T/N[k])
def latest(k,j,i):
    a=TIME[k][j]
    if k=='M' and j==M_LIFT and i==M_FACE:return 1044.
    if k=='X' and j==8:return 1144.916+.0068*((i+3)%12)
    if k=='X' and j==9:return 1155.08+.523*((i-1)%12)
    if k=='X' and j==11:
        if i==8:return 1198.
        return 1178.069+((i-2)%12)*.237
    n=N[k]
    rank=(i-j*3-1)%n
    if k=='M' and j==M_LIFT:return 1027.86+rank*.067
    if j==0:s=1.45
    else:s=min(1.81,max(.611,(a-TIME[k][j-1])*.802))
    return a-s*(1.-(rank+1.)/n)
def radius(k,z):
    if k=='M':
        if z<55:return prop(z,[(31.,10.31),(44.,10.19),(49.,9.68),(55.,9.05)])
        t=(z-80.)/20.
        return 7.403-1.842*t-.421*t*t
    if k=='X':
        return prop(z,[(47.,12.92),(60.,11.94),(68.,11.657),(72.,11.346),(79.,10.32),(85.,9.389),(90.,9.181),
             (95.,8.974),(100.,8.766),(105.,8.486),(110.,8.157),(115.,7.774),(120.,7.326),(125.,6.827),(130.,6.265),
             (135.,5.625),(140.,4.93),(142.5,4.55),(147.8,3.935),(155.5,3.17)])
    # The long straight piers give way to eight parabolic bays.
    if z<74.:return 3.864
    t=z-74.
    return 3.864-.01165*t-.000468*t*t-.0000043*t**3
def rib(k,z):
    return remap(z,65,113,.169,.108) if k=='M' else remap(z,91,145,.301,.204) if k=='X' else remap(z,79,122,.211,.138)
def radial(k,z):
    r=radius(k,z);d=rib(k,z)
    return r-d,(r+d)*cos(pi/N[k]),(r+d)*sin(pi/N[k])
@lru_cache(None)
def stones():
    # Sedimentary bands cross a course, the granite arris is separately dressed.
    out=[]
    for i,c in enumerate(('b5a18e','cfb396','bca58c','a99480','c4b4a3','dbb995','bfa38b','c5af9a','cebfab','b29f8b','e4caa8','b8a390')):
        out.append(pbr('Pedra tesada • veta %02d'%(i+1),c,['sandstone_blocks_05','white_sandstone_blocks_02','sandstone_cracks'][i%3],1.862+i*.094,.562,.0197,.718,.423,.00327))
    return out
@lru_cache(None)
def arris(k):
    tone=['64819c','6d89a6','65829a','7189a3'] if k=='M' else ['9e7966','ab816a','936b5a','967866'] if k=='X' else ['856a72','77636e','796673','786870']
    return tuple(pbr('Aristons • '+s,s,'granite_wall',.921,.401,.022,.724,.566,.00441) for s in tone)
@lru_cache(None)
def panels_glass(k):
    tint='233642' if k=='M' else '273137' if k in EV else '382623'
    a=mat('Finestra • '+PARTS[k],tint,.134,.288)
    bs=a.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Coat Weight'].default_value=.63;bs.inputs['Coat Roughness'].default_value=.081
    return a
def record(k,j,i):
    top=HEIGHT[k][j+1];ang=phase(k,i)
    r=radius(k,top);x,y=XY[k]
    return polar(x,y,top,r,ang),ang+pi/2
@lru_cache(None)
def backs():
    # Honed inside face. A complete texture with small fossils has no other
    # blocks, stones or joints printed on it. The unit selection, dip and
    # bedding differ from course to course.
    skins=[]
    for k,c in enumerate(['c7b297','b7a087','b8a68e','c1af9c','d3c6ae','ad9982','cbb191','baa28a','b4a895','bb9f83','b19a84','d4be9f']):
        mp=['rock_face_03','sandstone_cracks','grey_plaster_02'][k%3]
        m=pbr('Revers • pedra serra %02d'%k,c,mp,1.058+.0893*(k%5),.259 if k%3==1 else .347,.00447,.711,.332,.00249)
        nt=m.node_tree;ps=nt.nodes.get('Principled BSDF')
        co=nd(nt,'ShaderNodeTexCoord',-2185,771).outputs['Object']
        sediment=nd(nt,'ShaderNodeMapping',-1996,774);edge(nt,co,sediment.inputs[0])
        sediment.inputs['Location'].default_value=(k*.218,k*.712,k*.362)
        sediment.inputs['Rotation'].default_value=(.041,.037*(k%7-3),.0)
        sediment.inputs['Scale'].default_value=(4.33,4.57,9.671+.37*k)
        vein=noise(nt,sediment.outputs['Vector'],1.36,-1751,703,4.33,.68,.216)
        tint=ramp(nt,vein,[(.134,(.291,.216,.136)),(.364,(.636,.559,.443)),(.491,(.818,.777,.723)),(.53,(1.135,1.065,1.001)),(.701,(.674,.62,.6)),(.818,(.473,.347,.291))],-1506,736)
        base=ps.inputs['Base Color'].links[0].from_socket
        veins=mix(nt,base,tint,'MULTIPLY',.232,587,216)
        flecks=noise(nt,co,142.73,-669,-1001,2.6,.692,.277)
        fossil=ramp(nt,flecks,[(.211,(.17,.135,.12)),(.316,(.32,.28,.24)),(.422,(.987,.91,.86)),(.637,(1.14,1.09,1.06)),(.771,(1.982,1.919,1.81))],-447,-1046)
        pore=nd(nt,'ShaderNodeBump',671,-318)
        pore.inputs['Strength'].default_value=.713
        pore.inputs['Distance'].default_value=.00253
        edge(nt,fossil,pore.inputs['Height'])
        edge(nt,ps.inputs['Normal'].links[0].from_socket,pore.inputs['Normal'])
        edge(nt,pore.outputs['Normal'],ps.inputs['Normal'])
        dust=nd(nt,'ShaderNodeAttribute',311,819);dust.attribute_name='Sorra de tall'
        dry=mix(nt,veins,fossil,'MULTIPLY',.517,461,351)
        edge(nt,mix(nt,dry,(.179,.149,.118,1.),'MULTIPLY',dust.outputs['Fac'],712,386),ps.inputs['Base Color'])
        skins.append(m)
    return tuple(skins)
def stonework(k,j,i,detail=False):
    # Geometry in the hoisting frame. Origin is the top centre of the panel.
    # Slightly hollow faces and a flaring arris on the two sides of each bay.
    Z=HEIGHT[k];lo,hi=Z[j],Z[j+1];dz=hi-lo
    n=N[k];g=Geo();R=radius(k,hi)
    rng=Random(7883+ORDER.index(k)*10191+83*i+1927*j)
    depth=.452 if k=='X' else .298
    signature=1 if (j+(k=='X'))%2 else -1
    def pt(u,v,d=0.):
        z=lo+dz*v;r0,r1,W=radial(k,z)
        return u*W,R-r0-(r1-r0)*abs(u)**1.967+d,z-hi
    def block(x0,x1,y0,y1,b,t,m,d=0.,offset=.0024):
        sk=min(offset,.24*(min(x1-x0,y1-y0)))
        if detail or (k=='M' and 4<=j<=10 and 1<=i<=5):
            from rustic import chipped
            if chipped(g,pt,x0,x1,y0,y1,b,t,m,d,depth,sk,dz,radial(k,lo)[2],k,j,i,detail):return
        p=[(x0+sk,b),(x1-sk,b),(y1-sk,t),(y0+sk,t)]
        g.add([pt(u,v,h) for h in [d,depth] for u,v in p],faces_box,m)
    width=.169 if k in EV else .166 if k=='M' else .203
    if k=='X' and j>=8:width*=1.-.043*(j-7)
    u0=.302 if k in EV else .313 if k=='M' else .359
    length=.742 if k in EV else .76
    def bands(v):
        t=v if signature>0 else 1.-v
        l=min(.056,.201/dz);h=1.-l
        a=width*clamp((length-t)/(.77-l))
        b=width*clamp((t+length-1.)/(.77-l))
        if t<l:a=0
        if t>h:b=0
        return [(-.873,-u0-a),(-u0+a,-b),(b,u0-a),(u0+a,.873)]
    parts=max(6,round(dz/.438))
    row=sorted(set([i/parts for i in range(parts+1)]+[length,1.-length,min(.056,.201/dz),1.-min(.056,.201/dz)]))
    heroBack=(k=='X' and j>=9 and detail)
    mats=backs() if heroBack else stones();cols=arris(k)
    course=[]
    for count,(b,t) in enumerate(zip(row,row[1:])):
        if t-b<.0001:continue
        slip=min((.00396+.0017*sin(count*2.677+j*.771) if heroBack else .0039)/dz,(t-b)*.11)
        vb=b+slip;vt=t-slip
        m=rng.choice(mats)
        g0=rng.uniform(-.0021,.0021)
        bot=bands(vb);top=bands(vt)
        if b>.0:course.append(b)
        for part,(lower,upper) in enumerate(zip(bot,top)):
            x0,x1=lower;y0,y1=upper
            front=g0+rng.uniform(-.0018,.0018)
            if heroBack:
                # Inset pointing behind vertical joints and just inside the
                # dressed reveal. Bridge every longitudinal slit. The interior
                # is opaque at all angles, even along the tangent of the stone.
                margin=.0043
                a=max(.0,b-.0021);u=min(1.,t+.0021)
                g.panel([pt(x0-margin,a,depth-.0284),pt(x1+margin,a,depth-.0284),
                    pt(y1+margin,u,depth-.0284),pt(y0-margin,u,depth-.0284)],'796a58')
                if part in [0,3]:
                    sign=1 if part else -1
                    g.panel([pt(v*sign,w,depth-.074)for v,w in [(.864,a),(1.018,a),(1.018,u),(.864,u)]],'7c5540')
            splits=2 if part in (0,3) and k=='X' and rng.random()<.688 else 1
            for o in range(splits):
                c=blend(x0,x1,o/splits);d=blend(x0,x1,(o+1)/splits)
                e=blend(y0,y1,o/splits);f=blend(y0,y1,(o+1)/splits)
                block(c,d,e,f,vb,vt,rng.choice(mats) if rng.random()<(.717 if heroBack else .28) else m,front,min(.00268,.0034/radial(k,lo)[2]))
            # Mortar at all bedding faces. Stop before the triangular reveal.
            if b>.0:
                rr=bands(b+.00001)[part];ll=bands(b-.00001)[part]
                h=max(rr[0],ll[0]);y=min(rr[1],ll[1])
                if h<y:g.panel([pt(h,b-.009,.012),pt(y,b-.009,.012),pt(y,b+.009,.012),pt(h,b+.009,.012)],'897c6b')
        for sign in (-1,1):
            col=rng.choice(cols)
            # Hand-pecked rustication. Chips at different depths break the silhouette.
            rough=9 if detail else 4
            vs=[blend(vb,vt,k0/6) for k0 in range(7)] if detail else [vb,(vb+vt)*.5,vt]
            line=[]
            for v in vs:
                track=[]
                for ix in range(rough+1):
                    q=ix/rough
                    u=sign*blend(.869,.997,q)
                    d=-(.017+.061*q+rng.uniform(-.009,.037))
                    if k=='X':d-=.096*q
                    if detail and ix not in [0,rough]:v1=v+min(.010,(vt-v)*.14)*rng.uniform(-1,1)
                    else:v1=v
                    track.append(pt(u,v1,d))
                line.append(track)
            for low,high in zip(line,line[1:]):
                for m1 in range(rough):
                    a,c=low[m1:m1+2];d,e=high[m1:m1+2]
                    g.panel([a,c,e],col);g.panel([a,e,d],col if rng.random()<.642 else rng.choice(cols))
                for p in [0,-1]:
                    g.panel([low[p],high[p],(high[p][0],high[p][1]+depth+.07,high[p][2]),(low[p][0],low[p][1]+depth+.07,low[p][2])],col)
            for l in [line[0],line[-1]]:
                for a,c in zip(l,l[1:]):g.panel([a,c,(c[0],c[1]+depth+.07,c[2]),(a[0],a[1]+depth+.07,a[2])],col)
    # Steel tendon ducts and bearing plates at the interface of successive panels.
    for s in (-1,1):
        for x in ([.624,.782] if k=='X' or detail else [.693]):
            pp=V(pt(s*x,1.,.149))
            g.box(pp,(.161,.162,.022),'Steel')
            g.rod(pp,pp+V((.0,.0,.108)),.022,'Steel',7)
            g.rod(pp,pp+V((.0,.0,.038)),.041,'Cable',6)
    return g,pt,bands

def frame_for(k,z,q):
    # Local centre of a dressed stone course.
    x,y=XY[k];return polar(x,y,z,radius(k,z),q),q+pi/2
def lanterns(first=1013,last=1140,flags=None):
    selection=ORDER if not flags else flags
    hook=None
    for k in selection:
        note('Paquets de pedra',PARTS[k])
        nr=N[k]
        for j,(a,b) in enumerate(zip(HEIGHT[k],HEIGHT[k][1:])):
            if min(latest(k,j,i) for i in range(nr))>last+1.:continue
            for i in range(nr):
                when=latest(k,j,i)
                if when>last+1.:continue
                on=when>first-.42
                pick=k=='M' and j==M_LIFT and i==M_FACE and on
                detail=pick or (k=='M' and 4<=j<=6 and 0<=i<=5 and first<1045) or (k=='X' and j>=10 and first<1200)
                g,pt,bands=stonework(k,j,i,detail)
                p,az=record(k,j,i)
                title='%s   %02d / %02d'%(PARTS[k],j+1,i+1)
                # Pointing-up and pointing-down openings share one concealed
                # glazing frame, installed a few days after the row is set.
                glass=Geo(p,az)
                matg=panels_glass(k)
                deep=.405 if k=='X' else .244
                # The actual reveal follows the margins of the M and W section.
                sig=(j+(k=='X'))%2
                end=min(.056,.201/(b-a))
                length=.742 if k in EV else .76
                for index in range(3):
                    centre=index==1
                    y=end if bool(sig)!=centre else 1.-end
                    tip=(length if y<.5 else 1.-length)
                    pairs=bands(y+(.00001 if y<.5 else -.00001))
                    left=pairs[index][1];right=pairs[index+1][0]
                    middle=(left+right)*.5
                    width=(right-left)*.5
                    points=[(left-.012,y),(right+.012,y),(middle,tip)]
                    glass.panel([pt(x0,y0,deep) for x0,y0 in points],matg)
                    for l,r in zip(points,points[1:]+points[:1]):
                        glass.rod(pt(*l,deep-.012),pt(*r,deep-.012),.021,'Steel',6)
                    for w in [.316,.678]:
                        h=blend(y,tip,w)
                        span=width*(1.-w)
                        glass.rod(pt(middle-span,h,deep-.006),pt(middle+span,h,deep-.006),.011,'Cable',6)
                glass.make('Finestral • '+title,GR[k],None if when+3.91<=first else round(when+3.91))
                if k=='X' and j==11 and i==8 and first==1162:continue
                if pick:
                    from viatge import hero
                    hook=hero(g,pt,p,az,k,j,i,first,last)
                    continue
                ob=g.make('Panell • '+title,GR[k],None if not on else ceil(when-.00001),bevel=.0047 if detail else 0.)
                ob.location=p;ob.rotation_euler.z=az
                if detail and k=='X' and j in (10,11) and i in (7,8,9):
                    from patines import limestone
                    limestone(ob,'X%d.%d'%(j,i))
                if on:
                    # Compress days into one exposure. At the last fraction of
                    # each move the bedding shim lifts clear on a vertical line.
                    z=V((0.,0.,1.))
                    drift=V((cos(phase(k,i)),sin(phase(k,i)),0.))
                    at=ceil(when-.00001)
                    # Masons adjust the small bedding shims off-shutter. Cells in
                    # the wide timelapse are photographed after the crane leaves.
                    # Hero loads remain connected to their winch on every frame.
                    anim(ob,'location',[(at-.595,V(p)+z*.074+drift*.003),(at-.336,V(p)+z*.012),(at-.211,V(p))])
                    ob['course']=j;ob['course_top']=b;ob['face']=i
    return hook
def drum_face(g,k,n,i,b,t,l=.001,pitch=None):
    q=phase(k,i)
    # Local height and offsets projected into the true parabolic shaft.
    x,y=XY[k]
    g.frame((x,y,0),q+pi/2)
    def P(u,z,d=0.):
        rb,rc,W=radial(k,z)
        return u*W,-rb-(rc-rb)*u*u+d,z
    return P
def bases(first,last):
    # Apse lantern emerging from the upper gables. Through base up to the
    # springing of the tensioned blocks. Mortar bands, blue-grey arrises.
    rng=Random(374)
    for k in ORDER:
        cat=GR[k]
        base=HEIGHT[k][0]
        nr=N[k]
        z0=35.891 if k=='M' else 43.52 if k in EV else 47.224
        so=59.72 if k=='M' else 72.379 if k in EV else 82.99
        zstep=7.456 if k=='M' else 7.481 if k in EV else 8.876
        levels=np.linspace(z0,so,round((so-z0)/zstep)+1)
        g=Geo()
        for i in range(nr):
            P=drum_face(g,k,nr,i,z0,base)
            def grid(a,b,h,H,m,d=0.,th=.421):
                g.add([P(u,z,dx) for dx in [d,d+th] for u,z in [(a,h),(b,h),(b,H),(a,H)]],faces_box,m)
            wood=panels_glass(k)
            for j,(bottom,top0) in enumerate(zip(levels,levels[1:])):
                gap=top0-bottom
                if k=='M':w=.433 if j<2 else .242
                elif k=='X':w=.627
                else:w=.514
                grid(-.936,.936,bottom,top0+.004,wood,.307,.046)
                for tile in range(17):
                    h=bottom+gap*(tile+.005)/17;H=bottom+gap*(tile+.997)/17
                    if tile==0:grid(-1,1,h,H,rng.choice(stones()))
                    else:
                        for s in [-1,1]:
                            grid(w*s,s,h,H,rng.choice(stones()))
                            grid(.58*s,.86*s,h,H,rng.choice(stones()),-.137,.169)
                    if tile<2:grid(-w,w,h,H,rng.choice(stones()),.011)
                for s in [-1,1]:
                    g.rod(P(s*w,bottom,.034),P(s*w,top0-1.189,.034),.082,HNY,10)
                    g.rod(P(0.,top0),P(s*w,top0-1.189),.118,LIT,10)
                    g.prism([P(.0,top0),P(s*w,top0),P(s*w,top0-1.189)],(0,.357,0),rng.choice(stones()))
                    g.rod(P(0.,top0),P(s*w*.81,top0+.618),.061,LIT,8)
                    if k=='M':
                        g.rod(P(s*.916,bottom,-.046),P(s*.916,top0,-.046),.127,arris('M')[1],8)
                if k not in EV:
                    for u in [-.311,-.162,0.,.162,.311]:g.rod(P(u,bottom,.24),P(u,top0,.24),.059,BONE,7)
                # Sandstone ribs with six joints per bay bend toward the crossing.
                for l in range(11):
                    a=blend(bottom,top0,l/11.);b=blend(bottom,top0,(l+.996)/11.)
                    g.rod(P(1.,a,.091),P(1.,b,.091),.433 if k in EV else .456,rng.choice(stones()),10)
            grid(-1.,1.,so,base,rng.choice(stones()))
            if k in EV:
                # Small red crosses and rosettes at the heads of the eight ribs.
                hi=base-.839
                c=P(0,hi,-.367)[1]
                g.prism([(-.417,c,hi+.082),(.0,c,hi-.937),(.417,c,hi+.082),(.384,c,hi+.738),(-.384,c,hi+.738)],(0.,.411,.0),HNY)
                for r in range(4):
                    a=r*pi/2
                    def st(u,v,depth=-.041):return (sin(a)*u+cos(a)*v,c+depth,hi+cos(a)*u-sin(a)*v)
                    for frac,m in [(1.,'ead5a9'),(.814,'912e25')]:
                        q=[st(u*(.8 if r%2 else (1 if r==0 else 1.416)),v*frac,-.059+.029*frac) for u,v in [(.057,0),(.214,.067),(.363,.104),(.484,0),(.363,-.104),(.214,-.067)]]
                        g.prism(q,(.0,.036,.0),m)
                for s in [-1,1]:
                    for u in [-1,1]:
                        g.sphere((s*.206,c-.032,hi+u*.208),(.072,.02,.072),'Brass',9,5)
            elif k=='M':
                for s in [-1,1]:
                    for r in range(5):
                        g.rod(P(0,base-.115),P(.052*s*r,base-.933),.09,arris('M')[2],8,.145)
            if k=='X':
                for s in [-1,1]:
                    g.beam(P(.894*s,47.724),P(.641*s,74.403),.704,.906,HNY)
                    g.beam(P(.641*s,74.403),P(0.,82.872),.547,.887,HNY)
        g.frame()
        x,y=XY[k]
        for z in (levels[1:-1] if k=='X' else levels[1:]):
            g.cyl(x,y,z-.259,z-.012,radius(k,z)-.127,'Concrete' if 'Concrete' in SURF else 'Basalt',nr)
        g.make('Cimbori inferior • '+PARTS[k],cat)
def ties(first,last):
    g=Geo()
    for k in EV:
        at=1036 if k in 'LK' else 1043
        x,y=XY[k];L=hypot(x,y);a=atan2(y,x)-pi/2
        g.frame((0,0,85.),a)
        r=radius('X',85.)-.113;end=L-radius(k,85.)+.486
        g.box((0,(r+end)*.5,-.146),(2.175,end-r,.396),'Basalt')
        for s in [-1,1]:
            g.box((s*1.076,(r+end)*.5,.338),(.169,end-r,.867),LIT)
            for h in [.742,.938,1.173]:
                g.rod((s*1.076,r,h),(s*1.076,end,h),.038,'Steel',7)
            for j in range(7):
                d=blend(r,end,j/6)
                g.cyl(s*1.076,d,.623,1.176,.042,'Steel',7)
            g.beam((s*.72,r,-3.57),(s*.72,end,-.31),.215,.216,LIT)
        g.make('Passera • '+PARTS[k],CT+'/06   Passeres',None if at<=first else at)
        g=Geo()
def spine(first,last):
    # Central spiral in post-tensioned sandstone. Leave the eye open for the lift.
    x,y=XY['X']
    g=Geo((x,y,0.))
    for j,(a,b) in enumerate(zip(Z_X,Z_X[1:])):
        if TIME['X'][j]>last:break
        if j==11 and first==1162:continue
        steps=round((b-a)/.174)
        for i in range(steps):
            t0=blend(a,b,i/steps);t1=blend(a,b,(i+1)/steps)
            u=T*(t0-85.)/6.0
            g.sector(0,0,u,u+T/34.,1.277,2.397,t0-.165,t1-.131,rng_stair(i),2)
            g.rod(polar(0,0,t0,2.24,u),polar(0,0,t0+.987,2.24,u),.022,'Steel',5)
            g.rod(polar(0,0,t0+.987,2.24,u),polar(0,0,t1+.987,2.24,u+T/34),.039,'Steel',6)
        g.cyl(0,0,a,b,1.294,'Glass',24)
        g.make('Nucli de l’escala • tram '+str(j+1),GR['X'],None if TIME['X'][j]<=first else TIME['X'][j])
        g=Geo((x,y,0.))
def rng_stair(i):return stones()[(i*7+3)%12]


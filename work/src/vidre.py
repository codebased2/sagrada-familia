"""Glass and daylight. Rays through leaded windows are filtered by the visible panes."""
from passio import *
from instants import lateral,volta,altell
from mathutils import Euler
WINDOWS='07 • Llum/01   Vitralls i trifori'
VAULTS='07 • Llum/02   Voltes'
COLUMNS='07 • Llum/03   Bosc'
CHANCEL='07 • Llum/04   Altar'
CONSTRUCTION='07 • Llum/05   Estructura'
PEOPLE='07 • Llum/06   Visitants'
NAVE_X=[-15.,-7.5,7.5,15.]
NAVE_Y=[-48.75,-41.25,-33.75,-26.25,-18.75]
def lampglass(name,file=None,tint='efe7cc',power=2.1,saturation=1.04,trans=.754,phase=0,hue=.5,rich=False):
    matname='Vitrall • '+name
    if D.materials.get(matname):return D.materials[matname]
    m=mat(matname,tint,.34)
    nt=m.node_tree;nt.nodes.clear()
    path=nd(nt,'ShaderNodeLightPath',-1110,379)
    col=srgb(tint)
    if file:
        raw=pic(nt,file,-1280,-94)
        raw.extension='EXTEND'
        hs=nd(nt,'ShaderNodeHueSaturation',-972,-103)
        edge(nt,raw.outputs[0],hs.inputs['Color']);hs.inputs['Saturation'].default_value=saturation
        hs.inputs['Value'].default_value=1.011 if rich else 1.287
        hs.inputs['Hue'].default_value=hue
        col=hs.outputs[0]
        if rich:
            gam=nd(nt,'ShaderNodeGamma',-742,-134)
            gam.inputs['Gamma'].default_value=1.224
            edge(nt,col,gam.inputs[0]);col=gam.outputs[0]
        if phase:
            co=mix(nt,(.764,.805,.872,1.),col,'MIX',1.,-711,-363)
            anim(co.node.inputs[0],'default_value',[(1,0.),(phase,0.),(phase+8,1.),(1440,1.)])
            col=co
    # Thick glazed light. The camera sees modulated luminance and shadow rays carry the transmitted color.
    emit=nd(nt,'ShaderNodeEmission',-122,426)
    if file:edge(nt,col,emit.inputs['Color'])
    else:emit.inputs[0].default_value=col
    emit.inputs[1].default_value=power
    glass=nd(nt,'ShaderNodeBsdfTransparent',-236,141)
    passed=mix(nt,(.025,.018,.013,1),col,'MIX',trans,-499,139)
    edge(nt,passed,glass.inputs[0])
    comb=nd(nt,'ShaderNodeMixShader',132,238)
    ray=path.outputs['Is Camera Ray']
    if rich:
        w=nd(nt,'ShaderNodeMath',-142,741);w.operation='MAXIMUM'
        edge(nt,ray,w.inputs[0]);edge(nt,path.outputs['Is Glossy Ray'],w.inputs[1])
        ray=w.outputs[0]
    edge(nt,ray,comb.inputs[0])
    edge(nt,glass.outputs[0],comb.inputs[1]);edge(nt,emit.outputs[0],comb.inputs[2])
    edge(nt,comb.outputs[0],nd(nt,'ShaderNodeOutputMaterial',441,248).inputs[0])
    m.cycles.emission_sampling='NONE'
    return m
@lru_cache(None)
def baymesh(sign,variant=0,subset=0,relief=False):
    cold=sign==1;key='nativity' if cold else 'passion'
    A=np.load(BASE/'photography'/(key+('_relief.npz' if relief else '_lights.npz')))
    if relief:
        off=([.496,.495,.502,.523,.561] if not cold else [.5,.531,.491,.476,.416])[variant]
        glass=lampglass(key+' • encaix '+str(variant),BASE/'photography/raw'/('197452338.jpg' if cold else '197452848.jpg'),
                   power=(2.637 if cold else 1.973)*[1.246,.917,1.,1.155,1.053][variant],trans=.729,phase=857+((4-variant)%4)*15+(0 if cold else 11),saturation=1.114,hue=off,rich=True)
    else:glass=lampglass(key+' • '+str(variant),BASE/'photography/raw'/('197452338.jpg' if cold else '197452848.jpg'),power=3.37+variant*.513,trans=.791,phase=858+variant*22+(0 if cold else 11))
    me=D.meshes.new('55 obertures • '+key+' '+str(variant))
    ind=A['m']<2 if subset==1 else A['m']>=2 if subset==2 else np.ones_like(A['m'],dtype=bool)
    faces=A['f'][ind]
    idx,tri=np.unique(faces,return_inverse=True)
    verts=A['v'][idx].copy()
    if relief:
        # Shallower rebate in the upper boss and the radiating petals.
        # They take light at much steeper angles than the lower groups.
        height=verts[:,2];depth=verts[:,1]
        factor=np.interp(height,[0,4.87,7.031,9.667,12.551],[1,1,.771,.422,.314])
        depth*=np.where(depth>0,factor,.541+.451*factor)
    me.from_pydata(verts.tolist(),[],tri.reshape(-1,3).tolist())
    from porfir import ivori
    for m in [ivori() if relief else M('Ochre'),M('Bronze'),glass,glass]:me.materials.append(m)
    me.polygons.foreach_set('material_index',A['m'][ind])
    layer=me.uv_layers.new(name='Glass survey')
    if relief and not cold and 'gent' in args:
        from ploms import glaziers
        coords=glaziers(A,variant)
    else:coords=A['uv']
    layer.data.foreach_set('uv',coords[faces.reshape(-1)].ravel())
    me.update()
    return me
def stained(cat,point,angle,sign,index=0,begin=1,subset=0,relief=False):
    ob=obj('Vila-Grau • '+('Llevant' if sign>0 else 'Ponent')+' %02d'%index,baymesh(sign,index if relief else index%3,subset,relief),cat)
    ob.location=point;ob.rotation_euler.z=angle
    show(ob,begin)
    if begin>1:drop(ob,begin,.314,3)
    return ob
def tulip(g,x,y,z,w,h,col,edgecol,inner,oct=8):
    # Double lancet. An open double-cone reveal has its throat at the glass plane.
    rings=[]
    for j,(d,size) in enumerate([(-.37,1.08),(-.26,.986),(-.082,.95),(.192,.807),(.324,.745),(.522,.723),(.653,.859),(.968,1.062)]):
        points=[]
        for i,a in enumerate(circle(2*oct)):
            v=sin(a);u=cos(a)
            xx=w*u*size*(1-.22*abs(v)**.62)
            points.append((x+xx,y+d,z+h*v*size))
        rings.append(points)
    g.strip(rings,edgecol,True,False,True)
    g.pipe(rings[0],.051,inner,5,True)
    g.panel(rings[5],col)
    for u,v in loop(oct):
        g.rod((x,y+.49,z),(x+w*u*.66,y+.49,z+h*v*.717),.021,'Bronze',5)
    return rings
def choir(g,z=14.964,depth=-1.57):
    # Curved gallery fringe. Five shallow waves between prismatic main piers.
    def point(t,d,h):return ((t-.5)*7.5,depth-.43*cos(2*T*t)-.173*cos(4*T*t)+d,z+h-.11*sin(2*T*t))
    g.strip([[point(t,0,0),point(t,.242,-.543),point(t,.722,-.923),point(t,1.716,-.992),point(t,2.101,.177),point(t,.145,.29)] for t in np.linspace(0,1,33)],'Granite • quartz')
    for i in range(24):
        p=point(i/24,.16,.169);q=point(i/24,.16,1.472)
        g.rod(p,q,.029,'Bronze',6)
        if i%4==0:g.rod(p,q,.067,'Brass',7)
    for h in [.46,1.416,1.516]:
        g.pipe([point(i/48,.167,h) for i in range(49)],.044 if h<1.5 else .059,'Bronze',7)
    for j in range(4):
        t=(j+.5)/4;p=point(t,.578,-.893)
        g.cyl(*p[:2],p[2]-.109,p[2]+.158,.176,'Brass',12)
        g.cyl(*p[:2],p[2]-.124,p[2]-.11,.121,mat('Canelobre','fff1bd',.264,.2,6.32),12)
def windowframe(g,high=True):
    # Pairs of flutes and perforated sandstone collars shelter the coloured glass.
    for s in (-1,1):
        for j in range(6):
            t=j/6;z=1.42+12.54*t
            g.box((3.168*s,.275,z+1.068),(1.198,.783,2.14),PAS)
            for x0,th in [(2.717,.134),(3.254,.326),(3.634,.224)]:
                g.cyl(x0*s,-.051,z,z+2.147,th,LIT,9,th*1.094 if j%2==0 else th*.948,.144*j)
            if j in (1,3,5):
                g.cyl(3.278*s,-.157,z-1.06,z+.141,.139,PAS,9,.467)
                g.cyl(3.278*s,-.157,z+.14,z+.678,.47,LIT,9,.064)
                g.sphere((3.278*s,-.512,z+.187),(.131,.115,.232),smalt('f4c375'),8,6)
    g.box((0,.171,.764),(7.538,1.221,1.536),'Granite • quartz')
    g.box((0,-.139,1.589),(7.556,.853,.267),PAS)
    g.box((0,.211,14.556),(7.526,.83,.912),LIT)
    for x in [-1.75,0,1.75]:
        g.cyl(x,-.344,0,.176,.218,'Granite • quartz',9,.188)
    if high:choir(g)
def upperwindow(g,sign,cold,phase=0,raised=False):
    glass1=lampglass('White • upper',tint='fff2da',power=3.885)
    glass2=lampglass('Clear • upper',tint='d3e3f9',power=2.947)
    accent=lampglass('Season '+str(sign),tint='63bccc' if cold else 'ff9c3d',power=2.711)
    # Each lancet ring goes all the way through the facade. Splayed panes are joined by solid webs.
    if not raised:g.box((0,.26,15.818),(7.53,.853,1.76),PAS)
    for i in range(3):
        x=(i-1)*2.328
        h=3.057 if i%2 else 2.377
        z=20.233 if i%2 else 19.615
        m=glass2 if i%2 else glass1
        g.box((x,.321,17.046 if raised else 16.812),(2.348,.742,.336 if raised else .651),PAS)
        rings=tulip(g,x,.023,z,.946,h,m,LIT,PAS,12)
        ring=rings[0]
        # Sew the curved throat to its rectangular surround without plugging it.
        for j,p in enumerate(ring):
            q=ring[j-1]
            def outside(p):
                u=p[0]-x;v=p[2]-z
                factor=1/max(abs(u)/1.186,abs(v)/(h+.344),.0001)
                return (x+u*factor,.227,z+v*factor)
            g.panel([p,q,outside(q),outside(p)],PAS)
        for s in (-1,1):
            g.rod((x+s*.961,-.096,z-h),(x+s*.88,-.13,z+h*.72),.121,LIT,7,.089)
        g.beam((x-1.41,-.073,z+h*.62),(x,-.273,z+h+1.471),.284,.34,BONE)
        g.beam((x+1.41,-.073,z+h*.62),(x,-.273,z+h+1.471),.284,.34,BONE)
        if not i%2:
            ellipse_rose(g,x,.321,23.67,.828,.804,6,accent,BONE,.114,True)
            for j,(u,v) in enumerate(loop(12)):
                q,r=loop(12)[j-1]
                g.panel([(x+u*.812,.248,23.67+v*.818),(x+q*.812,.248,23.67+r*.818),(x+q*1.428,.18,23.67+r*1.351),(x+u*1.428,.18,23.67+v*1.351)],PAS)
    for s in [-1,1]:
        g.cyl(s*3.521,.271,15.698,27.185,.472,PAS,8,.3)
        g.rod((3.448*s,-.354,17.859),(.213*s,-.44,26.142),.154,LIT,7,.267)
        g.rod((3.448*s,-.354,17.859),(3.614*s,-.916,26.638),.196,BONE,7,.297)
        g.rod((3.514*s,.29,23.744),(.117*s,.223,28.165),.323,PAS,7)
        g.rod((3.445*s,.122,24.284),(3.728*s,.531,29.533),.813,LIT,8,.093)
    for i in range(5):
        g.box((0.,.571,24.5+i*.795),(7.07-i*.613,.868,.816),PAS)
    g.box((0,.434,28.539),(7.59,1.306,1.905),LIT)
def stained_walls(intro=0,inside=False):
    c=Course('Vitralls i festejadors',WINDOWS,intro)
    for s in (-1,1):
        for j,y in enumerate(NAVE_Y):
            base=(22.533*s,y,0);rot=-pi/2*s
            f=lateral(s,j)
            a=1 if intro>=f+13 else f+13
            g=c(f+10,base,rot)
            if inside:
                from rosetons import SILL,interiorframe,pendentive
                interiorframe(g,j,s)
                g=c(altell(s,j),base,rot)
                pendentive(g,j)
            else:
                windowframe(g,False)
                g=c(altell(s,j),base,rot)
                choir(g,depth=-6.791)
                g.box((0.,-3.486,14.578),(7.5,6.626,.823),LIT)
            point=(base[0],y,SILL if inside else 1.621)
            if intro<840:
                stained(WINDOWS,point,rot,s,j,a,1)
                # Individual glazed lights are fitted later. For years there is
                # daylight through the empty mullions and no coloured bounce.
                stained(WINDOWS,point,rot,s,j,812+3*j+2*s,2)
            else:stained(WINDOWS,point,rot,s,j,1,0,inside)
            g=c(745+j*3+2*s,base,rot)
            upperwindow(g,s,s>0,raised=inside)
        c.build()
def apex_flare(g,x,y,z,size,mat,cap,angle=0):
    g.cyl(x,y,z,z+.983*size,.209*size,mat,9,.933*size)
    for a in circle(8,angle):
        p=polar(x,y,z+.381*size,.322*size,a)
        g.rod(p,polar(x,y,z+size,size,a),.131*size,cap,6,.032*size)
    g.cyl(x,y,z+.97*size,z+1.07*size,1.016*size,cap,16)
def fruit(g,tone=0,simple=False):
    # Grape clusters, wheat sheaves and the white disk on every roof gable.
    white=smalt('fff5d5')
    rng=Random(825+tone)
    g.lathe(0,0,[(34.54,.596),(35.74,.901),(36.591,.779),(37.414,.67),(38.276,.591)],HNY,8)
    apex_flare(g,0,0,37.63,.927,PAS,LIT)
    if tone%3==1:
        mx=[smalt('d98726'),smalt('f2c35a'),smalt('ac5f27')]
        for j,a in enumerate(circle(12)):
            r=.543 if j%2 else .314
            p=polar(0,0,38.553,r*.84,a)
            q=polar(0,0,40.602-.637*r,r,a)
            g.rod(p,q,.125,mx[j%3],7,.061)
            if not simple:
                for i in range(6):
                    u,v,z=vec(p,q,(i+.31)/6)
                    g.sphere((u+.048*cos(i*pi),v,z),(.096,.108,.167),mx[(i+j)%3],7,4,.09)
        g.rod((0,-.136,40.513),(0,.136,40.513),.622,white,18)
    else:
        cols=[['9d4730','cf6331','d69629','c97f29'],['68772f','808f28','b09930','ba8c28'],['70304c','602f55','844360','9d5260'],['c04c28','ad3a20','dd7c2e','cb6732']][tone%4]
        for j in range(7):
            for i,a in enumerate(circle(7,j*.493)):
                d=.526*(1-.669*(j/6)**2)
                p=polar(0,0,38.717+.257*j,d,a)
                g.sphere(p,(.209,.216,.254),smalt(rng.choice(cols)),6 if simple else 9,4 if simple else 6,.077)
        g.rod((0,-.117,40.624),(0,.117,40.624),.517,white,18)
def naveout(intro=0,simple=False):
    c=Course('Frontons • fruits i espigues','07 • Llum/07   Cobertera',intro)
    for side in [-1,1]:
        a=side*pi/2
        for j,y in enumerate(NAVE_Y):
            base=(22.769*side,y,0.)
            f=lateral(side,j)
            # Triangulated upright fins and window voussoirs.
            for i in range(5):
                g=c(f+[2,7,11,38,42][i],base,a)
                z=i*5.811
                for s in (-1,1):
                    x=s*3.719
                    g.cyl(x,-.621,z-.041,z+5.824,.641,HNY,8,.614,pi/8)
                    g.cyl(x,-1.11,z-.081,z+5.82,.328,LIT,8,.251,pi/8)
                    g.beam((x,-.965,z+.326),(x,-.211,z+5.98),.414,.443,PAS)
                    if i%2==1:
                        g.rod((x,-.661,z+1.273),(x,-1.747,z+4.442),.275,LIT,7,.059)
                        g.cyl(x,-1.46,z+2.07,z+4.851,.173,PAS,8,.026)
                if i in [2,4]:
                    g.box((0,-.431,z+2.76),(7.59,.727,.432),LIT)
            g=c(753+2*j+2*side,base,a)
            if not simple:patch(c,755+2*j+2*side,base,a,'nave',0,-.741,17.72,2.41,5.33,.427,36,.019,.041)
            for s in [-1,1]:
                g.rod((s*3.712,-.672,24.121),(0,-.448,35.961),.392,LIT,8,.219)
                g.beam((s*3.624,-.917,24.479),(0,-.761,35.681),.299,.257,BONE)
                g.panel([(0,-.121,35.181),(s*3.447,-.19,25.118),(s*2.115,-.35,28.639)],HNY)
                for i in range(5):
                    p=vec((s*3.627,-.348,24.931),(0,-.311,36.144),(i+1)/6)
                    g.rod(p,p+V((.156*s,-.11,1.121)),.172,BONE,6,.021)
            ellipse_rose(g,0,-.608,28.737,1.38,1.379,10,'Glass',BONE,.177)
            for t in [0,pi]:
                g.rod((1.45*cos(t),-.677,29.263),(0,-.413,35.319),.152,LIT,7)
            g.cyl(0,-.045,29.599,36.666,.868,LIT,8,.538)
            g=c(800+j*3+side,base,a)
            fruit(g,j+(0 if side==1 else 3),simple)
            g=c(volta(j,side,0)+1.,base,a)
            g.box((0,3.597,30.141),(7.476,7.496,.483),LIT)
            g.box((0,4.086,30.568),(7.184,6.096,.422),BONE)
            # Ridge over central nave. Zigzag system assembled from paired gable spars.
            g=c(volta(j,side,2)+3.,base,a)
            g.box((0,11.512,37.961),(7.514,7.846,.547),LIT)
            g.box((0,13.672,33.86),(7.533,2.453,8.498),HNY)
            for s in [-1,1]:
                g.beam((s*3.779,14.463,38.321),(0,14.767,48.063),.651,.664,LIT)
                g.beam((s*3.682,13.568,36.17),(0,13.831,46.776),.354,.467,PAS)
                g.panel([(s*3.79,14.421,38.115),(0,14.421,48.),(s*.491,14.421,38.121)],'Glass')
            for q in [-.74,0,.74]:
                g.rod((q,14.02,38.123),(q*.217,14.021,46.198-abs(q)),.136,BONE,7)
            g.box((0,18.826,46.718),(7.51,7.932,.617),LIT)
            g.cyl(0,14.474,46.957,49.851,.498,LIT,7,.164)
            g.sphere((0,14.422,49.843),(.406,.416,.737),smalt('d9a237'),9,6,.106)
        c.build()


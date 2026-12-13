"""Dovella del darrer pis. Final set on the 12th level, December 2024.
Only contact and the wardrobe are reconstructed. No faces of actual site
workers are used. Moving clothes, work gloves, hard hats and harnesses."""
from elevador import *
from muntatge import board
import rostres
from performance import repeat
import json
CFG=json.loads((BASE/'guests/cota.json').read_text())
PERSONAL=CT+'/26   Equip de treball'
XWORK=CT+'/25   Últim nivell'
HEIGHT0=CFG['floor']
BED=CFG['support']
RIG=CFG['hook']
PAIR=CFG['crew']
LIFT=CFG['camins']
at0,angle0=record('X',CFG['j'],CFG['i'])
def world(x,y,z):
    return V((at0[0]+x*cos(angle0)-y*sin(angle0),at0[1]+x*sin(angle0)+y*cos(angle0),z))
def sitepath(t):
    return [prop(t,[(row[0],row[i]) for row in LIFT]) for i in range(1,5)]
def elevacio():
    rows=[]
    for t,x,y,h,a in LIFT:
        p=world(x,y,at0[2]+RIG+h)
        rows.append((t,*p,a+angle0))
    from peanca import liftarc
    arc=liftarc()
    return [q for q in rows if q[0]<=1200]+[(1200.17,*rows[next(i for i,q in enumerate(rows) if q[0]==1200)][1:])]+arc
@lru_cache(None)
def fiber12(i,label):
    blue=label=='ajustador'
    tint=['354658' if blue else '907b62','273a47' if blue else '625044','425a71' if blue else '70655a','4f413b','211f1d','242424' if blue else '3c4038','86847c' if blue else 'afa177','9e3226' if blue else 'cc732c','282421','a79571','585354'][i]
    m=mat('Tèxtil • '+label+' %d'%i,tint,.658 if i not in (4,5,6) else .56,.022)
    bs=m.node_tree.nodes['Principled BSDF'];nt=m.node_tree
    bs.inputs['Specular IOR Level'].default_value=.275
    if i in [0,1,2,7,9]:
        bs.inputs['Sheen Weight'].default_value=.127
        bs.inputs['Sheen Roughness'].default_value=.731
        bs.inputs['Roughness'].default_value=.814
    co=nd(nt,'ShaderNodeTexCoord',-1252,-457).outputs['Generated']
    soil=noise(nt,co,24.641,-1037,551,3.467,.615,.661)
    dull=noise(nt,co,7.538,-1322,97,4.813,.531,.217)
    speck=noise(nt,co,386.,-1044,-224,3,.633,.068)
    wear=mix(nt,soil,dull,'MIX',.456,-912,143)
    chalk=ramp(nt,wear,[(.167,'151520'),(.372,tint),(.55,tint),(.744,'aa9782')],-673,533)
    tailored=label in PAIR and i in (0,1,2,7,8,9,10)
    if tailored:
        from sarja import samarreta
        chalk,speck=samarreta(i,label,nt,bs)
    detail=nd(nt,'ShaderNodeAttribute',-715,162);detail.attribute_name='Plec'
    dye=mix(nt,chalk,detail.outputs['Fac'],'MULTIPLY',.701,-362,429)
    # Low-order measured irradiance for fibres, high-frequency illumination
    # and shadow from live Cycles transport. A fold remains dark at the seam.
    if label in PAIR:
        ax=nd(nt,'ShaderNodeAttribute',-523,151);ax.attribute_name='Pols · SH'
        sh=nd(nt,'ShaderNodeAttribute',-542,-297);sh.attribute_name='Fibra · SH'
        notch=nd(nt,'ShaderNodeAttribute',-544,861);notch.attribute_name='Visibilitat · SH'
        exposed=mix(nt,dye,ax.outputs['Fac'],'MULTIPLY',.934,-84,677)
        dye=mix(nt,exposed,notch.outputs['Fac'],'MULTIPLY',.612,161,573)
        facing=nd(nt,'ShaderNodeLayerWeight',-472,1117)
        raking=ramp(nt,facing.outputs['Facing'],[(.0,(.05,.05,.05)),(.51,(.18,.18,.18)),(.817,(.471,.471,.471)),(1.,(.742,.742,.742))],-147,1126)
        scatter=mix(nt,sh.outputs['Color'],raking,'MULTIPLY',1.,69,893)
        fibre=mix(nt,scatter,dye,'MULTIPLY',.729,328,863)
        bs.inputs['Emission Strength'].default_value=.369 if i in (0,1,2,7) else .118 if i in (3,5) else .047
        edge(nt,fibre,bs.inputs['Emission Color'])
        bs.location=(681,213);nt.nodes.get('Material Output').location=(984,324)
        m.cycles.emission_sampling='NONE'
    edge(nt,dye,bs.inputs['Base Color'])
    node=nd(nt,'ShaderNodeBump',-387,-371);node.inputs['Strength'].default_value=.397
    node.inputs['Distance'].default_value=.00075 if tailored else .00082
    edge(nt,speck,node.inputs['Height']);edge(nt,node.outputs[0],bs.inputs['Normal'])
    return m
@lru_cache(None)
def shell(simple=False):
    tone='e1e1da' if not simple else 'e6b94d'
    m=mat('Protecció • casc '+tone,tone,.338,.055)
    b=m.node_tree.nodes.get('Principled BSDF');nt=m.node_tree
    b.inputs['Coat Weight'].default_value=.248
    b.inputs['Coat Roughness'].default_value=.243
    co=nd(nt,'ShaderNodeTexCoord',-926,-172).outputs['Object']
    grain=noise(nt,co,180.71,-694,-371,3.274,.561,.021)
    r=ramp(nt,grain,[(.177,(.127,.127,.127)),(.779,(.467,.467,.467))],-329,656)
    edge(nt,r,b.inputs['Roughness'])
    fine=nd(nt,'ShaderNodeBump',-374,-247)
    fine.inputs['Strength'].default_value=.26;fine.inputs['Distance'].default_value=.000043
    edge(nt,grain,fine.inputs['Height']);edge(nt,fine.outputs['Normal'],b.inputs['Normal'])
    return m
def hat(g,simple=False,variant=0):
    m=shell(simple);dark=mat('Casc • escuma','29292c',.583,.067)
    buckle=mat('Casc • corretja','1e2123',.638,.107)
    strap=mat('Casc • corretja vermella','a43921',.589,.047)
    # Coordinates normalised to overall stature. Vent ribs, ridges,
    # moulded ears, ratcheting head strap, brim and chin strap.
    def rim(t,r,z):
        return V((r*.0642*cos(t),.0047+.0787*r*sin(t),z+.0031*sin(t)-.00241*cos(t)**2))
    rings=[]
    for r,z in [(1.04,.0083),(1.057,.0114),(1.017,.014),(1.014,.027),(.968,.034),(.913,.049),(.821,.061),(.694,.071),(.518,.077),(.296,.081),(.134,.083),(.019,.0837)]:
        rings.append([rim(t,r,z) for t in circle(56)])
    g.strip(rings,m,True,False,True)
    g.pipe(rings[1],.00191,m,7,True)
    g.pipe([rim(t,1.024,.0079) for t in circle(48)],.0017,dark,7,True)
    g.pipe([rim(t,.961,.0037) for t in circle(48)],.00329,dark,7,True)

    for j in range(32):
        a=pi+j*pi/32;b=pi+(j+1)*pi/32
        def brim(t,d):return V((.0677*cos(t),.0043+.0819*sin(t)-.0147*d*sin(t)**2,.0097+.0035*sin(t)-.0024*d))
        g.panel([brim(a,0),brim(b,0),brim(b,1),brim(a,1)],m)
        g.rod(brim(a,1),brim(b,1),.00132,m,6)
    for s in [-1.,1.]:
        for a in (.011,.021):
            u=a*s
            pts=[(u,.0049+.0679*sin(t),.027+.0564*cos(t)-a*.154) for t in np.linspace(-1.389,1.401,25)]
            g.pipe(pts,.0027,m,8,False)
        g.box((.0657*s,.0002,.0176),(.0057,.0281,.0143),m)
        g.box((s*.0684,.0002,.0189),(.0026,.0224,.0046),dark)
        for j in range(4):
            z=.0487-j*.0037
            g.rod((s*(.0548+.00171*j),-.003,z),(s*(.0566+.00171*j),.009,z-.0058),.00116,buckle,6)
        for d in [-1.,1.]:
            g.beam((s*.059,.006+.033*d,.009),(s*.052,-.0003,-.0291),.006,.0024,buckle)
        g.beam((s*.052,-.0003,-.0291),(s*.041,-.033,-.0491),.0069,.0022,buckle)
        g.beam((s*.041,-.033,-.0491),(0.,-.036,-.056),.0067,.0024,buckle)
        g.box((s*.0521,-.002,-.0288),(.0056,.0112,.0112),strap if s>0 else dark)
        g.rod((s*.0599,.0143,.0217),(s*.0659,.0143,.0217),.0041,'Steel',11)
    import casc
    casc.detail(g,m,rim,strap,buckle,dark,variant)
def posed(name,co,f,m,t,begin=1179,metal=None):
    me=D.meshes.new(name)
    me.vertices.add(co.shape[1]);me.vertices.foreach_set('co',np.ascontiguousarray(co[0],dtype='f').ravel())
    me.loops.add(f.size);me.loops.foreach_set('vertex_index',np.ascontiguousarray(f,dtype='i').ravel())
    me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
    if metal:
        me.materials.append(metal)
    else:
        for i in range(11):me.materials.append(fiber12(i,name))
        me.polygons.foreach_set('material_index',m.astype('i'))
        me.attributes.new('Plec','FLOAT','POINT').data.foreach_set('value',np.ascontiguousarray(t,dtype='f'))
        if name in PAIR:
            import sarja
            sarja.attach(me,name)
            cols=np.load(BASE/'qa'/'irradiance'/(name+'_bake.npz'))
            mat=np.ones((len(t),4),dtype='f')
            mat[:,:3]=cols['fibre']
            me.attributes.new('Fibra · SH','FLOAT_COLOR','POINT').data.foreach_set('color',mat.ravel())
            for key,tag in [('shadow','Visibilitat · SH'),('dust','Pols · SH')]:
                me.attributes.new(tag,'FLOAT','POINT').data.foreach_set('value',np.ascontiguousarray(cols[key],dtype='f'))
            me['environment SH']=[float(n) for n in cols['sh'].ravel()]
    me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=np.bool_))
    me.update(calc_edges=True)
    o=obj(name,me,PERSONAL)
    for i,p in enumerate(co):
        k=o.shape_key_add(name='12   %04d'%(i+begin),from_mix=False)
        if i==0:me.shape_keys.use_relative=False
        k.data.foreach_set('co',np.ascontiguousarray(p,dtype='f').ravel())
        k.interpolation='KEY_LINEAR'
    sk=me.shape_keys
    anim(sk,'eval_time',[(begin,sk.key_blocks[0].frame),(begin+len(co)-1,sk.key_blocks[-1].frame)])
    return o
def lifeline(points,sign,h):
    # Textile lanyard and small screw-gate clip. Rest length near the shoulder
    # allows the end to move independently of the two nearby vertical pipes.
    track=[]
    for pt,r in points:
        a=V(pt);b=V((-.676*sign,.57,1.714))/h
        geo=Geo();tether=[]
        for j in range(25):
            s=j/24.;swing=sin(pi*s)
            pos=a.lerp(b,s)+V((-.117*sign,.033,-.249))*swing/h
            tether.append(pos)
        for j,(u,v) in enumerate(zip(tether,tether[1:])):
            geo.rod(u,v,.00518,'Steel',7)
        geo.rod(a,a+V((0,.022,.0)),.0097,'Steel',8)
        geo.rod(a,V(r),.0094,'Steel',9)
        geo.rod(b,b-XX*.025*sign,.013,'Steel',9)
        track.append(geo.v)
    f=[(tri[0],tri[i],tri[i+1]) for tri in geo.f for i in range(1,len(tri)-1)]
    return posed('Cinta de seguretat',np.array(track),np.array(f,dtype=np.int32),None,None,metal=mat('Cinta • teixit','b89051',.67))
def technician(label):
    x,y,h,sign,portrait=PAIR[label]
    with np.load(BASE/'guests/cenyit'/(label+'.npz')) as a:
        vest=posed(label,a['co'],a['f'],a['m'],a['t'])
        vest.location=world(x,y,HEIGHT0+.002)
        vest.rotation_euler.z=angle0
        vest.scale=(h,)*3
        import ferratge
        line=ferratge.build(a,sign,h,PERSONAL)
        line.parent=vest
    show(vest,1178,1202);show(line,1178,1202)
    g=Geo()
    hat(g,sign<0,sign)
    helmet=g.make('Casc • '+label,PERSONAL,1178,1202,parent=vest)
    face=obj('Operari • '+label,rostres.visage(portrait),PERSONAL)
    face.parent=helmet;show(face,1178,1202)
    q0=None;loc=[];rot=[]
    with np.load(BASE/'guests/poses'/(label+'.npz')) as a:
        for frame,(p,r) in enumerate(zip(a['head'],a['headrot']),1179):
            gaze=prop(frame,[(1179,-.461),(1184,-.282),(1188,-.114),(1192,.082),(1195,.148),(1199,.311),(1202,.099)])
            yaw=sign*prop(frame,[(1179,.867),(1183,.739),(1186,.411),(1192,.176),(1199,.139),(1202,.428)])
            if sign<0:
                yaw+=prop(frame,[(1179,.213),(1185,.317),(1188,-.313),(1191,-.513),(1193,.203),(1195,.956),(1197,1.074),(1199,.604),(1202,.467)])
                gaze+=prop(frame,[(1179,-.113),(1189,-.196),(1192,-.086),(1194,-.191),(1197,-.377),(1200,-.063),(1201,-.074)])
            look=Matrix(r).to_quaternion()@Quaternion((.0,.0,1.),yaw)@Quaternion((1.,.0,.0),gaze)
            if q0 and q0.dot(look)<0:look.negate()
            q0=look;loc.append((frame,tuple(p)));rot.append((frame,look))
    helmet.rotation_mode='QUATERNION';anim(helmet,'location',loc);anim(helmet,'rotation_quaternion',rot)
    return vest
def platform():
    zinc,red,green,rail,tarp,white=batch()
    y,s,rust,iron,blue,cobalt,cement,foil,alert,_,_=paint()
    rng=Random(11854)
    g=Geo(world(.0,.0,HEIGHT0),angle0)
    for x in [-1.767,-.926,.0,.926,1.747]:
        g.beam((x,.431,-.182),(x,2.691,-.182),.123,.141,zinc)
        g.beam((x,.286,-1.539),(x,2.301,-.186),.071,.086,green)
    for j in range(10):
        Y=.481+j*.198
        g.box((0,Y,-.041),(3.817,.191,.082),tarp if j%4 else board(2))
        for x in [-1.767,.0,1.746]:g.cyl(x,Y,-.071,.004,.017,rail,8)
    # No horizontal tube across the insertion path. The two spotters are
    # clipped to the inboard portal at shoulder and head height.
    for sign in [-1.,1.]:
        for d in [.619,1.303]:
            x=sign*1.663
            g.cyl(x,d,-.22,3.899,.036,zinc,11)
            g.cyl(x,d,-.053,.079,.067,zinc,9)
            g.box((x,d,.023),(.241,.237,.029),iron)
            for h in [.319,1.098,1.729,2.386,3.618]:
                g.cyl(x,d,h-.031,h+.031,.068,rail,9)
                g.rod((x-.086,d,h),(x+.076,d,h),.039,iron,7)
                for a in (.0,.11,.225):
                    q=(x,d+a,h-.031)
                    g.box(q,(.022,.074,.031),green)
            for x0 in [x-.086,x+.086]:g.cyl(x0,d-.089,.018,.046,.016,rust,6)
            g.rod((x,d,1.049),(x+sign*.938,d+.739,1.049),.026,rail,8)
            g.rod((x,d,1.712),(x+sign*.938,d+.739,1.712),.027,zinc,8)
            g.beam((x,d,1.947),(x+sign*.931,d+.71,2.513),.044,.042,zinc)
            g.beam((x,d,2.456),(x+sign*.911,d+.74,2.201),.039,.037,zinc)
        for h in [.228,.613,1.137,1.711,2.412,3.618]:
            g.rod((x,.468,h),(x,1.576,h),.027,rail,7)
        g.rod((x,.604,2.319),(x,1.341,3.619),.029,zinc,7)
        g.rod((x,.613,1.726),(x,1.298,.214),.026,zinc,7)
        # Chain tackle, rubber handle and jacketed safety line.
        Y=PAIR['ajustador' if sign<0 else 'oficial'][1]+.57
        g.rod((x,1.303,1.713),(x,Y,1.713),.034,red,8)
        ringfv(g,x,Y,1.717,.077,.011,iron,19,1.31)
        for i in range(34):
            center=(x-.117*sign,1.129,1.054-.028*i)
            xx,yy,zz=center
            sample=[(xx+.0121*u*cos(i*pi/2),yy+.0121*u*sin(i*pi/2),zz+.019*v) for u,v in loop(8)]
            g.pipe(sample,.0039,iron,5,True)
        g.box((x-sign*.117,1.129,1.113),(.079,.097,.158),red)
        g.rod((x,1.116,1.126),(x-sign*.134,1.116,1.126),.023,zinc,8)
        # Plates and tendon ducts cut into the bed.
        for h in [.851,.948]:
            g.box((sign*1.299,.031,h),(.176,.367,.019),zinc)
        g.box((1.29*sign,.116,.98),(.216,.311,.016),red)
        for j in range(5):
            xx=sign*(.099+.237*j)
            g.box((xx,.077,.991),(.073,.141,.009),rail if j in (0,4) else iron)
        x=sign*1.596
        g.box((x,.792,.159),(.303,.457,.279),y if sign>0 else green)
        g.box((x,.793,.293),(.317,.476,.066),iron)
        g.box((x,.783,.365),(.061,.204,.022),iron)
        for b in [-.087,.087]:
            g.box((x,.783+b,.349),(.061,.026,.052),iron)
        g.box((x-sign*.163,.791,.217),(.02,.189,.053),foil)
        for j in range(5):
            g.box((x-sign*.178,.739+j*.028,.211),(.007,.021,.027),rust)
    for d in [.612,1.303]:
        g.rod((-1.94,d,3.633),(1.94,d,3.633),.035,zinc,9)
    for i in range(54):
        angle=rng.random()*T
        x=rng.uniform(-1.521,1.471);d=rng.uniform(.491,.715)
        g.box((x,d,.006),(.014+rng.random()*.027,.021,rng.uniform(.004,.012)),rng.choice(stones()),angle)
    g.make('Passera de l’última girada',XWORK,1177,1203)
    for name in PAIR:technician(name)
    # Large indirect sources shaped by the unglazed upper annulus.
    # Include a warm reflection from the upper scaffold on the west side.
    for i,(p,q,energy,size,col) in enumerate([
        ((.6,2.471,143.81),(.0,.442,139.779),62.6,4.34,'b7d2ef'),
        ((-2.137,2.78,141.654),(-.38,.581,139.868),47.6,1.844,'ffd4a6'),
        ((2.18,.834,142.793),(1.034,.991,140.14),16.382,1.166,'ffcc98')]):
        o=lamp('Llum reflectida • '+str(i),'AREA',world(*p),world(*q),energy,col,size,PERSONAL)
        anim(o.data,'energy',[(1178,0.),(1180,energy),(1197,energy*.92),(1200,energy*.778),(1202,.0)])
def install_panel(g,pt,p,az,rig):
    # Tensioning anchor components and bearing collars above the opening.
    zinc,red,green,rail,tarp,white=batch()
    tone=mat('Cinta • càrrega','d9862b',.777,.023)
    line=mat('Cinta • costura','673821',.587,.039)
    for sign in [-1.,1.]:
        for i in range(6):
            q=V(pt(.867*sign,i/6.,.451))
            u=V(pt(.871*sign,(i+1)/6.,.451))
            g.rod(q,u,.033,zinc,9);g.rod(q,q+YY*.027,.049,rail,9)
        for i in range(4):
            q=V(pt((.19+.171*i)*sign,.972,.455))
            g.box(q,(.113,.018,.083),zinc)
            g.rod(q,q+YY*.031,.021,rail,7)
        # Bolted lifting ears and preloaded steel around each upper edge.
        top=V(pt(sign*.712,1.,.168))
        g.box(top,(.193,.253,.041),rail)
        g.rod(top,top+ZZ*.126,.041,zinc,8)
        ringfv(g,top.x,top.y,top.z+.16,.075,.022,zinc,14,1.018)
    # A hard bearing edge across every crown course. Fine horizontal joints
    # catch grazing highlights on the otherwise flat internal faces.
    for j in range(1,7):
        a=j/7;z=a*3.-3.
        for s in [-1.,1.]:
            q=V(pt(s*.596,a,.454))
            b=V(pt(s*.842,a,.454))
            g.beam(q,b,.014,.011,'74685c')
    o=g.make('Nivell 12 • Panell de tancament',XWORK,1177,1199,bevel=.0023,parent=rig)
    from patines import limestone
    limestone(o,'X11.8')
    o.location=(.0,.0,-RIG)
    placed=o.copy();group(GR['X']).objects.link(placed)
    placed.parent=None;placed.animation_data_clear()
    placed.location=p;placed.rotation_euler.z=az
    placed.name='Nivell 12 • Dovella ajustada'
    show(placed,1199)
    g=Geo((.0,.0,-RIG))
    for side in [-1.,1.]:
        q=V(pt(side*.712,1.,.168))+ZZ*.161
        for u in [-1.,1.]:
            a=q+YY*.038*u;v=V((.0,.043*u,RIG-.106))
            g.beam(a,v,.104,.038,tone)
            for v0 in [.095,.903]:
                cut=a.lerp(v,v0)
                g.rod(cut-(v-a).normalized()*.103,cut+(v-a).normalized()*.113,.066,line,10)
            h=a.lerp(v,.633);k=a.lerp(v,.872)
            g.beam(h,k,.112,.047,red)
        g.rod(q-YY*.092,q+YY*.092,.041,zinc,9)
    ringfv(g,0,0,RIG-.149,.131,.025,red,18,1.242)
    g.make('Eslingues de niló',XWORK,1177,1201,parent=rig)
def whole_rig(first,last):
    # The previous high crane is struck as the new one is erected on the nave.
    from viatge import FOOT
    if first<=1178:
        path=[(1161,14.841,-9.917,141.53,6.441),(1164,5.944,-9.163,137.439,6.614),(1166,2.126,-5.734,138.396,6.866),
             (1169,-.727,-17.997,128.94,7.082),(1172,1.082,-24.49,128.337,7.317),
             (1173.0,-11.469,-20.963,140.892,7.492),(1175,-7.759,-5.997,143.764,7.621),(1177,-4.777,-1.187,143.414,7.924),(1179,-17.439,9.374,144.287,8.069)]
        tower_crane(OBRES,FOOT,149.74,69.08,1004,1180,controls=rig_controls(FOOT,path),
            color=mat('Grua central • ocre vell','ca7b2b',.417,.221),heavy=True,load=False)
    return machine(elevacio(),first,last)
def closing(first,last):
    rig=whole_rig(first,last)
    p,a=record('X',11,CFG['i'])
    g,pt,bands=stonework('X',11,CFG['i'],True)
    install_panel(g,pt,p,a,rig)
    from peanca import upper
    upper(rig)
    platform()
    from factotum import lead
    lead(pt)

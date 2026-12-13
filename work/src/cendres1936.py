"""The draughtsman's worktop. Paper, dust and a bench model in broken plaster.
The arrangement is an imagined detail, not a surviving historical photograph."""
from bell import *
from farga import patinated
from envellit import oak
from functools import lru_cache
@lru_cache(None)
def char_mat(top):
    m=(image_mat('1885 · Planta general',BASE/'archival/files/W123594916.jpg',.89,0,.851,.981)
        if top else mat('Carpeta · paper força','b18e61',.841))
    nt=m.node_tree
    b=nt.nodes.get('Principled BSDF');b.location=(894,225)
    nt.nodes.get('Material Output').location=(1185,232)
    sock=b.inputs['Base Color']
    base=tuple(sock.default_value) if not sock.is_linked else sock.links[0].from_socket
    x=nd(nt,'ShaderNodeAttribute',-1218,1057);x.attribute_name='Embalum'
    uv=nd(nt,'ShaderNodeTexCoord',-1526,213).outputs['Object']
    grain=noise(nt,uv,1906.,-1216,-76,2.918,.69,.139)
    vein=noise(nt,uv,267.,-1216,-536,4,.517,.117)
    cloud=noise(nt,uv,12.727,-1216,-994,7.29,.649,.164)
    edge1=mix(nt,x.outputs['Fac'],vein,'ADD',.133,-873,911)
    edge2=mix(nt,edge1,grain,'ADD',.117,-656,941)
    edge3=mix(nt,edge2,cloud,'ADD',.128,-461,909)
    charcoal=ramp(nt,edge3,[(.08,'211f1f'),(.198,'534f4c'),(.236,'2b2626'),(.27,'161313'),(.309,'35241c'),(.333,'88431e'),(.369,'a85f2d'),(.432,'9a693a'),(.516,'b99463'),(.646,'ddc89b'),(.917,'e9dabf'),(.999,'eee6d6')],-79,924)
    fiber=ramp(nt,grain,[(.25,'866d5c'),(.508,'efe7d2'),(.76,(1.35,1.25,1.169))],-643,-398)
    soot=ramp(nt,cloud,[(.218,'100c0b'),(.307,'4d3426'),(.383,'b99571'),(.539,'f7eddd'),(.65,(1.027,1.021,1.015))],-636,-913)
    colour=mix(nt,base,charcoal,'MULTIPLY',1.,241,532)
    colour=mix(nt,colour,fiber,'MULTIPLY',.439,445,551)
    colour=mix(nt,colour,soot,'MULTIPLY',.697,624,506)
    edge(nt,colour,sock)
    nub=nd(nt,'ShaderNodeBump',439,-262);nub.inputs['Distance'].default_value=.000183;nub.inputs['Strength'].default_value=.371
    edge(nt,mix(nt,grain,vein,'ADD',.67,-53,-331),nub.inputs['Height']);edge(nt,nub.outputs['Normal'],b.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value=.097
    return m
def drawing(cat):
    rng=Random(1936)
    for top,x,y,z,angle,w,h in [(False,-.099,.099,.0002,-.061,1.02,.783),(True,-.081,.041,.0039,.127,.946,.788)]:
        m=char_mat(top)
        g=Geo((x,y,z),angle)
        N=497 if top else 323;H=round(N*h/w)
        xx=np.linspace(-.5*w,.5*w,N+1);yy=np.linspace(-.5*h,.5*h,H+1)
        U,V1=np.meshgrid(xx,yy)
        # A connected scorched corner with two smaller holes, plus a soot trail.
        x0=U+.038*(not top);y0=V1+.035*(not top)
        dd=np.minimum.reduce([w*.5-abs(U)+.116,h*.5-abs(V1)+.115,
            np.hypot(x0-.446,(y0-.089)*1.131)-.196,
            np.hypot(x0-.308,(y0-.003)*1.221)-.084,
            np.hypot(x0-.219,(y0-.096)*.827)-.052,
            np.hypot(x0-.247,(y0+.147)*1.451)-.041,
            np.hypot(x0+.401,(y0+.121)*.634)-.089,
            np.hypot(x0+.283,(y0+.123)*.86)-.023])
        rs=np.random.default_rng(1936+int(top))
        for i in range(23):
            u=rng.uniform(.238,.401) if i%3 else rng.uniform(-.371,-.157)
            v=rng.uniform(-.167,.167);rad=rng.uniform(.002,.019)
            dd=np.minimum(dd,np.hypot(U-u,(V1-v)*1.466)-rad)
        X=U+rs.uniform(-.00071,.00071,U.shape);Y=V1+rs.uniform(-.00078,.00078,U.shape)
        wav=.012*np.sin(41*X-78*Y+np.cos(51*Y))*np.cos(62*X+42*Y)+.0057*np.sin(161*Y+4*np.sin(74*X+Y))+.00235*np.sin(579*X+305*Y)+rs.normal(0,.00137,U.shape)
        delta=dd+wav
        lip=np.exp(-np.maximum(0.,delta)*83.)
        F=(.00024*np.sin(41*X+2*Y)**3+.00036*np.sin(21.*X-17*Y)+.00049)
        Z=F+lip*(.0018+.0046*np.cos(124*X+75*Y)**4+.00285*np.cos(245*Y+101*X)**2)
        Z+=.00292*abs(U*2/w)**19+.00397*abs(V1*2/h)**17
        Z+=.00038*np.sin(217*X+62*Y)*lip
        # Sheet and fibres are a single topology. Missing corners have physical edge thickness.
        ids=np.arange(X.size).reshape(X.shape)
        ij=np.stack([ids[:-1,:-1],ids[:-1,1:],ids[1:,1:],ids[1:,:-1]],2).reshape(-1,4)
        F=ij[delta.ravel()[ij].mean(1)>.00013]
        V=np.stack((X,Y,Z),-1).reshape(-1,3)
        UV=np.stack((U/w+.5,V1/h+.5),-1).reshape(-1,2)
        me=D.meshes.new('Paper · fibres')
        me.vertices.add(len(V));me.vertices.foreach_set('co',np.ascontiguousarray(V,'f').ravel())
        me.loops.add(F.size);me.loops.foreach_set('vertex_index',np.ascontiguousarray(F,'i').ravel())
        me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i'))
        me.polygons.foreach_set('use_smooth',np.ones(len(F),dtype=np.bool_))
        me.update(calc_edges=True)
        me.uv_layers.new(name='Plànol').data.foreach_set('uv',np.ascontiguousarray(UV[F],'f').ravel())
        me.materials.append(m)
        t=np.clip((delta-.00034)*9.414,.0,.8)**.73
        me.attributes.new('Embalum','FLOAT','POINT').data.foreach_set('value',np.ascontiguousarray(t,'f').ravel())
        ob=obj('Planta · restes' if top else 'Portafolis',me,cat)
        ob.location=(x,y,z);ob.rotation_euler.z=angle
        thick=ob.modifiers.new('Gruix del paper','SOLIDIFY');thick.thickness=.00021 if top else .00047
        thick.use_rim=True
    # Fine dry dust drifts sit in the hollows, and fragments collect by the fracture.
    cinders=pbr('Fusta · cremada','302928','weathered_brown_planks',.141,.377,.0024,.9,.62,.0004)
    g=Geo()
    for j in range(5401):
        if j%4==0:u=rng.uniform(-.353,.446);v=rng.uniform(-.24,.511)
        elif j%4==1:u=rng.gauss(-.287,.039);v=rng.gauss(-.145,.055)
        elif j%4==2:u=rng.gauss(.202,.051);v=rng.gauss(-.041,.059)
        else:u=rng.gauss(.067,.088);v=rng.gauss(.018,.05)
        l=rng.uniform(.00017,.00178)
        g.sphere((u,v,.00442+.14*l),(.719*l,l,.4*l),rng.choice([cinders,'Guix','Negre','Negre','Guix Fosc']),5,3,.374,rng.random()*T)
    for j in range(184):
        u=rng.gauss(.179,.099) if j%3 else rng.gauss(-.267,.056)
        v=rng.gauss(.039,.104)
        s=rng.uniform(.0021,.0123)
        g.roughblock(u,v,.0043+s*.23,s*.41,s*1.3,s*.74,s*.122,rng.choice(['Guix','Guix Fosc','Negre',cinders]),s*.133,rng.uniform(-2.8,2.8))
    g.make('Guix molt i cendra',cat)
def castings(cat):
    # Matching two sides of the same broken portico. The plaster shell is a
    # positive cast with a closed reverse and two iron pins at the fracture.
    base=(-.117,.159,.0097);angle=.147
    g=Geo(base,angle)
    g.roughblock(.003,.006,.0037,.398,.119,.017,.00164,'Guix Fosc',.00094)
    g.box((0.,.001,-.0006),(.413,.132,.0063),oak(0,-1))
    for i in [-1,1]:
        g.roughblock(.16*i,.036,.025,.014,.021,.043,.001,'Guix Fosc',.0009)
        g.beam((.161*i,.038,.009),(.158*i,.049,.043),.016,.012,'Guix')
    g.make('Peanya · cassetó',cat)
    def piece(i):
        a=np.load(BASE/f'surf/portals/guixD{i}.npz')
        v=a['v'];f=a['f']
        # Plaster skin at the fractured edges. Score several hundred irregular
        # ridges in the gypsum without changing the historical relief at the front.
        x,y,z=v.T.copy()
        wear=np.clip((y+.015)/.047,0.,1.)*np.clip((z-.036)/.053,.0,1.)
        v[:,2]+=(.000541*np.sin(503*x+326*y)+.00084*np.sin(234*y+53*x)+.000416*np.cos(981*x+413*y)+.000343*np.cos(2204*y+73*z))*wear
        v[:,0]+=(.000696*np.sin(251*y+142*z)+.000573*np.cos(291*x+726*z)+.000322*np.cos(1017*y+73*z))*wear
        v[:,1]+=(.000272*np.sin(1261*x+1046*z)+.000471*np.cos(351*x+345*z))*wear
        tri=v[f];center=tri.mean(1)
        g=D.meshes.new('Estudi de motlle')
        g.vertices.add(len(v));g.vertices.foreach_set('co',np.ascontiguousarray(v,'f').ravel())
        g.loops.add(f.size);g.loops.foreach_set('vertex_index',f.ravel())
        g.polygons.add(len(f));g.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
        g.materials.append(M('Guix'));g.materials.append(M('Guix Fosc'))
        normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
        rough=(normals[:,2]>np.linalg.norm(normals,axis=1)*.736)&(center[:,2]>.041)
        g.polygons.foreach_set('material_index',rough.astype('i'))
        g.polygons.foreach_set('use_smooth',np.ascontiguousarray(~rough,dtype=np.bool_))
        g.update(calc_edges=True)
        o=obj('Motlle · pòrtic' if i==0 else 'Fragment desprès',g,cat)
        if not i:o.location=base;o.rotation_euler.z=angle
        else:
            o.rotation_euler=(-pi/2.,0.,-.716)
            c=np.asarray(o.rotation_euler.to_matrix())@v.mean(0)
            o.location=(.0911-c[0],.0196-c[1],.00422+v[:,1].max())
        return v
    v=piece(0);piece(1)
    # Keep the half-round mouldings partly inside the cast. Profiles are in metres.
    g=Geo(base,angle)
    for j,x in enumerate([-.1447,-.1354,-.0957,-.0366,-.0309,0.,.0309,.0366,.0957,.1354,.1447]):
        central=abs(x)<.061
        r=[.00451,.00393,.00318,.00449,.00313,.00399,.00313,.00449,.00318,.00393,.00451][j]
        y=-.0078 if central and abs(x)>.031 else -.0056 if central else -.0037 if abs(x)>.101 else .0036
        h=.0589 if central else .0543
        mat0='Guix Fosc' if j in (1,7) else 'Guix'
        g.lathe(x,y,[(.0116,r*1.47),(.0157,r*1.467),(.01617,r*1.19),(.0171,r*1.37),(.01792,r*1.39),(.01842,r),(.0243,r*.991),(.0281,r*.943),(.0381,r*.913),(h-.003,r*.881),(h-.0024,r*1.224),(h,r*1.297),(h+.0021,r*1.188),(h+.0047,r*.21)],mat0,16)
        u=abs(x)
        if j not in (1,4,6,9):
            g.roughblock(x,y+.021,.01446,r*3.435,.055,.0054,.00061,mat0,.00018)
            g.roughblock(x,y+.021,.01855,r*3.021,.051,.0035,.00046,'Guix',.00015)
    g.make('Perfils de guix · sòcol i mainells',cat)
    # Small crumbs in contact with both fracture surfaces. They catch the side light.
    g=Geo()
    rng=Random(78453)
    for j in range(260):
        ang=rng.uniform(-2.865,2.641)
        rad=rng.uniform(.039,.082)
        x=.091+rad*cos(ang);y=.0196+rad*sin(ang)
        s=.00037+.0037*rng.random()**3
        g.sphere((x,y,.00419+.22*s),(s,.673*s,.547*s),'Guix' if j%4 else 'Guix Fosc',7,4,.348,ang)
    g.make('Granulat i polsim',cat)
    r=Random(868)
    g=Geo(base,angle)
    for k,u in enumerate([-.161,-.158,-.12,-.086,-.073,.041,.073,.109,.1164,.152,.153]):
        ix=(abs(v[:,0]-u)<.0035)&(v[:,1]>.016)
        top=v[ix,2].max()
        d=r.uniform(.017,.034)
        x,y=u,.022+r.uniform(-.007,.007)
        g.rod((x,y,top-.019),(x+.00271,y,top+d),.00099,'Wrought',9,.0012)
        g.rod((x+.00271,y,top+d),(x+.0039,y-.0017,top+d+.004),.00119,'Wrought',9,.00084)
        if k%2:
            for j in range(6):
                g.sphere((x+r.uniform(-.0046,.0041),y+r.uniform(-.004,.004),top-.003+r.random()*.003),(.0037,.0032,.0039),'Guix Fosc' if j%2 else 'Guix',6,4,.326)
    g.make('Ferro i canyes de l’ànima',cat)
    # The rear left edge of the bench is darkened below splintered timber.
    g=Geo()
    c=patinated('Claustre · calç')
    for j in range(18):
        x=r.uniform(.308,.585) if j%3 else r.uniform(-.722,-.376)
        y=r.uniform(-.088,.643);l=r.uniform(.09,.37);ang=r.uniform(-.969,.784)
        g.frame((x,y,.009+j*.00191),ang)
        g.roughblock(0,0,0,l,.022,.019,.003,'Negre' if j%3 else 'Cendra',.00243)
        for t in [-1.,1.]:
            for k in range(8):
                x1=t*l*.5;y1=r.uniform(-.011,.011);z=r.uniform(-.009,.009)
                g.rod((x1-t*.029,y1,z),(x1+t*r.uniform(.012,.056),y1+.0041,z+.00157),r.uniform(.00064,.00271),'Negre' if k%3 else 'Cendra',5,.000283)
        if j%2:
            g.cyl(l*.293,-.005,.008,.021,.0011,c,7)
            g.cyl(l*.293,-.005,.021,.0227,.0021,c,8)
    g.make('Encavallades · restes',cat)

def compass(cat):
    old=mat('Compàs · llautó amb pàtina','ae8354',.392,.832)
    nt=old.node_tree;p=nt.nodes.get('Principled BSDF')
    co=nd(nt,'ShaderNodeTexCoord',-1569,283).outputs['Object']
    flaw=noise(nt,co,37.23,-1368,552,6.571,.741,.476)
    frost=noise(nt,co,2631.,-1124,482,2.7,.742,.175)
    rank=ramp(nt,flaw,[(.316,'2c3938'),(.377,'4e5040'),(.491,'9f6940'),(.589,'c18e48'),(.7,'cea64c')],-841,826)
    scuff=ramp(nt,frost,[(.25,'45301d'),(.56,'e3d4ae'),(.759,(1.439,1.419,1.227))],-788,492)
    edge(nt,mix(nt,rank,scuff,'MULTIPLY',.687,-441,371),p.inputs['Base Color'])
    nb=nd(nt,'ShaderNodeBump',-401,-329);nb.inputs['Strength'].default_value=.341;nb.inputs['Distance'].default_value=.000172
    edge(nt,frost,nb.inputs['Height']);edge(nt,nb.outputs['Normal'],p.inputs['Normal'])
    black=patinated('Puntes · acer pavonat')
    steel=patinated('Puntes · acer',.816)
    g=Geo((.029,-.093,.0149),-.418)
    for s in [-1.,1.]:
        a=s*.292
        def p(t,d=0.,z=0.):return (t*cos(a)-d*sin(a),t*sin(a)+d*cos(a),z)
        g.beam(p(.002,0,.002*s),p(.089,0,-.00115),.00996,.00671,old)
        for u in [-1.,1.]:
            g.rod(p(.015,.0041*u,.0031+.002*s),p(.078,.0041*u,.0026),.00063,old,8)
        g.rod(p(.069,.0,.0025),p(.039,0,.0042),.00083,black,9)
        g.rod(p(.071),p(.107),.00576,old,12,.00453)
        g.rod(p(.092),p(.102),.0045,black,11)
        g.rod(p(.106),p(.158,0.,-.008),.00262,steel,13,.00019)
        for x in [.079,.103]:
            g.rod(p(x,0,-.006),p(x,0,.006),.00354,old,12)
            g.rod(p(x,0,.0061),p(x,0,.0074),.00241,black,10)
            g.beam(p(x,-.0022,.00751),p(x,.0023,.00751),.00052,.00043,'191918')
    g.lathe(0,0,[(-.009,.0091),(-.007,.0114),(-.005,.0114),(-.003,.009),(.004,.011),(.007,.011),(.008,.009),(.009,.004),(.011,.0037)],old,30,0,True)
    g.hoop(0,0,.0083,.0077,.00036,black,34,7)
    g.hoop(0,0,.0082,.0064,.00029,old,34,7)
    g.rod((-.004,0,.011),(.0034,0,.011),.00054,'26201b',7)
    for j in range(29):
        a=T*j/29
        g.rod((.01119*cos(a),.01119*sin(a),.0035),(.01119*cos(a),.01119*sin(a),.00661),.00039,black,6)
    g.rod((-.009,0,0),(-.031,0,-.003),.0031,old,12)
    for j in range(9):g.rod((-.031-j*.0014,0,-.003),(-.0325-j*.0014,0,-.003),.0059,old,17,.0053)
    g.rod((.071,-.033,.001),(.071,.036,.001),.00172,steel,11)
    path=[(.071+.00181*cos(a),.000104*a,.001+.00181*sin(a)) for a in np.linspace(-272,303,1126)]
    g.pipe(path,.000277,old,5)
    g.rod((.071,-.0026,0),(.071,.0026,0),.0077,old,28)
    for a in circle(21):
        x=.071+.0077*cos(a);z=.0077*sin(a)
        g.rod((x,-.00271,z),(x,.00271,z),.000494,black,7)
    g.make('Compàs · vis micromètric',cat,bevel=.000173)


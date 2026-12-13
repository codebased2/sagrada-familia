"""The star and crown with a six-legged hyperboloid and three forked fingers.
Based on the 2021 photo series issued by the Junta Constructora. Stone cornice,
trencadís, metalwork and lamps are separate. No render-time Python callbacks."""
from cimboris import *
from mathutils import Quaternion
from random import Random
from itertools import combinations
P=V((*XY['M'],0.))
AX=GR['M']
@lru_cache(None)
def geometry_star():
    # Pentagons are the dual of twenty equilateral triangular faces. Aim the
    # normal of a threefold rotation axis to the zenith, then seat it on the crown.
    tau=(1+sqrt(5))/2.
    verts=[V(t).normalized() for s in [-1,1] for q in [-tau,tau] for t in [(s,q,0),(q,0,s),(0,s,q)]]
    def inside(i,j):return (verts[i]-verts[j]).length<1.065
    tri=[(i,j,k) for i,j,k in combinations(range(12),3) if inside(i,j) and inside(i,k) and inside(j,k)]
    apex=max(tri,key=lambda row:sum(verts[i][2] for i in row))
    axis=sum((verts[i] for i in apex),V((0.,0.,0.))).normalized()
    spin=Quaternion((0.,0.,1.),.358641)@axis.rotation_difference(V((0.,0.,1.)))
    ray=[spin@v for v in verts]
    faces=[]
    for i,n in enumerate(ray):
        L=n.orthogonal().normalized();M=n.cross(L)
        p=[sum((ray[m] for m in t),V((0.,0.,0.))).normalized() for t in tri if i in t]
        assert len(p)==5
        faces.append((n,sorted(p,key=lambda v:atan2(v.dot(M),v.dot(L)))))
    return faces
CENTRE=138.-3.75*max(v.z for v,q in geometry_star())
LIFT_Z=143.672-CENTRE
def inox():
    return mat('Estel • acer inoxidable','718188',.183,.91)
def ice():
    panes=[]
    for j,tint in enumerate(['b8d4da','bad8de','c8d8dc','bad7d7','b5d3df','aec6d1']):
        m=mat('Estel • vidre '+str(j+1),tint,.205,.112,.001)
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        bs.inputs['IOR'].default_value=1.488
        bs.inputs['Transmission Weight'].default_value=.591
        bs.inputs['Coat Weight'].default_value=.507
        bs.inputs['Coat Roughness'].default_value=.093
        tex=nd(nt,'ShaderNodeTexCoord',-963,495)
        grain=noise(nt,tex.outputs['Object'],138.,-711,384,3,.644)
        sparkle=ramp(nt,grain,[(.251,'7496a4'),(.541,tint),(.739,'f7feff')],-443,394)
        edge(nt,sparkle,bs.inputs['Base Color'])
        glass=noise(nt,tex.outputs['Object'],2.53,-710,-48,3,.686,.579)
        frosted=ramp(nt,glass,[(.22,(.117,.117,.117)),(.68,(.259,.259,.259))],-446,-55)
        edge(nt,frosted,bs.inputs['Roughness'])
        tints=['bbd8ec','daeaf3','e9f4f7','f1ffff','d5fcff','cce6ef']
        diffuse=ramp(nt,glass,[(.274,'293846'),(.521,tints[j]),(.731,'f2ffff')],-419,-273)
        spot=nd(nt,'ShaderNodeVectorMath',-732,-518)
        spot.operation='LENGTH';edge(nt,tex.outputs['Object'],spot.inputs[0])
        # Light from the internal projectors falls away toward every tip.
        driver=nd(nt,'ShaderNodeMapRange',-523,-617)
        edge(nt,spot.outputs['Value'],driver.inputs['Value'])
        for key,val in [('From Min',.779),('From Max',3.632),('To Min',1.899+.129*j),('To Max',.293+.033*j)]:
            driver.inputs[key].default_value=val
        colour=mix(nt,diffuse,driver.outputs['Result'],'MULTIPLY',1.,-277,-588)
        edge(nt,colour,bs.inputs['Emission Color'])
        pits=nd(nt,'ShaderNodeBump',-245,-773)
        pits.inputs['Distance'].default_value=.00049
        pits.inputs['Strength'].default_value=.346
        edge(nt,grain,pits.inputs['Height']);edge(nt,pits.outputs[0],bs.inputs['Normal'])
        anim(bs.inputs['Emission Strength'],'default_value',[(1075,.036),(1094,.044+j*.007),(1101,.018),(1104,.009),(1105,.008),(1106,.009),(1106.71,.017),(1107,.411+j*.041),(1108,.607+j*.053),(1109,.661+j*.066),(1111,.682+j*.076),(1115,.695+j*.077),(1116,0.),(1273,0.),(1281,.116),(1286,.531),(1295,.773),(1296,0.),(1368,.0),(1369,.576+j*.057),(1381,.561+j*.048),(1389,.367),(1397,.0),(1440,.0)])
        panes.append(m)
    return panes
def star(g,size,large=True):
    rng=Random(51021)
    steel=inox()
    frame=mat('Estel • perfil plegat','849397',.219,.829) if large else mat('Corona • forja negra','24242e',.29,.771)
    strip=mat('Estel • cantonada','8c9696',.296,.744)
    glass=ice() if large else [frame]
    for normal,base in geometry_star():
        tip=normal*size
        q=[p*(size*(.344 if large else .312)) for p in base]
        core=sum(q,V((.0,.0,.0)))/5
        for j,(a,b) in enumerate(zip(q,q[1:]+q[:1])):
            # Triangular laminated facets with a folded edge cover and a fine mid seam.
            centre=(a+b+tip)/3.
            d1=a.lerp(centre,.021);d2=b.lerp(centre,.021);d3=tip.lerp(centre,.035)
            g.panel([d1,d2,d3],rng.choice(glass))
            if not large:
                g.rod(a,tip,size*.022,frame,5,size*.0075)
                continue
            n=(b-a).cross(tip-a).normalized()
            g.rod(a,b,.027,frame,9)
            g.beam(a,tip,.031,.037,frame)
            g.rod(a+n*.024,tip+n*.005,.011,strip,7,.009)
            g.rod(d1.lerp(tip,.357),d2.lerp(tip,.357),.012,steel,7)
            g.rod(d1.lerp(tip,.816),d2.lerp(tip,.816),.009,steel,6)
            for alpha in [.036,.183,.323,.503,.666,.795,.939]:
                p=a.lerp(tip,alpha)+n*.025
                g.rod(p,p+n*.014,.0087,steel,6)
            # Setback geometry behind the glazing shows naturally in transmission.
            g.rod(a.lerp(core,.064),b.lerp(core,.064),.041,steel,8)
            if j==2:
                g.rod(a.lerp(core,.064),tip*.948,.017,steel,7)
            g.sphere(a,(.052,.052,.057),steel,9,6)
        if large:
            g.rod(normal*size*.946,normal*size,.048,frame,8,.007)
            g.rod(normal*size*.212,normal*size*.536,.121,steel,10,.041)
            g.rod(core*.84,core*1.07,.168,frame,12,.079)
            g.rod(core*.995,core*1.124,.107,strip,15,.089)
    if large:g.sphere((.0,.0,.0),(.679,.679,.674),frame,18,12)
def chains(hook):
    # Triple-chain sling, one fall per lug over the central hub.
    light=inox()
    strap=mat('Cinta • senyal','e7ad31',.635)
    g=Geo()
    for j,a in enumerate(circle(3,.079)):
        p=V(polar(0,0,-LIFT_Z+1.071,.827,a))
        q=V(polar(0,0,-2.231,.705,a))
        g.rod(q,(.0,.0,-.771),.043,strap,10)
        g.rod(p,p*.0+q,.025,'Cable',9)
        g.rod(q,q+V((0,0,-.216)),.071,light,12)
        g.sphere(q,(.087,.087,.113),'Steel',9,6)
        for i in range(62):
            m=p.lerp(q,(i+.5)/62)
            width=V((cos(a+i*pi/2),sin(a+i*pi/2),0.))
            g.pipe([tuple(m+.032*u*width+V((0,0,.054*v))) for u,v in loop(8)],.0117,light,5,True)
        g.rod(p-V((0.,0.,.187)),p+V((0.,0.,.131)),.037,light,8)
        # The fork and shackle make a weighted, legible lower termination.
        g.rod(p-V((0.,0.,.075)),p+V((0.,0.,.041)),.064,strap,12)
        g.pipe([p+V((.081*u*cos(a),.081*u*sin(a),-.116+.107*v)) for u,v in loop(16)],.025,light,8,True)
        t=V((-sin(a),cos(a),.0))
        g.rod(p-.087*t-V((0.,0.,.183)),p+.087*t-V((0.,0.,.183)),.026,light,8)
    ob=g.make('Cadenes de l’estel',OBRES,1087,1108,parent=hook)
    ob.shape_key_add(name='Suspensió',from_mix=False)
    for t,slack,lateral in [(1102,.195,.0),(1103,-.021,.284),(1104,.003,.336),(1105,.0,.294),(1106,.0,.197),(1107,.0,.134)]:
        key=ob.shape_key_add(name='Represa • %d'%t,from_mix=False)
        pts=np.asarray(g.v,dtype='f').copy()
        h=np.clip((-pts[:,2]-2.231)/(LIFT_Z-1.071-2.231),.0,1.)
        angle=np.arctan2(pts[:,1],pts[:,0])
        cols=(.816+.176*np.sin(angle+.831*t))
        arc=np.sin(h*pi)*(.151+.311*slack)+lateral*h*cols
        pts[:,0]+=arc*np.cos(angle)+lateral*.186*h
        pts[:,1]+=arc*np.sin(angle)-lateral*.227*h
        pts[:,2]+=slack*h**1.079
        key.data.foreach_set('co',pts.ravel())
        anim(key,'value',[(t-1,.0),(t,1.),(t+1,.0)])
def twinkle(first,last,hook):
    # Duplicate at release, retaining exactly the same frame origin and normals.
    g=Geo();star(g,3.75)
    o=g.make('Estel de vidre • 12 puntes',AX,1102 if first<1102 else None)
    o.location=P+V((0.,.0,CENTRE))
    if first<=1101 and last>=1085:
        flight=o.copy()
        group(OBRES).objects.link(flight)
        flight.animation_data_clear();flight.parent=hook
        flight.name='Estel • hissada'
        flight.location=(0,0,-LIFT_Z)
        show(flight,1087,1102)
        chains(hook)
        from cordistes import guides
        guides()
    for i,a in enumerate(circle(3,.11)):
        s=polar(P.x,P.y,CENTRE+1.098,2.84,a)
        t=(P.x,P.y,CENTRE-.191)
        o=lamp('Corona • reflex','AREA',s,t,.134,'cce9ff',1.348,AX)
        anim(o.data,'energy',[(1104,0.),(1106,.01),(1106.681,1.341),(1108,37.81),(1110,41.26),(1115,42.39),(1116,0.),(1278,0.),(1288,81.44),(1295,143.1),(1296,0.),(1368,.0),(1369,103.),(1385,79.),(1394,.0),(1440,0.)])
@lru_cache(None)
def esmalts():
    ls=['345384','486596','324e87','4a74a9','335796','7e9fc8','92b8cf','aec2d6','87b1ce','accadf','d2dee0','c8d5da','daebee','d0dfe9','c1dbea','dad7c1','f1e9d3','e0cb7a']
    result=[]
    for s in ls:
        m=mat('Mare de Déu • esmalt '+s,s,.206,.12)
        b=m.node_tree.nodes['Principled BSDF']
        b.inputs['Coat Weight'].default_value=.426;b.inputs['Coat Roughness'].default_value=.116
        result.append(m)
    return result
def fragments(g,F,H,span,stretch,seed):
    # Broken glazed tile. Irregular four-, five- and three-sided shards set to a
    # bed with open grout lines. The mesh, material and normals all follow the curve.
    rng=Random(23346+seed)
    sm=esmalts()
    rows=max(6,round(H/.119));cols=max(3,round(span/.122))
    seam=mat('Trencadís • junt fosc','3c484e',.797)
    last=None
    for i in range(rows+1):
        v=i/rows
        curr=[]
        for k in range(cols+1):
            u=(k+(rng.uniform(-.293,.295) if 0<k<cols else 0.))/cols
            b=v+(rng.uniform(-.348,.344)/rows if 0<i<rows else 0.)
            curr.append((u,b))
        if last is not None:
            for a,b,c,d in zip(last,last[1:],curr[1:],curr):
                verts=[a,b,c,d]
                g.panel([F(x,y,.015) for x,y in verts],seam)
                u0,v0=stretch(.5*(a[0]+c[0]),.5*(a[1]+c[1]))
                t=rng.random()
                patterns=[[a,b,c,d]] if t<.344 else [[a,b,c],[a,c,d]] if t<.695 else [[d,a,b],[b,c,d]]
                for poly in patterns:
                    u=sum(pt[0] for pt in poly)/len(poly);v=sum(pt[1] for pt in poly)/len(poly)
                    depth=rng.uniform(-.0042,.0027)
                    spec=rng.randint(0,4) if v0<.32 else rng.randint(3,10) if v0<.57 else rng.randint(6,14)
                    if rng.random()<.071:spec=rng.choice([15,16,17])
                    face=[F(blend(x,u,.063),blend(y,v,.057),depth+rng.uniform(-.0027,.0027)) for x,y in poly]
                    g.panel(face,sm[spec])
        last=curr
def mast(hook,first,last):
    """Six lower arms cross to three upper supports. Gang-lift the upper
    factory assembly in September and hang the smaller stars in November."""
    stone=pbr('Formigó blanc • corona','dbd3c2','grey_plaster_02',2.141,.561,.004,.6,.284,.00063)
    metal=inox()
    low=115.733;seam=126.533;high=133.733
    view=2.064
    # The three arms face the valleys between the lower points. The
    # original alignment faced into a point and caused a false seat.
    JUNCTURE=.358641+pi/3.
    def R(z):
        return prop(z,[(113.174,2.447),(116.4,2.239),(120.5,1.676),(124.,1.268),(127.,.979),(128.7,.779),(132.,1.081),(133.73,1.429)])
    def pair(k,z,where):
        a=k*T/3.+JUNCTURE
        if where==0:
            ang=remap(z,113.,123.94,.557,.192)
            return a-ang,a+ang
        return a-.224,a+.224
    def section(lower):
        g=Geo()
        start,end=(low,seam) if lower else (seam,high)
        for k in range(3):
            a=k*T/3+JUNCTURE
            # Six diagonal supports converge on the cast socket.
            def surface(u,v,d=0.):
                z=blend(start,end,v)
                az=a+(u-.5)*(remap(z,113.,124.,1.483,1.778) if lower else remap(z,124.,133.71,1.844,.239))
                wave=sin(pi*.5*v)
                rad=R(z)-d
                if lower:
                    z+=4.493*(1.-v)**2.6*max(0.,1.-abs(u-.5)*2.69)**1.433
                else:z-=4.733*(v**2.107)*(2.*abs(u-.5))**2.694
                return polar(0,0,z,rad,az)
            def xy(u,v):return u,remap(blend(start,end,v),low,132.3,0.,1.)
            if lower:
                # The ten-metre reinforcement and formwork went up first.
                # Prefabricated curved backing, visible ties, two crews and
                # trencadís sheets arrive in successive lifts during summer.
                zinc=mat('Fust • acer de lligam','665449',.496,.617)
                ply=mat('Fust • encofrat','906f45',.864)
                for n in range(10):
                    u=(n+.5)/10.
                    g.pipe([surface(u,j/18.,.101) for j in range(19)],.024,zinc,8)
                for n in range(36):
                    g.pipe([surface(j/10.,(n+.5)/36.,.129) for j in range(11)],.016,zinc,7)
                for n in range(8):
                    for r in range(6):
                        g.panel([surface(u,v,.156) for u,v in [(r/6.,n/8.),((r+1.)/6.,n/8.),((r+1.)/6.,(n+1.)/8.),(r/6.,(n+1.)/8.)]],ply if (n+2*r)%3 else stone)
                for band in range(3):
                    h=Geo(P)
                    def skin(u,v,d):return surface(u,(v+band)/3.,d)
                    fragments(h,skin,(end-start)/3.,2.384,lambda u,v:xy(u,(v+band)/3.),k+10+band*173)
                    showAt=1074+((band+2*k)%3)+int(k==2)
                    h.make('Fust • trencadís %s.%s'%(k+1,band+1),AX,None if first>=showAt else showAt)
            else:
                fragments(g,surface,end-start,1.279,xy,k)
            for u in [0.,1.]:
                path=[surface(u,j/26.,.035) for j in range(27)]
                g.pipe(path,.108,stone,10)
                g.pipe([surface(u,j/26.,-.059) for j in range(27)],.025,metal,7)
            for s in (-1,1):
                points=[]
                for j in range(24):
                    z=blend(start,end,j/23.)
                    az=a+s*(remap(z,low,seam,.493,.412) if lower else remap(z,seam,high,.401,.034))
                    points.append(polar(0,0,z,R(z)-.181,az))
                g.pipe(points,.193 if lower else .137,stone,10)
            if lower:
                g.pipe([surface(j/60.,0,.041) for j in range(61)],.099,stone,9)
            else:
                g.pipe([surface(j/60.,1,.074) for j in range(61)],.083,stone,8)
                g.pipe([surface(.5,j/25.,.152) for j in range(26)],.176,stone,10)
                p=polar(0,0,133.413,1.254,a)
                g.pipe([polar(0,0,z,r,a) for z,r in [(133.134,1.197),(133.413,1.254),(133.491,1.182),(133.512,1.031),(133.511,.51),(133.468,.121)]],.082,metal,12)
                g.rod(p,polar(0,0,133.413,.244,a),.056,metal,10)
                for w in [-.074,.074]:
                    g.rod(polar(0,0,132.902,1.089,a+w),polar(0,0,133.59,1.018,a+w),.024,metal,7)
                for z in (129.222,131.562,132.661):
                    g.rod(polar(0,0,z,R(z)-.14,a),(.0,.069,z),.022,metal,7)
        if lower:
            g.hoop(0.,0.,low+.041,2.326,.089,metal,32,7)
            g.hoop(0,0,seam-.02,1.219,.084,metal,36,8)
            for z in [116.382,120.027,123.56,126.326]:
                g.hoop(0,0,z,R(z)-.219,.067,metal,32,7)
        else:
            g.cyl(0,0,seam-.059,seam+.086,1.265,metal,32)
            g.hoop(0,0,129.251,.659,.071,metal,36,8)
            # Triangular mounting plate. The boss matches the lowest node
            # of the star. Recess and fastening pins remain above the ladder.
            g.cyl(0.,.0,133.376,133.481,.261,metal,24,.223)
            g.cyl(0.,.0,133.481,133.654,.103,metal,24,.016)
            for a in circle(12):
                x=.161*cos(a);y=.161*sin(a)
                g.cyl(x,y,133.452,133.516,.022,metal,6)
        if not lower:end=133.312
        # The small ladder visible between the ribs is a useful scale cue.
        for u in [-.202,.202]:
            g.rod((u,.069,start),(u,.069,end),.021,metal,9)
        for z in np.arange(start,end,.244):g.rod((-.215,.069,z),(.215,.069,z),.018,metal,7)
        return g
    for lower in [True,False]:
        obj=section(lower)
        z=seam if lower else high
        title='Fust • sis potes' if lower else 'Fust • tres braços'
        f=1075 if lower else 1085
        o=obj.make(title,AX,None if first>f else f)
        o.location=P
        if first<1077 and last>=1081 and not lower:
            v=1075
            d=4.34 if lower else 3.6
            fly=o.copy();group(OBRES).objects.link(fly)
            fly.animation_data_clear()
            fly.parent=hook;fly.name=title+' • muntatge'
            fly.location=(0.,0.,-d-z)
            show(fly,v,f)
            g=Geo()
            for a in circle(3,JUNCTURE):
                p=V(polar(0,0,-d,1.16 if lower else .926,a))
                g.rod(p,(.0,.0,-.74),.023,'Cable',7)
                g.rod(p,p+V((0,0,.171)),.056,'Steel',8,.038)
                g.rod(p,p-V((0,0,.083)),.052,'Steel',8)
            g.make('Eslinga • '+title,OBRES,v,f+1,parent=hook)
    return

def crown(first,last):
    # Pierced, contrasting, axe-dressed stone with gilded trencadís lozenges.
    rng=Random(40693)
    pale=pbr('Es­trella • arenisca daurada','bba184','sandstone_cracks',1.911,.366,.017,.619,.43,.0031)
    gold=mat('Corona • or de vidre','fbc459',.218,.619)
    ochre=mat('Corona • daurat','c7954e',.274,.684)
    strip=mat('Corona • filet','efdfa8',.176,.351)
    def piece(i):
        a=pi/12+i*pi/6
        def mk(u,z,d=0.):
            radius0=prop(z,[(112.67,3.341),(113.614,3.176),(116.191,2.82),(118.19,2.707),(118.78,2.764)])
            return polar(0.,0.,z,radius0+d,a+u*pi/12.)
        g=Geo(P)
        for j,(low,top) in enumerate([(112.67,113.491),(113.495,114.259),(114.266,114.889),(114.895,115.616),(115.62,116.24),(116.245,116.966),(116.971,117.624),(117.63,118.242),(118.246,118.596)]):
            def half(z):return remap(z,114.395,118.72,.998,.106)
            if j==4:
                baseAt=1069.617+.111*((i*5)%12)
                g.make('Corona • arrencada %02d'%(i+1),AX,None if first>=baseAt else baseAt)
                g=Geo(P)
            w=half(low);t=half(top)
            for s in (-1,1):
                h=0. if j<3 or j==8 else .134*sin((j-2.)*pi/6.)
                c=0. if j<2 or j>=7 else .134*sin((j-1.)*pi/6.)
                f=[(s*h,low),(s*w,low),(s*t,top),(s*c,top)]
                pts=[mk(x,z,b) for b in [-.423,.0] for x,z in f]
                g.add(pts,faces_box,pale if j%3 else stones()[8])
                g.rod(mk(s*w,low,.017),mk(s*t,top,.017),.041,LIT,7,.034)
            if j in [3,4,5]:
                for side in [-1,1]:
                    u=side*half(.5*(low+top))*.637
                    center=(low+top)*.5
                    g.panel([mk(u-.071,center,.009),mk(u,top-.031,.016),mk(u+.072,center,.014),mk(u,low+.024,.011)],gold if j==4 else strip)
        for k in [.0,.5,-.5]:
            for side in [-1,1]:
                b=115.681+.391*abs(k)
                dx=k+.028*side
                for j in range(14):
                    f0=j/14;f1=(j+.99)/14.
                    verts=[]
                    for phi,mag in [(f0,.0),(f1,.0),(f1,1.),(f0,1.)]:
                        u=dx+side*.044*(1.-abs(phi*2.-1.))*mag
                        verts.append(mk(u,b+.757*phi,.02+rng.uniform(-.003,.008)))
                    g.panel(verts,rng.choice([gold,ochre,strip]))
        g.cyl(*mk(.0,118.457)[:2],118.45,118.902,.063,inox(),8)
        f=1085.521+.118*((i*5)%12)
        g.make('Corona • punta %02d'%(i+1),AX,None if first>f else f,arrival=.26 if f>first else 0.)
        q=Geo()
        star(q,.633,False)
        at=1087.721+((i*3)%13)*.149
        p=V(mk(0.,118.968))
        obj=q.make('Estrelletes de forja • %02d'%(i+1),AX,at if first<at else None)
        obj.location=P+p
        if first<at:anim(obj,'location',[(at-.713,P+p+V((0.,0.,.377))),(at,P+p)])
    for i in range(12):piece(i)
    g=Geo(P)
    g.cyl(0,0,112.68,115.591,2.807,pale,24,2.381)
    g.cyl(0,0,115.591,115.733,2.438,pale,24,2.354)
    g.make('Coronament de la llanterna',AX,1071 if first<1071 else None)
def de_deu(first,last,hook):
    if first<1089:
        from maromes import shaft
        shaft(first,last)
    crown(first,last)
    mast(hook,first,last)
    twinkle(first,last,hook)


"""Street trees, shuttered balconies and layers of the old Eixample.
The prewar urban mass is fitted to the interpreted 1945 aerial survey.
Replaced properties leave the edit before their postwar successors arrive."""
from assembly import *
from groves import grow,cluster
from eixos import site_xy,survey_axis,point_xy,offset,street_segment
from milieu import scan,dusty
TREE='01 • Barcelona/08   Arbrat'
ROOF='01 • Barcelona/07   Terrats'
TOWN='01 • Barcelona/06   Les illes'
LANE='01 • Barcelona/09   Als carrers'
YARD='02 • Recinte/02   Tallers'
def chalk(t,i):
    nt=t.node_tree
    p=nt.nodes.get('Principled BSDF')
    if t.get('encaustic'):return t
    if p.inputs['Base Color'].is_linked:
        col=p.inputs['Base Color'].links[0].from_socket
    else:col=tuple(p.inputs['Base Color'].default_value)
    uv=nd(nt,'ShaderNodeTexCoord',-1318,1520).outputs['Object']
    layer=scale(nt,uv,1./(7.485+i*.221),-1002,1348)
    tone=pic(nt,BASE/('surf/clay_plaster_Diffuse.jpg' if i%2 else 'surf/grey_plaster_02_Diffuse.jpg'),-751,1417,False,True)
    edge(nt,layer,tone.inputs['Vector'])
    hv=noise(nt,uv,.104,-1247,1968,5,.72,.814)
    residue=ramp(nt,hv,[(.227,(.239,.211,.179)),(.49,(.739,.717,.671)),(.725,(1.217,1.115,1.018))],-888,1958)
    l=mix(nt,col,residue,'MULTIPLY',.85,-187,1318)
    col=mix(nt,l,tone.outputs[0],'MULTIPLY',.342 if i>=0 else .251,46,1123)
    edge(nt,col,p.inputs['Base Color'])
    if not p.inputs['Normal'].is_linked:
        b=nd(nt,'ShaderNodeBump',-228,1065)
        b.inputs['Distance'].default_value=.026;b.inputs['Strength'].default_value=.47
        edge(nt,tone.outputs[0],b.inputs['Height']);edge(nt,b.outputs['Normal'],p.inputs['Normal'])
    t['encaustic']=True
    return t
def weather():
    for i in range(18):
        t=D.materials.get('Limewash '+str(i+1).zfill(2))
        if t:chalk(t,i)
    tex=D.materials.get('Balconies • local elevation')
    if tex:chalk(tex,-1)
    for i in range(9):
        t=D.materials.get('Roof '+str(i+1))
        if t:chalk(t,i+1)
def ceramic():
    return [pbr('Old tile '+str(i),tone,'brick_pavement',2.74+i*.38,.438,.015,.792,.587,.001) for i,tone in enumerate(['a66d57','b97960','985842','b97b51','815543','a57561'])]
def shade_table():
    return [pbr('Mitgera '+str(i),tone,'grey_plaster_02' if i%2 else 'clay_plaster',4.77+i*.47,.472,.031,.81,.723,.002) for i,tone in enumerate(['b69c84','c1a78b','998876','caab89','9a6c51','ae8d6d','c7a684','ad7655','b98a6a','e4cfad','b2aa9a','ab9278'])]
def courtyard(g,rng,x,y,z,wide,length,heading,r,late=False):
    g.frame((x,y,z),heading)
    h=color=rng.choice(['9b8872','b19478','beb2a1','9f8a77','d0b18d','b79775','b17851'])
    ww=min(3.68,wide*.294);ll=min(4.68,length*.275)
    if ww<.919 or ll<1.2:g.frame();return
    typ=rng.random()
    if typ<.418:
        # Chimney-pot clusters on common stacks.
        g.box((.0,.0,.472),(ww*.38,ll*.476,1.074),'Quartz' if 'Quartz' in SURF else color)
        for j in range(rng.randint(2,5)):
            wx=(j%2-.5)*.513;wy=j//2*.497-.19;hh=1.15+rng.random()*.612
            g.cyl(wx,wy,.969,hh,.137,'Terracotta',9,.154)
            g.cyl(wx,wy,hh,hh+.085,.191,color,9)
            g.cyl(wx,wy,hh+.085,hh+.303,.094,'Slate',7)
            g.cyl(wx,wy,hh+.302,hh+.489,.176,'Terracotta',7,.036)
    elif typ<.646:
        # Narrow roof access and a dressing of wood shutters.
        g.box((0,0,1.118),(ww,ll,2.38),color)
        g.box((0,0,2.387),(ww+.104,ll+.135,.16),'c98564')
        g.box((0,-ll/2-.026,.936),(.826,.077,1.872),'616058')
        for k in range(5):g.box((ww*.506,0,.957+.108*k),(.04,ll*.53,.078),'65635c')
        if late and r<350:
            g.cyl(-ww*.33,ll*.21,2.47,6.893,.029,'Steel',5)
            for z1 in [6.24,6.83]:
                g.rod((-ww*.33-.846,ll*.212,z1),(-ww*.33+.926,ll*.21,z1),.028,'Steel',5)
    elif typ<.893:
        # Raised skylights and tiles around staircases.
        g.box((0,0,.233),(ww,ll,.514),color)
        for side in [-1,1]:
            g.beam((-ww*.51,side*ll*.245,.814),(ww*.51,side*ll*.245,.814),ll*.534,.065,rng.choice(['695f51','7b7975','635744','858b91']),side*.326)
            for j in range(5):
                xx=-ww*.5+.25*j*ww
                g.beam((xx,0,1.076),(xx,.498*ll*side,.518),.061,.061,'Slate')
    else:
        xx=-ww*.452
        g.cyl(xx,0,.018,2.117,.476,color,8,.387)
        g.cyl(xx,0,2.105,2.246,.617,'Slate',9)
        for k in [-1,1]:g.rod((k*ww*.51,ll*.17,.06),(k*ww*.51,ll*.17,1.777),.041,'Wrought',5)
        for k in range(5):
            x0=(k-2)*ww*.156
            g.box((x0,ll*.17,1.342),(ww*.137,.1,.691),rng.choice(['eeeac9','cdb287','a2978d','6c5349','e3d7bc']),.14*sin(k))
    g.frame()
def old_blocks(era):
    from terrats import inset,terrazzo,facade as inhabited
    from bastir import schedule,Neighbours
    around=Neighbours(era)
    blocks=json.loads((P/'earlier.json').read_text())
    tint=shade_table();tiles=ceramic()
    groups=defaultdict(Geo)
    from teulades import blinds
    from font import facade as workshop
    origin=1 if era=='historic' else 574 if era=='early' else 703
    last=526 if era=='historic' else 703 if era=='early' else 1246
    plaster=D.materials.get('Balconies • local elevation')
    if not plaster:plaster=image_mat('Balconies • local elevation',BASE/'photography/raw/61900330.jpg',.74,sat=.79,value=.707)
    count=0
    for ref,begin,year,n,poly,x,y in blocks:
        r=hypot(x,y);rng=Random(ref+'low')
        a=fr(begin);end=fr(year)
        if year>1933 and era=='historic':end=1441
        if year>1977 and era=='early':end=1441
        # As lots are redeveloped, they are exchanged for their surviving building parts.
        b=end//(4 if r<300 else 13)*(4 if r<300 else 13) if end<1441 else 1441
        if b<=origin or a>last:continue
        if era=='late' and r>1500:continue
        if 82<x<179 and -58<y<54 or -188<x<-84 and -58<y<54:continue
        a=max(1,(a//(3 if r<311 else 9))*(3 if r<311 else 9) if a>origin else 1)
        ar=a
        _,a=schedule(era,ref,r,a)
        b,_=schedule(era,ref,r,b)
        if a>=b:continue
        g=groups[(a,b)]
        z0=level(x,y);h=n*rng.uniform(3.271,3.695)+rng.uniform(.185,.886)
        if n==1:h+=rng.random()*1.326
        wall=rng.choice(tint);roof=rng.choice(tiles);z=z0+h
        if r<311:around.scaffold(ref,r,poly,x,y,z0,h,n,ar,wall)
        if r<566:roof=terrazzo(Random(str(ref)+'rajola').randrange(16))
        g.panel([(u,v,z) for u,v in poly],roof)
        secondary=Random(str(ref)+' Persianes')
        wind=rng.choice(['433c35','303637','444133','4c4a41','58534c','3d423b'])
        length_max=.01;angle=0
        for (x1,y1),(x2,y2) in zip(poly,poly[1:]+poly[:1]):
            length=hypot(x2-x1,y2-y1)
            if length<.01:continue
            a1=atan2(y2-y1,x2-x1)
            if length>length_max:length_max=length;angle=a1
            if r<281 and workshop(g,ref,begin,x,y,z0,x1,y1,x2,y2,h,n,r,wall):continue
            g.panel([(x1,y1,z0-1.738),(x2,y2,z0-1.738),(x2,y2,z),(x1,y1,z)],wall)
            if length<2.75 or r>632 and length<4.01:continue
            g.frame((x1,y1,z0),a1)
            if length>4 and n>=3 and rng.random()<.63:
                xw,xw1=rng.choice([(70,190),(199,344),(355,496),(509,665),(675,832),(844,1018)])
                nrep=max(1,round(length/14.172));wid=length/nrep
                for l in range(nrep):
                    for j in range(0,n,3):
                        rows=min(3,n-j)
                        uv=[(xw/1030,1-679/683),(xw1/1030,1-679/683),(xw1/1030,1-(679-118*rows/3)/683),(xw/1030,1-(679-118*rows/3)/683)]
                        g.panel([(l*wid,-.032,h*j/n),((l+1)*wid,-.032,h*j/n),((l+1)*wid,-.032,h*(j+rows)/n),(l*wid,-.032,h*(j+rows)/n)],plaster,uv)
            else:
                pitch=rng.uniform(2.764,3.841);num=max(1,round(length/pitch));pitch=length/num
                for i in range(num):
                    xx=(i+.5)*pitch;w=min(1.73,pitch*.476)
                    for j in range(n):
                        zz=j*h/n;h1=h/n
                        awning=rng.random()<.184
                        if j==0 and i==num//2 and r<459:
                            g.box((xx,-.077,1.27),(w*1.32,.183,2.486),wind)
                            g.box((xx,-.157,2.621),(w*1.564,.427,.183),wall)
                            continue
                        z1=zz+h1*rng.uniform(.182,.348);z2=zz+h1*.818
                        g.panel([(xx-w*.5,-.037,z1),(xx+w*.5,-.037,z1),(xx+w*.5,-.037,z2),(xx-w*.5,-.037,z2)],wind if not awning else '7e775f')
                        if 246<r<488 and sin(a1)*x-cos(a1)*y<.16*r and secondary.random()<.633:
                            blinds(g,xx,z1,z2,w,secondary,r<341)
                        if r<283 and (i+j+int(x1*3.336))%5<3:
                            shades=['554735','484f41','575141','705649','676958','755b3f','8c8365','534835']
                            m=shades[(int(x1+y2)+i+3*j)%len(shades)]
                            v=1.+cos(x1*.91-i*2.657+j*.836)
                            h3=(z2-z1)*(.132+.376*v)
                            g.box((xx,-.117,z2-h3*.5),(w-.039,.057,h3),m)
                            g.box((xx,-.139,z2-h3),(w+.022,.083,.097),'694e36')
                            if v<1.754:
                                g.box((xx,-.078,z1+.43*(z2-z1-h3)),(.048,.071,z2-z1-h3),m)
                                g.box((xx+.181*w,-.078,z2-h3-.133),(.281*w,.061,.251),'817967')
                        if r<272:
                            g.box((xx,-.081,z1-.022),(w+.186,.255,.152),'a79784')
                            g.box((xx,-.069,z2-.078),(w+.184,.223,.145),wall)
                            if j>0 and rng.random()>.369:
                                g.box((xx,-.414,z1-.073),(w+.512,.852,.137),'d0b698')
                                g.box((xx,-.829,z1+.843),(w+.514,.047,.061),'454441')
                                for t in [-1,0,1]:g.box((xx+t*(w+.462)*.5,-.823,z1+.369),(.055,.055,.821),'414033')
            if r<273 and math.sin(a1)*x-math.cos(a1)*y<.176*r:
                inhabited(g,Random(str(ref)+'baixa'+str(x1)),length,n,h,r,begin)
            if r<424:
                g.box((length*.5,0,h+.226),(length+.035,.264,.501),wall)
                g.box((length*.5,0,h-.117),(length+.172,.476,.168),'bfaa92')
            g.frame()
        if not inset(g,'O'+str(ref),z,n,r,begin,poly) and r<433 and len(poly)>3:
            courtyard(g,rng,x,y,z,length_max*.77,length_max,angle,r)
        count+=1
        if len(g.f)>42217:
            g.make('Tallers i baixos • '+ref,TOWN,a,b);groups[(a,b)]=Geo()
    for (a,b),g in groups.items():
        if g.f:g.make('Tallers i baixos',TOWN,a,b)
    around.finish(TOWN)
    note('Interpreted earlier lots',count)
def finish_block(g,idx,xy,x,y,z,n,r,year):
    '''Add chimneys, wells and blinds on the closest roofs, following a single reference corner.'''
    if r>655 or len(xy)<4:return
    area=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(xy,xy[1:]+xy[:1]))*.5)
    if area<38:return
    rng=Random(idx+'vents'+str(round(x,1)))
    edge0=max(zip(xy,xy[1:]+xy[:1]),key=lambda t:math.dist(*t))
    e1,e2=edge0
    L=math.dist(e1,e2);head=atan2(e2[1]-e1[1],e2[0]-e1[0])
    if L<3.14:return
    ht=area/L
    fore=V((e1[0],e1[1],z)).lerp(V((e2[0],e2[1],z)),rng.uniform(.24,.76))
    dis=min(ht*.321,2.87)
    xx,yy=fore.x-dis*sin(head),fore.y+dis*cos(head)
    if r>368:
        if rng.random()<.52:
            g.box((xx,yy,z+.761),(rng.uniform(1.244,2.468),rng.uniform(1.113,3.711),1.698),rng.choice(['d0b191','bf966e','beac95','b98470']),head)
            g.cyl(xx-.48,yy,z+1.571,z+2.936,.208,'Terracotta',6)
        return
    if n>1 and L>=4.06:
        courtyard(g,rng,xx,yy,z,L,ht,head,r,year>1962)
        if ht>7 and rng.random()<.438:
            courtyard(g,rng,2*x-xx,2*y-yy,z,L,ht,head+pi,r,year>1961)
    for s in range(rng.randint(1,4)):
        r1=rng.uniform(.12,.86)
        xx=blend(e1[0],e2[0],r1)-1.178*sin(head)
        yy=blend(e1[1],e2[1],r1)+1.178*cos(head)
        ht=rng.uniform(.83,2.314)
        g.box((xx,yy,z+.5*ht-.078),(.37,.548,ht),'bc9176',head)
        g.box((xx,yy,z+ht),(.678,.68,.169),'d9ba94',head)
        if rng.random()<.427:g.cyl(xx,yy,z+ht,z+ht+.852,.097,'82807a',7)


def streets(era):
    """Cerdà grid. A setted carriageway, drainage, flowering squares and the plane canopy."""
    rng=Random(11374)
    old=era=='historic';middle=era=='early'
    basefr=268 if old else 575 if middle else 704
    upper=527 if old else 704 if middle else 1441
    # In 1915-30 the trees are full-grown along the main streets and newly planted elsewhere.
    pavement=pbr('Llamborda','827566','brick_pavement',3.17,.572,.028,.676,.24,.004)
    curb=pbr('Vorera','a69c89','granite_tile',2.96,.421,.017,.756,.47,.002)
    gray=pbr('Sorra','806f59','gravel_ground_01',4.57,.517,.024,.77,.518,.003)
    coal=pbr('Rail oil','545048','gravel_ground_01',2.19,.398,.022,.74,.287,.001)
    n=5 if not old else 4
    roads=defaultdict(Geo)
    for k in range(-n,n):
        for dim in (0,1):
            axis=survey_axis(dim,k)
            def place1(s,v,z=.0):
                x,y=site_xy(dim,k,s,v)
                return (x,y,level(x,y)+z)
            for j in range(-n,n+1):
                q0,q1=street_segment(dim,k,j)
                L=q1-q0
                x0,y0,_=place1((q0+q1)*.5,0.)
                r=hypot(x0,y0)
                if r>671:continue
                # Distinct street dates. No modern centre line or asphalt in a pre-car view.
                mallorca=dim and k==-1 and -333<x0<506
                asphalt=basefr if not old else fr(rng.randint(1896,1911) if r<205 else rng.randint(1903,1927))
                if mallorca:asphalt=min(asphalt,fr(1900))
                g=roads[max(basefr,asphalt//6*6)]
                mat1=pavement if old and (r<281 or mallorca) else gray if old else 'Street'
                lane=5.187 if old else 6.03
                # Project each transverse sample onto the sloping street surface.
                # This keeps the walk, tram, carts, painted arrows and gutter at one grade.
                def sweep(u,v,left,right,z,material,width=4.6):
                    if v<=u:return
                    count=max(1,round((v-u)/width))
                    last=None
                    for ii in range(count+1):
                        s=blend(u,v,ii/count)
                        pair=[place1(s,a,z) for a in (left,right)]
                        p=g.verts(pair)
                        if last is not None:
                            g.fc((p-2,p,p+1,p-1) if dim else (p-1,p+1,p,p-2),material,True)
                        last=p
                # Marina became a pedestrian plaza on the east side of the church.
                walk=not dim and k==0 and j==0 and not (old or middle)
                floor=.085 if dim else .072
                near=r<249
                sweep(q0,q1,-lane,lane,floor,mat1,2.92 if near else 7.33)
                if dim:
                    # Give the 19 m octagonal intersections their own continuous surface.
                    # Keep the transverse tram route proud of the crossing by 20 mm.
                    crossing=14.33
                    for i in range(20 if r<271 else 8):
                        nstrips=20 if r<271 else 8
                        u0=(i*2/nstrips-1)*crossing
                        u1=((i+1)*2/nstrips-1)*crossing
                        start=0
                        for jj in range(nstrips+1):
                            w=(2*jj/nstrips-1)*crossing
                            dx=min(crossing,lane+crossing-abs(w))
                            left,right=max(-dx,u0),min(dx,u1)
                            if left>=right:
                                start=0
                                continue
                            pp=g.verts([place1(q0+t,w,.0575) for t in (left,right)])
                            if start:g.fc((pp-2,pp-1,pp+1,pp),mat1,True)
                            start=1
                sw=10.46 if r<225 else 10.02
                for side in [-1,1]:
                    start=lane*side;end=sw*side
                    a0=q0+14.3;a1=q1-14.3
                    sweep(a0,a1,min(start,end),max(start,end),.177,curb if r<299 else 'Paving')
                    if r<330:
                        for t in range(12):
                            s=blend(a0,a1,t/12);e=blend(a0,a1,(t+1)/12)
                            g.beam(place1(s,start+.112*side,.109),place1(e,start+.112*side,.109),.233,.184,curb)
                            g.beam(place1(s,start-.222*side,.081),place1(e,start-.222*side,.081),.401,.023,coal)
                            if t%4==2 and near:
                                for dx in range(6):
                                    g.beam(place1(s+.069*dx,start-side*.424,.105),place1(s+.069*dx,start-side*.042,.105),.037,.029,'Wrought')
                    # The diagonal kerbs of the xamfrans leave an octagonal crossing.
                    for q,direction in [(q0,1),(q1,-1)]:
                        p=[place1(q+direction*along,side*delta,.18) for along,delta in [(14.3,lane),(14.3,sw),(13.472,13.472),((14.3+lane)*.5,(14.3+lane)*.5)]]
                        g.panel(p,curb if near else 'Paving')
                        if near:g.beam(V(p[0])+V((0,0,-.091)),V(p[3])+V((0,0,-.091)),.189,.202,curb)
                    if near and not old:
                        for idx in range(5):
                            u=a0+6.273+idx*((a1-a0-12.)/4)
                            if walk and side<0:continue
                            x,y,z=place1(u,side*(lane+.994),.139)
                            g.cyl(x,y,z,z+7.5,.091,'Slate',7,.054)
                            p=place1(u,side*(lane-.393),7.913)
                            g.rod((x,y,z+7.297),p,.054,'Steel',6)
                            g.sphere(p,(.39,.26,.134),'Cream',7,4)
                if not old and r<368:
                    g=roads[max(basefr,fr(1966))]
                    for frac in range(12):
                        s=blend(q0+20.,q1-20.,frac/12)
                        for side in (-1.,1.):
                            sweep(s,s+3.091,side*2.023-.063,side*2.023+.063,floor+.021,'c3c2b1')
                    for q,direction in [(q0,1),(q1,-1)]:
                        s=q+direction*13.861
                        for ii in range(-5,6):
                            b=abs((int(abs(q)*38)+ii*11+23*k)%7)
                            paint=['a19d8c','c2bcb2','a9a698','b9b4a1','aba594','999489','bdb6ae'][b]
                            sweep(s-1.655,s-.217,ii-.216,ii+.211,floor+.018,paint)
                            sweep(s-.206,s+.371,ii-.217,ii+.212,floor+.018,'9d998f' if b%3==1 else paint)
                            sweep(s+.381,s+1.641,ii-.216,ii+.212,floor+.018,paint)
                # Rows of plane trees, visible above cornices after decades.
                for side in [-1,1]:
                    f0=fr(rng.randint(1904,1919) if r<260 else rng.randint(1908,1935))
                    if not old:f0=basefr
                    length=10 if r<346 else 7
                    for t in range(length):
                        if rng.random()<(.289 if r<280 else .228):continue
                        s=blend(q0+19.86,q1-19.87,t/(length-1))+rng.uniform(-1.19,1.463)
                        x,y,z=place1(s,side*(lane+1.737+rng.uniform(-.21,.349)))
                        if 55<x<118 and abs(y)<33 and f0<=396:f0=398
                        a=f0+rng.randint(-4,5) if old else f0
                        if a>=upper:continue
                        kind=rng.choice([0,1,1,2,0,2,2,0,1])
                        height=rng.uniform(6.31,11.63)*(1.06 if middle else 1.29 if not old else 1)
                        plant=grow(TREE,x,y,z-.146,height,kind,max(1,a),1441,far=r>178,rotation=rng.random()*T,scalex=.912)
                        if old and r<317:
                            size=V(plant.scale)
                            anim(plant,'scale',[(a-1,size*.231),(a+32,size*.683),(a+98,size)])
    # Aprons between the church wall and the outer kerbs. The corner with Mallorca
    # descends over two metres in section. Patch the slope at setting-out accuracy.
    bed=Geo();flank=Geo()
    for kk in range(4):
        def p(s,u,h=0.):
            x,y=point_xy(kk,s,u)
            return (x,y,level(x,y)+h)
        sign=1 if kk%2 else -1
        edge=abs(offset(kk))
        e0=[52.692,52.702,51.639,48.874][kk]
        s0,s1=(-54.436,52.861) if kk<2 else (-55.301,55.887)
        count=132
        near=3.317 if kk>=2 else 3.612
        for j in range(count+1):
            s=blend(s0,s1,j/count)
            idx=bed.verts([p(s,sign*blend(e0,edge-8.017,u/16),.0043+.0031*kk) for u in range(17)])
            if j:
                for u in range(16):
                    surf=curb if not old and (kk==1 or u>=11) else gray
                    bed.fc((idx-17+u,idx-16+u,idx+1+u,idx+u),surf,True)
            if j and j%2==0:
                sp=blend(s0,s1,(j-2)/count)
                for dd,h,w,d in [(1.637,.094,.142,.173),(1.779,.043,.181,.108),(1.516,.027,.147,.156)]:
                    if abs(s-[27.,0.,-15.,29.][kk])<5.51:continue
                    u=sign*(e0+dd)
                    flank.beam(p(sp,u,h),p(s,u,h),w,d,curb)
                if j%8==2:
                    u=sign*(e0+1.911)
                    for l in range(5):
                        flank.beam(p(sp+.083*l,u,.052),p(sp+.083*l,u+.381*sign,.052),.047,.066,'Wrought')
    bed.make('Replà de l’illa • rasants',LANE,basefr,upper)
    flank.make('Rigola de contenció',LANE,fr(1910) if old else basefr,upper)
    for a,g in roads.items():g.make('Cantonades i voreres',LANE,a,upper)
    # Timber poles, cast iron standpipes and the occasional laundry stall.
    g=Geo()
    if old:
        for k in [-1,1]:
            for dim in [0,1]:
                def pp(s,dx,z=.0):
                    x,y=site_xy(dim,0 if k==1 else -1,s,dx)
                    return x,y,level(x,y)+z
                for i in range(-2,3):
                    off=-k*6.753
                    s=i*20.148
                    x,y,z=pp(s,off)
                    g.frame((x,y,z));x=y=0.
                    g.cyl(x,y,0,.637,.179,'Wrought',10,.117)
                    g.cyl(x,y,.637,3.812,.085,'483c2d',9,.052)
                    g.cyl(x,y,3.753,3.895,.223,'Wrought',6)
                    g.cyl(x,y,3.896,4.406,.188,'c2b59c',6,.261)
                    g.cyl(x,y,4.386,4.59,.339,'Slate',6,.026)
                    for a in circle(6):
                        g.rod(polar(x,y,3.895,.178,a),polar(x,y,4.408,.269,a),.021,'Wrought',5)
        g.make('Fanals',LANE,387,576)
    if old or middle:
        # Small allotments and the school aprons along the opposite façades
        for originx,originy,sx,sy in [(-48.,-39.,6.,14.),(-41.,18.,11.,24.),(32.,39.,17.,11.),(8.,-42.,11.,6.)] if old else [(39.,37.,9.,11.),(21.,-42.,18.,6.)]:
            for k in range(22):
                x,y=originx+rng.gauss(0,.289)*sx,originy+rng.gauss(0,.318)*sy
                if abs(x)>51 or y>46 or y<-51 or (-42<x<-19 and y<-38):continue
                if x>12 and x<23 and y<16:continue
                if -25<x<25 and y>4:continue
                grow(TREE,x,y,-.286,rng.uniform(2.018,5.817),rng.choice([0,3,3,3,2,4,4]),basefr,upper,False,rng.random()*T)
    note('Rasants i plàtans',era)

def car_livery():
    for material in list(D.materials):
        if not material.name.startswith('Textile • '):continue
        if not any(key in material.name for key in ['sedan','truck','cargo-van','hatchback','moped','panel-van','touring-car','station-wagon','city-car','scooter']):continue
        if any(key in material.name for key in ['mixer','dump','flatbed']):continue
        nt=material.node_tree;p=nt.nodes.get('Principled BSDF')
        orig=p.inputs['Base Color'].links[0].from_socket
        hsv=nd(nt,'ShaderNodeSeparateColor',-727,813);hsv.mode='HSV'
        edge(nt,orig,hsv.inputs[0])
        mask=nd(nt,'ShaderNodeMapRange',-457,852)
        edge(nt,hsv.outputs[1],mask.inputs[0]);mask.inputs[1].default_value=.086;mask.inputs[2].default_value=.319
        count=nd(nt,'ShaderNodeObjectInfo',-908,1432).outputs['Random']
        row=['4e585c','756f61','a3927d','44636e','643936','4b4b44','ece1ce','9d9786','86775d','817a60','416064','baa389','344954','4c4240','6e787a','bab9a8','bcbcac','5d867e','864337']
        value=ramp(nt,count,[(i/len(row),c) for i,c in enumerate(row)],-641,1293)
        value.node.color_ramp.interpolation='CONSTANT'
        raw=nd(nt,'ShaderNodeRGBToBW',-587,688);edge(nt,orig,raw.inputs[0])
        amount=nd(nt,'ShaderNodeMath',-324,659);amount.operation='MULTIPLY';amount.inputs[1].default_value=2.371;edge(nt,raw.outputs[0],amount.inputs[0])
        value=mix(nt,value,amount.outputs[0],'MULTIPLY',.923,-230,1138)
        edge(nt,mix(nt,orig,value,'MIX',mask.outputs[0],7,801),p.inputs['Base Color'])
        p.inputs['Metallic'].default_value=.165;p.inputs['Roughness'].default_value=.339
def pedestrians(era):
    rng=Random(95670)
    old=era=='historic';mid=era=='early'
    a,b=(267,527) if old else (574,705) if mid else (710,1441)
    people=['man-in-gray-suit','man-in-black-suit',VEST,'man-in-trench-coat','tailor-character','fisherman-character'] if old or mid else ['man-in-gray-suit','man-in-black-suit','man-in-trench-coat','tailor-character','gardener-character','fisherman-character']
    for i in range(162 if old else 144 if mid else 421):
        k=rng.randrange(4)
        axis=offset(k)
        off=axis+rng.choice([-8.617,-6.835,7.874,9.179])+rng.uniform(-.187,.186)
        direction=rng.choice([-1,1])
        root=rng.uniform(-61.74,61.74)
        def point(q):
            x,y=point_xy(k,q,off)
            return x,y,level(x,y)+.182
        span=rng.uniform(9.713,22.261)
        y1=max(-64.,min(64.,root+span*direction))
        if abs(y1-root)<5.1:continue
        start=rng.randint(a-63,b-6)
        if old and axis>0 and k<2 and start<380 and root<28 and root>-26 and rng.random()<.4:continue
        transit(LANE,point(root),point(y1),start,start+round(abs(y1-root)*3.42),rng.choice(people),rng.uniform(1.56,1.822),period=9)
    if old:
        for i in range(18):
            k=i%4;axis=offset(k)
            direction=(-1 if k%2 else 1)
            off=axis-2.856*direction
            def point(q):
                x,y=point_xy(k,q,off)
                return x,y,level(x,y)+.094
            f=296+(i//4)*52+rng.randrange(-18,17)
            if k==1 and f<375:f+=39
            transit(LANE,point(-76.*direction),point(81.*direction),f,f+86,'horse-cart',rng.uniform(2.06,2.31),'trot',11)
        for i in range(22):
            k=i%4;axis=offset(k)
            direction=(1 if k%2 else -1)
            off=axis+1.02*direction+rng.uniform(-.51,.56)
            q0=rng.uniform(-41,40)
            x,y=point_xy(k,q0,off+3.538*direction)
            cat=rng.choice(['1920s-vintage-touring-car','1930s-black-sedan']) if i>13 else '1920s-vintage-touring-car'
            f=rng.randint(514,524) if cat.startswith('1930') else rng.randint(437,517)
            put(cat,LANE,(x,y,level(x,y)+.093),pi*(.5*(k//2)+(k%2))+rng.uniform(-.041,.056),start=f,end=f+rng.randint(20,61),length=rng.uniform(3.36,4.52))
    if mid:
        for k in range(4):
            for i in range(4):
                f=618+rng.randint(0,72)
                axis=offset(k)+rng.choice([-2.841,1.768])
                direction=1 if k in [0,3] else -1
                def point(q):
                    x,y=point_xy(k,q,axis)
                    return x,y,level(x,y)+.098
                travel(LANE,'mint-green-retro-scooter',point(-95*direction),point(90*direction),f,f+34,1.81,.246)
    car_livery()

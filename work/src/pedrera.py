"""Paired gantry timbers, traveling upper sheave, banded masonry drums.
The block is a member of the actual crypt pier and stays put as new stone seats on it."""
from assembly import *
from performance import play,move,pailbridge,repeat
from farga import patinated
from scanned import scan
from envellit import oak,fray,rigged,lathed,apex_details
def winch(cat,base,angle,height,cap,start,end,target,period=11,costume=0):
    # A hand path in the same stature-normalised coordinate system as the two grips.
    H=height;w=.096*H;phase=start-4
    iron=patinated('Ferro de la cripta')
    g=Geo(base,angle)
    axis=(.498,-.235*H,.640*H)
    for i in range(2):
        x=.332+i*.573
        g.box((x,axis[1],.062),(.289,1.299,.127),'Timber')
        for s in (-1,1):
            g.beam((x,axis[1]+s*.503,.068),(x,axis[1],axis[2]-.021),.127,.112,'Timber')
            g.rod((x-.108,axis[1]+.209*s,.644),(x+.118,axis[1]+.209*s,.644),.024,iron,7)
        g.box((x,axis[1],axis[2]-.02),(.143,.264,.197),iron)
    g.beam((.282,axis[1],.32),(.921,axis[1],.32),.147,.116,'Timber')
    anchor=g.local((.643,axis[1],axis[2]+.211))
    g.frame()
    g.rod(anchor,target,.026,'Rope',7)
    g.make('Torn • suports i retorn',cat,start,end,bevel=.004)
    gp=Geo()
    for x in [.429,.809]:
        gp.rod((x-.014,0,0),(x+.031,0,0),.311,iron,21)
        for a in circle(17):
            gp.rod((x-.033,.216*cos(a),.216*sin(a)),(x+.041,.216*cos(a),.216*sin(a)),.019,iron,6)
    for j in range(11):
        x=.456+.032*j;r=.213+.002*cos(j*1.479)
        gp.rod((x,0,0),(x+.031,0,0),r,'Rope',22)
    gp.rod((.223,0.,0.),(1.042,0,0),.072,iron,9)
    gp.beam((.231,0,0),(.231,-w,0),.056,.069,iron)
    gp.rod((-.224,-w,0),(.249,-w,0),.028,'Timber',10)
    for x in [-.23,.234]:gp.rod((x-.015,-w,0),(x+.012,-w,0),.038,iron,10)
    mount=empty('Torn • eix',cat,points2(base[0],base[1],angle,(0,axis[1],base[2]+axis[2])))
    mount.rotation_euler.z=angle
    ob=gp.make('Maneta, rodes i tambor',cat,start,end,parent=mount,bevel=.003)
    anim(ob,'rotation_euler',[(phase,0.),(phase+period,-T)],index=0);repeat(ob,['rotation_euler'])
    worker,_=play(cat,base,angle,'ccrank',H,start,end,phase,period,True,cap,scarf='574939',costume=costume)
    return worker
def chisel(cat,x,y,z,angle,height,start,end,mat,cap,period,costume=0,local=True):
    # A hammer, a struck chisel, and a rough workpiece. The hand and hammer trajectories share key poses.
    actor,a=play(cat,(x,y,z),angle,'cstrike',height,start,end,0,period,True,cap,costume=costume)
    iron=patinated('Ferro dels tallants')
    h=height
    if local:
        g=Geo((x,y,z),angle)
        for side in [-1,1]:
            g.box((.048+side*.341,-.294*h,.135),(.167,.604,.269),'Timber')
            g.box((.048+side*.341,-.294*h,.317),(.279,.536,.116),'Formwork')
        g.roughblock(.048,-.294*h,(.388*h+.364)*.5,1.233,.449,.388*h-.364,.033,mat,.044,.052)
        rng=Random(int(x*1273))
        for j in range(19):
            x1=rng.uniform(-.457,.504);y1=-.284*h+rng.uniform(-.188,.193)
            g.sphere((x1,y1,.39*h),(.034,.021,.013),EARLY if j%2 else mat,6,4,.327)
        g.make('Treball de cisell',cat,start,end,bevel=.003)
    g=Geo()
    g.rod((-.038,0,0),(.169,.0,.0),.012,'Timber',9)
    g.rod((.151,0,-.058),(.151,0,.048),.024,iron,8)
    g.box((.148,0,-.062),(.043,.049,.023),iron)
    hammer=g.make('Maceta de picapedrer',cat,start,end,parent=actor,bevel=.0017)
    g=Geo()
    g.rod((-.007,0,-.066),(.0,0,.055),.0079,iron,7)
    g.cyl(0,0,.052,.067,.013,iron,7)
    ch=g.make('Escoda',cat,start,end,parent=actor)
    ps=[];qs=[];angles=[]
    for i,(p,q) in enumerate(zip(a['rhand'],a['lhand'])):
        f=i/(len(a['rhand'])-1)*period
        ps.append((f,p));qs.append((f,q))
        angles.append((f,(0.,-.413*clamp((p[2]-.523)/.171),-.327)))
    for ob,loc in [(hammer,ps),(ch,qs)]:
        anim(ob,'location',loc)
        if ob==hammer:anim(ob,'rotation_euler',angles)
        repeat(ob,['location','rotation_euler'])
def timber_gin(cat,x,y,r,start,contact,end,side=1,hero=False):
    # Depth of the original cut is ten metres. Two independent heads transfer the load to a pierced drum.
    iron=patinated('Ferro de la cripta')
    g=Geo();rng=Random(7182+contact)
    top=-2.203 if hero else -2.994
    lane=2.511 if hero else 2.117
    u=1.837 if hero else 1.548
    if hero:fray(cat,x,y,u,lane,top,end)
    grain=oak(2,-1) if hero else oak(2)
    sleeper=oak(1)
    for j,sg in enumerate((-1,1)):
        post=x+sg*u
        g=Geo()
        g.roughblock(post,y-.833,-9.902,.533,lane+2.586,.196,.017,sleeper,.007)
        for v in [-lane-.779,.958]:
            g.beam((post,y+v,-9.873),(post-.068*sg,y+v,top+.512),.193,.218,grain)
            g.beam((post,y+v,top-1.765),(post,y+v-1.327*(1 if v>0 else -1),top+.153),.148,.135,grain)
            g.rod((post,y+v,-8.771),(post-.079*sg,y+v-1.471*(1 if v>0 else -1),top-.477),.078,grain,13)
            for k in [-9.347,-6.561,top-.176]:
                for n in range(0 if hero else 5):
                    g.hoop(post-.029*sg,y+v,k+n*.031,.139+.007*sin(n),.018,'Rope',8,5)
            g.beam((post,y+v,-9.731),(post+sg*.786,y+v-.512,-9.729),.22,.192,sleeper)
            g.beam((post+sg*.754,y+v-.505,-9.712),(post-.011*sg,y+v,-7.854),.131,.127,grain)
            g.box((post+.726*sg,y+v-.513,-9.868),(.313,.375,.232),sleeper)
        g.beam((post,y-lane-1.252,top+.171),(post,y+1.549,top+.171),.239,.342,sleeper)
        g.rod((post,y-lane-1.197,top+.365),(post,y+1.47,top+.365),.046,iron,8)
        for k in range(12):
            y0=y-lane-1.219+(lane+2.678)*k/11
            g.box((post,y0,top+.147),(.263,.05,.317),iron)
            g.rod((post-.153,y0,top+.151),(post+.143,y0,top+.151),.037,iron,7)
        g.rod((post,y+.96,-9.07),(post,y-lane-.779,top-.994),.064,grain,11)
        if j==1:g.rod((post,y-lane-.779,-8.221),(post,y+.96,top-.143),.068,grain,12)
        g.make('Peu dret • %d'%(j+1),cat,start-7+j*2,end+4-j,bevel=.009 if hero else 0)
    for j,v in enumerate([-lane-.779,.958]):
        g=Geo()
        g.beam((x-u-.287,y+v,top+.137),(x+u+.312,y+v,top+.137),.177,.237,oak(0))
        for s in [-1,1]:
            g.rod((x+s*u,y+v,top-1.514),(x+s*.37,y+v,top+.077),.07,'Timber',7)
        g.make('Travesser',cat,start-4+j,end+2)
    g=Geo()
    g.beam((-u-.202,0,.517),(u+.202,0,.517),.327,.246,oak(0))
    for s in (-1,1):
        g.rod((u*s-.074,0,.517),(u*s+.074,0,.517),.184,iron,14)
        g.box((.175*s,0,.155),(.089,.207,.47),iron)
        g.rod((.209*s,-.078,0),(.209*s,.081,0),.046,iron,7)
    g.rod((-.222,0,.026),(.222,0,.026),.212,iron,15)
    car=g.make('Biga en moviment',cat,start-2,end)
    y0=y-lane
    path=[]
    for k in range(-36,end-contact+3):
        dy=-lane*(1.-ease((k+(14 if hero else 11))/(10 if hero else 7)))
        path.append((contact+k,(x,y+dy,top)))
    anim(car,'location',path)
    g=Geo()
    for j in [-1,1]:
        if hero:hemp(g,[(j*.051,.13*j,0),(j*.051,.112*j,-1)],.022)
        else:g.rod((j*.051,.13*j,0),(j*.051,.112*j,-1),.024,'Rope',9)
    runners=g.make('Quadernals',cat,start,end,parent=car)
    g=Geo()
    for k in (-1,1):
        g.box((.108*k,0,0),(.025,.336,.296),iron)
        g.rod((.081*k,0,0),(.137*k,0,0),.046,iron,7)
    g.rod((-.071,0,0),(.071,0,0),.14,iron,14)
    g.rod((0,0,-.066),(0,0,-.219),.053,iron,7)
    g.pipe([(0,.081*cos(a),-.226+.103*sin(a)) for a in [i*pi*.119 for i in range(-4,12)]],.026,iron,9)
    pulley=g.make('Corriola del ternal',cat,start,end,bevel=.004)
    g=Geo()
    if hero:apex_details(cat,pulley)
    # A dog iron sling above the block. Lifting lewises enter sockets cut into the upper face.
    for j in range(4):
        a=(j+.5)*pi/2
        p=polar(0,0,.49,r*.775,a)
        if hero:
            d=V(p)
            rigged(g,[(d.x*.086,d.y*.086,1.658),(d.x*.093,d.y*.093,1.574),(d.x*.837,d.y*.838,.717),(d.x,d.y,.55)],.021,macro=False,seed=114+j,flatten=False)
            from tascos import clevis
            clevis(g,p,a,j,iron)
        else:g.rod((0,0,1.658),p,.021,'Rope',7)
        if hero:continue
        g.cyl(p[0],p[1],.437,.558,.05,iron,8)
        for i in range(4):g.hoop(p[0],p[1],.544+.024*i,.035,.013,'Rope',7,4)
    if hero:
        from tascos import binding
        binding(g,(0,0,1.554),.05,.0096,6,17)
        g.pipe([(.034*cos(t),.018,1.658+.056*sin(t))for t in circle(19)],.012,'79614b',7,True)
    ropes=g.make('Gafes i eslingues',cat,start,end if hero else contact+13)
    if hero:
        from tascos import ease_load
        ease_load(ropes,contact)
    if hero:
        block=lathed('dovella',cat,(x,y,-9.139),start-6,189)
    else:
        g=Geo()
        # The block replaces the first shaft drum in the parametric masonry.
        h=6.247
        hh=(h-1.526)*.1
        g.cyl(0,0,0.,hh-.003,r,CUT,18)
        for j in range(8):
            d=r*(.379 if j%2==0 else .209)
            tx,ty=.946*r*cos(j*pi/4),.946*r*sin(j*pi/4)
            g.cyl(tx,ty,0,hh-.004,d,EARLY if j%3 else CUT,18)
            turned(g,tx,ty,0,[(0,d*1.5),(.139,d*1.1),(.174,d*1.31),(.237,d)],CUT,10)
        block=g.make('Tambor • col·locat al seu peu',cat,min(67,start-4),189,bevel=.006)
    loc=[];rot=[];length=[];swing=[]
    for k,p in path:
        u0=k-contact
        above=prop(u0,[(-26,-.666),(-20,-.647),(-17,-.249),(-12,1.154),(-9,1.723),(-6,1.638),(-4,1.047),(-2,.387),(-1,.127),(0,.001)])
        z=(-9.131 if hero else -9.139)+above
        release=prop(u0,[(0,0),(1,-.108),(2,-.081),(3,.041),(5,.661),(10,2.033),(13,2.341),(16,1.852)])
        if hero:release=prop(u0,[(0,0),(1,-.078),(2,-.118),(3,-.115),(4,-.124),(5,-.077),(6,.182),(7,.798),(9,2.201),(11,2.916),(13,3.02),(16,2.921)])
        p0=(p[0],p[1],z)
        dx=clamp(-u0/4.)*clamp((u0+21)/4.)
        loc.append((k,p0))
        rot.append((k,(.015*sin(k*1.48)*dx,.028*cos(k*.71)*dx,.168*sin(k*.53)*dx)))
        swing.append((k,(p[0],p[1],z+1.946+release)))
        length.append((k,top-z-1.946-release))
    for ob in [block]:
        anim(ob,'location',loc)
        anim(ob,'rotation_euler',rot)
    # Loose legs draw together outside the sockets, then trail the moving hook.
    sling_pos=[];sling_rot=[];sling_scale=[]
    for (k,p),(_,a0) in zip(loc,rot):
        dt=k-contact
        down=prop(dt,[(0,1.),(1,.914),(2,.889),(4,.942),(6,1.018),(10,1.)])
        away=prop(dt,[(0,1.),(2,1.),(3,.942),(5,.438),(7,.192),(12,.154)])
        h=swing[len(sling_pos)][1][2]-1.946
        lift=max(0.,h-p[2])+(1.-down)*1.141*ease((dt-1)/2.)
        shift=-lane*ease((dt-2.)/6.)
        sway=sin((dt-4)*.826)*.107*ease((dt-4.)/2.)
        if hero:
            shift=-lane*ease((dt-6.)/4.235)
            lift=max(0.,h-p[2])
            sway=.115*sin(1.811*(dt-8.))*ease((dt-7.)*.55)
            down=1.
            away=1.-.586*ease((dt-5.)/3.7)
        sling_pos.append((k,(p[0],p[1]+shift+1.56*sin(sway),p[2]+lift)))
        sling_rot.append((k,(a0[0]+sway,a0[1],a0[2] if hero else a0[2]-.133*ease((dt-3)/8.))))
        sling_scale.append((k,(away,away,down)))
    anim(ropes,'location',sling_pos);anim(ropes,'rotation_euler',sling_rot);anim(ropes,'scale',sling_scale)
    # The freed hook moves off the axis to allow the next courses to clear.
    for idx,(frame_,place) in enumerate(swing):
        disp=-lane*ease((frame_-contact-(6. if hero else 2.))/(4.235 if hero else 6.))
        swing[idx]=(frame_,(place[0],place[1]+disp,place[2]))
        old=path[idx][1]
        path[idx]=(frame_,(old[0],old[1]+disp,old[2]))
    car.animation_data_clear()
    anim(car,'location',path)
    anim(pulley,'location',swing)
    anim(runners,'scale',length,index=2)
    # Winch at the end of the rail, clear of the path followed by the lower block.
    wx=x+side*(u+.821);wy=y-lane-1.486
    use=contact+11
    winch(cat,(wx,wy,-9.996),pi,1.68 if side>0 else 1.731,'6e5b43',start-1,use,(x+side*u,y-lane-.773,top+.16),11 if hero else 9,1 if side<0 else 2)
    # A receiver in the recess behind the pier stays clear of both timber cheeks.
    receiver,_=play(cat,(x+1.359 if hero else x,y+.052 if hero else y+r*1.297+.483,-9.997),-1.524 if hero else .0,'creceive' if hero else 'cguide',1.741,contact-23,contact+14,contact-17,26,False,'685840',scarf='733b2a' if hero else '4c4033',costume=2 if hero else 3)
    if hero:
        # Clear the flight path between lifts. A short backward step and a turn along the pier.
        p0=receiver.location.copy()
        anim(receiver,'location',[(contact-2,p0),(contact+4,p0),(contact+6,p0+V((.075,.082,.036))),(contact+8,p0+V((.38,.278,.018))),(contact+10,p0+V((.53,.52,.028))),(contact+13,p0+V((.621,1.024,.004)))],'BEZIER')
        anim(receiver,'rotation_euler',[(contact+3,-1.524),(contact+7,-1.991),(contact+11,-2.947),(contact+14,-3.221)],'BEZIER',index=2)
    g=Geo()
    for i in (-1,1):
        g.roughblock(x+.411*i,y0,-9.902,.215,1.826,.184,.019,oak(1),.014,.187*i)
    chips(g,x,y0,-9.982,2.375,2.512,128,.127,'Rough • 1')
    g.make('Travesses de roure',cat,start-6,end+5)
def clear(x,y):
    if abs(x+1.816)<2.994 and 25.87<y<33.359:return False
    if min(abs(x-7.353),abs(x+7.353))<3.458 and 21.521<y<29.209:return False
    if any(hypot(x-v,y-w)<2.13 for v,w in [(1.609,20.443),(-3.434,17.7),(5.86,15.833),(-9.936,31.206)]):return False
    return True
def shifts(cat):
    for k,a,t,e,s in [(4,57,85,99,-1),(1,61,98,113,1),(6,59,89,108,-1)]:
        x,y,_=aps_xy(8.16,k*pi/7,0)
        timber_gin(cat,x,y,.683,a,t,e,s,k==6)
def masonry(cat):
    # Keep the centre clear for the supplies and the masonry-gang routes.
    rng=Random(1214)
    for j,(x,y,a,begin,end) in enumerate([
        (1.609,20.443,-.77,60,123),(-3.434,17.71,-2.763,67,111),
        (5.86,15.833,-.43,65,127),(-9.936,31.206,2.427,63,89),
        (-15.4,25.791,-.388,49,97),(2.262,24.987,1.303,61,129),
        (-13.412,14.379,.462,64,111),(9.939,12.536,2.518,94,132),
        (14.352,18.571,-.921,67,103)]):
        chisel(cat,x,y,-9.991,a,1.652+rng.random()*.114,begin,end,rng.choice([CUT,EARLY,REL]),rng.choice(['584e47','907758','544035','443e39']),[9,14,13,11,8,15,14,12,15][j],j%6)
        g=Geo((x,y,-9.989),a)
        for i in range(7):
            u=(i%3)*.527-.573;v=-.989-.292*(i//3)
            g.roughblock(u,v,.123,.487,.271,.233,.021,rng.choice([EARLY,CUT,NAT]),.016,.079*i)
        for i in range(3):
            g.rod((-.894,-.219-.061*i,.109),(-.576,-.638-.123*i,.023),.022,'Wrought',6)
        g.frame()
        chips(g,x,y-.13,-9.987,3.714,2.681,267,.108,'Rough • 1')
        g.make('Tallants, còdols i runa',cat,begin-3,end+3)
        scan('wooden_bucket_02',cat,points2(x,y,a,(.926,-.063,-9.99)),a+.276,h=.38,f1=begin-2,f2=end+2)
    # Short carry paths in unoccupied bays, on a different beat to the stone lifts.
    for i,(x,y,a,begin,end) in enumerate([(-13.271,19.237,1.43,63,107),(9.139,20.611,-.54,72,111),(2.618,27.831,-.14,69,116),(-6.115,13.531,1.58,72,109),(-14.664,30.02,1.45,83,111)]):
        h=rng.uniform(1.607,1.765);phase=begin-i*4;d=end-begin+i*4
        o,a=play(cat,(x,y,-9.993),a,'cliftcycle',h,begin,end,phase,d,False,rng.choice(['736451','745e49','563937']),costume=(i+4)%6)
        pailbridge(cat,o,a,phase,d,begin,end)
    # Timelapse workers leave the frame by walking behind a pier.
    for j,(x,y,u,v,t,d) in enumerate([(-12.761,11.985,12.755,11.61,58,46),(-6.742,19.177,-10.944,19.121,51,18),(-5.746,21.598,4.931,21.891,61,37),(14.213,20.537,7.311,18.624,73,29),(-10.636,29.524,-11.22,20.837,94,21),(7.341,20.613,2.941,21.404,98,18),(-2.219,19.277,-7.961,19.583,105,16)]):
        move(cat,(x,y,-9.984),(u,v,-9.984),'cwalk',1.641+.027*(j%6),t,t+d,cap=['554839','5d472c','564234','645043','87735f'][j%5],costume=(j+1)%6)
    # A pair on the upper path advance together to the architect's hut, instead of popping off on the skyline.
    move(cat,(-3.62,46.43,.037),(-21.53,39.927,.044),'cwalk',1.798,66,131,cap='645747',costume=3)
    move(cat,(-1.975,46.569,.037),(-20.541,40.382,.045),'cwalk',1.656,70,127,cap='826449',costume=0)
    move(cat,(25.11,4.219,.053),(-9.84,3.67,.057),'cwalk',1.739,88,141,cap='7f6c54',costume=1)
    move(cat,(-31.16,18.22,.066),(-29.331,48.63,.054),'cwalk',1.718,77,124,cap='41322b',costume=2)

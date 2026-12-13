"""One presawn bundle from banksman to the outboard landing. 1890s gin."""
from assembly import *
from envellit import oak
def quay(cat,axis,lines,x,y,z,L,H,a,b):
    # The first lift comes from the yard, then the empty block returns.
    # A platform cantilevers from ledger one on the outer row.
    s=-1 if y<0 else 1
    start=270
    stop=b
    dt=5 if s>0 else 0
    angle1=-s*1.3793;angle0=-s*.614
    flight=V((x+L*cos(angle1),y+L*sin(angle1),3.041+.009))
    g=Geo((0,flight.y,flight.z))
    wood=oak(0,-1)
    for j in range(13):
        g.roughblock(43.648,.2257*(j-6),-.052,2.348,.214,.101,.011,wood,.004,.003*cos(j))
    for j in (-1.,1.):
        u=j*1.113
        g.box((43.176,u,-.176),(3.051,.166,.169),'Timber')
        g.beam((42.913,u,-2.716),(44.598,u,-.232),.143,.161,'Timber')
        g.cyl(42.974,u,-3.026,-.096,.097,'Timber',7)
        g.cyl(43.115,u*1.194,-.185,.727,.049,'Timber',8)
        g.rod((42.708,u*1.194,.586),(43.682,u*1.194,.654),.036,'Timber',6)
        g.box((44.159,u,-.219),(.302,.228,.093),'Formwork')
        for d in [42.944,44.287]:
            g.cyl(d,u,-.011,.009,.028,'Wrought',7)
    # The carriage runs down two timber ways through the first ledger.
    for rail in (-.421,.421):
        g.box((41.586,rail,-.118),(4.144,.154,.167),wood)
        for k in range(8):
            px=43.449-.366*k
            g.rod((px,rail-.079,-.011),(px,rail+.081,-.011),.04,'Wrought',8)
        g.beam((42.91,rail,-1.781),(40.081,rail,-.194),.154,.172,wood)
    for k in range(11):
        g.box((41.12,.18*(k-5),-.046),(2.811,.177,.084),wood)
    g.make('Bastida • descarregador',cat,271,stop,bevel=.005)
    # Slew at a height sufficient to clear each platform. Anchor tip and line on
    # separate drives, leaving the bearers and block on the outboard boards.
    sx=[(268,angle0),(274,angle0),(277,blend(angle0,angle1,.117)),(281,blend(angle0,angle1,.7)),(284,angle1),(293,angle1),(296,blend(angle0,angle1,.183)),(298,angle0),(301,angle0),(305,blend(angle0,angle1,.028)),(308,blend(angle0,angle1,.169)),(311,blend(angle0,angle1,.558)),(314,blend(angle0,angle1,.927)),(316,angle1),(324,angle1),(327,blend(angle0,angle1,.91)),(332,angle0)]
    # Both hooks accelerate under load and come to rest directly above
    # the bearing pads. The gantry slews through 43.8 degrees.
    h=[(268,.875),(272,.875),(273,.998),(276,2.177),(279,3.872),(282,4.836),
       (283,4.903),(284,4.831),(285,4.643),(286,4.458),(287,4.268),(288,4.008),
       (289,3.874),(290,3.801),(291,3.769),(292,3.731),(293,4.37),(294,4.784),
       (295,4.996),(296,4.533),(297,3.641),(298,1.436),(299,.875),(300,.895),
       (301,1.042),(302,1.276),(303,1.621),(304,1.988),(305,2.401),(306,2.811),
       (307,3.181),(308,3.524),(309,3.804),(310,4.097),(311,4.288),(312,4.415),
       (313,4.446),(314,4.427),(315,4.365),(316,4.274),(317,4.159),
       (318,4.051),(319,3.977),(320,3.902),(321,3.837),(322,3.801),(323,3.768),
       (324,3.729),(325,4.084),(327,4.87),(329,5.037),(332,3.441)]
    anim(axis,'rotation_euler',[(f,prop(f-dt,sx)) for f in range(267,338)],index=2)
    travel=[(f,(L,0,prop(f-dt,h)-z)) for f in range(267,338)]
    anim(lines,'scale',[(f,H*.69-q[2]-.09) for f,q in travel],index=2)
    g=Geo()
    g.rod((0,-.077,.095),(0,.077,.095),.093,'Wrought',11)
    for j in [-1,1]:g.rod((0,j*.074,.093),(0,0,-.036),.036,'Wrought',7)
    g.pipe([(0.,0.,.061),(.0,.0,-.042),(.037,0,-.091),(.002,.0,-.128),(-.042,.0,-.119),(-.061,.0,-.064)],.018,'Steel',7)
    hook=g.make('Corriola • buida i en càrrega',cat,a,b,parent=axis)
    anim(hook,'location',travel)
    for when,last in [(290,stop-dt),(322,stop-dt)]:
        fw=when+dt
        pickup=(272 if when==290 else 299)+dt
        g=Geo()
        for j in [-1.,1.]:
            for t in [-1.,1.]:g.rod((0,0,-.091),(j*.394,t*.345,-.707),.023,'593926',8)
        strap=g.make('Eslingues • soltar a peu d’obra',cat,pickup,fw+3,parent=axis)
        # As the bearers come to rest, both upper sling legs lose tension.
        anim(strap,'location',[(f,(L,0,prop(min(f,fw)-dt,h)-z)) for f in range(267,338)])
        strap.shape_key_add(name='Tensió',from_mix=False)
        sk=strap.shape_key_add(name='Repòs',from_mix=False)
        v=np.array(g.v,dtype='f')
        t=np.clip((v[:,2]+.702)/.628,.0,1.)
        v[:,2]-=t*.135
        v[:,0]-=t*.075
        sk.data.foreach_set('co',v.ravel())
        anim(sk,'value',[(fw,.0),(fw+1,.208),(fw+2,1.)])
        g=Geo()
        for j in [-1.,1.]:
            g.box((j*.387,0,-.714),(.094,.776,.074),'Timber')
        from farga import patinated
        g.roughblock(0,0,-.421,.991,.641,.493,.019,'Montjuïc • early',.007,-.005)
        for j in range(2):
            g.box((.112*(-1)**j,0,-.166),(.043,.577,.018),'Timber')
        bundle=g.make('Carretó de pedra • en repòs',cat,(a if when==290 else 270+dt),min(stop,last+dt),bevel=.005)
        # World transform after the release, independent of the continuing empty hoist.
        def pose(f):
            f=max(f,pickup)
            angle=prop(min(f,fw)-dt,sx)
            run=ease((f-fw-3)/12.) if when==290 else 0.
            return (x+L*cos(angle)-run*3.427,y+L*sin(angle)+run*.014*s,prop(min(f,fw)-dt,h)+.012*sin(run*pi)),angle
        anim(bundle,'location',[(f,pose(f)[0]) for f in range(min(a,pickup),fw+18)])
        anim(bundle,'rotation_euler',[(f,pose(f)[1]) for f in range(min(a,pickup),fw+18)],index=2)
        from performance import play
        if when==290:
            # The second mason follows the trolley along its skids.
            from performance import channels
            person,dancer=play(cat,(0,0,0),0.,'cwalk',1.718,270,stop,0,17,False,'49382e',costume=2)
            stride=float(dancer['period'])*1.718
            hold=[];turn=[];timing=[];xt=.0
            for i in range(2*(stop-267)+1):
                f=i*.5+267
                t0=ease((f-fw-3.4)/12.73)
                step=.343+.017*sin(.536*(f-fw))+2.*t0
                if i and int(step)>int(xt):
                    flip=f-.5+.5*(int(step)-xt)/(step-xt)
                    timing.extend([(flip-.009,17.),(flip+.009,0.)])
                if abs(step-round(step))>.005:timing.append((f,17*(step%1.)))
                xt=step
                yaw=-pi/2+s*(.783*ease((fw+7-f)/5.9)-1.621*ease((f-fw-17)/6.1))+.039*sin(f*.789)
                x0=flight.x+.549-2.*t0*stride
                y0=flight.y-s*(.942-.235*t0)
                hold.append((f,(x0-.779*sin(yaw),y0+.779*cos(yaw),flight.z+.003)))
                turn.append((f,yaw))
            for shape in [person.data.shape_keys,*list(person.children)]:
                if not shape.animation_data or not shape.animation_data.action:continue
                for cu in channels(shape):
                    if cu.data_path not in ('location','rotation_quaternion','eval_time'):continue
                    keys=np.array([(tt,cu.evaluate(frame)) for tt,frame in timing],dtype='f')
                    cu.keyframe_points.clear();cu.keyframe_points.add(len(keys))
                    cu.keyframe_points.foreach_set('co',keys.ravel())
                    for pt in cu.keyframe_points:pt.interpolation='LINEAR'
                    cu.update()
            anim(person,'location',hold);anim(person,'rotation_euler',turn,index=2)
            px=flight.x+s*1.038*cos(angle1)
            py=flight.y+s*1.038*sin(angle1)
            play(cat,(px,py,flight.z+.007),angle1-s*pi/2,'crebedor',1.701,270+dt,stop,270+dt,61,False,'62513d',costume=1)
    g=Geo((x+L*cos(angle0),y+L*sin(angle0),.011),angle0)
    for j in [-.337,.337]:g.box((j,0,.026),(.216,.884,.104),'Timber')
    g.make('Soca del moll de càrrega',cat,a,b)
    g=Geo((x,y,z))
    g.box((.193,-.912,.452),(.683,.489,.744),'Formwork')
    g.rod((.164,-.613,.775),(.17,-1.194,.775),.089,'Wrought',9)
    g.hoop(.157,-1.03,.838,.29,.039,'Timber',11,6)
    g.make('Torn • suport',cat,a,b)
    from pedrera import winch
    winch(cat,(x+1.786,y-.762,z+.024),-pi*.114,1.749,'6a5540',a,b,(x+.125,y,H+.032),13,3)


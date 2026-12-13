"""A single setting on the eastern bell tower. Follow the two hands from outboard to the cradle."""
from portal import *
from farga import patinated
from performance import play,move,pailbridge
from cordage import rigged
def landing(cat,crew):
    r=Random(4219)
    deck=32.0+(98.45-32)*(3+.482)/13+.048
    steel=patinated('Pavó i òxid');bright=patinated('Eix tornejat',1)
    # The front is in +X. The two jambs flank a removable section of rail.
    # Bank the trolley on a short second runway cantilevered from a shoe on the travelling bridge.
    g=Geo()
    for x in [32.011,35.029]:
        for j in (-1,1):
            y=-14.94+.522*j
            g.rod((x-.197,y,54.566),(x+.197,y,54.566),.127,steel,16)
            for s in (-1,1):
                g.rod((x+.143*s,y,54.566),(x+.166*s,y,54.566),.152,bright,16)
                g.rod((x+.17*s,y,54.566),(x+.201*s,y,54.566),.047,steel,9)
    for j in [-1,1]:
        y=-14.94+.543*j
        g.beam((31.163,y,54.35),(39.98,y,54.35),.186,.239,'Timber')
        g.beam((31.731,y,54.546),(39.98,y,54.546),.121,.117,steel)
        g.rod((34.938,y,54.18),(35.029,y,55.938),.124,'Timber',8)
        g.rod((35.026,y,55.893),(39.851,y,54.546),.033,steel,8)
        g.rod((31.739,y,54.456),(35.053,y,55.912),.032,steel,8)
        g.box((31.995,y,54.051),(.706,.448,.48),EARLY)
        for x in [31.276,32.479,33.663,34.878,35.992,36.532,37.861,38.707,39.82]:
            g.box((x,y,54.355),(.125,.209,.281),steel)
            g.rod((x,y-.139,54.361),(x,y+.139,54.361),.048,bright,7)
            g.beam((x,y,54.218),(x,-14.947,54.221),.117,.143,'Timber')
    from pescant import height
    boom=g.make('Bigues en volada',cat,389,427,bevel=.005)
    anim(boom,'location',[(f,(0.,0.,height(f)-48.78)) for f in range(387,429)])
    g=Geo()
    for y in [-.523,.523]:
        for x in [-.379,.379]:
            g.rod((x,y-.088,.53),(x,y+.088,.53),.172,steel,13)
            g.rod((x,y-.165,.53),(x,y+.165,.53),.065,bright,8)
        g.beam((-.574,y,.24),(.574,y,.24),.162,.196,'Timber')
        g.rod((-.359,y,.323),(.0,0,.001),.045,steel,8)
        g.rod((.354,y,.323),(.0,0,.001),.053,steel,8)
    for y in (-.092,.095):
        g.box((0,y,.103),(.411,.028,.474),steel)
    g.rod((0,-.101,.105),(0,.102,.105),.167,bright,21)
    g.rod((0,-.144,.105),(0,.145,.105),.041,steel,8)
    car=g.make('Galera • centrador mòbil',cat,393,427,bevel=.005)
    g=Geo()
    for s in [-1,1]:g.rod((.145*s,0,0),(.127*s,0,-1),.022,'Rope',9)
    running=g.make('Corda de tracció • 2 ramals',cat,393,427,parent=car)
    g=Geo()
    for y in [-.094,.094]:
        g.rod((0,y,0),(0,y,-.203),.035,steel,7)
        g.box((0,y,0),(.31,.037,.31),steel)
        g.rod((0,y-.015,0),(0,y+.015,0),.071,bright,9)
        g.rod((0,y-.037,0),(0,y+.037,0),.046,steel,6)
        g.rod((0,y,-.21),(0,0,-.255),.031,steel,7)
    g.rod((0,-.07,0),(0,.07,0),.132,bright,20)
    h=[(.0,.0,-.219),(.0,.0,-.302)]
    for j in range(13):
        a=j*.439
        h.append((.076*sin(a),0.,-.302+.078*(cos(a)-1)))
    g.pipe(h,.021,steel,10)
    hook=g.make('Politja inferior',cat,393,427,bevel=.004)
    g=Geo()
    for i in range(4):
        x=(i-1.5)*.212
        g.roughblock(x,0,.136,.209,.984,.092,.009,'Formwork',.009,.006*(i-1))
        for y in [.27,-.27]:
            g.cyl(x,y,.181,.188,.016,steel,6)
    for j in [-1,1]:
        g.roughblock(0,.293*j,.043,.951,.142,.087,.007,'Timber',.008)
        g.roughblock(j*.213,.007,.423,.422,.892,.492,.026,NAT if j==1 else CUT,.024,j*.009)
        for k in range(8):
            y=r.uniform(-.347,.292)
            g.rod((j*.212,y,.658),(j*.31,y+.031,.656),.0063,REL,5)
    for j in range(47):
        x,y=r.uniform(-.378,.381),r.uniform(-.367,.384)
        g.sphere((x,y,.665+r.uniform(-.011,.008)),(.018,.011,.006),EARLY if j%2==0 else CUT,5,4,.42)
    tray=g.make('Safata i dues dovelles',cat,393,425,bevel=.003)
    g=Geo()
    for xsign in [-1,1]:
        for ysign in [-1,1]:
            p=(xsign*.477,.362*ysign,.111)
            seq=[(xsign*.018,ysign*.015,1.467),(xsign*.043,.03*ysign,1.378),(xsign*.419,ysign*.383,.702),(xsign*.458,ysign*.371,.509),p,(xsign*.432,.354*ysign,.087)]
            rigged(g,seq,.019,macro=False,seed=xsign*11+ysign*17)
            g.rod((xsign*.441,.332*ysign,.104),(xsign*.472,.382*ysign,.104),.037,steel,6)
    for j in range(8):
        g.hoop(0,0,1.349+j*.019,.067-.005*j,.013,'Rope',12,7)
    g.pipe([(0,.034,.01+1.494+.049*sin(k*pi/18)) if k==0 else (.047*cos(k*pi/18),.013,1.455+.08*sin(k*pi/18)) for k in range(19)],.012,'Rope',7)
    rig=g.make('Eslingues',cat,393,424,parent=tray)
    stage=[];rack=[];block=[];length=[];pitch=[]
    fixed=54.049
    for f in range(392,429):
        fixed=54.049+height(f)-48.78
        # Real working levels. Speed falls as the load clears the shear pole.
        x=prop(f,[(392,39.779),(397,39.746),(400,39.701),(401,39.62),(402,39.395),(403,38.918),(404,38.341),(405,37.926),(406,37.785),(407,37.729),(408,37.704),(409,37.715)])
        y=-14.954+.018*sin(1.391*f)*clamp((407-f)*.144)
        a=prop(f,[(392,-2.376),(395,-1.048),(396,-.674),(397,-.392),(398,-.057),(399,.257),(400,.548),(401,.812),(402,1.036),(403,1.137),(404,1.007),(405,.671),(406,.418),(407,.185),(408,.038),(409,.003)])
        release=prop(f,[(411,.0),(412,-.088),(413,-.121),(414,-.085),(415,.132),(416,.363),(417,.723)])
        stage.append((f,(x,y,deck+a)))
        if f>414:x+=1.604*ease((f-414)/5)
        rack.append((f,(x,y,fixed)))
        z=deck+a+1.884+release+max(0.,fixed-54.049)*ease((f-415)/4.)+.883*ease((f-417.)/4)
        block.append((f,(x,y,z)))
        length.append((f,fixed-z))
        wet=clamp((409-f)/11)
        pitch.append((f,(.019*cos(f*1.291)*wet,.026*sin(f*.844)*wet,.151*sin(f*.511)*wet)))
    anim(car,'location',rack)
    anim(running,'scale',length,index=2);anim(hook,'location',block)
    anim(tray,'location',stage);anim(tray,'rotation_euler',pitch)
    # On the ground the net visibly slackens. The four outer legs stay at their
    # deck bearings and the eye falls onto the stone after the retaining pin is drawn.
    rig.shape_key_add(name='Tensió',from_mix=False)
    for name,pull,at in [('Alleujament',.137,[(410,0.),(412,.714),(413,1.),(415,.0)]),('Repòs',.728,[(413,0.),(414,.124),(415,.592),(417,1.)])]:
        sk=rig.shape_key_add(name=name,from_mix=False)
        co=np.array(g.v,dtype='f')
        q=np.clip((co[:,2]-.683)/.79,0.,1.)
        u=np.sin(q*pi)
        co[:,2]-=pull*q
        co[:,0]+=pull*(.164*q+.239*np.sign(co[:,0])*u)
        co[:,1]-=pull*(.316*q+.084*np.sign(co[:,1])*u)
        sk.data.foreach_set('co',co.ravel())
        anim(sk,'value',at)
    from pescant import cordeta
    cordeta(cat,deck,block,stage)
    # The mason on the apron receives the load, the man below advances mortar.
    ob,a=play(crew,(37.718,-15.927,deck+.001),pi,'cseat',1.758,391,424,392,26,cap='564236',costume=1)
    anim(ob,'location',[(416,(37.718,-15.927,deck+.001)),(418,(37.706,-15.948,deck+.011)),(419,(37.704,-15.957,deck+.008)),(421,(37.694,-15.961,deck+.003)),(423,(37.686,-15.959,deck+.001))])
    anim(ob,'rotation_euler',[(416,pi),(419,3.117),(423,3.049)],index=2)
    ob,a=play(crew,(37.39,-17.536,deck-2.459),-2.516,'clift',1.665,390,421,392,24,False,'64594b',costume=2)
    pailbridge(crew,ob,a,392,24,390,421)
    g=Geo()
    for x,y in []:  # the knots are now part of the uprights in andami
        for k in range(6):
            g.hoop(x,y,deck+.09+k*.026,.082+.003*sin(k),.014,'Rope',13,6)
        g.rod((x-.034,y-.037,deck+.067),(x+.069,y+.063,deck+.279),.012,'Rope',7)
    # Scuffed timber grain, worn through at the landing and wet sand at the foot of the stage.
    for j in range(112):
        x=r.uniform(37.139,38.157);y=r.uniform(-15.997,-13.854)
        g.sphere((x,y,deck+.003),(.013,.011,.008),r.choice([CUT,EARLY,REL]),6,3,.348)
    g.make('Lligades i pols',cat,390,426)

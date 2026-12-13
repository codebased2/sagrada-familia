"""Tower cranes in the 1980s and 1990s photographs. Followed by the recorded
late fleet (Cranes & Access 26, issue 4, pp.56-57). Working envelopes, loads,
orientations and temporary marine yard arrangements are reconstructed."""
from grua import *
from bastidors import board,tubes
from encofrats import warren,joist,straps
def mount(cat,p,f,end=844,west=True):
    x,y,z=p
    g=Geo((x,y,z));green=tubes()[-1]
    s=-1 if west else 1
    # Ties back to the portal and tower cores support the load spreader.
    g.box((.15*s,.0,-.435),(7.92,7.932,.867),'Mortar')
    for side in [-1.,1.]:
        y0=side*2.807
        q=(s*7.867,y0,0.)
        warren(g,(-s*3.872,y0,-.257),q,green,'Steel',2.278,1.37,.127)
        g.beam((0,y0,-1.735),(s*8.367,side*6.48,-9.837),.568,.743,'Steel')
        g.beam((-s*2.951,y0,-1.465),(s*7.866,side*6.17,-14.311),.486,.437,green)
        for k in range(4):
            xx=(k-1.5)*1.553
            g.box((xx,side*3.387,.273),(1.521,.977,.978),'Basalt')
            for v in [-1.,1.]:
                g.cyl(xx+v*.39,side*3.387,.493,.819,.056,'Steel',7)
        straps(g,(-4.,side*4.01,0.),(4.,side*4.01,0.),board(1),'Yellow','Steel')
    g.make('Bastida de la base de la grua',cat,f,end)
def pack(cat,hook,a,b,kind):
    orange,gold,zinc,light,red,green=tubes()
    rng=Random(4735+a)
    g=Geo()
    for s in (-1.,1.):
        # Swage fittings, ears & the two opposed basket hitches.
        g.rod((.036*s,.0,-.684),(s*1.194,0,-1.964),.047,'Cable',7)
        g.rod((1.141*s,.0,-1.895),(1.229*s,0,-2.063),.063,'Steel',7)
        for t in [-1,1]:
            g.rod((s*1.131,0.,-2.09),(s*1.234,t*.636,-3.41),.052,red,7)
            g.rod((s*1.234,t*.636,-3.41),(s*1.234,t*.636,-4.038),.049,red,7)
    g.box((0,.0,-2.041),(2.78,.225,.267),gold)
    # Rest the dispatch on timber dunnage above the toe board. The spreader,
    # hooks and cables are a separate moving assembly from the material.
    lift=g.make('Jàssera de repartiment',cat,a,b,parent=hook)
    g=Geo()
    for s in [-1,1]:g.box((s*1.232,0,-4.094),(.126,1.477,.126),zinc)
    if kind==1:
        for j in range(8):
            g.box((.0,0.,-3.996+.081*j),(3.544,1.17,.068),board(rng.choice([0,1,2,3,4])))
        for s in [-1.,1.]:
            g.box((1.431*s,0.,-3.679),(.051,1.199,.703),green)
    elif kind==2:
        for k in range(2):
            for j in range(6):
                g.box(((j-2.5)*.535,0,-3.866+.336*k),(.521,1.041,.328),rng.choice([LIT,BONE,HNY]))
                for s in (-1.,1.):
                    g.box(((j-2.5)*.535,.521*s,-3.866+.336*k),(.033,.011,.329),green)
        for s in [-1.,1.]:
            g.box((0,.428*s,-4.037),(3.324,.133,.069),board(1))
    else:
        for j in range(9):
            for i in range(4):
                y=.1327*(j-4)+.051*(i%2)
                z=-3.986+.122*i
                h=rng.uniform(-.091,.097)
                g.rod((-2.789+h,y,z),(2.773+h,y,z),.061,orange if (i+j)%7==1 else zinc,9)
                for t in [-1,1]:g.rod((t*2.742+h,y,z),(t*2.781+h,y,z),.065,'Steel',9)
    arrival={769:(783,-4.841,-20.541,40.682+1.222,1.569,790),803:(818,-5.379,7.503,37.174+1.218,1.581,829)}
    end=b
    if a in arrival:
        f,x,y,z,az,end=arrival[a]
    o=g.make('Materials de l’encofrat',cat,a,b,parent=hook)
    anim(o,'rotation_euler',[(f,.039*sin(.713*f)+.021*cos(.431*f+.943)) for f in range(a,b+4,2)],index=1)
    anim(o,'rotation_euler',[(f,.036*cos(.546*f-.741)) for f in range(a,b+4,2)],index=0)
    if a in arrival:
        floor=z-1.218
        # Rotations reach zero under the last metre of approach.
        for ang in range(2):
            anim(o,'rotation_euler',[(f-1,.0),(f,.0),(f+1,.0)],index=ang)
        g=Geo()
        for s in [-1.,1.]:
            g.rod((.036*s,0.,-.684),(1.194*s,0.,-1.964),.039,'Cable',7)
            g.rod((1.142*s,0.,-1.895),(1.227*s,0.,-2.063),.066,'Steel',7)
            for t in [-1.,1.]:
                g.pipe([(s*1.131,0.,-2.09),(s*1.167,.31*t,-2.731),(s*1.198,.47*t,-3.397),(s*1.21,.369*t,-3.731)],.032,red,7)
                g.rod((s*1.21,.369*t,-3.739),(s*1.214,.351*t,-3.871),.048,zinc,7)
        g.box((0,0,-2.041),(2.78,.225,.267),gold)
        unslung=g.make('Retorn buit',cat,b,791 if a==769 else 835,parent=hook)
        anim(unslung,'rotation_euler',[(b,0.),(b+2,.081),(b+5,-.036),(b+9,.006)],index=0)
        o2=o.copy();o2.parent=None;o2.animation_data_clear()
        o2.name='Feix assentat a l’alçada de treball'
        o.users_collection[0].objects.link(o2)
        o2.location=(x,y,z+4.157);o2.rotation_euler=(0,0,az)
        show(o2,b,end)
        g=Geo((x,y,floor),az)
        for s in [-1.,1.]:
            g.box((s*.826,0,.597),(.091,1.377,1.191),board(3))
            for t in [-1.,1.]:
                g.beam((s*.826,.583*t,.047),(s*.387,.584*t,1.177),.072,.069,orange)
            g.box((s*.826,0,1.122),(1.076,1.433,.196),board(4))
        for t in [-1.,1.]:
            g.box((0.,.584*t,.084),(2.043,.118,.123),green)
        g.make('Bancada • rebre el feix',cat,f-4,end+1)
    return o
def assisted(cat,foot,top,L,start,end,paint,knots,loads,heavy=False,install=3,climb=None):
    # Maintain true under-hook radius and clear the blocks at both stops.
    records=[]
    for (f,x,y,z,u) in knots:
        assert hypot(x-foot[0],y-foot[1])<L-.47,(x,y,foot)
        assert z<top-.61,(z,top)
        records.append((f,x,y,z,u))
    rr=rig_controls(foot,records)
    # PCHIP interpolation slows for the handoff. Avoid velocity reversals
    # at the boundary between a slewing and a hoisting action.
    def val(t,k):
        n=0
        while n<len(rr)-2 and t>rr[n+1][0]:n+=1
        def slope(i):return (rr[i+1][k]-rr[i][k])/(rr[i+1][0]-rr[i][0])
        def deriv(i):
            if i in (0,len(rr)-1):return 0.
            l=slope(i-1);r=slope(i)
            return 2*l*r/(l+r) if l*r>0. else 0.
        dt=rr[n+1][0]-rr[n][0]
        u=clamp((t-rr[n][0])/dt)
        return blend(rr[n][k],rr[n+1][k],ease(u))+dt*(u*(1-u)**2*deriv(n)-u*u*(1-u)*deriv(n+1))
    ctrl=[(j*.5,*(val(j*.5,k) for k in range(1,5))) for j in range(2*start-2,2*end+2)]
    hook=tower_crane(cat,foot,top,L,start,end,controls=ctrl,color=paint,heavy=heavy,load=False,install=install,climb=climb)
    for a,b,k in loads:
        if k==-1:bucket(cat,hook,a,b)
        else:pack(cat,hook,a,b,k)
    return hook

def lifting(cat):
    primers(cat,last=844)
    paint=mat('Torre de l’obra • ivori','dbcfad',.476,.344)
    clay=mat('Ploma • pintura groga','eaa834',.536,.377)
    # Indicative pre-Potain luffing envelope. The white and ochre cranes
    # can both be seen in SF897EE7B9F.
    foot=(13.292,-13.649,.0)
    h=assisted(cat,foot,66.612,42.,716,791,paint,[
       (716,26.,-35.,9.7,.21),(720,25.,-35.,33.,.41),
       (726,-9.82,-42.71,28.69,1.038),(729,-4.177,-47.3,9.486,.322),
       (731,-1.721,-49.201,3.619,.187),(732,-1.697,-49.203,3.623,.186),
       (733,-.212,-49.,6.962,.166),(734,1.247,-48.731,6.27,.134),
       (735,1.294,-48.718,5.941,.127),(736,1.294,-48.718,5.941,.127),
       (739,.698,-48.249,18.873,.231),(741,-1.269,-48.447,30.384,.172),
       (742,-3.559,-47.338,30.821,.134),(743,-5.736,-46.217,28.446,.073),
       (745,-7.521,-45.091,23.364,-.012),(746,-7.509,-45.012,21.478,-.005),
       (747,-7.5,-45.,20.532,.0),(749,-7.5,-45.,20.532,.0),
       (751,-7.787,-44.184,28.552,-.031),(753,-7.315,-41.712,34.317,.263),
       (756,-7.41,-37.52,34.619,.171),(758,-7.461,-37.42,31.112,.052),
       (761,-6.51,-37.017,41.57,-.031),
       (765,4.331,-30.001,51.448,-.033),(768,14.16,-26.041,38.064,.164),
       (770,14.29,-26.421,36.792,.106),(772,11.13,-26.11,47.33,-.173),
       (776,3.117,-20.48,55.961,-.416),(779,-1.32,-20.611,51.74,.44),
       (782,-4.809,-20.573,46.39,1.555),(783,-4.841,-20.541,46.061,1.569),(784,-4.84,-20.54,46.263,1.569),
       (785,-4.308,-20.544,49.076,1.265),(788,-11.162,-20.447,57.772,.624),(790,-22.173,-19.225,61.437,.126)],
       [(716,733,-1),(769,784,1)])
    from ametlla import wait,supports
    wait(cat,h);supports(cat)
    # First Potain on the Passion side, 1998. 60 m horizontal jib and 127 m under the hook.
    foot=(-25.697,-.34,54.)
    mount(cat,foot,775)
    assisted(cat,foot,128.181,60.,781,844,clay,[
        (781,-31.73,-33.712,31.325,.0),(786,-16.433,-21.414,63.56,.947),
        (792,-1.21,-7.547,62.67,1.51),(795,6.416,3.714,52.913,1.848),
        (798,16.52,8.23,42.194,2.216),(802,25.108,24.702,19.842,1.412),
        (805,24.111,26.331,45.622,.716),(808,11.616,15.236,64.769,.214),
        (811,3.712,9.416,61.766,.371),(814,-4.315,6.917,46.938,1.412),
        (817,-5.33,7.386,42.97,1.541),(818,-5.379,7.503,42.549,1.581),(819,-5.378,7.51,42.924,1.581),
        (821,-4.312,6.321,54.817,1.406),(825,-12.562,10.628,81.226,.511),
        (829,-25.416,31.556,74.43,.281),(833,-28.446,38.548,42.374,.661),
        (835,-28.603,38.703,11.914,.556),(837,-27.319,38.633,47.413,.531),
        (841,-14.629,22.439,84.274,1.338),(844,1.527,21.37,78.399,1.728)],
        [(781,802,-1),(803,819,0),(835,844,2)],True,5)
    # Small MC50A, relocated to the cutting yard around 2001.
    tower_crane(cat,(28.646,32.116,.0),31.187,20.,785,797,az=-1.64,span=.617,period=24,color=clay,install=2)
    # MD238B, 80.7 under the hook. The tip is swung directly past the lens as
    # we enter the crossing, then follows the northeast side of the apse.
    assisted(cat,(1.421,36.421,.0),81.832,60.,785,844,clay,[
        # The jib is already connected when the arch opens onto the sky.
        # Start in the northern yard and slew into the transept with the bucket.
        (785,5.487,63.326,31.52,-.923),(787,1.196,62.76,38.479,-.871),(790,-9.824,55.441,51.148,-.721),
        (793,-16.298,40.263,61.491,-.457),
        (796,-13.413,26.226,57.417,-.311),(801,-6.611,7.57,54.07,-.108),
        (806,.794,-3.129,49.428,.211),(810,12.716,-4.317,48.712,.811),
        (813,17.64,-4.141,47.672,1.793),(818,27.114,18.711,59.614,1.421),
        (821,31.117,29.416,29.617,.548),(824,31.112,30.817,9.726,.456),
        (827,27.316,28.964,47.416,.478),(830,13.618,23.914,68.661,.753),
        (833,3.123,25.846,71.617,.266),(838,-4.832,20.311,71.428,.216),
        (841,1.716,24.821,76.821,-.133),(844,11.316,28.23,68.114,-.248)],
        [(785,822,-1),(824,844,1)],True,4,climb=[(785,52.313),(787,63.195),(790,76.72),(792,81.832),(844,81.832)])
    # Sept 2001 and mid 2004 machines. Their bases are estimated from available obliques.
    tower_crane(cat,(-39.435,-22.017,.0),116.05,35.,799,844,az=.481,span=.997,period=39,color=clay,install=3)
    tower_crane(cat,(31.117,-31.631,.0),35.12,22.5,798,844,az=.214,span=1.113,period=29,color=clay,install=2)
    foot=(25.533,-.56,54.)
    mount(cat,foot,811,844,False)
    tower_crane(cat,foot,111.331,35.,814,844,az=pi+.238,span=.971,period=43,color=clay,install=4,heavy=True)


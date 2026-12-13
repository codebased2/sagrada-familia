"""18th and 19th century shop iron, stone haulage and the traveling camera."""
from milieu import *
from groves import grow

def frenet(table,t):
    # Cubic Hermite spline in frame time with restrained extrema. Each row contains
    # frame, optical centre XYZ, aim XYZ and focal length in millimetres.
    f=blend(table[0][0],table[-1][0],t)
    i=max(0,min(len(table)-2,next((j for j in range(len(table)-1) if f<=table[j+1][0]),len(table)-2)))
    def xyz(j):return np.asarray(table[j][1:],dtype=float)
    def v(j):
        p=max(0,j-1);q=min(len(table)-1,j+1)
        a=(xyz(q)-xyz(p))/(table[q][0]-table[p][0])
        if p==j or q==j:return a
        h=(xyz(j)-xyz(p))/(table[j][0]-table[p][0])
        k=(xyz(q)-xyz(j))/(table[q][0]-table[j][0])
        return np.where(h*k>0,np.clip(a,-np.abs(h)*2.6,np.abs(h)*2.6).clip(-np.abs(k)*2.6,np.abs(k)*2.6),0.)
    dt=table[i+1][0]-table[i][0]
    u=(f-table[i][0])/dt
    a=xyz(i);b=xyz(i+1)
    r=a+u*u*(3.-2*u)*(b-a)+u*(u-1.)*dt*((u-1.)*v(i)+u*v(i+1))
    return tuple(r[:3]),tuple(r[3:6]),float(r[6])
def bogie_y(f):
    # First acceleration under load, a steady walk through the close view, then accelerated time.
    q=clamp((f-272.)/6.)
    # integral of a speed easing over 6 frames
    slow=(6*q**3-3*q**4)+max(0.,f-278.)
    h=clamp((f-290.)/27.)
    fast=27*(h**3-.5*h**4)+max(0.,f-317.)
    return -24.814+.096*(f-268)-.0275*slow+.641*fast
def trackfocus(t):
    centre,aim,lens=corso(t)
    u=ease((t*126-6.)/9.)
    target=(47.126-.335*u,bogie_y(270+t*126)-.402-1.223*u,.485+.653*u)
    return blend((V(centre)-V(target)).length,(V(centre)-V(aim)).length,ease((t-.143)*9.3))
def corso(t):
    return frenet([
     [270,48.863,-25.643,.443,46.901,bogie_y(270)-.213,.444,40.116],
     [276,48.96,-25.458,.546,46.819,bogie_y(276)-.154,.513,40.193],
     [281,49.529,-25.037,.824,46.672,bogie_y(281)-.621,.829,41.706],
     [286,50.096,-25.246,1.311,46.614,bogie_y(286)-1.209,1.129,42.887],
     [290,50.319,-26.725,2.036,46.195,bogie_y(290)-1.016,1.357,40.644],
     [294,51.661,-28.198,3.184,45.471,-21.337,1.676,37.568],
     [300,53.792,-25.861,4.774,44.066,-17.754,2.371,34.218],
     [305,55.811,-23.528,5.916,42.943,-14.512,2.621,33.407],
     [311,59.462,-22.397,7.53,41.181,-11.527,4.263,32.961],
     [319,65.782,-22.746,10.848,37.681,-7.401,6.841,32.019],
     [330,76.525,-23.274,14.123,34.462,-1.794,11.179,29.371],
     [347,88.476,-15.33,18.299,33.889,.19,16.741,29.64],
     [373,103.377,3.21,20.549,33.213,.12,21.293,25.116],
     [396,112.916,17.256,22.772,32.512,.201,25.248,22.633]],t)
def torre(t):
    return frenet([
     [397,44.378,-20.663,48.822,38.553,-15.471,50.168,39.859],
     [402,45.154,-21.224,50.969,38.184,-15.37,51.146,46.886],
     [409,46.528,-22.197,52.145,37.462,-15.307,50.725,46.275],
     [415,47.993,-23.864,53.552,36.74,-14.747,51.829,42.041],
     [424,52.345,-28.441,58.159,35.271,-12.692,57.962,37.517],
     [433,56.838,-30.466,62.938,34.217,-10.651,62.364,35.428],
     [452,68.644,-21.912,76.339,33.626,-9.182,76.52,35.973],
     [464,76.593,-14.521,85.398,33.633,-8.421,85.933,34.734],
     [477,89.687,-3.16,95.358,33.612,-5.39,90.816,32.461],
     [485,101.115,7.085,97.469,32.915,-2.905,84.058,29.912],
     [496,128.947,23.494,102.368,28.514,-1.535,70.081,26.092],
     [511,190.293,68.415,116.13,18.613,1.723,47.461,24.173],
     [521,218.256,92.176,125.012,12.193,4.168,36.771,24.517],
     [526,221.94,95.68,126.053,11.25,4.571,35.739,24.636]],t)
def passing(cat):
    # Measured narrow-gauge clearances with flange running inside each rail.
    rng=Random(5010)
    from farga import patinated,wheel,sideboard
    from envellit import lime_rind,oak
    steel=patinated('Track • polished steel',1.)
    iron=patinated('Track • cast')
    wood=oak(0,-1)
    umber=pbr('Tallow','4c3427','sandstone_cracks',.081,.489,.003,.811,.684,.0007)
    g=Geo((46.576,-28.615,.046),pi/2)
    for k in range(73):
        xc=.672*k
        a=rng.uniform(-.026,.026);hh=rng.uniform(.044,.055)
        g.roughblock(xc,rng.uniform(-.066,.064),hh-.059,.234,1.341,.141,.011,oak(1,-1),.0084,a)
        for j in (-1,1):
            y=.402*j
            g.roughblock(xc,y,.061,.195,.219,.021,.008,iron,.002)
            for s in [-1,1]:
                g.cyl(xc,y+.078*s,.058,.098,.019,iron,6)
                g.box((xc,y+.068*s,.101),(.043,.054,.015),iron,.034)
    for j in (-1,1):
        y=.402*j
        for k in range(9):
            z=.079;x=k*5.43;L=5.425
            for zz,w,h,m in [(0,.108,.018,iron),(.049,.023,.097,iron),(.089,.048,.021,iron),(.103,.054,.014,steel)]:
                g.box((x+L*.5,y,z+zz),(L,w,h),m)
            for s in [-1,1]:
                g.box((x,y+s*.024,z+.049),(.43,.019,.065),iron)
                for u in [-.142,-.052,.052,.142]:
                    g.rod((x+u,y-.047,.127),(x+u,y+.046,.127),.014,iron,7,smooth=False)
    g.make('Rails, flitch plates, spikes',cat,268,527,bevel=.0026)
    g=Geo()
    from saulo import stones
    stones(g,cat,rng)
    g.make('Ballast and spoil • sleepers',cat,264,335)
    root=empty('Bogie • 1890s',cat)
    root.rotation_euler.z=pi*.5
    anim(root,'location',[(f,(46.576+sin(f*1.737)*.0017,bogie_y(f),.046+.00163*sin(bogie_y(f)*T/.672))) for f in range(266,357)])
    g=Geo()
    for side in [-1,1]:
        y=.473*side
        g.roughblock(.014,y,.484,1.722,.093,.123,.006,wood,.004)
        for z in [.434,.556]:
            g.box((0,y,z),(1.726,.11,.021),iron)
        for x in [-.548,.548]:
            g.box((x,y,.424),(.183,.116,.135),iron)
            g.box((x,y,.46),(.241,.121,.032),iron)
            for s in [-1,1]:
                g.rod((x+s*.083,y,.403),(x+s*.083,y,.532),.016,steel,6)
                g.rod((x+s*.083,y,.391),(x+s*.083,y,.423),.028,iron,6)
            g.rod((x,y*.98,.364),(x,y*1.181,.364),.087,iron,16)
        for i in range(7):
            x=-.724+.245*i
            g.rod((x,y-.071,.505),(x,y+.072,.505),.016,iron,7)
        g.rod((-.747,y,.516),(-1.555,y,.984),.048,wood,11)
        g.rod((-.777,y,.557),(-.996,y,.664),.056,iron,11)
        g.box((0,y,.647),(1.814,.066,.135),wood)
        sideboard(g,(.473+.0474)*side,umber,iron,rng)
    g.rod((-1.54,.531,.996),(-1.54,-.531,.996),.034,oak(1,-1),24)
    for s in [-1,1]:
        g.rod((-1.54,.483*s,.996),(-1.54,.539*s,.996),.046,iron,16)
        for d in [-.078,-.064,.065,.079]:
            t=(.266+d)*s
            g.rod((-1.54,t,.996),(-1.54,t+.012*s,.996),.0347,umber,16)
    saddle=oak(1,0)
    for k in range(8):
        g.roughblock(-.783+.226*k,0,.602,.223,1.145,.101,.005,saddle,.003)
        for s in [-1,1]:g.cyl(-.783+.226*k,.492*s,.648,.656,.019,iron,6)
    for x in [-.847,.854]:
        for j in [-1,1]:
            y=.493*j
            g.box((x,y,.516),(.094,.141,.161),iron)
            g.rod((x,y*.794,.47),(x,y*1.173,.47),.017,steel,7)
            g.rod((x,y*.794,.563),(x,y*1.173,.563),.017,iron,7)
    for y in [-.573,.573]:
        for k in range(16):
            x=-.86+.117*k
            g.rod((x,y-.008,.616),(x,y+.009,.616),.009,iron,7)
    # Sand and spall in the rebates, irregular marks at the clamp lines.
    dust=Random(1974)
    for j in range(2):
        for i in range(94):
            x=dust.uniform(-.858,.858)
            y=(-1 if j else 1)*dust.uniform(.433,.57)
            rad=dust.uniform(.0012,.0073)
            g.sphere((x,y,.651),(.81*rad,1.131*rad,rad*.77),dust.choice(['Loam','Quarry floor',umber,'Cut','Timber']),6,3,.362)
        for l in [-.54,.54]:
            s=(-1 if j else 1)
            g.rod((l,.518*s,.379),(l,.542*s,.379),.059,iron,19)
            g.rod((l,.543*s,.379),(l,.556*s,.379),.054,steel,21)
    g.make('Cart deck • oak with iron plates',cat,268,353,bevel=.0018,parent=root)
    from cordage import rigged
    from stone import limestone
    g=Geo()
    for j in range(2):
        x=(j-.5)*.771
        rise=.492-.013*j
        w=.826-.029*j
        g.frame((x,.0,.651),-.006+j*.022)
        limestone(g,(0,0,rise*.5),(.737,w,rise),lime_rind('Carreu al peu • '+str(j),'b49c81' if not j else 'cfb493',.996,2.542+j*.423),.0073,1611+j*271)
        g.frame()
        for i in range(2):
            tx=x+.522*i-.261
            angle=-.006+j*.022
            shift=(tx-x)*angle
            lo=shift-w*.5-.014
            hi=shift+w*.5+.014
            top=.651+rise+.013
            tx2=tx+.0189-2*.018*j
            path=[(tx,.272,.407),(tx,-.468,.405),(tx,-.545,.419),(tx,-.588,.542),
                  (tx,-.588,.614),(tx,-.565,.683),(tx,lo,.756),(tx2,lo,top-.061),
                  (tx2,lo+.041,top),(tx2,shift+.015,top),(tx,hi-.036,top),(tx,hi,top-.038),
                  (tx,hi,.778),(tx,.569,.669),(tx,.589,.578),(tx,.555,.428),
                  (tx,.518,.402),(tx,.272,.407)]
            rigged(g,path,.0158,macro=i==0,flatten=False,seed=3371+j*3+i)
            if i==j:
                path=[(tx2+.026*cos(a),lo+.027*sin(a),.787+.0161*a/T) for a in [i*T/16 for i in range(47)]]
                path += [(tx+.025,lo-.051,.829),(tx+.051,lo-.054,.762),(tx+.068,lo-.081,.714),(tx+.125,lo-.092,.693)]
                rigged(g,path,.0086,macro=True,flatten=False,seed=410+j)
    g.make('Dressed blocks • cordage',cat,268,353,parent=root)
    for j,x in enumerate([-.548,.548]):
        g=Geo()
        for s in [-1,1]:
            y=.401*s
            wheel(g,y,s,iron,steel)
        g.rod((0,-.572,0),(0,.572,0),.041,iron,24)
        for sy in [-1,1]:
            g.rod((0,.548*sy,0),(0,.584*sy,0),.052,iron,26,smooth=False)
            g.rod((0,.584*sy,0),(0,.613*sy,0),.033,iron,6,smooth=False)
            g.rod((0,.613*sy,0),(0,.628*sy,0),.021,umber,12,smooth=False)
            g.rod((-.035,.621*sy,.013),(.035,.621*sy,-.013),.005,steel,5)
            for j1 in range(12):
                a=j1*T/12
                g.rod((.044*cos(a),.581*sy,.044*sin(a)),(.044*cos(a),.585*sy,.044*sin(a)),.003,umber,5)
        
        obj0=g.make('Wheel flanges, rivets and axle',cat,268,353,parent=root,bevel=.0015)
        obj0.location=(x,0,.362)
        anim(obj0,'rotation_euler',[(f,(bogie_y(f)-bogie_y(268))/.1741) for f in range(266,356)],index=1)
    from empeny import push
    actor=push(cat,bogie_y)
    # Stones balancing on the tipping table, handled with dog irons.
    for j in range(7):
        x=rng.uniform(39,44.88);y=-25.64+rng.uniform(-1.,2.284)
        scan('stone_01',cat,(x,y,-.027),rng.random()*T,w=rng.uniform(.64,2.192),f1=270,f2=359)
    for (x,y,a) in [(43.894,-22.145,.126),(49.664,-17.274,1.36),(51.48,-18.763,1.918)]:
        scan('wine_barrel_01',cat,(x,y,-.07),a,h=1.004,f1=270,f2=341)
        scan('wooden_bucket_02',cat,(x-.65,y-.365,-.018),a,h=.541,f1=270,f2=361)
        scan('sand_rocks_small_01',cat,(x,y+.224,-.089),-a,w=2.438,f1=270,f2=386)
    from pedrera import chisel
    # Level timber sills bed the block and mason on the compacted ramp.
    # Heights below include the 21 cm grade found by onset.py.
    g=Geo()
    for x0,y0,a0 in [(44.157,-18.074,.025),(44.112,-8.281,.008)]:
        g.frame((x0,y0,.0),a0)
        for j in range(9):
            m=oak(0,(-1)**j) if j%2==0 else oak(1,-1)
            yy=(j-4)*.218
            g.box((-.218,yy,.298),(1.561,.214,.079),m)
            for s in (-1.,1.):
                g.rod((-.218+s*.541,yy,.333),(-.218+s*.541,yy,.339),.011,iron,7)
        for s in [-1.,1.]:
            g.box((-.218+s*.541,.0,.202),(.105,2.007,.171),wood)
        g.box((.377,.001,.134),(.211,2.036,.261),wood)
    g.frame()
    for k in range(37):
        yy=-16.333+.302*k
        wp=.947+.073*cos(1.337*k)
        g.box((45.202,yy,-.021),(wp,.296,.122),oak(0,-1 if k%2 else 1),.007*sin(k))
        for s in [-1.,1.]:
            g.cyl(45.202+.369*s,yy,-.022,.041,.013,iron,7)
    g.make('Pas pla dels picapedrers',cat,270,379)
    chisel(cat,44.226,-18.193,.339,-2.314,1.746,267,331,'Montjuïc • early','5e4734',14,3)
    chisel(cat,44.129,-8.364,.34,-1.887,1.686,280,368,'Montjuïc • smoked','67685e',17,5)
    from performance import move
    move(cat,(45.16,-5.674,.042),(45.252,-12.404,.042),'cwalk',1.732,288,324,cap='52473a',costume=2)


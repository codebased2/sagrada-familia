"""Intimacy in the wide. Small outdoor foundry, domestic rooftop courts
and services in the interwar blocks. These plot uses are interpretations."""
from barris import *
from eixos import point_xy,offset
from performance import play,move
from milieu import handbarrow,pot
from random import Random
def pati(era):
    if era=='late':return
    rng=Random(195717);old=era=='historic'
    from farga import patinated
    iron=patinated('Bigam de la foneria',.11)
    # Scrub and bent rails with varied highlights, two brick hearths with corbelled cowls.
    for j in range(2):
        x=94.441+12.791*j;y=41.426-3.718*j
        first=fr(1919+j*3.)
        last=704+j*2
        g=Geo(station(x,y,.136),-.057+j*.218)
        for k in range(3):
            wd=1.982-.316*k
            g.box((0,.08,1.839+1.707*k),(2*wd,wd*1.529,3.296-k*.57),'934a39' if k==0 else '92543f')
            g.box((0.,0,3.462+1.408*k),(2*wd+.143,wd*1.529+.224,.234),iron)
        g.cyl(0,.051,4.996,8.318,.767,iron,10,.424)
        g.cyl(0,.051,8.291,8.671,.564,'615450',10,.501)
        g.cyl(0,.051,8.671,8.695,.428,'2d2523',10)
        g.box((0,-1.478,1.121),(2.11,.132,2.294),'493831')
        for s in [-1.,1.]:
            g.box((s*2.093,0,2.195),(.176,3.98,4.397),'874739')
            g.rod((2.11*s,-1.994,.131),(1.611*s,-3.79,2.391),.081,iron,6)
        g.make('Foneria • forns auxiliars',ROIG,first,last)
    # Rail-mounted hand gantry, rolling stock and open sand mould boxes.
    g=Geo(station(98.4,20.837,.187),-.094)
    for s in [-1.,1.]:
        g.rod((-8.477,4.035*s,.061),(13.221,4.035*s,.093),.106,iron,7)
        for j in range(23):g.box((-8.198+j*.938,4.028*s,.0),(.229,1.638,.109),'Formwork')
        for m in [-1.,1.]:
            g.beam((2.16*m,4.04*s,.193),(.367*m,4.024*s,5.778),.201,.318,iron)
            g.rod((2.016*m,3.873*s,.219),(2.017*m,4.232*s,.22),.287,iron,9)
            g.beam((.376*m,-5.431,5.779),(.376*m,5.426,5.783),.309,.619,'6a5141')
            g.rod((2.196*m,4.041*s,.716),(-.11*m,4.081*s,3.661),.067,iron,5)
    for j in range(11):g.box((0,j-5.,6.174),(1.177,.157,.188),iron)
    for j in range(4):
        x=4.177+j*1.663
        g.box((x,.244,.44),(1.256,4.211,.618),iron)
        g.box((x,.227,.769),(.981,3.894,.083),'a5835c')
        for s in [-1.,1.]:g.cyl(x,s*.87,.776,.823,.367,'765e47',13)
    g.make('Foneria • carros i motlles',ROIG,fr(1914),705)
    for j in range(11):
        x,y=[(95.,48.291),(103.758,48.18),(110.88,46.02),(91.979,32.456),(99.172,31.914),
             (108.02,30.816),(112.229,18.441),(92.11,11.333),(97.733,10.223),(106.677,12.719),(111.911,10.267)][j]
        g=Geo(station(x,y,.117),rng.choice([.03,-.08,.098,.227,-.432]))
        if j in [0,1,2,4,9]:
            n=rng.randint(5,14)
            for i in range(n):
                g.box((.04*(i%3),0,.089+i*.181),(rng.uniform(3.487,5.717),.921,.174),rng.choice(['614538','844d38','99714b','694738']),rng.uniform(-.111,.138))
            for s in [-1.,1.]:g.box((1.132*s,.049,.091*n),(.092,1.041,.184*n),iron)
            if j in [1,4]:
                for sign in (-1.,1.):
                    g.beam((0,-1.114*sign,n*.181+.052),(0,0,n*.181+.814),6.267,.144,'756854')
                    for s in (-1,1):g.box((s*2.68,-sign*1.136,n*.101+.117),(.193,.211,n*.202+.401),iron)
        else:
            for k in range(rng.randint(11,22)):
                x0,y0=rng.uniform(-1.927,1.896),rng.uniform(-1.67,1.661)
                if j in (3,6,7):
                    g.cyl(x0,y0,.055,rng.uniform(.794,1.483),.312,'974f32' if k%3 else iron,11)
                else:
                    g.box((x0,y0,.417),(.729,1.372,.804),'876649',k*.213)
                    g.box((x0,y0,.833),(.717,1.461,.062),'ab8960',k*.213)
        g.make('Taller • magatzem al ras',ROIG,fr(1910+j*1.398),705+j%4)
    # An unroofed yard. Wheel ruts follow the gate bends rather than bisect the bays.
    for i in range(1):
        g=Geo()
        def v(t,s):
            x=84.046+6.077*t+i*.123+6.372*t*t+s*.818*t
            y=-10.214+s*.843+11.918*t+2.486*t*t-.561*s*t
            return station(x,y,.149)
        for s in (-1,1):
            for j in range(24):g.beam(v(j/24,s),v((j+1)/24,s),.189,.041,'79604b')
        g.make('Roderes entre els tallers',ROIG,fr(1913),707)
    cat=ROIG
    put('horse-cart',cat,station(92.946,3.271,.18),1.52,start=fr(1927.63),end=fr(1941),length=4.576)
    if old:
        for i in range(6):
            x=96.78+i*2.813
            move(cat,station(x,6.189,.139),station(x+5.097,8.87,.138),'cwalk',1.666+(i%3)*.045,499+i*3,525+i*3,cap='54433b',costume=i%5)
    else:
        put('blue-vintage-panel-van',cat,station(94.764,7.119,.141),1.627,start=575,end=697,length=4.686)
        put('beige-vintage-pickup-truck',cat,station(107.741,6.927,.156),1.711,start=591,end=695,length=4.92)
    if old:
        for j,(k,t0,t1) in enumerate([(3,58.,114.),(1,86.,13.),(3,124.,77.),(1,-53.,29.),(3,-26.,56.)]):
            direction=1 if t1>t0 else -1
            a=[514,502,498,514,495][j]
            end=[542,549,527,538,531][j]
            axis=offset(k)+direction*(-1.973 if k==3 else 2.092)
            pts=[]
            for t in range(a,end+1):
                p=point_xy(k,blend(t0,t1,(t-a)/(end-a)),axis+.091*sin(t*.211))
                pts.append((t,station(*p,.091)))
            if j==2:
                transit(cat,pts[0][1],pts[-1][1],a,end,'horse-cart',2.117,'trot',9)
            else:
                car=travel(cat,'1920s-vintage-touring-car' if j in (1,4) else '1930s-black-sedan',pts[0][1],pts[-1][1],a,end,rng.uniform(3.84,4.439))
                anim(car,'location',pts)
    # A group sheltering in the shadow at the turn on Provença.
    for i in range(16):
        k=1 if i%2 else 3
        d=1 if i%4<2 else -1
        s=rng.uniform(17.8,56.) if i<8 else rng.uniform(88.626,132.)
        a=483+i if old else 568+2*i
        def point(h):return station(*point_xy(k,h,offset(k)+d*rng.uniform(6.447,8.8)),.196)
        transit(cat,point(s),point(s+d*15.7),a,a+57,rng.choice([VEST,'man-in-trench-coat','man-in-gray-suit','tailor-character']),rng.uniform(1.56,1.826),'walk')


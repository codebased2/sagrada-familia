"""Beyond the timber enclosure. Stalls for dressing stone, incoming carts,
one kiln yard and the traces of the walking routes into the fields."""
from assembly import *
from performance import play,move
from milieu import handbarrow,pot,dusty,scan
from groves import grow
from furrows import spoil
def backs(g,w,d,h):
    # The service side exposed in the camera move. A central loft shutter, gable eaves and
    # simulated render repairs, with original lime visible around the window jambs.
    x=-w*.5
    front='957351';frame='7f6349'
    for level0 in [.193,.386,.579]:
        g.box((x-.095,0,level0),(.176,d+.142,.179),'a68767')
        g.box((0,d/2+.167,level0),(w+.14,.139,.188),'b69a78')
    for y in [-d*.29,.201,d*.331]:
        g.box((x-.125,y,h*.554),(.147,1.02,1.412),'Recess')
        for a in [-1,1]:
            g.box((x-.183,y+.569*a,h*.554),(.196,.151,1.638),'b69a7a')
            g.box((x-.214,y,h*.554+.726*a),(.236,1.271,.166),'b69a7a')
            g.box((x-.214,y+a*.187,h*.554),(.109,.053,1.371),'Timber')
            g.box((x-.217,y,h*.554+a*.226),(.089,1.027,.041),'Timber')
    for j in range(4):
        u=blend(-w*.368,w*.368,j/3)
        g.box((u,d/2+.132,h*.551),(1.343,.108,1.414),'Recess')
        g.box((u,d/2+.281,h*.551-.735),(1.546,.251,.111),'b39a7c')
        g.box((u,d/2+.213,h*.551+.735),(1.528,.144,.161),'b19879')
        for s in [-1,0,1]:
            g.box((u+s*.649,d/2+.24,h*.551),(.071,.118,1.394),'Formwork')
            g.box((u,d/2+.236,h*.551+s*.352),(1.437,.091,.061),'Timber')
        for k in range(3):
            g.box((u+(k-1)*.341,d/2+.201,h*.551),(.014,.031,1.401),'Wrought')
    g.box((x-.124,0,h+.35),(.188,.671,.751),'Recess')
    for j in range(9):
        g.box((x-.236,0,h+.297+(j-4)*.072),(.125,.678,.033),'Timber')
    for s in (-1,1):
        g.beam((x-.243,0,h+1.412),(x-.243,s*(d*.5+.301),h+.041),.218,.197,frame)
        g.box((0,s*(d/2+.302),h-.11),(w+.645,.141,.189),'Timber')
        for i in range(23):
            g.box((w*(i/22-.5),s*d/2,h-.097),(.096,1.015,.129),front)
def bench_lean(g,loc,a,w):
    g.frame(loc,a)
    for s in [-1,1]:
        for j in range(5):
            x=w*(.25*j-.5)
            g.rod((x,s*1.679,-.057),(x-.082*sin(j),s*1.721,2.591+s*.474),.109,'Timber',8)
            g.rod((x,s*1.646,1.462+s*.474),(x+(.94 if j!=4 else -.94),s*1.719,2.555+s*.474),.063,'Timber',7)
            g.rod((x,1.913,3.121),(x,-1.884,2.094),.077,'Timber',8)
        g.beam((-w*.533,s*1.719,2.552+s*.474),(w*.532,s*1.718,2.552+s*.474),.16,.151,'Timber')
    for j in range(13):
        y=(j-6)*.312
        g.box((.118*sin(j*2.91),y,2.718+.265*y),(w+.757,.33,.096),['746049','493828','7f6749','755d42'][j%4])
    for s in (-1,1):
        g.box((s*.24*w,-.256,.742),(w*.396,.855,.114),'Formwork')
        for u in (-1,1):
            for v in (-1,1):
                g.beam((s*.24*w+.143*w*u,-.256+.347*v,0),(s*.24*w+.14*w*u,-.256+.253*v,.715),.097,.101,'Timber')
        for j in range(3):
            g.roughblock(s*.24*w+.68*(j-1),-.267,1.09,.537,.624,.602,.042,DRESSED[(2+s+j)%7],.027)
    g.frame()
def cover(cat):
    rng=Random(28741)
    g=Geo((47.51,30.6,0),-1.394)
    backs(g,10.635,8.16,3.8)
    g.frame((-43.4,14.8,0),-.16)
    backs(g,15.39,7.8,3.)
    g.make('Llindes, finestrons i bigues dels coberts',cat,186,270)
    g=Geo()
    for i,(x,y,a,w) in enumerate([(50.264,11.177,1.491,11.973),(48.412,39.584,-.048,10.786),(-41.992,33.127,.137,12.481),(-47.1,-6.274,1.798,11.15)]):
        bench_lean(g,(x,y,.014),a,w)
        for k in range(5):
            q=at(x,y,a,rng.uniform(-.46*w,.46*w),rng.uniform(2.,2.716),.026)
            g.roughblock(*q[:2],.313,.836,.684,.581,.04,rng.choice(DRESSED),.031,a)
        q=at(x,y,a,-.224*w,-2.226,.034)
        handbarrow(g,*q,a-.676)
        if i<3:
            q=at(x,y,a,.21*w,-1.089,.021)
            from pedrera import chisel
            q=at(x,y,a,.246*w,-2.771,.021)
            chisel(cat,*q,a+pi,1.676,194+i*12,270,'Rough • 2','685446',19+i,i)
        for j in range(3):
            q=at(x,y,a,.094*w,-2.172-.582*j,.021)
            pot(g,*q,rng.uniform(.246,.358))
    g.make('Coberts de fusta • picapedrers',cat,186,270)
    # A band of debris and work along the lane, interrupted for the gate and the access tracks.
    for i,(x,y,d,ang) in enumerate([(21.662,14.148,8.972,-.32),(40.181,42.181,6.926,.152),(43.467,-13.174,9.886,-1.42),(44.285,4.239,5.214,1.31),(36.244,24.942,6.19,-.391),(-24.763,40.633,5.411,.431),(-32.89,13.081,5.5,-.192),(25.064,34.59,4.6,-.717),(8.244,47.896,3.421,-.11)]):
        g=Geo();g.frame((x,y,.02),ang)
        n=int(d/1.011)
        for j in range(n):
            xx=(j+.5)*d/n-d*.5
            h=rng.randint(1,4)
            for k in range(h):
                g.roughblock(xx,-.419+.114*sin(j+2),.198+.405*k,d/n-.038,.871,.402,.048,rng.choice(DRESSED),.02,rng.uniform(-.062,.057))
            if j%3==0:pot(g,xx,.404,.017,.279)
        for j in range(7):
            g.rod((.136-d*.5,1.014+j*.215,.123),(d*.5+rng.uniform(.1,1.256),1.017+.206*j,.151+rng.uniform(-.027,.03)),rng.uniform(.064,.145),'Timber',7,.092)
        g.frame();chips(g,x,y,.021,d*.829,2.516,136,.134)
        g.make('Pedres a peu d’obra',cat,184+(i%3)*9,270)
        g=Geo()
        spoil(g,x-.471,y-1.701,d*.489,1.089,.531,ang,'Cut')
        g.make('Runam de la pedra',cat,191+i,270)
        scan('wooden_bucket_02',cat,(x-1,y-1.76,.037),rng.random()*6.283,h=.394,f1=186+i,f2=270)
        if i%2:scan('wine_barrel_01',cat,(x-.613,y-.934,.039),.289+i,h=.92,f1=186+i,f2=270)
    # Mark two packed-earth paths. Scuffing and chips collect in small islands by the stones.
    g=Geo()
    for pts in [[(5.2,49.1),(12.67,46.11),(22.03,42.39),(34.69,33.877),(39.282,22.23),(39.78,4.531),(40.113,-12.058),(38.23,-22.61)],[(38.41,35.084),(29.19,30.902),(25.88,27.531),(24.7,17.31),(25.936,2.422),(25.41,-8.803)]]:
        for p,q in zip(pts,pts[1:]):
            n=round(hypot(q[0]-p[0],q[1]-p[1])/.433);th=atan2(q[1]-p[1],q[0]-p[0])
            for j in range(n):
                x=blend(p[0],q[0],j/n);y=blend(p[1],q[1],j/n)
                for a in [-.743,.749]:
                    g.frame((x,y,.012),th)
                    g.rod((-.025,a,-.057),(.549,a+.015,-.049),.072,dusty('Loam'),6)
                    for r in range(rng.randint(1,7)):
                        g.sphere((rng.uniform(-.277,.276),a+rng.uniform(-.517,.542),rng.uniform(-.024,.019)),(.073,.064,.059),rng.choice(['71583e','926e52',DRESSED[j%7]]),6,3,.381)
            g.frame()
    g.make('Traces de carros',cat,186,270)
    # Work in the lower eastern yards. Leave the circulation opening between stock and wall.
    for i,(p,q,a,b) in enumerate([((29.61,38.226),(39.32,21.311),187,218),((39.891,23.13),(40.154,3.761),205,238),((40.117,-16.578),(40.486,10.392),216,265),((27.128,28.11),(26.69,37.627),211,226),((38.281,32.957),(32.647,38.183),234,250),((26.841,34.967),(27.841,16.513),243,271)]):
        move(cat,(*p,.022),(*q,.025),'cwalk',1.64+.035*(i%5),a,b,'574229' if i%2 else '77583a',costume=(i+1)%6)
    # Give the end of the field a less orthogonal edge with brambles and stunted olives.
    for x,y,dx,dy in [(69,62,90,4.7),(-106.7,-83.2,-1.1,-134),(-62.7,47.4,-63.18,3.57),(-81,-174.2,-113,-8.57),(75.26,-124.,156.42,-7.),(-274,134,-6.2,-124.),(-153.7,215.1,-101.61,21.064),(53.68,135.,118.11,6.22)]:
        length=hypot(dx,dy)
        g=Geo()
        for i in range(round(length/3.07)):
            u=x+dx*3.07*i/length;v=y+dy*3.07*i/length
            z=level(u,v)
            if i%24 in [0,1]:continue
            g.box((u,v,z+.367),(3.123,.277,.927),['907058','9c7d5b','a27f63','ae9076'][i%4],atan2(dy,dx))
            if rng.random()<.221:
                grow(cat,u+1.288,v-.878,z-.074,rng.uniform(2.416,6.621),rng.choice([1,2,2,3]),1,335+i,True,rng.uniform(-pi,pi),1.487,1.317)
            for j in range(6):
                g.sphere((u+rng.uniform(-1.58,1.62),v+rng.uniform(-1.327,1.337),z+.386),(.633,.569,rng.uniform(.272,.913)),rng.choice(['586134','635c36','4b5027','53532e','404225']),7,4,.286)
        g.make('Hortes i parets del Poblet',cat,90,350)


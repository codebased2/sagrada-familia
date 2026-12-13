"""Temporary uses of the Sardenya edge. The locations of the courts, isolated trees,
workshops and gates are estimated from the 1975 and 1980s ICGC strips, SFEA7A2497B,
SF50D29C153 and SFE6E66842A. Inventories, vehicles and shifts are interpretive."""
from assembly import *
from milieu import handbarrow,pot,dusty
from groves import grow
from teulades import local,roof
from random import Random
from farga import patinated

def pati(cat):
    rng=Random(64141)
    tile,plaster,brick,zinc,oak=local()
    frame=patinated('Angle • ferreteria')
    lime=pbr('Pols de la pedrera','9f816a','grey_plaster_02',4.481,.42,.046,.822,.394)
    waveform=pbr('Plaques ondulades • antic','73695d','grey_plaster_02',2.403,.61,.016,.783,.512)
    # Obra and bosc both render the same physical court at the match cut.
    g=Geo()
    for x,y,h,k,a,b in [
        (-26.113,44.193,8.387,6,514,763),(-34.713,46.149,7.387,8,559,807),
        (-50.918,39.667,8.578,5,663,789),(-50.391,28.829,6.271,2,670,809),
        (-18.671,-45.34,6.123,2,500,743),(-31.21,-52.638,4.704,6,562,791),
        (-26.867,-51.979,4.142,2,566,789),(-36.831,-52.227,3.941,8,593,793),
        (-40.936,-43.031,7.357,3,578,796),(-21.285,-40.684,5.149,12,611,797),
        (-43.634,-49.688,5.348,5,643,792),(-42.912,-37.116,4.723,3,685,748),
        (42.571,35.199,7.771,7,578,781),(38.713,41.686,6.128,8,576,782),
        (45.729,-44.12,7.119,2,541,786)]:
        grow(cat,x,y,-.04,h,k,a,b,False,rng.random()*T,1.121,.912)
    # Timber and corrugated fibre cement on a narrow brick wall. Open doors
    # facing the aisle. Shared pitch of the joists visible along the edge.
    for j,(x,y,w,d,h,a,st,end) in enumerate([
        (-45.77,31.611,16.428,6.141,3.549,pi/2-.029,660,791),
        (-34.147,44.261,12.088,4.388,3.442,-.042,628,764),
        (-47.712,-36.107,9.783,5.726,3.163,pi/2+.016,668,749),
        (-46.412,-45.529,5.864,4.169,3.069,pi*.276,686,746),
        (39.747,25.001,15.732,6.721,4.728,-pi/2+.021,579,801)]):
        g=Geo((x,y,.032),a)
        if j in (1,2,3):
            roof(g,w,d,h,x,y,a,True)
        else:
            g.box((0,.5*d,h*.5),(w,.214,h),brick[j%3])
            for t in (-.5,.5):
                g.box((w*t,0,.5*h),(.247,d,h),plaster[j])
                g.panel([(w*t,-d*.5,h),(w*t,0,h+1),(w*t,.5*d,h)],brick[j%3])
                g.beam((0,0,h+1.),(0,(d+.719)*t,h),w+.371,.124,waveform)
                for l in range(ceil(w/.178)):
                    Y=-w*.5+l*.178
                    g.rod((Y,0,h+1.04),(Y,(d+.719)*t,h+.05),.043,waveform,6)
                for k in range(5):
                    xx=(k-2)*w*.25
                    g.box((xx,.484*d*t*2,h*.5),(.221,.247,h),oak)
                    g.beam((xx,0,h+.868),(xx,(d+.611)*t,h-.163),.152,.198,frame)
            for block in [-.378,.379]:
                g.box((block*w,-.493*d,.482*h),(.234*w,.16,.968*h),oak)
                for y1 in [-.34,.34]:
                    g.box((block*w,-.494*d-.11,(.471+y1)*h),(.24*w,.14,.103),frame)
        g.make('Servei del tall • coberts',cat,st,end)
    # Material beds in front of the western shops
    r=Random(634)
    for i in range(18):
        x=-36.181+4.626*(i%3);y=22.637+(i//3)*3.672
        if i in (3,4,5,14,16):continue
        until=(705+i%2 if i>5 and i%3<2 else 730+i%7)
        g=Geo((x,y,.046),r.uniform(-.126,.111))
        for k in [-1.449,1.449]:
            g.box((k,.052,.082),(.161,1.442,.185),oak)
        if i%4!=2:
            for row in range(r.choice([1,2,2,3])):
                for k in [-1,0,1]:
                    g.roughblock(k*1.337,r.uniform(-.128,.141),.497+.64*row,1.312,1.117,.628,.095,r.choice([CUT,HNY,PAS,BONE,DARK,EARLY]),.052,r.uniform(-.079,.098))
        else:
            for k in range(7):
                for m in range(5):
                    g.box((r.uniform(-.113,.284),.261*(m-2),.224+.103*k),(3.917,.255,.097),oak if r.random()<.62 else 'Formwork')
        g.make('Llots de pedrera i llits',cat,660+i,until)
    for j,(x,y) in enumerate([(-43.441,21.181),(-27.173,42.691),(-32.887,18.976),(-40.977,-26.17)]):
        g=Geo();handbarrow(g,x,y,.018,rng.random()*T);pot(g,x+.552,y+1.107,.012,.262)
        for i in range(394):
            t=rng.random()*T;t0=.65+2.57*rng.random();q=rng.uniform(.058,.239)
            g.roughblock(x+cos(t)*t0,y+sin(t)*t0,.147*q,q,q*.62,.682*q,.051,rng.choice([BONE,EARLY,DARK,CUT]),.083,t)
        g.make('Escairades • grava i capseres',cat,664+j,731+j)
    # 1985 view towards the school, rank of cars facing Sardenya.
    for j,(x,y,a) in enumerate([
        (-41.638,-39.484,-.569),(-41.428,-34.267,-1.468),(-41.521,-31.631,-1.537),
        (-46.611,-23.339,-1.675),(-47.576,-20.374,-1.554),(-45.796,-17.771,-1.509),
        (-40.125,40.867,1.648),(-38.261,35.066,.143),(-43.926,17.822,-1.669),
        (-18.078,-37.271,.12),(-17.49,-32.774,.19)]):
        name=rng.choice(['classic-mini-city-car','1970s-compact-hatchback','1950s-classic-sedan'])
        if j in (3,8):name='blue-vintage-panel-van'
        if j in (0,6):name='beige-vintage-pickup-truck'
        put(name,cat,(x,y,.032),a+rng.uniform(-.098,.112),length=4.774 if j in (0,3,6,8) else rng.uniform(3.22,4.131),start=668+j*2 if j<9 else 722+j%2,end=722+(j*3)%25)
    for j in range(13):
        a=664+j*5
        x=-39.633 if j%3 else -24.155
        y=18.582+rng.random()*4.521
        transit(cat,(x,y,.02),(x+.217,y+10.887,.023),a,a+21,rng.choice(['factory-worker-character',SAPPER,'oil-rig-worker','house-painter-character']),rng.uniform(1.614,1.796),'walk',period=10)
    g=Geo()
    for y in [-40.076,-52.131]:
        for i in range(20):
            x=-40.281+i*1.012
            if min(abs(x-q) for q in (-36.977,-30.1,-23.221))<.976:continue
            for _ in range(18):
                q=rng.random()*.231+.17
                g.sphere((x+rng.uniform(-.471,.451),y+rng.uniform(-.174,.185),rng.uniform(.121,.911)),(q,q,q*.91),rng.choice(['40402a','464829','534e29','605e31','45462d']),7,4,.218,rng.random()*T)
    g.make('Jardí escolar • mur baix',cat,558,779)


def nau(cat,x,y,w,d,h,a,b,rot):
    # Ribs run along the shorter span. The centre and right sheds are
    # separated by a boxed gutter. Compare the 1985 view SFEA7A2497B.
    t,m,brass,zinc,oak=local()
    i=round((x-7.217)/9.588)
    rag=Random(1630+i)
    iron=patinated('Coberta • cantoneres')
    panel=[pbr('Fibrociment • full '+str(k),c,'grey_plaster_02',2.661,.312,.011,.644,.59) for k,c in enumerate(['70635b','8f857b','958779','a69887','9d9087','71685a','8e827b'])]
    g=Geo((x,y,.061),rot)
    z=h-1.231+.479*i
    ridge=z+1.174
    wall=brass[i]
    g.box((0,d/2,z/2),(w,.21,z),wall)
    for j in [-1,1]:
        g.panel([(w/2,j*d*.5,z),(-w/2,j*d*.5,z),(0,j*d*.5,ridge)],m[i])
        x0=j*w*.5
        g.beam((x0,-d*.5,z-.19),(x0,d*.5,z-.19),.182,.237,oak)
        g.beam((x0,-d*.5,z-.35),(x0,d*.5,z-.35),.297,.089,zinc)
        g.beam((x0,-d*.5,.288),(x0,d*.5,.288),.324,.646,m[(i+3)%5])
        g.box((x0,0,z*.439),(.147,d,z*.891),wall)
        for k in range(13):
            cy=(k/12-.5)*d
            g.box((x0,cy,z*.509),(.266,.271,z*1.026),m[i+1])
            if k<12:
                g.box((x0+j*.134,cy+d/24,z*.684),(.115,d*.062,1.863),'Glass')
                for l in range(4):
                    g.box((x0+j*.187,cy+d*(.011+.0207*l),z*.681),(.111,.061,1.954),oak)
                g.box((x0+j*.192,cy+d/24,z*.731),(.121,d*.063,.092),oak)
        g.rod((x0+j*.198,d*.416,z-.331),(x0+j*.198,d*.416,.113),.082,zinc,8)
        for k in range(2):
            g.box((j*(4.347-1.399*k),-d*.5,z*.486),(1.38,.224,z*.971),wall)
        for l in range(4):
            g.box((j*(2.721+l*.528),-d*.5-.148,z*.588),(.491,.063,2.417),'Glass')
        g.box((j*2.13,-d*.5,z*.448),(.267,.341,z*.89),m[i])
        for k in range(23):
            y0=(k/23.-.5)*(d+.472)
            width=(d+.472)/23.
            cy=y0+width*.5
            mat0=rag.choice(panel[1:4] if i%2 else panel[3:])
            if k in [3,7,19] and j==1:mat0=panel[6]
            g.beam((0,cy,ridge),(x0,cy,z),width+.027,.121,mat0)
            for t1 in range(8):
                t0=y0+width*t1/8
                g.rod((0,t0,ridge+.069),(x0,t0,z+.069),.046,mat0,5)
        for t1 in [-.48,-.29,.095,.453]:
            p=(x0*.55,t1*d,ridge-.43)
            g.cyl(*p,p[2]+.493,.211,zinc,10)
            g.cyl(*p[:2],p[2]+.467,p[2]+.653,.304,iron,10,.155)
        for t1 in [-.28,.17]:
            if (i==0 and t1<0) or i==2:continue
            g.beam((j*2.19,t1*d,ridge-.349),(j*3.783,t1*d,z+.401),2.911,.175,'667476')
            for m0 in range(6):
                v=t1*d-.49*2.93+m0*.569
                g.beam((j*2.148,v,ridge-.24),(j*3.891,v,z+.517),.065,.091,zinc)
    g.rod((0,-d*.51,ridge+.132),(0,d*.51,ridge+.132),.163,panel[1],9)
    g.box((0,-d*.5,z*.914),(w,.222,z*.187),wall)
    g.make('Naus i plaques de la fàbrica',cat,a,b)


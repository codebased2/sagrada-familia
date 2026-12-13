"""A look back down the three boulevards and a projected last campaign.
Frames from 1310 onwards represent one possible future appearance. There
is no assigned date, promise of schedule or demolition of the blocks south."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from culminacio import *
import gloria
from gloria import CG,BAPT,CASES,lift,bellsize
from creu import KEYS_GLOW
from performance import play
FIRST,LAST=1296,1440
def when(k,z):
    return lift('G',k,z)
def hoistpoints():
    # Point at the steel hook. Cable travel is relative to the moving angle
    # of the actual boom, including vertical movement when the mast is lowered.
    path=[(1295,19.644,-37.611,159.586,2.031),(1296,20.737,-37.217,159.894,2.115),
        (1297,24.169,-37.833,142.117,2.317),(1298,27.535,-38.174,121.391,2.816),
        (1299,30.057,-38.643,106.337,3.421),(1301,32.216,-39.511,62.554,3.84),
        (1303,32.391,-39.598,19.143,3.987),(1304,32.487,-39.646,8.263,3.973),
        (1306,32.527,-39.826,25.39,3.483),(1308,31.608,-44.116,42.317,3.231),
        (1310,27.184,-53.4,44.676,2.914),(1312,20.411,-57.85,35.091,2.61),
        (1314,19.33,-58.26,13.18,2.22),(1316,19.641,-58.42,22.917,2.67),
        (1318,13.764,-64.932,43.758,2.975),(1320,1.323,-69.118,47.633,3.126),
        (1322,-9.479,-66.066,44.271,3.219),(1324,-14.31,-60.01,32.174,3.412),
        (1326,-15.63,-59.889,50.158,3.719),(1328,-22.916,-60.16,58.821,3.977),
        (1329,-26.701,-56.247,60.382,4.04),(1331,-33.219,-42.891,73.261,4.64),
        (1333,-27.191,-49.991,74.185,4.386),(1335,-19.946,-56.21,67.437,3.997),
        (1336,-16.954,-56.312,64.312,3.949),(1337,-16.959,-56.217,76.114,3.815),
        (1339,-11.317,-50.347,93.513,3.52),(1341,-3.273,-40.743,85.191,3.36),
        (1343,-.067,-42.312,61.719,3.194),(1345,4.967,-51.116,92.532,3.036),
        (1347,7.861,-55.131,81.768,2.957),(1349,13.937,-55.481,96.791,3.107),
        (1351,19.941,-51.623,105.917,3.317),(1353,16.929,-55.965,99.148,3.244),
        (1355,12.51,-48.44,118.873,3.123),(1357,7.647,-54.31,114.833,3.423),
        (1358,7.763,-55.898,114.017,3.541),(1359,7.781,-55.963,117.131,3.68),(1360,7.659,-56.041,128.183,3.891),
        (1361,3.334,-53.891,139.753,4.234),(1362,-3.661,-52.567,143.211,4.65),
        (1363,-7.631,-55.666,137.617,4.917),(1364,-7.521,-55.866,129.072,5.423),
        (1365,-7.519,-55.866,124.494,6.222),(1366,-7.515,-55.863,123.071,T),(1366.321,-7.515,-55.863,123.071,T),
        (1367,-7.768,-55.557,129.213,6.349),(1368,-12.835,-53.131,139.183,6.688),
        (1369,-19.748,-52.453,141.839,6.931)]
    return path
def workcrane(first,last):
    hook=machine(hoistpoints(),first,last)
    if hook is None:return
    y,c,red,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    g=Geo()
    # Pair of sister slings, a reeved bridle and swivel pelican hook
    for u in [-1.,1.]:
        g.rod((.0,u*.019,-.196),(u*1.113,.0,-1.495),.029,iron,7)
        g.rod((u*1.11,.0,-1.479),(u*1.11,.0,-1.766),.046,red,8)
        for v in [-1.,1.]:g.rod((u*1.11,.0,-1.669),(u*1.211,v*.544,-3.016),.026,red,7)
    g.box((0.,.0,-1.616),(2.47,.151,.228),y)
    g.make('Bigues i cables de la ploma',CG,1296,1361,parent=hook)
    mitre(hook)
    for i,(a,b) in enumerate([(1304,1315),(1329,1337),(1343,1348),(1354,1359)]):
        g=Geo()
        g.box((.0,.0,-3.137),(2.665,1.417,.141),rail)
        for j in range(5):
            g.box(((j-2)*.481,.0,-3.714),(.473,1.241,.991),GLO if j%3==0 else HNY)
        for u in [-.991,.989]:
            for v in [-.661,.661]:g.rod((u,v,-3.126),(u,v,-4.166),.036,iron,7)
        g.make('Palet en ascens %d'%i,CG,a,b,parent=hook)
def mitre(hook):
    from mitra import ceilaxy
    g=Geo()
    ceilaxy(g,(.0,.0,-3.071),.0,'P','G')
    g.make('Pere • pany de trencadís',CG,1361,1367,parent=hook)
    y,s,red,iron,blue,_,cement,foil,alert,zinc,rail=paint()
    g=Geo()
    for i in (-1.,1.):
        g.rod((.0,.0,-.142),(i*1.469,.0,-1.843),.037,iron,8)
        for j in (-1.,1.):
            g.beam((i*1.477,.0,-1.814),(i*1.923,j*.84,-5.052),.127,.039,red)
            g.beam((i*1.923,j*.84,-5.052),(i*.786,j*.447,-6.971),.131,.039,red)
            g.rod((i*.791,j*.447,-6.971),(i*.756,-j*.447,-6.971),.086,zinc,8)
            g.beam((i*.789,j*.447,-6.971),(-i*.793,j*.447,-6.971),.133,.049,red)
    g.box((.0,.0,-1.843),(3.466,.314,.256),y)
    g.make('Pere • cistell de tracció',CG,1361,1367,parent=hook)
def climbing(k):
    # Platforms move at the rate of the adjacent masonry. Jack locations
    # track the last joint and stand on the completed lower half.
    name,x,y,h=CASES['G'][2][k]
    yel,s,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    zinc2,red,green,anod,tarp,white=batch()
    b=8 if k in [1,2] else 6
    angle=pi*.5 if k%2 else -.5*pi
    rng=Random(1267+k*161)
    t0=round(when(k,31.));t1=min(1368,round(when(k,h)+1.))
    def installed(f):
        lo=25.;hi=h
        for j in range(16):
            z=(lo+hi)*.5
            if when(k,z)<=f:lo=z
            else:hi=z
        return lo
    for j in range(7):
        d=(j-1)*1.784
        g=Geo();g2=Geo()
        for i,a in enumerate(circle(18)):
            # Fit each side of the platform between the adjacent shafts,
            # leaving two transfer holes to step through at the centre.
            if (i in [8,9])==(k in (1,3)) and i in [0,8,9,17]:continue
            rr=3.591 if j<=2 else 3.864
            yscale=1.123
            def p(u,v,s):return V((cos(a+u*T/18)*v,yscale*sin(a+u*T/18)*v,s))
            for u in [.0,.51,1.143]:
                g.rod(p(0,rr+1.02,u),p(1,rr+1.02,u),.021,rail,6)
            g.rod(p(0,rr+1.02,-.111),p(0,rr+1.02,1.799 if j<6 else 1.372),.041,zinc,7)
            g.rod(p(0,rr+1.02,.072),p(1,rr+1.02,1.768 if j<6 else 1.147),.019,zinc2,6)
            if j%2:g.rod(p(0,rr+1.02,.0),p(0,rr-1.216,-.746),.041,iron,6)
            g.beam(p(.0,rr+1.04,.041),p(1,rr+1.04,.041),.079,.171,rng.choice([red,white,tarp,zinc]))
            g.prism([p(.0,rr-.964,.0),p(.0,rr+1.036,.0),p(1,rr+1.036,.0),p(1,rr-.964,.0)],ZZ*-.061,anod if j!=6 else zinc)
            if j<5 and (i+j+k*7)%13!=9:
                g2.panel([p(.0,rr+1.067,.013),p(1,rr+1.067,.013),p(1,rr+1.067,1.764),p(.0,rr+1.067,1.764)],protective14())
        a1=t0+round(j*.359);b1=min(1369,t1+1+(1 if j<3 else 0))
        o=g.make('Plataforma • '+name+' %d'%j,CG,a1,b1)
        q=g2.make('Contenció • '+name+' %d'%j,CG,a1,b1-1)
        pos=[]
        for f in range(t0-1,t1+3):
            z=installed(f)
            pos.append((f,(x,y,z+d-8.67)))
        for ob in (o,q):
            if ob:
                anim(ob,'location',pos)
                anim(ob,'scale',[(f,(v,v,1.)) for f,p in pos for v in [prop(p[2],[(30.,1.),(64.,.98),(80.,.921),(94.,.813),(101.,.664),(111.,.453)])]])
        if j==6:
            for ii in range(4):
                a=-pi*.73+ii*.49+.067*k
                p=V((4.316*cos(a),4.625*sin(a),.039))
                role=['vlook','wduck','wlook','vsignal','vhammer'][(ii+2*k)%5]
                b2=b1-11
                ob=play(CG,tuple(p),a-pi*.5,role,1.731+sin(i*4.8+ii)*.081,a1+1,b2,phase=ii*1.781+3.,duration=14.679,loop=True,parent=o)
@lru_cache(None)
def protective14():
    m=mat('Malla • torres','9e9b98',.746)
    nt=m.node_tree
    co=nd(nt,'ShaderNodeTexCoord',-733,16)
    tex=noise(nt,co.outputs['Object'],4.967,-571,33,3.6,.643,.444)
    bs=nt.nodes.get('Principled BSDF')
    mask=ramp(nt,tex,[(.21,(.058,.058,.058)),(.47,(.213,.213,.213)),(.822,(.364,.364,.364))],-286,-8)
    edge(nt,mask,bs.inputs['Alpha'])
    return m


# Keyed with the last street façade in middle ground. At a width of 1.896
# street blocks the central crossing rises clear of the bell towers. Move
# back far enough that one of the Cerdà octagons can read in the same frame.
DAY=[
    (1296,0,-4.017,16.216,4.833,'ffda9e',1.113,.219),
    (1309,1,-37.441,29.022,6.197,'ffebc5',.942,.281),
    (1316,1,-88.314,32.444,6.281,'fff0d1',1.272,.357),
    (1324,2,-133.714,25.631,5.657,'ffd79d',.774,.263),
    (1330,0,-172.771,10.511,4.139,'ffb179',1.578,.168),
    (1337,3,-24.188,23.346,3.287,'fff0cf',2.394,.365),
    (1344,1,-63.411,41.136,7.003,'fff6e1',.721,.331),
    (1351,1,-107.137,29.867,6.571,'ffebbb',1.244,.307),
    (1360,2,-140.169,19.366,5.42,'ffca84',1.442,.266),
    (1368,0,-172.229,9.714,4.614,'ffb771',.967,.175),
    # The last astronomical night gives way to an early-spring dawn.
    (1369,4,-46.198,-1.614,.013,'f67845',2.651,.043),
    (1377,4,-47.352,-.361,.032,'fe7d4b',2.123,.059),
    (1384,5,-48.647,.916,.193,'ff874b',1.527,.087),
    (1391,5,-49.899,2.817,1.861,'ff974e',1.117,.127),
    (1398,0,-51.812,5.056,3.846,'ffa357',1.037,.171),
    (1407,0,-54.175,7.811,4.691,'ffae6a',.967,.186),
    (1416,0,-56.897,10.674,5.327,'ffb978',.748,.19),
    (1427,0,-59.338,12.717,5.615,'ffbd7d',.719,.207),
    (1440,0,-61.628,14.216,5.633,'ffc17e',.707,.218)]
def finale():
    def move(cap,track,stop):
        camera(cap,track[0][0],track[-1][0],lambda t:frenet(track,t),stop=stop)
    move('14a   Després de la creu • 2026 i projecció',[
        (1296,117.611,-121.611,119.477,4.441,-31.474,71.671,17.81),
        (1303,99.013,-126.347,92.081,3.151,-41.034,56.431,19.182),
        (1310,76.291,-127.216,75.741,3.067,-48.443,39.931,20.626),
        (1319,53.882,-122.113,61.926,2.468,-54.341,29.571,22.619),
        (1327,36.631,-118.471,57.712,.612,-55.028,30.721,22.371),
        (1334,21.271,-118.746,59.877,.0,-55.711,37.264,21.693),
        (1343,1.711,-122.939,70.761,.0,-56.142,51.493,20.917),
        (1351,-16.591,-128.964,87.358,.0,-56.141,70.376,20.793),
        (1360,-37.261,-131.788,104.147,.0,-55.176,91.174,21.877),
        (1368,-55.321,-130.776,112.381,.0,-54.151,100.427,22.378)],6.248)
    move('14b   Casa de llum • projecció',[
        (1369,127.612,-246.773,91.674,.0,-16.714,91.412,28.832),
        (1379,155.684,-254.839,95.436,.0,-16.129,89.317,29.132),
        (1392,196.138,-262.638,102.789,.0,-14.938,85.327,29.557),
        (1404,233.929,-265.334,111.721,.0,-13.386,81.011,30.157),
        (1416,264.281,-262.774,120.737,.0,-12.462,77.495,30.716),
        (1428,283.322,-258.313,126.859,.0,-11.828,75.982,30.962),
        (1435,287.255,-257.223,128.647,.0,-11.727,75.742,31.054),
        (1440,288.061,-256.984,128.986,.0,-11.703,75.681,31.062)],7.616)
def rebuild(first,last):
    if 'cut' not in args:
        skyline(first,last)
        bases(first,last);ties(first,last);spine(first,last)
        lanterns(first,last);de_deu(first,last,None)
        symbols(first,last)
        terminal(first,last);installed(first,last)
    else:
        from mallorca import waiting
        waiting(first,last)
    workcrane(first,last)
    from bastida import falsework
    falsework()
    gloria.portico(first,last)
    gloria.skylights(first,last)
    gloria.chapels(first,last)
    gloria.joints(first,last)
    campaniles('G',first,False)
    for k in range(4):climbing(k)
    if 'cut' not in args:
        emphasis(first,last)
        homes(first,last)
        from matinada import facanes
        facanes(gain=4.69)
        from claraboia import reveals
        from espigues import horizon
        reveals(False)
        horizon(False)
        from visita import marina
        marina()
def make():
    first,last=FIRST,LAST
    stone();llevant()
    rebuild(first,last)
    finale()
    look(first,last,DAY,[(1296,-.117),(1309,-.152),(1316,-.209),(1334,-.027),(1341,-.179),(1351,-.218),(1368,-.066),
       (1369,.671),(1383,.549),(1390,.226),(1397,.019),(1406,-.131),(1421,-.21),(1435,-.232),(1440,-.231)],
       [(1296,.127),(1313,.176),(1327,.193),(1346,.183),(1368,.173),(1369,.238),(1408,.276),(1440,.301)])
    blue_hour(sc)
    tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)
    anim(tau.inputs[1],'default_value',[(1296,-1.393),(1328,-1.817),(1348,-1.631),(1368,-1.531),(1369,-1.719),(1387,-1.461),(1394,-1.103),(1413,-1.142),(1440,-1.103)])
    finish(option('take','FuturA'),'1296,1310,1321,1327,1343,1353,1368,1369,1382,1406,1421,1431,1440',1406)
if __name__=='__main__':make()

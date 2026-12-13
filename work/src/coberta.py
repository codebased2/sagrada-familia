"""The transept and return, roof terrace, lantern room and working yards.
Profile samples taken in geo/fanal.py from the June 2022 laser survey.
An interpretation of the inaccessible areas below decks. The construction
materials on each floor change between campaigns, as do the access railings.
"""
from cimboris import *
from muntatge import batch
from vidre import windowframe,NAVE_Y,ellipse_rose,fruit
from altures import stock
from performance import play
COV=CT+'/11   Terrats i cobertes'
WORK=CT+'/12   Aplec i maniobres'
GL=CT+'/13   Carrer de Mallorca'
@lru_cache(None)
def finishes():
    screed=pbr('Lluernaris • morter','9f9488','grey_plaster_02',3.431,.396,.011,.658,.435,.002)
    bronze=mat('Lluernaris • torre','49463e',.28,.64)
    terracotta=pbr('Lluernaris • rajola','a16f5d','sandstone_blocks_05',2.14,.403,.007,.67,.409,.0011)
    gla=mat('Lluernaris • vidre fred','365667',.19,.46)
    deep=mat('Pendent • porticó','504a41',.57,.119)
    return screed,bronze,terracotta,gla,deep
def fin(g,x,y,z,r,h,m,n=9):
    for k in range(3):
        a=z+h*k/3.;b=z+h*(k+1)/3.
        g.cyl(x,y,a,b-.012,r*(1.-k*.264),m,n,r*(1.-(k+1)*.264),.204*k)
        g.cyl(x,y,b-.018,b+.039,r*(.81-k*.231),BONE,n,r*(.77-k*.235),.204*k)
    for a in circle(4,.432):
        g.rod(polar(x,y,z+h*.29,r*.611,a),polar(x,y,z+h*.641,r*1.471,a),r*.207,LIT,7,r*.047)
def clerestory(g,w,z0,z1,scale=1.,outer=0.,cap=True):
    """Local -Y faces the street. A tier of paired divergent lancets."""
    H=z1-z0
    screed,bronze,terracotta,gla,deep=finishes()
    def p(u,v,d=0):return (w*u,outer+d,z0+v*H)
    for s in [-1,1]:
        g.beam(p(s*.954,-.046),p(s*.92,.413,-.173),.586*scale,.727*scale,HNY)
        g.beam(p(s*.917,.398,-.173),p(0.,1.013,-.151),.412*scale,.39*scale,BONE)
        g.beam(p(s*.707,.048,-.094),p(s*.131,.866,-.265),.196*scale,.194*scale,LIT)
        for u in [.902,.74,.12]:
            g.cyl(s*u*w,outer-.12,z0-.046,z0+H*(.389 if u>.705 else .826),.143*scale,LIT,8,.116*scale)
        g.panel([p(s*.865,.042,.114),p(s*.864,.397,.117),p(0.,.982,.123),p(0.,.04,.133)],gla)
        for k in range(1,7):
            v=k/7.
            u=.835 if v<.4 else .835*clamp((.966-v)/.578)
            g.rod(p(0.,v,.059),p(s*u,v,.047),.043,bronze,6)
        for u in [.261,.452,.621]:
            g.rod(p(s*u,.044,.064),p(s*u,.941-.608*u,.054),.069*scale,HNY,7)
        g.prism([p(s,.38,.01),p(s,1.,.03),p(0.,1.,.013)],(.0,.582,.0),PAS)
        if cap:
            for i in range(4):
                u=s*(.851-.233*i)
                z=z0+H*(.44+.154*i)
                g.rod((u*w,outer-.232,z),((u+.061*s)*w,outer-.433,z+scale*1.572),.172*scale,LIT,7,.036*scale)
    g.rod(p(0.,.039),p(0.,.921,-.243),.154*scale,BONE,9,.093*scale)
    g.box((0.,outer+.091,z0+.021*H),(w*2.,.581,.073*H),LIT)
    g.box((0.,outer+.116,z1+.096),(w*2.,.749,.373),HNY)
    if cap:fin(g,0.,outer-.156,z1-.156,.416*scale,3.597*scale,LIT,8)
def roofs(first,last):
    screed,bronze,terracotta,gla,deep=finishes()
    rng=Random(61499)
    g=Geo()
    # Wrapper beneath the Mary lantern. The seven chapels and gargoyles belong
    # to the much older shell in apse.py. No seamless cylinder across their tops.
    cx,cy=XY['M']
    g.cyl(cx,cy,14.1,33.823,11.068,EARLY,28,10.873)
    for i in range(7):
        a=(i+.5)*pi/7
        g.frame(polar(cx,cy,0.,10.817,a),a+pi/2)
        clerestory(g,2.484,32.811,42.383,.763,.0,False)
        g.box((.0,.384,33.894),(4.901,1.378,1.147),HNY)
        for s in [-1.,1.]:
            for j in range(9):
                u=1.-(j+.36)/9
                h=33.935+j*1.0973
                g.cyl(s*(.141+1.93*u),-.301,h,h+1.123,.201,LIT,8,.157)
            g.rod((s*2.374,-.381,38.453),(s*.07,-.216,45.368),.216,LIT,8,.137)
            g.rod((s*2.494,-.339,32.841),(s*2.471,-.471,39.741),.339,HNY,9,.174)
        fin(g,.0,-.191,42.385,.491,4.741,BONE,8)
    g.frame()
    # Stepped deck for the crossing and the bottom of each octagonal stem.
    for s in [-1.,1.]:
        for t in [-1.,1.]:
            k=('A' if s<0 else 'J') if t<0 else ('K' if s<0 else 'L')
            x,y=XY[k];a=atan2(y,x)
            g.frame((x,y,0.),a+pi/2)
            g.cyl(0,0,27.181,38.991,5.536,PAS,8,5.236,pi/8)
            for j in range(10):
                h=38.814+.478*j
                g.cyl(0,0,h,h+.474,5.236-j*.092,rng.choice(stones()),8,5.148-j*.092,pi/8)
            for r in circle(8,pi/8):
                g.rod(polar(0,0,33.541,5.66,r),polar(0,0,44.768,4.143,r),.416,BONE,8,.313)
                g.rod(polar(0,0,34.718,5.48,r),polar(0,0,42.606,6.001,r),.299,HNY,7,.061)
            for i in range(3):
                b=a+(i-1)*pi/4
                g.frame(polar(x,y,0.,4.743,b),b+pi/2)
                clerestory(g,1.928,32.,39.79,.617,-.191)
    # Recessed gables below the central crossing and the three wings of the roof.
    g.frame()
    g.box((0.,1.986,21.517),(26.893,26.194,43.324),HNY)
    g.cyl(.0,.0,39.981,52.898,13.259,HNY,12,12.761)
    g.cyl(.0,.0,46.603,47.481,13.576,LIT,12,13.418)
    g.cyl(.0,.0,53.884,54.226,13.091,screed,12)
    g.box((0.,12.109,34.151),(17.23,7.563,39.672),HNY)
    g.box((0.,13.382,54.011),(18.325,6.415,.451),screed)
    for s in [-1.,1.]:
        g.frame((s*8.216,19.213,0.),s*pi/2)
        g.box((0,3.716,19.868),(8.656,7.615,39.226),HNY)
        clerestory(g,4.233,36.997,48.559,1.079,-1.054)
        for j in [-1,1]:
            g.beam((j*4.,-.617,32.9),(j*2.,.0,49.713),.838,.751,HNY)
            g.rod((j*4.,.991,32.396),(.0,1.,53.471),.526,LIT,10,.232)
        # The long walls stand under the fruit baskets. The reverse surface of
        # the windows is dark glass, with stonework in front of each reveal.
        for j,y in enumerate(NAVE_Y):
            g.frame((s*22.61,y,0.),s*pi/2)
            windowframe(g,False)
            g.box((0.,.892,14.793),(7.532,.485,29.531),deep)
            for m in range(5):
                x=(m-2)*1.104
                g.box((x,.451,7.53),(1.018,.168,11.768),gla)
                for z in [3.826,6.397,9.016,11.554]:
                    g.box((x,.323,z),(1.072,.143,.116),bronze)
                g.cyl(x+.549,.261,1.536,14.31,.087,LIT,8)
                g.rod((x+.549,.261,10.617),(x,.091,14.417),.092,BONE,7)
            for m in [-1,0,1]:
                g.frame((s*22.61,y+s*m*2.391,0.),s*pi/2)
                clerestory(g,1.194,16.133,23.27,.491,.312,False)
            g.frame((s*15.118,y,0.),s*pi/2)
            g.box((.0,1.072,32.923),(7.482,2.476,5.073),PAS)
            clerestory(g,3.751,30.373,37.923,.923,-.221)
            for u in [-1.,1.]:
                g.rod((3.631*u,-.404,29.659),(3.716*u,-.207,39.539),.389,HNY,9,.093)
                g.cyl(3.716*u,-.217,39.539,41.068,.189,LIT,8,.021)
            for d,z in [(3.65,38.332),(-3.784,30.824)]:
                # Ridges of the lead covers and triangular rooflights.
                for off in [-2.11,1.951]:
                    h=1.141 if d<0 else 1.928
                    g.cyl(off,d,z-.082,z+.102,1.609,BONE,10,1.546)
                    g.cyl(off,d,z+.086,z+h,1.487,gla,10,.456)
                    for az in circle(10):
                        g.rod(polar(off,d,z+.085,1.512,az),polar(off,d,z+h,.456,az),.061,LIT,7)
                    g.hoop(off,d,z+h-.017,.447,.081,BONE,16,6)
                for off in [-3.521,-.201,3.512]:
                    g.box((off,d,z),(.214,7.038,.193),LIT)
    # The two transepts have a second high level of late glass just behind the 
    # counter-facades. Outermost 7½-m bays meet the historical bell towers.
    for s in [-1.,1.]:
        for t in [-1.,1.]:
            for j in range(2):
                x=s*(18.75+7.5*j)
                g.frame((x,14.861*t,0),pi if t>0 else 0)
                g.box((0.,3.466,15.184),(7.496,6.972,30.491),HNY)
                for j1 in [-1,0,1]:
                    g.box((2.278*j1,-.016,13.713),(1.936,.297,21.762),gla)
                    for k1 in range(7):
                        g.box((j1*2.278,-.264,4.158+k1*3.),(2.091,.214,.218),LIT)
                for j1 in [-3.516,-1.151,1.151,3.516]:
                    g.cyl(j1,-.184,.156,28.818,.389,BONE,10,.279)
                    g.cyl(j1,-.166,28.634,33.269,.306,LIT,8,.037)
                g.box((0.,3.772,30.39),(7.531,7.613,.561),screed)
                clerestory(g,3.721,15.77,29.621,.929,-.372)
                g.frame((x,t*8.416,0.),pi if t>0 else 0)
                clerestory(g,3.737,30.476,43.841,1.066,-.085)
                g.box((0.,1.442,21.437),(7.573,1.487,42.713),PAS)
                g.rod((-3.745,-.396,29.672),(-3.693,-.491,44.281),.416,HNY,8,.277)
                g.rod((3.747,-.396,29.672),(3.691,-.491,44.281),.416,HNY,8,.277)
                g.box((0.,1.053,43.637),(7.508,2.643,.681),screed)
    for angle in [0,pi/2,-pi/2]:
        length=42.75 if not angle else 20.198
        g.frame((0.,0.,0.),angle)
        g.box((0.,-10.091-length*.5,37.956),(14.713,length,16.161),HNY)
        g.box((0.,-10.091-length*.5,47.114),(15.725,length,.474),screed)
        for s in [-1.,1.]:
            for i in range(ceil(length/3.75)):
                y=-10.061-3.748*(i+.5)
                x=8.017*s
                g.box((x,y,49.051),(.621,3.742,3.774),rng.choice(stones()))
                g.beam((x,y-1.886,49.083),(x-s*.203,y,53.761),.32,.447,BONE)
                g.beam((x,y+1.886,49.083),(x-s*.203,y,53.761),.32,.447,BONE)
                g.panel([(x+.02*s,y-1.613,50.543),(x+.02*s,y+1.613,50.543),(x+.02*s,y,53.286)],gla)
                g.rod((x,y,50.584),(x,y,53.632),.103,LIT,7)
                g.rod((x,y+1.786,46.34),(x,y+1.786,52.431),.15,BONE,7)
                g.beam((x,y+1.777,52.29),(x+.681*s,y+1.777,54.07),.191,.172,HNY)
        for k in range(ceil(length/1.689)):
            pitch=length/ceil(length/1.689);yy=-10.091-(k+.5)*pitch
            g.box((0.,yy,54.078),(17.482,pitch-.014,.327),screed)
            g.box((0.,yy,53.703),(17.116,.456,.52),LIT)
        for s in [-1.,1.]:
            g.box((s*8.664,-10.091-length*.5,54.327),(.198,length,.227),LIT)
    g.make('Volums dels tres braços i tambors',COV)

def terrace(first,last):
    """A 54 m worksite on the central nave. The printed survey reveals four
    rectangular stores, along with the near-square lower skylight enclosure.
    A clear central strip accommodates the cross modules in 2025–26."""
    screed,bronze,terracotta,gla,deep=finishes()
    zinc,red,green,rail,tarp,white=batch()
    rng=Random(70137)
    if first>1391:return
    g=Geo()
    for angle in [0,pi/2,-pi/2]:
        length=41.614 if not angle else 19.662
        g.frame((0.,0.,54.24),angle)
        for s in [-1.,1.]:
            x=8.491*s
            for h in [.476,1.038]:
                g.rod((x,-11.08,h),(x,-11.08-length,h),.033,rail,7)
            for j in range(ceil(length/2.)+1):
                y=-11.08-length*j/ceil(length/2.)
                g.cyl(x,y,.025,1.173,.038,zinc,7)
                g.box((x,y,.247),(.094,.092,.289),red if j%3 else green)
                if not j%3:g.rod((x,y,.811),(.91*x,y,.037),.034,zinc,6)
            for j in range(ceil(length/3)):
                y=-12.466-length*j/ceil(length/3.)
                g.box((x,y,.167),(.127,2.927,.297),green if (j%4) else red)
    def shed(x,y,w,d,h,z,angle=0.):
        g.frame((x,y,z),angle)
        g.box((0.,0.,h*.487),(w,d,h*.974),white)
        g.box((0.,0.,h),(w+.091,d+.091,.13),zinc)
        for j in range(ceil(w/.279)):
            g.box((-.5*w+j*.279,0,h+.061),(.047,d+.04,.053),rail)
        for s in [-1.,1.]:
            g.box((0.,s*(d*.5+.021),h*.551),(w-.456,.064,h*.371),gla)
            g.box((0.,s*(d*.5+.076),h-.092),(w+.021,.073,.198),green)
            for xx in np.arange(-w*.5,w*.5,.987):
                g.box((xx,s*(d*.5+.059),h*.541),(.044,.064,h*.464),white)
            for xx in [-w*.5,w*.5]:
                g.box((xx,s*d*.5,h*.471),(.106,.136,h),zinc)
    shed(-6.841,-44.33,7.911,2.556,2.773,54.24,pi*.5)
    shed(6.863,-31.97,5.41,2.54,2.694,54.24,-pi*.5)
    shed(-6.828,-37.344,5.467,2.56,2.747,54.24,pi*.5)
    shed(-25.811,4.497,5.835,2.878,2.668,54.24)
    shed(23.817,-6.846,7.851,2.592,2.711,54.24)
    for s in [-1.,1.]:
        g.frame((s*6.747,-49.549,54.24))
        for i in range(9):
            g.box((0.,0.,.121+i*.207),(2.243,1.864,.186),zinc)
            for u in [-1.,1.]:
                g.box((.983*u,.0,.139+i*.207),(.161,1.892,.217),red)
        # Tilted trestles under three pallets and a row of staff lockers.
        for j in range(4):
            x,y=s*(16.799+3.371*j),s*6.71
            if s==-1 and j>1:continue
            stock(g,x,y,54.241,.023*rng.uniform(-1.,1.),rng.choice([0,1,2]),rng)
    for sign in [-1,1]:
        for h in [-49.22,-26.781]:
            for i in range(5):
                g.frame((sign*4.166,h+.409*i,54.24))
                g.box((.0,.0,.242),(.549,.362,.493),white if i%2 else green)
                for u in [-1.,1.]:g.box((.191*u,.0,.469),(.039,.371,.011),zinc)
    # A bolt-down crane base, the attachment with a rectangular opening in
    # the deck, and two steel return struts well below the machinery platform.
    g.make('Badanes, baranes i barraques',WORK,None,1369)
    if first<1187:
        g=Geo((-.388,13.357,54.24))
        for x in [-1.18,1.18]:
            g.box((x,.0,.096),(.843,6.698,.312),zinc)
            for y in [-1.182,1.182]:
                g.box((x,y,.309),(.851,.856,.164),rail)
                for u in [-1,1]:
                    for v in [-1,1]:
                        g.cyl(x+u*.297,y+v*.297,.331,.432,.068,zinc,6)
        for z in [73.183]:
            for s in [-1.,1.]:
                g.beam((1.411*s,.0,z-54.24),(3.412*s,-4.886,z-54.24),.328,.251,zinc)
                g.beam((-1.411*s,.0,z-54.24+.371),(3.412*s,-4.886,z-54.24),.231,.182,zinc)
                g.box((3.381*s,-4.881,z-54.24),(.688,.283,1.183),red)
        g.make('Grup de contraventament i recolzament',WORK,None,1185)
    for k in range(5):
        for m in range(11):
            a=1001+int(42.5*k)+m%5
            b=a+34+m%4
            if b<first or a>last:continue
            x=(-5.917 if m%2==1 else 6.283)
            y=-17.947-(m//2)*4.237
            if (m%2==1 and y<-32.) or abs(y+32.)<4.:continue
            g=Geo()
            stock(g,x,y,54.248,pi/2+rng.uniform(-.157,.253),rng.randint(0,3),rng)
            g.make('Materials lliurats i emmagatzemats',WORK,a,b)
    # Activity over the transept, visible as the camera clears the pediments.
    for n,pt0 in enumerate([(-4.173,-24.761),(3.952,-27.716),(19.818,.174),(-17.421,3.762),(3.612,14.507)]):
        for k in range(4):
            a=1008+58*k+n%4
            b=a+38-n
            if b<first or a>last:continue
            play(WORK,(*pt0,54.247),k*.143+n*1.731,['vhammer','wduck','wlook','vsight','wcarry'][(n+k)%5],1.657+.047*n,a,b,a-.713*n,19.821-n*1.233)
def services(first,last):
    roofs(first,last)
    terrace(first,last)

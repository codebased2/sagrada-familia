"""Side aisles. Measured passages under the high tribune.
See geo/creuetes.py, qa/interior/llindar_orth.jpg, 197452848, 69767916, 38868837.
The woodwork and ends of the bench are reconstructions."""
from vidre import *
from porfir import ivori
from random import Random
SILL=4.307
@lru_cache(None)
def fabric():
    iron=mat('Ferro • ampit','342e27',.314,.651)
    oak=pbr('Passera • seient de roure','c39258','weathered_brown_planks',2.418,.213,.0018,.319,.148,.00014)
    stone=[pbr('Muntant • '+str(n),k,'grey_plaster_02',.913+.385*n,.368,.0025,.447,.317,.00084) for n,k in enumerate(['b7ac98','b5a58c','c5b9a7','aa9982','b1a187','c4b7a5'])]
    sock=[pbr('Sòcol lateral • '+str(n),k,'granite_tile',2.154+.321*n,.287,.00096,.352,.111,.00037) for n,k in enumerate(['a99d90','b6ac9d','b2a797','ae9e87'])]
    return iron,oak,stone,sock
def floorwall(g,j,s):
    iron,oak,stone,sock=fabric()
    rng=Random(271136+37*j+int(s))
    lm=ivori()
    def skin(d0,z,th,n,slab):
        for i in range(n):
            w=7.5/n
            g.box(((i+.5)*w-3.75,d0+.521,z+.5*th),(w-.003,1.046,th-.002),rng.choice(slab))
    skin(-.909,0.,.146,6,sock)
    for k in range(5):
        skin(-.838,.146+.384*k,.384,6,sock if k==0 else stone)
    g.box((0.,-.142,2.633),(7.5,.828,1.187),stone[0])
    # The low gallery is not the cantoria. Its deck and doors have an
    # independent section with a projecting stone cornice. The front edge
    # jogs forward by a metre where it passes the pinnacles above the doors.
    def wall(t):
        return -1.28-.867*abs(t)**2.14
    def surface(t):
        d=wall(t)
        return [(3.75*t,b,z) for b,z in [(.282,1.973),(-.841,2.02),(.41*d-.682,2.131),(.78*d-.141,2.359),(.89*d,2.434),(.892*d,2.566),(.928*d,2.599),(.932*d,2.673),(.963*d,2.693),(.972*d,2.843),(d,2.867),(d,3.118),(.282,3.118)]]
    t=np.linspace(-1,1,33)
    for i in range(8):
        g.strip([surface(a) for a in t[i*4:i*4+5]],rng.choice(stone))
    # Three small black iron lines and repeating oval connecting plates.
    def pt(a,z,off=.052):
        return (3.75*a,wall(a)+off,z)
    for h in (3.294,3.568,4.063):
        g.pipe([pt(a,h) for a in t],.0215 if h>4. else .0085,iron,10)
    for i,a in enumerate(np.linspace(-1.,1.,15)):
        if i%2==0:
            p=pt(a,3.118)
            g.cyl(*p[:2],3.094,3.168,.047,'Bronze',8)
            g.pipe([pt(a,h,d) for h,d in [(3.157,.053),(3.47,.032),(3.571,.016),(3.797,.053),(4.016,.052),(4.073,.044)]],.016,iron,8)
        else:
            g.sphere(pt(a,4.062),(.302,.033,.046),iron,16,6)
    # Floor in front of the windows, and a light bench wrapping the passage.
    for i in range(5):
        x=-2.2+1.1*i
        g.box((x,-.443,3.589),(1.089,.409,.052),oak)
        for k in range(2):g.box((x,-.191-.013*k,3.787+.12*k),(1.091,.041,.106),oak)
        g.rod((x,-.354,3.108),(x,-.354,3.567),.022,iron)
        g.rod((x,-.441,3.513),(x,-.142,3.894),.017,iron)
    for k in range(3):skin(-.139,3.117+.389*k,.389,6,stone)
    # Pointed crease at the spring of each tier. Razor-thin bedding lines
    # at the concave faces break the vertical continuity of the mullions.
    for h,w in [(4.264,.102),(5.862,.084),(8.45,.069),(11.42,.055)]:
        row=[]
        for a in np.linspace(-1,1,37):
            y=-.116-.148*(1-abs(a))-.067*cos(3*T*a)
            z=h+.036*cos(3*T*a)
            row.append([(a*2.591,.08,h-w*.825),(a*2.591,y,z),(a*2.591,.075,h+.032)])
        g.strip(row,stone[2])
def mullion(g,k,s):
    iron,oak,st,sock=fabric()
    x=3.75*k
    grey=st[3]
    lampplate=mat('Passera • llum','ecd5b5',.373,.079,.339)
    # The door frame and two petals project into the side aisle.
    def p(u,d,h):return (x-k*u,d,h)
    g.box(p(.34,-.081,4.942),(.723,.417,4.186),st[3])
    g.box(p(.319,-.336,4.264),(.682,.243,2.324),mat('Pas fosc','251d1b',.661,.09))
    g.box(p(.154,-.472,3.774),(.223,.032,1.252),lampplate)
    for h in [3.187,3.458,3.737,4.009,4.304]:
        g.box(p(.154,-.493,h),(.271,.028,.019),iron)
    for u in [.062,.157,.242]:
        g.box(p(u,-.493,3.806),(.022,.028,1.415),iron)
    for j in range(5):
        g.box(p(.398,-.476,3.363+j*.465),(.219,.083,.446),oak)
    g.box(p(.553,-.969,4.26),(.183,.995,2.318),st[2])
    g.box(p(.586,-1.533,4.248),(.221,.225,2.336),st[1])
    for h in (3.237,3.902,4.576,5.243):
        g.box(p(.592,-1.541,h),(.235,.236,.018),st[2])
    g.panel([p(.628,-1.615,5.155),p(.0,-1.615,5.815),p(.0,-1.615,6.205),p(.972,-1.615,5.172)],st[1])
    g.panel([p(.0,-2.411,6.294),p(.628,-1.615,5.155),p(.0,-1.615,5.821)],st[3])
    g.panel([p(.0,-2.411,6.294),p(.628,-1.615,5.155),p(1.077,-.163,5.136),p(1.115,-.187,5.484)],st[0])
    g.panel([p(.0,-2.411,6.294),p(1.115,-.187,5.484),p(.0,-.196,6.582)],st[5])
    g.beam(p(.0,-2.411,6.294),p(1.084,-.187,5.484),.082,.053,st[2])
    g.panel([p(.628,-1.615,5.155),p(.631,-.232,5.191),p(.0,-.232,5.835),p(.0,-1.615,5.821)],st[3])
    g.panel([p(.631,-.232,5.191),p(.912,-.152,5.193),p(.741,-.155,3.067),p(.632,-.213,3.067)],st[1])
    # Side reveal continues to the other half of the doorway.
    for i in range(6):
        h=3.128+.469*i
        g.box(p(.866,.162,h+.235),(.629,.514,.469),st[(i+3*k)%6])
        g.panel([p(.654,-.419,h),p(.903,-.178,h),p(.903,-.178,h+.47),p(.654,-.419,h+.47)],st[(i+2)%6])
    # Thin side lancets above doors are separated from the two main triplets.
    for a,b,style in [(5.918,6.488,0),(6.796,8.293,1),(8.607,9.061,0),(9.363,11.283,1),(11.542,12.071,0),(12.454,14.883,1),(15.081,15.499,0)]:
        for t in np.linspace(0,1,3)[:-1]:
            zz=blend(a,b,t)
            g.box(p(.713,.18,zz+.252*(b-a)),(.962,.742,.502*(b-a)),st[(int(a)+int(t>.1))%6])
        idx=int(a)
        if k==1:
            # A single opening across two contiguous halves of the door bay.
            from replans import light
            light(g,x,(a+b)*.5,.568,b-a,s,idx,style)
        z=(a+b)*.5
        outside=1.231 if style else 1.19
        for d,sgn in ((a,-1),(b,1)):
            g.panel([p(.265,-.204,d),p(.829,-.73 if style else -.45,z),p(outside,-.034,d),p(.884,-.293,d+.14*sgn)],st[2])
            g.panel([p(.266,-.204,d),p(.359,-.315,z),p(.829,-.73 if style else -.45,z)],st[1])
            g.panel([p(.829,-.73 if style else -.45,z),p(1.148,-.158,z),p(outside,-.034,d)],st[5])
        g.box(p(.656,.262,a-.158),(.998,.916,.375),st[1])
        g.panel([p(.0,-.417,b+.082),p(1.116,-.247,b+.038),p(.906,-.496,b-.179),p(.296,-.241,b-.19)],st[0])
    g.box(p(.612,.594,11.536),(1.232,.298,11.643),st[0])
def corner(g,s):
    iron,oak,st,sock=fabric()
    # South return towards the unfinished Glory work. There is glazing only
    # above the turn of the stair at this end of the aisle.
    for i in range(8):
        x=(i-3.5)*.9375
        d=-.808-.552*max(0.,1.-(i-3)**2*.23)
        g.box((x,d+.815,4.381),(.9375,1.63,8.811),st[0 if i<5 else 5])
        g.box((x,d-.018,.133),(.938,.119,.283),sock[2])
    for k in (-1,1):
        g.box((k*3.165,.264,12.721),(1.22,.852,8.152),st[2])
def pendentive(g,j):
    iron,oak,st,sock=fabric()
    for k in (-1,1):
        g.box((k*3.207,.113,16.123),(1.177,.883,1.331),st[0])
    g.box((0.,.078,17.102),(7.536,.723,.647),st[2])
    # Backing at the cantilever prevents daylight through the open edge.
    g.box((0.,-.796,17.367),(7.517,2.031,.483),st[1])
    # Continuous ruled soffit between fluted capitals, rising away from the nave.
    g.strip([[(-3.75+i*7.5/48,d,h+.151*cos(i*pi/8)) for d,h in [(-7.533,13.521),(-6.883,13.284),(-5.382,13.95),(-2.871,15.36),(-1.722,15.883),(-.213,16.932),(.244,17.11),(.264,17.212),(-7.487,14.977)]] for i in range(49)],st[2])
    for x in (-2.731,-.876,.876,2.731):
        z=15.924
        t=[]
        for r,h,l in [(.133,z-.131,0),(.18,z-.117,0),(.33,z+.109,.072),(.776,z+.122,.179),(1.121,z+.29,.161)]:
            t.append([(x+(r+l*cos(8*a))*cos(a),-1.486+(r+l*cos(8*a))*sin(a),h+.452*(r+l*cos(8*a))*sin(a)-.134*cos(8*a)*r) for a in circle(32)])
        g.strip(t,st[5],True,False)
        g.lathe(x,-1.486,[(z-.158,.059),(z-.162,.114),(z-.156,.144),(z-.127,.167),(z-.107,.163),(z-.088,.118)],'Bronze',24)
        g.hoop(x,-1.486,z-.147,.146,.012,'Brass',24,6)
        g.hoop(x,-1.486,z-.156,.098,.009,'Wrought',24,6)
        m=mat('Llums de l’ampit '+str(j%2),'ffcd88',.217,.06,4.663+.681*(j%2))
        g.cyl(x,-1.486,z-.163,z-.131,.084,m,20)
        g.sphere((x,-1.486,z-.157),(.045,.045,.012),mat('Llums • filament','fff1dc',.21,.107,12.33),16,7)
def interiorframe(g,j,s):
    if not j:corner(g,s)
    else:
        floorwall(g,j,s)
        for k in (-1,1):mullion(g,k,s)


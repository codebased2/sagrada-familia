"""The seven eastern chapels, both stair turrets and the back of the transepts.
Fitted to a folded plan of the survey at successive heights (geo/transept.py).
Rectified returns of corresponding nave glass are used for the few missing
patches of high tracery. The six-frame stained glass test uses the original UVs.
"""
from vidre import *
from porfir import ivori
from random import Random
def mosaic(g,x,c,w,h,j,sgn,dep=.232,low=False):
    # Narrow ribbed windows. A small opening with a reveal and an ogee head.
    s='197452338' if sgn>0 else '197452848'
    glass=lampglass(('Matí' if sgn>0 else 'Capvespre')+' · '+str(int(low)),
      BASE/'photography/raw'/(s+'.jpg'),power=3.297 if low else 5.945,trans=.823,saturation=1.046)
    border=pbr('Pavelló del finestral','a99582','grey_plaster_02',1.236,.397,.0017,.473,.153,.00031)
    m=ivori()
    u0=[.311,.342,.438,.471,.511,.566,.613,.647][j%8]+(-.033 if sgn<0 else 0.)
    v0=.042+.104*((j//3)%3)
    def point(a,b,offset=0.):return (x+w*a,dep+offset,c+h*b)
    def uv(a,b):return (u0+.0198*(2*a+1.),v0+.187*b)
    def glasspane(q):g.panel([point(a,b) for a,b in q],glass,[uv(a,b) for a,b in q])
    glasspane([(-.5,0),(.5,0),(.5,.841),(-.5,.841)])
    l=[(-.5,.841),(-.466,.88),(-.387,.91),(-.26,.951),(-.117,.977),(0,1.)]
    a=l+[(-t,z) for t,z in l[-2::-1]]
    for k,(p,q) in enumerate(zip(a,a[1:])):
        if k in [0,len(a)-2]:glasspane([p,q,(0,.822)])
        else:glasspane([p,q,(0,.822)])
        u,v=p;z,e=q
        g.panel([point(u,v,.037),point(z,e,.037),point(z,1.036,.037),point(u,1.036,.037)],m)
    wall=[(-.5,0),*a,(.5,0),(-.5,0)]
    for p,q in zip(wall,wall[1:]):
        g.panel([point(*p),point(*p,-.474),point(*q,-.474),point(*q)],border)
        g.rod(point(*p,-.471),point(*q,-.471),.042,m,7)
        g.rod(point(*p,-.024),point(*q,-.024),.019,'Bronze',6)
    for i in range(1,6):
        g.rod(point(-.5,.147*i,-.012),point(.5,.147*i,-.012),.012,'Wrought',6)
def arcade(g,span,count,side,variant,flip=False):
    c=span/count
    w=c*.566
    material=ivori()
    g.box((0,.142,.906),(span+.021,.839,1.889),material)
    for k,(z,h) in enumerate([(1.854,3.232),(5.545,3.682),(9.868,3.424),(15.77,4.321),(20.995,3.07)]):
        below=z+h
        above=[5.545,9.868,15.77,20.995,29.763][k]
        g.box((.0,.153,(below+above)*.5),(span+.021,.891,above-below+.008),material if k!=2 else BONE)
        g.box((.0,-.223,below+.103),(span+.03,.512,.218),LIT)
        for i in range(count):
            x=c*(i-.5*(count-1))
            mosaic(g,x,z,w,h,2*i+variant+3*k,side,low=k<2)
            g.box((x-c*.5,.167,z+h*.5),(c-w+.003,.87,h+.003),material)
            g.rod((x-c*.5,-.285,z-.32),(x-c*.5,-.285,below+.159),.121,LIT,8,.094)
        g.box((span*.5,.167,z+h*.5),(c-w+.003,.87,h+.004),material)
    for s in [-1,1]:
        g.lathe(.5*span*s,-.368,[(0,.393),(.84,.345),(.923,.263),(12.774,.241),(13.595,.346),(14.328,.438),(15.025,.369),(22.727,.229),(27.471,.447)],LIT,9)
        g.rod((span*.5*s,-.32,11.653),(0,-1.734,14.569),.293,material,10,.178)
    if not flip:
        g.box((0,-1.133,14.871),(span+.61,2.148,.571),LIT)
        g.box((0,-1.923,15.567),(span+.277,.444,1.),BONE)
def return_walls():
    g=Geo()
    stone=pbr('Llinda • deambulatori','c7b59b','white_sandstone_blocks_02',3.774,.417,.012,.546,.268,.00176)
    # The outer shell is behind the measured survey. Each chapel has an
    # offset raised apse screen, three inset members and a ribbed soffit.
    for j in range(7):
        ang=pi*(3-j)/7.
        base=(16.827*sin(ang),23.668+16.827*cos(ang),0.)
        s=1 if j<4 else -1
        def pt(t,d,h=.0):
            return (base[0]+t*cos(ang)+d*sin(ang),base[1]-t*sin(ang)+d*cos(ang),h)
        for i in range(5):
            a=(i-2)*pi/5
            p=pt(3.967*sin(a),3.967*cos(a))
            g.frame(p,-ang-a)
            arcade(g,2.583,2,s,i+1+j,True)
        g.frame(base,-ang)
        for sign in [-1,1]:
            g.box((4.04*sign,-1.092,14.346),(.804,2.7,29.469),stone)
            g.box((3.191*sign,-1.284,.865),(1.764,4.412,1.823),BONE)
            g.rod((3.291*sign,-1.776,.11),(3.291*sign,-1.776,17.638),.376,stone,9,.317)
            g.rod((3.291*sign,-1.776,12.762),(0,-1.394,16.275),.421,LIT,10,.289)
        g.cyl(0,0,24.989,25.155,4.653,stone,24)
        g.cyl(0,0,-.066,.121,4.103,BONE,30)
        for i in range(5):
            a=(i-2)*pi/5
            g.rod((3.861*sin(a),3.861*cos(a),13.225),(.0,-.614,17.266),.291,ivori(),9,.198)
    for s in [-1,1]:
        # The drum lies under a stair turret. The return of the choir
        # balcony runs along the north edge of the transverse aisle.
        g.frame((s*15.797,25.573,0),-s*pi/2)
        arcade(g,7.868,6,s,1+s,True)
        from replans import escales
        escales(g,s)
        g.frame((s*26.334,15.536,0))
        arcade(g,7.965,6,s,2+s)

        # Side of the choir and transept beyond the stair. Close the
        # exterior ends behind the measured stonework at x=30 m.
        g.frame((s*32.576,0,.0),-s*pi/2)
        for j in [-1.5,-.5,.5,1.5]:
            g.frame((s*32.576,7.582*j,0),-s*pi/2)
            arcade(g,7.711,6,s,int(j+4))
        g.frame()
        g.box((34.115*s,.0,27.456),(1.223,33.732,53.884),stone)
        g.box((31.202*s,16.135,18.886),(6.47,2.26,38.201),stone)
        g.box((27.308*s,-15.714,18.751),(13.352,1.342,38.514),stone)
        g.box((22.709*s,20.051,20.824),(1.366,9.281,42.321),stone)
        g.box((20.557*s,27.481,18.444),(5.419,6.051,37.354),stone)
        g.box((23.321*s,-34.589,1.067),(1.057,40.211,2.163),stone)
        # Lower pier and plinth under the photographed choir.
        g.frame((.072+15.061*s,15.175,0))
        g.lathe(.0,.0,[(-.032,1.021),(.129,1.008),(.165,.929),(.346,.907),(.811,.823),(.851,.847),(.91,.887),(.977,.853),(1.131,.792)],'Basalt',16)
        from bosc import exact_section
        rings=[]
        for j in range(86):
            t=j/85.
            ring=exact_section(8,round(t,7))
            rings.append([(a,b,1.086+t*13.971) for a,b in ring])
        g.strip(rings,'Basalt')
        for j in range(7):
            g.hoop(0,0,1.196+1.94*j,.704,.009,'Basalt',48,5)
        for u in circle(8):
            start=polar(0.,0.,12.134,.55,u)
            end=polar(0.,0.,14.712,1.392,u)
            g.rod(start,end,.174,ivori(),9,.4)
        g.lathe(0,0,[(11.813,.691),(12.143,.701),(13.376,1.039),(14.447,1.389),(15.028,1.312)],ivori(),16)
        for j in range(5):
            g.box((s*(1.615+j*1.733),3.991,.446),(1.74,.755,.924),ivori())
        g.frame()
    g.frame()
    g.box((0,-52.764,19.743),(49,1.43,41.891),BONE)
    # A light-tight liner outside the photographed masonry closes lacunae
    # in the upper vault at the eastern end and at the ribs over the stair.
    rings=[]
    for z,r in [(-.144,23.18),(26.31,23.18),(36.91,21.72),(49.94,14.1),(72.72,12.618),(80.432,1.96),(81.0,.02)]:
        rings.append([(r*cos(a),23.112+r*sin(a),z) for a in [pi*j/84. for j in range(85)]])
    g.strip(rings,stone,False,False)
    g.box((0,24.511,81.548),(26.224,27.711,1.162),BONE)
    for s in [-1,1]:
        g.box((16.551*s,25.655,50.12),(3.325,10.311,27.428),stone)
    g.make('Capelles absidals, escales i retorn de l’orgue',WINDOWS)


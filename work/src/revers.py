"""The inner face of the first completed front, 1954–86.
Viewed through the uprights of the Passion porch. Details from SF363E6F9BB
and SFD7C5B41C3, reverse 1959. The openings are real, including the low pair
of iron gates and the smaller wheel under the choir. Base normal points +Y."""
from assembly import *
from random import Random
def rear(g,m,n,d):
    # Inner pair, impost and the two stepped stone oriels. Separate consoles
    # support the small landings on the central mullion and both turrets.
    rng=Random(1949)
    base=pbr('Llevant • tornada','96775e','sandstone_cracks',2.173,.227,.007,.796,.651,.0043)
    dark=pbr('Llevant • ulls','795944','sandstone_cracks',2.418,.422,.015,.89,.626,.004)
    oak=pbr('Taulons d’accés','78573f','weathered_brown_planks',2.218,.587,.005,.642,.593)
    plaster=pbr('Calç • tornada','ab9a74','grey_plaster_02',1.927,.711,.013,.66,.722)
    def stone():return rng.choice([m,m,base,n,EARLY,base])
    def lug(x,y,z,L,t):
        g.box((x,y,z),(.286*t,.441*t,.331*t),n)
        for j in range(6):
            g.box((x,y+.066*t*j,z+.133*t*(1+j)),((.23+.027*j)*t,(.371+.112*j)*t,.168*t),stone())
        g.box((x,y+.218*t,z+.942*t),(.462*t,1.194*t,.19*t),n)
        g.sphere((x,y+.279*t,z-.217*t),(.139*t,.163*t,.244*t),base,7,4,.06)
    for side in [-1.,1.]:
        x=side*1.917
        # Two low doorways and inner stone bats.
        for i in range(16):
            z=.06+.371*i
            g.box((side*.312,6.039,z+.177),(.621,1.647,.369),stone())
            g.box((side*3.564,6.038,z+.191),(.611,1.651,.383),stone())
            if i%2==0:
                g.box((side*.311,6.918,z+.016),(.65,.18,.097),n)
        for q in (-1,1):
            g.cyl(x+1.416*q,6.88,.112,5.483,.141,n,9)
            g.box((x+1.41*q,6.888,5.143),(.417,.521,.413),n)
        g.arch(x,6.09,5.163,1.434,.573,m,.293,1.571,14,.441)
        g.box((x,5.483,.894),(2.796,.127,1.772),oak)
        for j in range(13):
            g.box((x+(j-6)*.215,5.578,.899),(.016,.053,1.812),base)
        g.box((x,6.091,6.068),(3.857,2.08,.572),n)
        g.box((x,6.084,9.393),(3.657,1.577,.231),m)
        g.cyl(x,5.961,6.034,10.097,.117,n,9)
        for j in [-1.,1.]:
            xx=x+j*.729
            g.arch(xx,5.863,8.277,.592,.681,n,.1,.532,12,.773)
            g.cyl(xx+j*.639,6.,6.114,8.863,.139,n,8)
            g.cyl(xx+j*.67,6.,9.32,10.876,.186,m,8)
            ringfv(g,xx,5.873,9.052,.227,.078,n,8)
            ringfv(g,x+j*.449,5.986,10.529,.407,.112,n,14)
        g.arch(x,6.086,10.032,1.384,2.159,m,.201,.966,16,.709)
        ringfv(g,x,5.956,11.441,.448,.134,n,13)
        # Splayed stair windows, offset courses at each landing and the three
        # projecting bands under the little columned upper gallery.
        center=side*6.831
        for i in range(78):
            z=.433*i+.031
            if z>=29.622:break
            r=1.668 if z<5.412 else 1.417 if z<12.823 else 1.349 if z<18.674 else 1.481
            gap=any(a<z<b for a,b in [(5.562,7.743),(11.623,13.295),(17.416,19.329),(22.585,26.467)])
            for j in range(5):
                if gap and j==2:continue
                a=pi*j/5;t=pi*(j+1)/5
                x0,y0=center+cos(a)*r,6.144+sin(a)*r
                x1,y1=center+cos(t)*r,6.144+sin(t)*r
                g.beam((x0,y0,z+.208),(x1,y1,z+.208),.348,.423,stone())
            if gap:g.box((center,7.187,z+.209),(1.056,.38,.442),'Recess')
        for height in [5.61,11.873,17.883,23.785,29.116]:
            for i,(r,b) in enumerate([(1.617,.19),(1.739,.117),(1.988,.16),(1.873,.112),(2.026,.209)]):
                z=height-.644+i*.153
                g.cyl(center,6.128,z,z+b,r,n if i%2 else m,10,r+.037)
            for j in range(5):
                xx=center+1.498*cos(pi*(.1+.2*j))
                y=6.132+1.498*sin(pi*(.1+.2*j))
                lug(xx,y,height-1.248,1.,.924)
        for j in range(3):
            xx=side*(10.73+1.032*j)
            for z,h in [(5.78,5.938),(13.,4.616),(20.352,3.542),(24.96,3.479)]:
                g.lancet(xx,6.395,z,.905,h,'Recess',n,.136,.511)
                for t in (-.467,.467):
                    g.cyl(xx+t,6.529,z,z+h-.793,.098,n,7)
                    g.cyl(xx+t,6.548,z+h-.814,z+h-.556,.163,m,8)
                if z==5.78:g.box((xx,6.629,8.178),(1.061,.42,.168),n)
        for z in (5.54,12.43,18.46,24.191,28.493):
            g.box((side*12.614,6.339,z),(7.904,1.486,.431),stone())
            for j in range(13):
                lug(side*(8.964+.622*j),6.483,z-.823,1.,.678)
        for j in range(7):
            z=4.74+j*1.933
            g.box((side*15.612,6.513,z),(1.896,.442,.222),n)
            g.cyl(side*15.616,6.559,z-.511,z,.201,n,8)
    for i,z in enumerate((6.274,9.622)):
        g.cyl(0,6.011,z-1.542,z,.336,m,8,.433)
        for j in range(5):g.cyl(0,6.721,z-1.+.183*j,z-.816+.183*j,.466+.177*j,stone(),9,.63+.177*j)
        for j in range(9):g.cyl(0,6.866,z-1.+.087*j,z-.853+.087*j,.227+.076*j,n,7)
    g.cyl(0.,6.02,6.081,13.614,.29,m,9)
    # Wheel below the concert gallery, with a six-petal interior.
    ringfv(g,0,6.03,13.18,1.718,.207,base,32)
    for a in circle(6):
        ringfv(g,1.031*cos(a),6.032,13.18+1.031*sin(a),.512,.094,n,14)
        g.rod((.446*cos(a+.521),6.,13.18+.446*sin(a+.521)),(1.653*cos(a+.521),6.,13.18+1.653*sin(a+.521)),.091,n,7)
    ringfv(g,0,6.,13.18,.454,.112,n,16)
    for i in range(4):
        g.arch(.0,5.772+i*.362,12.053,3.389+i*.122,3.364+i*.278,base if i%2==0 else n,.261,.423,26,.454)
    for j in range(15):
        t=j*pi/14;xx=cos(t)*4.051;z=12.111+4.228*sin(t)
        g.beam((xx,6.982,z),(xx*1.066,7.439,z+.344),.453,.447,stone())
    # Strips of stone, tracery and columns supporting the choir railing.
    for j in range(13):
        x=(j-6)*.792
        g.cyl(x,6.865,17.621,19.744,.109,n,8,.168)
        g.arch(x+.397,6.864,19.611,.361,.357,base,.126,.533,10,.641)
    g.box((0,6.532,17.845),(10.972,1.542,.311),n)
    g.box((0,6.418,20.226),(10.822,1.28,.479),n)
    for k in range(21):
        lug((k-10)*.47,6.617,17.061,1.,.594)
    for j in range(15):
        g.box((0.,5.791,20.549+.394*j),(.662,1.449,.4),stone())


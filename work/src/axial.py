"""Windows behind the divided organ cases. Two ranks of three lancets and round
lights measured from the eastern axial chapel, facing the altar along +Y."""
from vidre import *
from random import Random
def east_window():
    g=Geo((.073,43.651,0.))
    rng=Random(9253)
    ash=pbr('Capella • clar de lluna','bca995','white_sandstone_blocks_02',2.281,.426,.0088,.681,.26,.00084)
    returns=pbr('Capella • llinda','aa9984','grey_plaster_02',1.625,.478,.0042,.706,.142,.00141)
    lead=mat('Capella • plom','302d2a',.317,.421)
    # Interior glass illuminated from behind. Lead armatures remain in front.
    cel=['293b2a','364724','164729','48872d','869c45','627541','c0ce93','afbb6a','d5dbad','a1ccab','335641','174324']
    high=['dfc197','ffedcd','eef7f0','fff5e3','bcc4ac','d5c09a','825f36','81391d','706353','e0ceb9','566865','958a63']
    lights=[[mat('Capella • vidre '+c,c,.174,.13,2.663 if h else 1.558) for c in palette] for h,palette in enumerate((cel,high))]
    def pt(u,y,z):return (u,y,z)
    def edge(p,q,kind):
        x,z=p;a,b=q
        g.panel([pt(x,.157,z),pt(a,.157,b),pt(a,-.124,b),pt(x,-.124,z)],returns)
        for y,r,m in [(.153,.011,lead),(-.119,.037,ash),(-.137,.018,returns)]:
            g.rod(pt(x,y,z),pt(a,y,b),r,m,8)
    def pane(points,high):
        # Glass within a thin metal segment, cut with radial lead.
        p=[pt(x,.148,z) for x,z in points]
        g.panel(p,rng.choice(lights[high]))
        for u,v in zip(p,p[1:]):g.rod(u,v,.0054,lead,4)
    def oculus(x,z,r,h,e=1):
        def spot(a,u):return (x+u*r*cos(a),z+u*r*e*sin(a))
        for i in range(24):
            a=i*pi/12;b=(i+1)*pi/12
            p,q=spot(a,1),spot(b,1)
            edge(p,q,0)
            pane([(x,z),spot(a,.476),spot(b,.476)],h)
            pane([p,q,spot(b,.476),spot(a,.476)],h)
    def lancet(x,z,w,t,h):
        def point(u,v):return x+w*u,z+t*v-.33*abs(u)**1.8*max(0.,(v-.72)/.28)
        for k in range(10):
            a=k/10.;b=(k+1)/10.
            for side in [-1,1]:edge(point(side,a),point(side,b),0)
            for j in range(5):
                s=j*.4-1.
                p=point(s,a);q=point(s+.4,a);r=point(s+.4,b);v=point(s,b)
                if k==9:edge(r,v,0)
                if rng.random()<.39:
                    pane([p,q,r],h);pane([p,r,v],h)
                else:pane([p,q,r,v],h)
            if k in [2,5,8]:
                g.rod(pt(*[x-w,.118,z+t*a]),pt(x+w,.118,z+t*a),.012,lead,6)
    for j in range(2):
        z=5.873+j*3.528
        for k in [-1,0,1]:
            x=.792*k
            lancet(x,z,.344,1.972,j if k else 0)
            oculus(x,z+2.273,.294 if k==0 else .234,j)
        for s in [-1,1]:oculus(s*.511,z+2.941,.446,1)
        g.box((0,-.111,z-.051),(2.719,.229,.099),ash)
    g.box((0,.278,9.416),(3.692,.16,8.258),returns)
    for s in [-1,1]:
        x=s*1.304
        g.cyl(x,-.094,5.139,13.96,.159,ash,10)
        for j in range(15):
            g.cyl(x,-.094,5.498+.558*j,5.507+.558*j,.163,returns,10)
        for h in [8.46,11.983]:
            g.sphere((x,-.212,h),(.205,.11,.223),ash,15,9,.084)
            for k in range(9):
                a=k*pi/8
                g.sphere((x+.213*cos(a),-.201,h+.187*sin(a)),(.079,.097,.094),ash,7,5,.073)
            for k in range(4):
                g.rod((x-s*.119,-.15,h-.177),(x+s*(.412+.061*k),-.156,h+.049*k),.073,ash,6,.082)
    g.make('Capella de l’eix • vitrall verd i ambre',CHANCEL)


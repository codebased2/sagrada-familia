"""The south-west part of the Provença/Rosselló block.

Interpret the 1970–77 ICGC orthophoto, registered to block 10412. The sheds
are based on the ridges, profiles and shadow lengths in qa/poblet/cantonada.
They do not establish which business occupied a particular shop.
Current Catastro no. 1041225DF3814A. Nos 419–427, Sardenya 322 and Simó 10.
"""
from assembly import *
from random import Random
from teulades import local
from font import facade,plaster,limestone
from terrats import terrazzo
CAT='01 • Barcelona/15   Provença i Sardenya'
def at(x,y):
    return x-.016*(y-76.),y+.016*x
def house(c,number,outline,storeys,h,begin,end,ridge=None):
    rng=Random(71*number)
    ring=[at(*p) for p in outline]
    x,y=np.mean(np.asarray(ring),axis=0)
    ele=level(x,y)+.161
    z=ele+h
    g=c(begin,drop=.088,struck=end)
    surfaces=local()
    m=plaster(number%9)
    rim=limestone(number%7)
    wall=rng.choice(surfaces[1])
    sheet=terrazzo(number%16)
    for j,((x0,y0),(x1,y1)) in enumerate(zip(ring,ring[1:]+ring[:1])):
        w=hypot(x1-x0,y1-y0)
        if w<.14:continue
        # The chamfer returns into both streets. Gateways continue into the yard.
        visible=max(y0,y1)<75 or max(x0,x1)<-63 or min(x0,x1)<-64 and min(y0,y1)<77 or min(y0,y1)>90
        if not visible or not facade(g,'Provença '+str(number),1926,x,y,ele,x0,y0,x1,y1,h,storeys,hypot(x,y),m):
            g.panel([(x0,y0,ele-1.41),(x1,y1,ele-1.41),(x1,y1,z),(x0,y0,z)],wall)
        g.frame((x0,y0,z),atan2(y1-y0,x1-x0))
        g.box((w*.5,0,-.092),(w+.037,.248,.184),rim)
        if ridge is None:
            g.box((w*.5,.074,.223),(w+.038,.179,.477),m)
            g.box((w*.5,.074,.488),(w+.094,.232,.064),rim)
        elif visible:
            g.box((w*.5,-.158,.062),(w+.186,.138,.171),surfaces[3])
        g.frame()
    g.panel([(a,b,z-.041) for a,b in ring],sheet)
    if ridge is None:
        if storeys<2:return
        g.frame((x,y,z),.016)
        g.box((0,1.24,1.122),(2.734,3.602,2.258),m)
        g.box((0,1.24,2.326),(3.075,3.88,.188),sheet)
        g.box((.04,-.572,.891),(1.14,.089,1.826),'Timber')
        for a in [1.663,2.643]:
            g.cyl(a,.71,-.047,2.617,.138,'Terracotta',9)
            g.cyl(a,.71,2.61,2.77,.275,'Terracotta',9,.121)
        for s in [-1,1]:
            g.cyl(s*2.117,-1.67,0,1.39,.04,'Wrought',8)
        for k in range(14):
            u=k/14;v=(k+1)/14
            def pt(t):return (-2.117+t*4.234,-1.67,1.39-.18*sin(t*pi))
            g.rod(pt(u),pt(v),.008,'Timber',4)
            if k%3==1:g.box((pt(u)[0]+.14,-1.67,pt(u)[2]-.392),(.54,.027,.819),rng.choice(['d6d0b1','b8aa8c','ebe9d8','c9c8bf']))
        g.frame()
        return
    # The pitched workshops run perpendicular to Provença. Zinc valleys, roof lights and gutters.
    x0,y0=outline[0];x1,y1=outline[2]
    W=x1-x0;D0=y1-y0
    g.frame((*at((x0+x1)/2,(y0+y1)/2),z),.016)
    for s in (-1,1):
        m0=rng.choice(surfaces[0][1:8]);m1=surfaces[3]
        m2=mat('Vitralls del cobert','727b76',.257,.211)
        r=.5*W+.094
        for k in (-1,1):
            yside=k*.5*D0
            g.panel([(0,yside,ridge),(s*r,yside,.0),(0,yside,0)],wall)
            g.rod((0,yside,ridge),(s*r,yside,0),.091,rim,7)
        g.beam((0.,0.,ridge),(s*r,0.,.0),D0+.26,.182,m0)
        g.rod((s*r,-D0*.5,.065),(s*r,D0*.5,.065),.072,m1,7)
        for k in range(round(D0/.29)):
            yi=k*.29-D0*.5+.125
            g.rod((0,yi,ridge+.087),(s*r,yi,.094),.048,rng.choice(surfaces[0][2:6]),6)
        if number%2==0:
            for j in range(4):
                b=j*.777
                g.beam((.233*s*r,b,ridge*.767+.149),(.651*s*r,b,ridge*.349+.135),.756,.021,m2)
                g.rod((.233*s*r,b+.388,ridge*.767+.173),(.651*s*r,b+.388,ridge*.349+.158),.031,m1,5)
    g.rod((0,-.5*D0-.155,ridge+.107),(0,.5*D0+.155,ridge+.107),.148,'Terracotta',8)
    g.frame()
def square(a,b,c,d):return [(a,b),(c,b),(c,d),(a,d)]
def corner(era):
    if era=='historic':return
    late=era=='late'
    c=Course('Provença • tallers fins als anys vuitanta',CAT,704 if late else 575)
    house(c,419,[(-65.04,84.879),(-53.536,73.484),(-46.169,73.484),(-46.169,90.87),(-65.04,90.87)],2,7.47,1,721)
    house(c,420,square(-65.02,90.89,-43.292,94.58),1,4.76,1,722)
    house(c,421,square(-45.944,73.381,-36.917,87.905),1,4.83,1,718)
    house(c,422,square(-46.012,88.07,-36.893,96.395),2,7.306,1,720)
    house(c,423,square(-36.849,73.372,-25.827,97.188),1,5.007,1,717,1.687)
    house(c,424,square(-25.804,73.362,-13.483,97.247),1,5.973,1,719,1.856)
    house(c,425,square(-13.395,73.351,-.734,97.301),2,7.654,1,717,1.927)
    c.build()
    note('Provença • illes de cases i coberts')
    # Cars in the 1975 aerial stand obliquely at the chamfer and parallel to the curb.
    rng=Random(3357)
    places=[(-43.98+5.537*i,68.173,-pi/2) for i in range(8) if i!=4]
    places +=[(-66.55+1.85*i,78.835-1.85*i,.743) for i in range(6)]
    for i,(x,y,a) in enumerate(places):
        x,y=at(x,y)
        f0=634+i%7*3
        f1=711+i%4*2
        car=rng.choice(['1970s-compact-hatchback','classic-mini-city-car','blue-vintage-panel-van'] if i%2==0 else ['classic-mini-city-car','1950s-classic-sedan'])
        if car.startswith('1970'):f0=666+i%4*3
        put(car,CAT,(x,y,level(x,y)+.092),a+rng.uniform(-.027,.027),start=f0 if not late else 1,end=f1,length=rng.uniform(3.29,4.32) if i%3 else 3.647)


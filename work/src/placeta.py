"""Carrer de Provença and the edge of Mallorca before paving and through 1910.
A few barrows waiting at the corners and small groups out at the water pump.
Individual activities, locations of the verge and ruts are illustrative."""
from assembly import *
from eixos import point_xy,offset
from barris import station,unroll
from groves import garden_mat,grow
from milieu import handbarrow,pot
from envellit import oak
CAT='01 • Barcelona/17   Al carrer del Poblet'
def riera():
    from marges import brush
    rng=Random(180784)
    earth=[pbr('Rodada '+str(j),tone,'gravel_ground_01',2.353+.9*j,.427,.023,.881,.637,.0028)
        for j,tone in enumerate(['544538','705f50','756654','8d7762','7a674e','9a8976','705e4d'])]
    stone=mat('Paret dels horts','a18c73',.88)
    def pt(k,s,d,h=0.):return station(*point_xy(k,s,offset(k)+d),h)
    def rut(g,k,s0,s1,u,phase,w,h,m):
        end=round(abs(s1-s0)/.77)
        old=None
        for j in range(end+1):
            s=blend(s0,s1,j/end)
            dv=sin(phase+s*.123)*.558+.088*sin(phase*1.93+.423*s)
            ww=w*min(1.,j*.39,(end-j)*.59)*rng.uniform(.72,1.34)
            a,b=[pt(k,s,u+dv+t*ww,h+.0039*cos(s*1.187)) for t in (-1,1)]
            if old and rng.random()>.038:g.panel([old[0],a,b,old[1]],m)
            old=(a,b)
    for k in (2,3,0,1):
        g=Geo()
        for direction in [-1,1]:
            drift=rng.uniform(0.,T)
            lane=direction*rng.uniform(1.347,2.735)
            for j in [-1,1]:
                rut(g,k,-175.,169.,lane+j*.68,drift,.193,.097 if k>=2 else .083,earth[3])
                rut(g,k,-173.,171.,lane+j*.69,drift,.069,.102 if k>=2 else .089,earth[2])
                rut(g,k,-167.,168.,lane+j*.716,drift+.311,.055,.099 if k>=2 else .086,earth[1])
        for side in (-1,1):
            for i in [-1,0,1]:
                u0=i*132.-51.5;u1=u0+105.
                for j in range(3):
                    phase=rng.uniform(.0,T)
                    rut(g,k,u0,u1,side*(5.13-.184*j),phase,rng.uniform(.128,.393),.092+.006*j,earth[4+j%2])
                for j in range(103 if not i else 46):
                    s=rng.uniform(u0,u1)
                    dx=side*rng.uniform(4.627,5.018)
                    p=V(pt(k,s,dx,.101))
                    if j%3==0:
                        g.sphere(p,(.158,.205,.046),rng.choice(earth),5,3,.417)
                    if j%5==0:
                        m=garden_mat(rng.randrange(7))
                        for z in range(13):
                            r=rng.random()*T;w=rng.uniform(.081,.147)
                            q=p+V((rng.uniform(-.216,.237),rng.uniform(-.322,.297),-.045))
                            g.panel([q,q+V((.067,.012,0)),q+V((w*cos(r),w*sin(r),rng.uniform(.156,.364)))],m)
        g.make('Aiguavessos i marques dels carros',CAT,308,414+2*k)
    # At the intersection the pale aprons in front of the low wall taper towards
    # the unpaved lots. Project each boundary stone against the measured street grade.
    for k in [2,3]:
        g=Geo()
        side=-1 if k==2 else 1
        for i,(s0,s1) in enumerate([(-106.,-87.),(-48.,-28.),(-23.,8.),(18.,39.),(48.,57.),(94.,118.)]):
            n=round((s1-s0)/.771)
            h=rng.uniform(.38,.97)
            for j in range(n):
                s=blend(s0,s1,j/n)
                ss=blend(s0,s1,(j+1)/n)
                if k==2 and -22.813<s<-15.142:continue
                d=side*(9.742+.123*sin(s*.451))
                for q in range(2):
                    a=pt(k,s,d,h*(-.11+.523*q)+.145)
                    b=pt(k,ss,d,h*(-.11+.523*q)+.163)
                    g.beam(a,b,.368,.554*h,stone if j%5 else '90745a')
                g.beam(pt(k,s,d,h*.729+.164),pt(k,ss,d,h*.729+.145),.443,.107,'a38e79' if j%4 else '9d765e')
                if j%4==1:
                    x,y,z=pt(k,s,d+side*.441)
                    m=garden_mat(rng.randint(0,7))
                    brush(g,x,y,z-.144,h*1.122+.53,k*957+j*73+i*421)
                if j%19==6:
                    x,y,z=pt(k,s,d+side*.441)
                    grow(CAT,x,y,z-.171,rng.uniform(3.706,7.553),rng.choice([0,1,3,4]),319,420,False,rng.random()*T)
        g.make('Marge de pedra seca i tamarius',CAT,264,421)
    # Four horse-drawn carriers and walkers cross in two directions.
    for j,(k,s,t,a,b,d) in enumerate([
            (3,101.,-28.,328,418,2.704),(3,-68.,58.,341,418,-1.689),
            (2,-36.,101.,309,404,-2.145),(2,84.,-41.,369,449,2.88),
            (0,82.,-98.,330,431,-1.911),(1,-123.,42.,331,426,1.937)]):
        traj=[]
        for f in range(a,b+1):
            u=(f-a)/(b-a)
            road=blend(s,t,.577*u+.423*ease(u))
            p=pt(k,road,d+.314*sin(.079*road),.114)
            traj.append((f,p))
        actor=transit(CAT,traj[0][1],traj[-1][1],a,b,'horse-cart',2.026+j*.046,'trot',8)
        if isinstance(actor,bpy.types.Object):anim(actor,'location',traj)
    clothes=[VEST,'man-in-trench-coat','man-in-gray-suit','tailor-character','man-in-black-suit']
    for i in range(22):
        k=3 if i<10 else 2 if i<18 else 1
        d=(-1 if i%2 else 1)*rng.uniform(6.37,8.877)
        s=rng.uniform(-52.,48.) if k!=1 else rng.choice([-1.,1.])*rng.uniform(22.,52.)
        direction=1 if i%4<2 else -1
        a=rng.randrange(315,382)
        b=a+rng.randint(53,101)
        for j in range(1+i%3):
            u=s+direction*j*.337
            v=d-.71*j
            p=pt(k,u,v,.186);q=pt(k,u+direction*(b-a)*.384,v+.387,.186)
            transit(CAT,p,q,a,b,rng.choice(clothes),rng.uniform(1.576,1.851),'walk',phase=3*j,cap=rng.choice(['695239','4d3e32','403832',None]))
    # Small stalls and hand barrows inside the western gates.
    for k,s,d in [(3,27.,-8.832),(3,31.58,-8.976),(2,36.,8.628),(2,16.64,8.46),(1,31.,-8.934)]:
        x,y,z=pt(k,s,d,.187)
        g=Geo()
        handbarrow(g,x,y,z,.46+rng.random()*T)
        for j in range(4):
            xx=x+rng.uniform(.667,1.176);yy=y+rng.uniform(.54,1.713)
            if j%2:pot(g,xx,yy,z,.211+j*.021)
            else:g.box((xx,yy,z+.17),(.473,.52,.338),oak(0),.8*j)
        g.make('Traginers • al peu del mur',CAT,318,426)
        player(CAT,(x+.432,y-.718,z),.723,'tend',VEST,1.694,325,400,15,cap='463c2f')


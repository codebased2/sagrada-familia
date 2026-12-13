"""A stone and assembly yard, 1978–1999. Surveys of the reverse of the façades
SF0F6B1D4FC, SFEFCA82171 (1985), SF2A4F08525 (1987), SF186A1F275 (1989),
SF91B48BAF9 and SF9C5E3AC31 (1997–99). The canopy is a six-sided low pitched roof
over four substantial visible uprights and an open braced gable. The platform
follows the crypt. Yard operations and stock movement are reconstructed."""
from assembly import *
from encofrats import tubes,board
from milieu import dusty,pot
from furrows import spoil
from random import Random

def shelter(cat,start=698):
    steel=mat('Cobert • oxidació','644239',.551,.347)
    sheet=pbr('Cobert • fibrociment','75685c','grey_plaster_02',2.32,.432,.011,.683,.731,.002)
    metal=mat('Cobert • ribet','aba399',.614,.277)
    brick=pbr('Cobert • pilastres','a06b54','brick_wall_001',2.73,.651,.019,.71,.52,.002)
    # Maintain the old roof until work on the great apse columns is under way.
    g=Geo((.0,24.117,.974))
    for j in range(4):
        side=1 if j%2 else -1
        yy=-4.907 if j<2 else 4.907
        xx=side*4.477
        g.box((xx,yy,.238),(.891,1.022,.457),'Mortar')
        for k in range(12):
            z=.417+k*.703
            g.box((xx,yy,z+.35),(.713,.893,.707),brick)
            if not k%3:
                g.box((xx,yy,z+.068),(.736,.917,.134),EARLY)
        g.box((xx,yy,8.936),(.861,.961,.227),'Mortar')
        g.beam((xx,yy,7.814),(xx*.711,yy,9.057),.151,.16,steel)
        if j%2==0:
            g.beam((-4.697,yy,9.071),(4.697,yy,9.071),.174,.217,steel)
            for k in range(19):
                x=(k-9)*.492
                g.beam((x,yy,9.134),(x+.242,yy,10.669-.318*abs(x+.242)),.052,.066,steel)
                g.beam((x+.461,yy,9.134),(x+.242,yy,10.669-.318*abs(x+.242)),.052,.066,steel)
        else:
            for s in [-1,1]:
                g.beam((s*4.477,-5.422,9.131),(s*4.477,5.422,9.131),.147,.243,steel)
    for s in [-1,1]:
        for i in range(42):
            x=(i+.5)*.127*s
            z=10.723-.322*abs(x)
            bottom=-5.437+max(0.,abs(x)-4.691)*.811
            g.box((x,0,z),(.131,2*abs(bottom),.095),sheet if i%4 else metal)
            g.box((x,0,z+.048),(.052,2*abs(bottom),.039),sheet)
        for k in range(6):
            x=k*.943*s
            z=10.574-.324*abs(x)
            g.beam((x,-5.273,z),(x,5.273,z),.107,.183,steel)
        for k in [-1.,1.]:
            g.beam((0,k*5.437,10.716),(s*5.376,k*5.437,9.014),.114,.188,metal)
    g.box((0,0,.922),(5.374,1.113,1.831),brick)
    g.box((0,0,1.867),(5.561,1.333,.174),BONE)
    g.box((0,0,4.787),(.236,.25,6.518),board(0))
    g.box((0,0,6.659),(3.778,.252,.242),board(0))
    g.make('Antic cobert del presbiteri',cat,start,797)

def main(cat):
    from altures import stock
    from formigo import mixer
    orange,gold,zinc,light,red,green=tubes()
    rng=Random(28732)
    shelter(cat)
    # Cut stone between the old sacristy and the apse. Leave crane access.
    for j in range(23):
        g=Geo()
        x0=-12.713+(j%7)*4.071
        y0=7.812+(j//7)*2.089
        if abs(x0)<4.961 and j//7>1:continue
        for t in range(2):
            x=x0+1.732*t;y=y0+rng.uniform(-.227,.133)
            n=rng.randint(1,4)
            h=.951
            for i in range(n):
                m=rng.choice([LIT,HNY,PAS,CUT,BONE,'Granite • quartz'])
                dz=rng.uniform(.396,.713)
                w=rng.uniform(1.227,1.579)
                d=rng.uniform(.758,1.32)
                angle=rng.uniform(-.133,.106)
                g.roughblock(x,y,h+.5*dz,w,d,dz,.048,m,.021,angle)
                h+=dz+.009
            if j%3==1:
                g.cyl(x,y,h-.032,h+.359,.534,BONE,8,.637)
                g.cyl(x,y,h+.35,h+.464,.684,PAS,8,.671)
        g.make('Blocs del presbiteri',cat,693,756+(j*7)%22)
    for j,(x,y) in enumerate([(-21.27,2.36),(-21.43,-2.07),(-18.87,4.84),(19.113,2.55),(16.971,-4.199),(-21.381,-7.24),(19.871,-8.618)]):
        g=Geo()
        spoil(g,x,y,3.048,1.739,rng.uniform(.473,1.226),rng.uniform(-.18,.135),dusty('Quarry floor'),-.037)
        centers=[]
        for i in range(rng.randint(40,88)):
            a=rng.random()*T;t=rng.uniform(.14,1.582)
            dx=2.269*t*cos(a);dy=1.369*t*sin(a)
            sz=rng.uniform(.14,.842)*(1.-.26*t)
            xx=x+dx;yy=y+dy
            h=max([.01]+[hh for u,v,w,hh in centers if hypot(xx-u,yy-v)<.496*(sz+w)])
            if h>2.764:continue
            sc=rng.uniform(.71,1.137)
            # Discard half the high edge blocks to build a low, stable crest.
            if h>1.748 and t>1.087:continue
            g.roughblock(xx,yy,h+sz*.391,sz*1.316,sz*.936,sz*.846,.066,rng.choice([PAS,CUT,BONE,LIT,EARLY,HNY]),.033,a)
            centers.append((xx,yy,sz,h+sz*.765))
        g.make('Desbast • sobrants',cat,703+j%4,756+2*j)
    # Temporary fence and step protection at the base of the raised crypt.
    for i in range(8):
        g=Geo();x=(i-3.5)*4.281;y=5.507
        if abs(x)<2.67:continue
        for t in [-1.,1.]:
            g.cyl(x+t*2.081,y,-.03,1.793,.046,'Steel',7)
            g.rod((x+t*2.081,y,1.317),(x+t*2.081,y+.796,.106),.049,'Steel',6)
        for j in range(6):
            g.box((x+(j-2.5)*.707,y,1.342),(.698,.117,.694),red if j in (0,5) or i%2 else light)
        g.box((x,y,1.707),(4.267,.118,.082),zinc)
        g.make('Tanca davant de l’absis',cat,700,767+i)
    # Handling zone at the foot of the western crane. Barrows and modular supports.
    for k in range(13):
        start=698+rng.randrange(9)
        x=-24.661-3.457*(k%2);y=-13.281+k//2*4.273
        g=Geo()
        for m in range(3):
            stock(g,x+m*.117,y+m*1.394,.043,rng.uniform(-.11,.11),rng.choice([1,2,3,4,4]),rng)
        g.make('Pedra al peu de la grua',cat,start,742+2*k)
    for k in range(18):
        x=(-1 if k<9 else 1)*(10.41+(k%3)*3.664);y=-11.891+(k%9//3)*4.536
        if x>0 and y<-10 and 12<x<17:continue
        g=Geo()
        for j in range(2):
            stock(g,x+rng.uniform(-.19,.24),y+j*1.691,.032,.039*sin(k+j),rng.choice([1,1,3,4]),rng)
        g.make('Estaques del creuer',cat,710+rng.randrange(23),755+k%9)
    for k in range(9):
        x=-30.911-k%2*3.181;y=-26.681-5.446*(k//2)
        g=Geo()
        for j in range(10):
            a=j%3;xx=x+.724*(a-1);yy=y+.186*((j%4)-1)
            z=.146+.299*(j//3)
            g.box((xx,yy,z),(.653,3.639,.277),rng.choice([HNY,LIT,BONE,CUT]),.043*cos(k*j))
        g.make('Cantoneres per muntar',cat,720,743+k*2)
    # Truck thread along the central access, moving in while the pillars go up.
    # It clears the lens before the camera passes between the supporting bays.
    travel(cat,'orange-dump-truck',(-4.827,-39.21,.038),(-3.714,-6.527,.031),719,742,7.188,.53)
    travel(cat,'beige-vintage-pickup-truck',(-2.116,-11.111,.031),(-2.19,-47.839,.036),733,748,5.311,-.351)
    put('flatbed-truck',cat,(6.706,-1.011,.036),.22,start=721,end=760,length=7.442)
    g=Geo()
    spoil(g,-11.151,-17.4,1.821,1.168,1.18,.227,dusty('Site soil'),.012)
    g.make('Sorra del creuer',cat,726,754)
    mixer(cat,-9.967,-14.786,.17,728,752,2)
    for i in range(14):
        x=(-1 if i%2==0 else 1)*rng.uniform(1.457,3.427)
        y=rng.uniform(-14.526,4.371)
        a=rng.randrange(715,745);b=a+17
        transit(cat,(x,y,.034),(x+.822,y+4.51,.034),a,b,WORK,rng.uniform(1.651,1.783),period=9)
    # Salvaged roof panels and stacked red formwork on the terrace, ca. 1997.
    for i in range(11):
        g=Geo()
        x=-9.537+(i%3)*3.064;y=11.377+(i//3)*2.334
        for j in range(4):
            z=1.046+.306*j
            g.box((x,y,z),(2.891,1.769,.106),red if (j+i)%5 else zinc)
            for p in range(7):
                g.box((x-1.35+.444*p,y,z+.144),(.119,1.77,.206),red)
            for s in [-1.,1.]:
                g.box((x,y+.841*s,z+.156),(2.873,.122,.263),red)
        g.make('Bastidors al presbiteri',cat,765+2*i,798+i)


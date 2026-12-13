"""Fill, stair landings and wet rubble. Natural compacted profiles between the crypt and the edge of the trench."""
from milieu import *
from furrows import spoil
from furrows import rough_field
from groves import grow
def lift(g,box,k,floor,mat,peak=.026):
    x0,x1,y0,y1=box
    rng=np.random.default_rng(1032+k)
    nx=round((x1-x0)*4)+1;ny=round((y1-y0)*4)+1
    u,v=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny))
    x=x0+u*(x1-x0)
    y=y0+v*(y1-y0)
    bed=rough_field(x+3.18*k,y+1.11*k)
    z=floor+peak*(1+1.71*bed+rng.normal(0,.19,bed.shape))
    if y1>12:
        for xj in [-9.82,9.81]:
            z-=.076*np.exp(-((x-xj)/1.614)**2)
    v0=g.verts(np.stack((x,y,z),-1).reshape(-1,3).tolist())
    for j in range(ny-1):
        start=v0+j*nx
        for i in range(nx-1):
            a=start+i
            g.fc((a,a+1,a+nx+1,a+nx),mat,True)
def closecut(cat):
    # All compaction is integral to the backfill mesh.
    rng=Random(841)
    for i in range(17):
        g=Geo()
        s=-1 if i%2 else 1
        x=rng.uniform(9.4,22.46)*s
        y=rng.uniform(2.84,10.76)
        if abs(x)<11.2:x+=3*s
        spoil(g,x,y,rng.uniform(1.393,4.04),rng.uniform(1.,2.91),rng.uniform(.381,1.165),rng.uniform(-1.24,1.3),dusty('Loam'),.052)
        chips(g,x,y,.194,5.51,3.6,64,.193)
        arrive=170+i%9
        ob=g.make('Scattered fill and grit',cat,arrive,189+round(i*.717))
        anim(ob,'location',[(arrive,(0,0,-1.19)),(arrive+2,(.046,-.044,-.087)),(arrive+3,(.058,-.097,.023))])
    # Coarse top treads of the two stair turrets arrive as the vault is closed.
    for j in (-1,1):
        at=(j*17.361,18.634,0)
        c=Course('Stair towers • drums above grade',cat,finish=(209 if j>0 else 212))
        for k in range(13):
            z=.371*k-.101
            for i in range(15):
                a=i*T/15+.195*(k%2)
                if 2<i<5 and k<8:continue
                st=159.8+j*3.1+k*1.48+.213*i
                g=c(st,at,drop=.049)
                g.sector(0,0,a,a+T/15-.0068,2.771,3.662+rng.uniform(-.043,.046),z,z+.356,rng.choice(DRESSED),4)
                if k in (2,6,11):
                    g.sector(0,0,a,a+T/15-.004,3.586,3.744,z+.301,z+.384,EARLY,4)
        for i in range(33):
            a=i*pi*.057;z=.146*i
            g=c(160.2+j*3.1+i*.584,at,drop=.061)
            g.sector(0,0,a,a+.183,.31,2.83,z-.025,z+.139,CUT,3)
            g.cyl(0,0,z-.067,z+.157,.386,EARLY,12)
            if i%3==2:
                g.rod((.784*cos(a),.784*sin(a),z),(.784*cos(a),.784*sin(a),z+.903),.032,'Wrought',6)
        c.build()
        from reblert import castells
        castells(cat,at,j)
        g=Geo(at)
        for i in range(2):
            a=(1.35+.277*i)*pi if j<0 else (1.78+.277*i)*pi
            player(cat,g.local(polar(0,0,3.129,4.58,a)),a-pi/2,'tend' if i==0 else 'stoop',[VEST,SAPPER][i],1.651+i*.124,167+i+j*2,186,13+i*7)
    # Uneven high-light well guard, ladders and supply piles.
    for k in range(16):
        g=Geo()
        a=k*pi/16+.048
        p=aps_xy(23.643,a,.014)
        q=aps_xy(23.794,a+.162,.015)
        L=aim(g,p,q)
        if k in [2,7,12]:
            for i in range(8):
                g.box((.11*i-1.317,.166+.265*(i%3),.047+i//3*.102),(3.774,.272,.095),'Formwork',.143*sin(i))
            xx,yy,zz=g.local((-.41,-.693,.087));handbarrow(g,xx,yy,zz,a-.725)
        else:
            for j in [-1,1]:
                g.rod((L*.494*j,0,-.981),(L*.49*j,.059,1.139),.06,'Timber',7)
                g.rod((L*.495*j,-.93,-.272),(L*.489*j,.053,.856),.047,'Timber',6)
            for z in [.514,1.045]:g.rod((-L*.51,.015,z),(L*.502,.047,z+.077),.055,'Timber',7)
        g.make('Open light well • parapet',cat,90+(k*7)%15,189+(k%3))
def allotments(cat):
    rng=Random(1377)
    # Occasional trees between the ancient enclosure, the workshops and the far fields.
    for j,(x,y) in enumerate([(-34.72,43.7),(-35.53,41.157),(-31.75,46.734),(22.54,49.967),(27.31,50.934),(40.13,50.811),(52.1,48.63),(-43.76,48.27),(-52.94,37.72)]):
        grow(cat,x,y,-.072,rng.uniform(3.041,5.253) if x>0 else rng.uniform(4.017,8.214),[2,3,4][j%3],1,313+j,False,j*.83)
        for k in range(4):
            scan('shrub_0'+str(1+k%3),cat,(x+rng.uniform(-2.731,2.498),y+rng.uniform(-1.4,1.3),-.035),rng.random()*T,h=rng.uniform(.98,2.361),f1=71,f2=318)
    # Silhouette of a painterly irregular olive garden overlaps one side, leaving views of the tracery.
    for j in range(146):
        x,y=rng.uniform(-188,171),rng.uniform(-313,-87)
        if -90<y<-65:continue
        z=level(x,y)
        grow(cat,x,y,z-.162,rng.uniform(4.61,11.86),[1,2,4,3][j%4],1,303+j%35,True,j*.358)
    # Gothic nave was preceded by the open working field.
    for n in range(19):
        x,y=rng.uniform(-57,54),rng.uniform(-41,-24)
        for j in range(3):
            xx=x+rng.gauss(0,2.74);yy=y+rng.gauss(0,1.08)
            grow(cat,xx,yy,-.096,rng.uniform(3.543,9.04),rng.choice([0,2,3,4]),1,287+j,False,xx)
    g=Geo()
    for j in range(22):
        x=rng.uniform(-48,43);y=rng.uniform(-11,7)
        if abs(x)<12.31:continue
        g.frame((x,y,.004),rng.uniform(-.46,.46))
        for w in range(8):
            g.roughblock(.081*w,-.84+.29*(w%6),.076+.095*(w//6),rng.uniform(2.541,5.281),.266,.094,.009,'Formwork',.004,rng.gauss(0,.066))
    g.make('Stored timber and hedge shadows',cat,116,293)


def foundations(cat):
    # Work on the east front starts during the last stages of the apse, in 1891.
    for j in range(4):
        x,y=33.48,[-14.94,-7.49,7.5,14.93][j]
        t=214+(j%2)*7+j*3
        c=Course('First foundations • east',cat)
        for k in range(3):
            g=c(t+14+k*7,(x,y,.015))
            for a in circle(18,.166*k):
                g.sector(0,0,a,a+.347,1.971,3.899,.381*k,.381*k+.377,R.choice(DRESSED),3)
        c.build()
        g=Geo()
        for r in [3.95,4.287]:
            for k in range(12):
                a=k*T/12
                g.rod(polar(x,y,.028,r,a),polar(x,y,.019,r,a+T/12),.181,'Loam',7)
        g.make('Setting out • foundations',cat,t-3,270)
        scaffold(cat,(x+3.611,y,.012),pi*.5,6.09,2.873,t,t+11,276,2.27,False,True)
    derrick(cat,34.262,2.616,.037,12.289,9.963,224,277,-.412,1.182,False,27,2.544,8.981,'Work on the Nativity')
    # Rutted lane at the northern gate. Cart and pedestrians pass beyond the masons.
    transit(cat,(-48.137,56.571,.016),(52.271,56.037,.023),177,285,'donkey-cart',1.842,'trot',11)
    for j,name in enumerate([VEST,'man-in-black-suit','man-in-gray-suit',SAPPER]):
        t=203+int(j*9.178)
        transit(cat,(22.77+j*3,54.792+.611*j,.032),(-29.67,55.226+.674*j,.055),t,t+94,name,1.667+j*.028,'walk',10+j)
    rng=Random(7712)
    for j in range(21):
        x0=-54+j*5.091
        g=Geo()
        for y0 in [54.187,60.11]:
            g.rod((x0-.311,y0,.068),(x0+5.26,y0+.06,.058),.089,'Loam',5)
            chips(g,x0+2.5,y0,.049,5.07,.725,48,.087,'Loam')
        for k in [0,1]:
            y0=55.749+k*1.61
            for i in range(13):
                xx=x0-.11+i*.405
                g.rod((xx,y0+.087*cos(xx*.29),.032),(xx+.466,y0+.087*cos((xx+.466)*.29),.026),rng.uniform(.032,.052),'Loam',5)
        g.make('The lane across Provença',cat,103,288)


def closing_soil(cat):
    from reblert import terra
    terra(cat)
    # The masonry lifts are stocked next to the masons, then moved back.
    rng=Random(693)
    for j in range(8):
        x=(-1 if j%2 else 1)*(2.947+4.778*(j//2))
        y=rng.uniform(.198,1.263)
        g=Geo()
        a=146+j%5;b=169+j%3
        spoil(g,x,y,rng.uniform(2.611,4.753),rng.uniform(2.06,3.672),rng.uniform(.492,1.657),rng.uniform(-.132,.621),dusty('Loam'),.031)
        chips(g,x,y,.046,4.387,3.491,96,.151,'Loam')
        g.make('Spill before the second lift',cat,a,b)
        if j in (0,3,6):
            player(cat,(x-1.641,y+.854,.031),1.649,'stoop',[GREEN,SAPPER,VEST][j//3],1.746,a,b,13+j)
            g=Geo()
            handbarrow(g,x-2.141,y-.265,.03,-1.873)
            g.make('Earth barrows • tipping',cat,a,b)
    # A pair supplies the centre, moving across the finished ring as the last bays close.
    for j in range(2):
        g=Geo()
        for k in range(10):
            g.roughblock(-2.74+.607*k,34.65-j*2,.186,.597,.657,.233,.014,'Formwork',.011,.041*rng.random())
        g.make('Masonry walk over the haunch',cat,140+j*6,177+j*5)
        transit(cat,((-2.421+4.842*j),34.65-j*2,.31),((2.43-4.86*j),34.65-j*2,.31),141+j*6,161+j*8,VEST if j else GREEN,1.763,'walk',period=11)


"""The three deep porticos. Fit to the survey, then split by date and working level.
The measured points receive new indirect and direct light and share real supporting piers.
Pre-war voids are physically open as in E. Granell's archive glass plates."""
from portal import *
from registre import Survey
from rosassa import sgraffito
from orient import gate,backways,mortar,periods
from rosari import work_access
from roser import portals
def registered(c,frame,base,ang):
    rng=Random(4322)
    r=Survey('natal')
    r.fitted=dict(np.load(BASE/'surf/portals/fitted.npz'))
    x,y,z=r.centre().T
    w=np.abs(y)
    # Remove extraneous elements outside the portal line (modern kiosks, signs, terrace, tails of the adjoining wings).
    keep=(w<18.718)&(z>1.564)&(x>34.22)&(x<42.827)&(r.range().max(1)<np.where(z<5.4,1.71,1.42))
    keep&=~((w>16.2)&(z<6.1)&(x>40.34))&~((x>37.49)&(z<1.673))
    keep&=~((x>39.78)&(z<3.049)&(w>8.79)&(w<12.93))
    keep&=~((z<4.56)&(x>37.85)&(x<39.433)&(np.abs(y+5.337)<.966))
    keep&=~((w>14.68)&(z>14.)&(x>40))
    # Upper sky-filled openings are bounded by sculpted rising side bands and an ogee head.
    portal=np.minimum(np.abs(w-11.37)*1.408,w)
    open_top=((w<2.43)&(z>22.616)&(z<31.61-1.923*w))|((np.abs(w-11.37)<1.646)&(z>15.516)&(z<20.99-1.662*np.abs(w-11.37)))
    keep&=~(open_top&(x<37.821))
    # Museum's photographed 2017 surface makes no claim to date the material exactly.
    # Use construction milestones, interpolation within each slice and the pre-war voids.
    centre=(w<3.153)&(z<7.986)
    side=(np.abs(w-11.373)<1.644)&(z<5.914)
    keep&=~((centre&(z<6.972)&(x<36.066))|(side&(z<5.522)&(x<37.94)))
    keep&=~((z<4.883)&(w>13.125)&(w<15.52)&(x>40.911))
    keep&=~((w>15.264)&(z<5.461))&~((w>15.831)&(z<11.392)&(x>39.52))
    keep&=~((w>12.812)&(w<15.073)&(z<4.211)&(x>38.754))
    keep&=~((w>15.26)&(z>11.128)&(z<20.845)&(x>38.548))
    keep&=~((w>16.487)&(z>17.))
    keep&=~((w>13.3)&(z>35.201))
    keep&=~((w<7.19)&(z>32.52)&(x<36.48))
    keep&=~((z<4.544)&(w>.559)&(np.abs(w-7.458)>1.122))
    keep&=~((z<1.736)&(np.abs(w-7.458)>1.088))
    keep&=~((z>15.838)&(r.range().max(1)>.854))
    # Fibre ends from the open boundary of the photogrammetric capture must
    # return into a complete bearing, or be replaced by a solid stone section.
    # Keep the portal returns. Only trim the discarded sky facing flaps.
    on_rib=(np.abs(w-7.43)<1.162)|(np.abs(w-14.84)<1.274)
    keep&=~((w>5.286)&(z>np.where(on_rib,21.471,23.82)))
    keep&=~((w>5.072)&(w<6.721)&(z>22.54)&(x<39.33))
    keep&=~((w<5.953)&(z>35.366))
    keep&=~((w>4.04)&(w<6.001)&(z>26.307)&(x<38.825))
    keep&=~((w>3.344)&(w<5.101)&(z>30.14)&(x<38.593))
    t=np.floor(z/.54)*.54+.491
    f=np.interp(t,[0,5,9,13,17,25,27,30,33,36,39],[272,280,290,297,304,316,323,337,349,366,381])
    f+=.931*np.sin(y*1.28+.097*z)+.873*np.cos(y*.955+z*.108)+np.where(y>=0,.553,.472)+np.minimum(2.,np.maximum(0.,(x-38.536)*.844))
    f+=np.where(w<3.11,3.,.0)+np.where(y>5.,4.691*np.maximum(0,1.-abs(t-15.)/14.),.0)-np.where(y<-4.,3.413*np.maximum(0,1.-abs(t-20.)/19.),0.)
    f=periods(c,base,ang,f,x,y,z)
    # Holy family of J. Busquets (1958), shepherds & Magi of J. Ros i Bofarull, E. Sotoo's choir.
    buses=(w<1.834)&(z>7.022)&(z<9.599)&(x>35.216)
    adorers=(w>3.622)&(w<6.651)&(z>5.251)&(z<8.182)&(x>37.163)&(x>33.584+w*.94)
    singers=(w>1.604)&(w<6.712)&(z>8.241)&(z<12.084)&(x>34.696+w*.718)
    f=np.where(buses,598.,f)
    f=np.where(adorers,718.+(y>0)*5,f)
    f=np.where(singers,803.+(y>0)*4,f)
    f=np.where(centre&(z<6.577)&(x<36.131),983.,f)
    f=np.where(side&(z<5.53)&(x<37.8),994.,f)
    f=np.where((z>7.533)&(z<16.131)&(w<3.163)&(x<35.166),847.,f)
    f=np.where((w<3.916)&(z>35.99)&(x>38.313),373.,f)
    ff=np.rint(np.where(f<frame,1,f)).astype('i')
    # Stone at site in 1910 had not accumulated a century of coal and dust.
    mm=r.looks(sat=.467 if frame<526 else .814,gain=.886 if frame<526 else .758,weather=.378 if frame<526 else .48)
    from montjuic import tone
    tone(mm,frame)
    mortar(mm,frame)
    sgraffito(mm)
    from rosassa import voussoirs
    voussoirs(c,frame)
    for a in np.unique(ff[keep]):
        a=int(a);sel=keep&(ff==a)
        r.make(sel,'Gres tallat a mà • %03d'%a,c.cat,a,None,mm,a+1 if a>1 else None,.079)
    # Temporary seats for the later figures. Weathered mouldings are left in front of the rough stops.
    for j,s in enumerate([-1,1]):
        g=c(291+j,base,ang,struck=718+j*5)
        for k in range(6):
            g.roughblock(s*4.846,-3.716,5.363+k*.382,2.026,.539,.369,.039,REL if k%3 else DARK,.029,-.571*s)
        g=c(296+j,base,ang,struck=803+j*4)
        for k in range(3):
            u=2.673+1.063*k
            g.roughblock(s*u,-.604-.696*u,10.161,1.616,.735,4.138,.122,DARK,.089,-.566*s)
    g=c(297,base,ang,struck=598)
    for k in range(6):
        g.roughblock(.0,-.497,7.069+k*.462,3.254,.527,.45,.043,DARK,.016)
def backbone(c,frame,base,ang):
    rng=Random(88243)
    for i in range(10):
        g=c(568+i*.251,base,ang)
        g.box((0,-9.737+i*.424,.079+i*.154),(37.267-.241*i,6.148,.159),CUT)
    g=c(570.6,base,ang)
    g.box((0,-3.19,.728),(36.926,6.816,1.645),NAT)
    for side in [-1,1]:
        # Inclined and receding triangular walls, bedding keyed into the tower.
        for j,(lo,hi,x1,x2,H) in enumerate([(3.273,7.34,35.941,38.754,14.472),(7.34,9.812,38.736,37.346,14.612),(12.747,15.3,37.365,39.543,12.219),(15.3,18.686,39.339,38.371,11.336)]):
            for i in range(int(H/.37)+1):
                z=.369*i
                g=c(lift('N',0,z+.275)+1.314+.47*side+.218*j,base,ang)
                jitter=rng.uniform(-.084,.027)
                wall=[(lo*side,.811,z),(hi*side,.811,z),(hi*side,33.5-x2+jitter,z),(lo*side,33.5-x1+jitter,z)]
                g.prism(wall,(0,0,.362),rng.choice([DARK,NAT,REL,EARLY]))
        for i in range(20):
            z=i*.646+12.3
            g=c(lift('N',0,z+.599)+3.51,base,ang)
            for j in [0,1]:
                w=1.062-.014*i
                g.roughblock(side*(8.621+5.628*j),-3.881,z+.324,w*2,1.597,.64,.042,rng.choice([NAT,DARK,REL]),.043)
        # Large articulated pointed arches and hood moulds. Their springing is visible from below.
        for j,(x0,y0,w,z1,z2,steps) in enumerate([(11.31,-4.539,3.092,13.47,22.761,21),(0,-4.142,5.047,16.742,32.685,34)]):
            for k in range(steps):
                t=k/steps;t1=(k+1)/steps
                da=3.51*clamp((t1-.923)*11)
                def pt(t,d):
                    return (side*((x0 if j else 11.31)+(1-1.057*t**1.641)*w),y0+d-.421*sin(t*pi),blend(z1,z2,t))
                when=lift('N',0,pt(t1,0)[2])+4.8+side*.558
                g=c(when,base,ang)
                for l in range(3):
                    p=pt(t,l*.721);q=pt(t1,l*.721)
                    g.rod(p,q,.598-.046*l,rng.choice([NAT,REL,EARLY]),10,.601-.046*l)
    # The intermediate splayed arch returns are keyed into the tower drums. Behind
    # the tray of the central archivolt a nested ring is visible in profile.
    from caritat import seat
    seat(c,frame,base,ang)
    from entretaula import embrasure
    embrasure(c,frame,base,ang)
def shutters(c,frame,base,ang):
    # Retract the chapel doors behind the deep stone reveals.
    rng=Random(2781)
    backways(c,base,ang)
    for j,x in enumerate([-11.345,-1.622,1.622,11.349]):
        middle=j in (1,2);w=1.609 if middle else 1.437
        d=1.771 if middle else 3.838;h=5.073 if middle else 4.357
        for s in [-1,1]:
            g=c(278+j*1.33,base,ang)
            for k in range(6):
                g.roughblock(x+s*(w+.173),-d+.476,1.52+k*.618+.301,.391,1.749,.614,.013,rng.choice([DARK,REL,NAT]),.009)
        g=c(283+j,base,ang)
        for s in [-1,1]:
            g.cyl(x+s*(w+.11),-d-.269,1.391,h,.129,NAT,10)
            g.cyl(x+s*(w+.104),-d-.239,h-.117,h+.083,.193,REL,10)
        g.arch(x,-d-.224,h,w+.067,1.31,NAT,.193,.597,22,.323)
        gate(c,x,w,d,h,j,base,ang)
        g=c(572,base,ang)
        g.box((x,-d+.641,h*.626),(w*2+.131,.139,h*1.196),'Recess')
        g.lancet(x,-d+.162,1.379,w*2+.059,h+.143,'Recess',DARK,.162,.233)
        g=c(572,base,ang,struck=983+j*4)
        for i in range(16):
            xx=x+w*(i-7.5)/8
            if middle and ((j==1 and i>=12) or (j==2 and i<4)):continue
            z=h-.24+.14*cos((i-7.5)*pi/15)
            g.roughblock(xx,-d-.017,.5*(z+1.41),w*.125-.004,.152,z-1.409,.01,rng.choice(['Timber','47382d','413026','433731']),.009)
            if i in (2,5,13):
                for t in [1.944,2.91,4.131]:
                    g.box((xx,-d-.121,t),(.698,.03,.062),'Wrought')
                    g.sphere((xx,-d-.142,t),(.031,.02,.031),'Steel',5,4)
        for k in range(15):
            theta=pi*k/14
            g.rod((x,-d-.138,h-.073),(x+w*cos(theta),-d-.138,h+1.289*sin(theta)),.021,'Wrought',6)
        g.box((x,-d-.079,h-.082),(w*2,.318,.136),'Timber')
        g=c(983+j*4,base,ang)
        for s in (-1,1):
            g.box((x+w*s*.497,-d,1.45+(h-1.46)*.498),(w*.988,.227,h-1.441),'Bronze')
        patch(c,983+j*4,base,ang,'door',x,-d-.133,h-1.481,w*1.948,2.391,.193,48,.14,.11,.35)
def facana(c,base,ang,frame,simple):
    portals(c,base,ang)
    if frame<571:work_access(c,base,ang)
    c.build()
    backbone(c,frame,base,ang)
    shutters(c,frame,base,ang)
    from montjuic import grout,joints
    joints(c,base,ang)
    grout(c,base,ang)
    registered(c,frame,base,ang)
    from caritat import coronament
    coronament(c,base,ang)
    c.build()

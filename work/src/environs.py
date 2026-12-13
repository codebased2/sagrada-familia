"""Historic farmhouses west of the road and the outer fields of Sant Martí."""
from common import *
def scattered(cat,terrain,year):
    rng=random.Random(11901)
    from groves import grow
    tints=['a07761','ae8f72','c0a081','b29075','c7b897','96694f','997e64','aa835b','977858']
    fac=[]
    for i,t in enumerate(tints):fac.append(pbr('Mas • %d'%i,t,'clay_plaster' if i%2 else 'grey_plaster_02',4.73,.227,.018,.8,.475,.003))
    timber=['473b31','573c2b','374137','61543f','403830','4e4b42','645544']
    for i in range(193):
        x,y=rng.uniform(-741,820),rng.uniform(-728,821)
        if hypot(x,y)<149 or (x>50 and abs(y)<71):continue
        if 96<y<128 and -127<x<118:continue
        z=terrain(x,y)
        if z<-38:continue
        start=rng.choice([1,1,1,54,83,124,163,238]);end=rng.randint(282,489)
        w=rng.uniform(7.13,21.44);d=rng.uniform(7.46,15.89)
        nh=rng.choices([1,2,3],[4,5,1])[0]
        if hypot(x,y)<254:nh=min(2,nh)
        a=rng.choice([.007,-.031,.075,.016,-.169,.093,.32,.187,-.484])+rng.choice([0,0,pi/2])
        g=Geo((x,y,z),a)
        m=rng.choice(fac);h0=rng.uniform(3.016,3.72);h=nh*h0
        closed=rng.choice(timber)
        roof=rng.choice(['984d35','a55d42','7f4732','Terracotta','97462e','b77954','8c654c'])
        typ=rng.randrange(10)
        g.box((0,0,h*.5-1.481),(w,d,h+2.962),m)
        g.box((0,0,.073),(w+.172,d+.178,1.15),'75705d')
        g.box((0,0,h-.183),(w+.29,d+.318,.247),m)
        height=rng.uniform(.918,2.121)
        if typ<3:
            g.box((0,0,h),(w,d,.192),roof)
            for s in [-1,1]:
                g.box((0,.49*d*s,h+.232),(w,.249,.462),m)
                g.box((.49*w*s,0,h+.227),(.225,d,.472),m)
            if rng.random()<.792:
                g.box((.27*w,-.083*d,h+1.383),(w*.319,d*.476,2.742),m)
                g.box((.27*w,-.083*d,h+2.861),(w*.332,d*.489,.207),roof)
        else:
            for s in [-1,1]:
                g.beam((0.,0,h+height),(0,.528*d*s,h-.022),w+.664,.226,roof)
                g.panel([(s*w*.5,-d/2,h-.051),(s*w*.5,d/2,h-.051),(s*w*.5,0,h+height)],m)
                if hypot(x,y)<392:
                    g.rod((-.54*w,d*.521*s,h-.046),(.54*w,d*.521*s,h-.046),.101,'Timber',7)
            g.cyl(w*.341,d*.162,h-.484,h+height+.719,.224,'Terracotta',8)
            g.box((w*.341,d*.162,h+height+.743),(.654,.648,.165),roof)
        for sign in [-1,1]:
            n=max(2,round(w/rng.uniform(2.872,4.648)))
            bottom=rng.randrange(n)
            for j in range(nh):
                for k in range(n):
                    if rng.random()<.11 or sign==1 and typ==4:continue
                    xw=((k+.5)/n-.5)*w
                    door=j==0 and k==bottom
                    hs=rng.uniform(1.25,1.83) if not door else 2.684
                    width=rng.uniform(.686,1.075) if not door else rng.uniform(1.274,2.316)
                    center=j*h0+(1.682 if not door else hs*.5)
                    g.box((xw,d*.501*sign,center),(width,.122,hs),rng.choice(['3e362f','2e2823','463931','252528',closed]))
                    g.box((xw,d*.502*sign,center+hs*.5+.051),(width+.372,.26,.145),CUT if typ%2 else 'Timber')
                    if door or rng.random()<.371:continue
                    for u in [-1,1]:
                        g.box((xw+u*width*.711,d*.516*sign,center),(width*.451,.117,hs),closed,rng.uniform(-.331,.282))
                    if typ in [1,3,7] and j==1:
                        g.box((xw,(d*.511+.341)*sign,center-hs*.5),(width+.857,.848,.176),m)
                        g.box((xw,(d*.511+.761)*sign,center+.77-hs*.5),(width+.834,.053,.093),closed)
                        for q in range(6):g.box((xw+(q-2.5)*width*.324,(d*.511+.75)*sign,center+.361-hs*.5),(.052,.041,.773),closed)
            for j in range(nh):
                for k in range(rng.randint(0,3)):
                    g.box((sign*w*.5,d*.263*(k-1),1.776+h0*j),(.172,.916,1.696),closed)
        if typ%3!=0:
            g.box((w*.564,d*.16,h*.258),(w*.437,d*.68,h*.499),rng.choice(fac))
            g.beam((w*.473,d*.16,h*.612),(w*.816,d*.16,h*.477),d*.697,.219,roof)
        if i%3!=0:
            g.box((.026*w,-.938*d,.221),(w*1.722,.308,2.21),rng.choice(fac))
            g.box((-.812*w,-.216*d,.228),(.336,d*1.532,2.26),rng.choice(fac))
        g.make('Mas • %03d'%i,cat,start,end)
        if hypot(x,y)<341 or i%3==0:
            for j in range(rng.randint(2,8)):
                xx=x+w*.647+rng.uniform(-6.718,7.282);yy=y-d*.784+rng.uniform(-4.956,5.179)
                grow(cat,xx,yy,terrain(xx,yy)-.22,rng.uniform(3.517,11.432),rng.choice([1,2,4,4,3]),start,end,True,rng.random()*T,.784+rng.random()*.538,.713+rng.random()*.647)


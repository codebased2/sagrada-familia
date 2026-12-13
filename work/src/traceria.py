"""Passion reverse. Centre the arch, bed the legs, lay the vault stones in
opposed runs, build the rose as an annular corbel, then strike the falsework.
The releases are keyed to the 1954–77 edit. These functions also build static
later epochs using the exact same profiles."""
from portal import *
from math import acos
from envellit import oak
from random import Random

def tracery(c,base,angle,m,n,d,modern):
    rng=Random(953)
    made=[m,m,m,m,n,n,d]
    def at(t,amount=.052,end=None):
        return c(t,base,angle,end,amount)
    def arch(x,y,z,r,h,th,depth,apex,from_f,to_f,count=11,form=False,col=None):
        def point(s,t,b=0,v=0):
            a=t*acos(apex/(1.+apex))
            dx=((1.+apex)*cos(a)-apex)*(r+b)
            hh=(h+b)*sin(a)/sin(acos(apex/(1.+apex)))
            return (x+s*dx,y+v*depth*.5,z+hh)
        for s in (-1.,1.):
            if form:
                g=at(from_f-1.734,0,round(to_f+3.796))
                for l in range(2):
                    v=.63 if l else -.63
                    for k in range(13):
                        g=at(from_f-2.34+.311*l+1.76*k/12.,0,round(to_f+3.796))
                        g.beam(point(s,k/13,-.068,v),point(s,(k+1)/13,-.068,v),.124,.116,oak((k+l)%3))
                    for j in range(5):
                        g=at(from_f-2.871+.337*l+1.34*j/4.,0,round(to_f+3.89))
                        p=point(s,(j+.5)/5.,-.122,v)
                        q=point(s,.0,-r*.457,v)
                        g.beam((q[0],q[1],q[2]-.503),p,.117,.115,oak((j+l)%3))
                for k in range(6):
                    g.beam(point(s,k/6,-.071,-1.),point(s,k/6,-.071,1.),.174,.111,oak(0))
            for k in range(count):
                f=blend(from_f,to_f,(k+.21)/count)+.219*s
                g=at(f,.041)
                t0=(k+.009)/count;t1=(k+.991)/count
                g.add([point(s,t,b,v) for t in (t0,t1) for b,v in [(0,-1),(th,-1),(th,1),(0,1)]],faces_box,col or rng.choice(made))
    def annulus(x,y,z,r,w,a,b,depth=None,segments=32):
        # Bottom shoe, then left and right arcs seated on the shoe.
        if not depth:depth=1.596*w
        for j in range(segments):
            st=-pi*.5+T*j/segments
            t=1.-abs(2.*(j+.5)/segments-1.)
            g=at(blend(a,b,t),.033)
            q=T/segments
            g.add([(x+(r+u)*cos(theta),y+v,z+(r+u)*sin(theta))
                   for theta in (st+.002*q,st+.998*q) for u,v in [(-w,-depth),(w,-depth),(w,depth),(-w,depth)]],
                   faces_box,n if j%5 else m)
    for s in [-1,1]:
        x=2.625*s
        offset=.53*s+.361
        for j in range(2):
            u=x+(j-.5)*2.27
            adv=offset+.515*j
            # Each flight of shafts reaches the impost independently.
            for side in (-1.,1.,0.):
                ht=19.592 if not side else 19.915
                xc=u+side*1.074
                for l in range(7):
                    g=at(632.531+.746*l+adv+.229*side)
                    g.cyl(xc,5.963,blend(15.414,ht,l/7.),blend(15.414,ht,(l+1)/7.)-.007,.162 if side else .115,n,10)
                    if l in (0,6):
                        zz=blend(15.414,ht,(l+int(l>0))/7.)
                        g.cyl(xc,5.963,zz-.143,zz+.049,.241 if side else .152,m,12,.196)
            for side in (-1.,1.):
                arch(u+.476*side,6.102,19.52,.437,.97,.092,.72,.56,637.496+adv+.427*side,640.291+adv+.309*side,6)
            arch(u,5.825,19.9,1.022,2.173,.236,1.57,.73,638.246+adv,642.531+adv,9,True)
            annulus(u,6.129,20.742,.442,.09,640.123+adv,641.52+adv,.116,16)
            if modern:
                at(782+j*.91+s).lancet(u,5.383,15.32,2.051,5.763,'Glass',d,.052,.122)
        arch(x,5.678,21.52,2.298,3.978,.457,1.98,.448,641.311+offset,647.073+offset,14,True)
        annulus(x,5.825,23.162,1.727,.175,642.341+offset,646.436+offset,.277,24)
        for i,a in enumerate(circle(7)):
            g=at(643.073+offset+1.14*(1.+sin(a)))
            g.rod((x+.36*cos(a),5.868,23.162+.36*sin(a)),(x+1.68*cos(a),5.825,23.162+1.68*sin(a)),.071,m,8)
        annulus(x,5.825,23.162,.366,.081,645.211+offset,646.237+offset,.134,14)
        if modern:vdisc(at(790+s),x,5.98,23.162,1.672,'Glass',27,1.)
    # Flanks assembled in ashlar. The main arch closes above the rose.
    for i in range(22):
        for s in [-1,1]:
            for k in range(4):
                g=at(lift('P',1,15.87+i*.91)+.431*s+.177*k,.073)
                g.roughblock(s*(6.273+1.068*k),4.497,15.7+i*.918,1.067,2.856,.917,.006,rng.choice(made),.003)
    for j in range(6):
        arch(0,5.555+j*.338,24.36,5.29+.203*j,9.317+.484*j,.353,.674,.341,644.113+j*.781,652.628+j*.803,16,j==0,col=n)
    annulus(0,5.8,28.84,3.389,.229,646.403,653.244,.485,40)
    annulus(0,5.668,28.84,3.93,.328,645.081,653.771,.576,40)
    for j in range(16):
        a=j*T/16;u,v=cos(a),sin(a)
        f=648.551+v*2.987
        annulus(u*2.529,5.926,28.84+v*2.529,.411,.103,f,f+1.027,.202,12)
        g=at(650.917+v*2.473,.042)
        g.rod((u*.742,5.896,28.84+v*.742),(u*3.357,5.848,28.84+v*3.357),.092,m,8)
    annulus(0,5.777,28.84,.74,.094,650.211,651.974,.218,16)
    if modern:vdisc(at(797),0,6.151,28.84,3.369,'Glass',42,1.)
    # The temporary transverse span is a joisted truss in three lifts.
    for s in (-1.,1.):
        for j in range(2):
            y=-1.242+5.361*j
            g=at(643.82+.291*j+.442*s,0,663+j)
            g.beam((s*6.128,y,18.961),(s*4.92,y,26.387),.285,.291,oak(j))
            g.beam((s*4.92,y,26.387),(s*4.922,y,32.944),.253,.221,oak(j))
            g.beam((s*4.914,y,26.391),(s*4.014,y,32.91),.158,.16,oak(1))
            g.beam((s*6.51,y,19.37),(s*4.836,y,23.63),.186,.16,oak(2))
            if j==0:
                for z in (22.561,26.348,32.831):
                    xx=s*(5.514 if z<24. else 4.922)
                    g.beam((xx,y,z),(xx,y+5.536,z),.178,.161,oak(0))
                    g.beam((xx,y,z),(s*4.92,y+5.36,z+2.12 if z<30. else z-3.984),.144,.128,oak(1))
            g=at(646.51+.413*j+.4*s,0,662+j)
            g.beam((s*4.915,y,26.387),(0,y,33.916),.243,.248,'Timber')
            g.beam((s*4.915,y,26.387),(s*1.981,y,32.976),.161,.175,oak(2))
            for zz in (27.31,29.76,31.111,32.891):
                xx=4.915*(33.916-zz)/(33.916-26.387)
                g.beam((s*4.915,y,zz),(s*xx,y,zz),.156,.121,oak(j))
            for k in range(6):
                x=s*1.026*(5.5-k)
                z=31.981+.31*k
                g=at(648.561+.664*k+.344*j,0,661+j)
                g.beam((x-.544*s,y,33.791),(x+.544*s,y,33.791),.247,.181,'Formwork')
                g.beam((x-.544*s,y,32.927),(x+.544*s,y,32.927),.163,.148,'Formwork')
                g.beam((x-.512*s,y,32.926 if k%2 else 33.79),(x+.512*s,y,33.79 if k%2 else 32.926),.131,.129,'Timber')
                if not j:
                    g=at(650.413+.66*k,0,660)
                    for l in range(4):
                        xx=x+(.251*l-.361)*s
                        g.box((xx,1.473,33.926),(.241,7.481,.117),oak(l%3))
    for i in range(6):
        width=11.878-i*.265
        for j in range(3):
            for k in range(11):
                u=(k-5.)/11.;q=1.-abs(2.*u)
                g=at(652.681+.93*i+.607*j+q*2.781,.076)
                g.roughblock(width*u,1.723+(j-1)*2.277,34.137+i*.466,width/11.-.009,2.268,.463,.009,rng.choice(made),.006)


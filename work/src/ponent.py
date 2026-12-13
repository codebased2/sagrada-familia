"""Passion. Section registered in geo/ponent.py. The reverse screen, angled
narthex, return beams, later colonnade and climactic west cross are separate work."""
from portal import *
from envellit import lime_rind
from random import Random
def stone():
    for j,(ma,color,h) in enumerate([(PAS,'b89e83',.78),(HNY,'b29d84',.77),(BONE,'d1c3aa',1.),(LIT,'b9ab98',.73)]):
        m=lime_rind(ma,color,.739,.68+h*.28+j*.16)
def zlow(x):return 26.414-.5817*sqrt(x*x+.664)
def dlow(x):return 13.046-.097*abs(x)-.00546*x*x
def zup(x):return 38.596-.786*sqrt(x*x+.339)
def dup(x):return 12.185-.101*abs(x)-.0032*x*x
# Horizontal station u, depth measured out of the local nave face, half-width,
# top station, depth and shoulder height. 2022 lidar, symmetry averaged on both sides.
RANGES=[(9.448,15.331,1.123,5.097,12.615,22.786),
        (16.661,13.418,1.002,12.408,10.835,18.735),
        (22.209,10.941,1.089,17.733,8.871,15.552)]
def loc(s,n,t):
    u,d,w,x,r,h=RANGES[n]
    return V((s*blend(u,x,t),-blend(d,r,t)-.118*sin(pi*t),blend(.128,h,t)))
def section(s,n,t,scale=1.):
    p=loc(s,n,t);u,d,w,x,r,h=RANGES[n]
    q=loc(s,n,t+.0001)-p
    v=q.normalized()
    u0=V((1.,0.,0.));a0=(u0-v.dot(u0)*v).normalized()
    a1=v.cross(a0)
    angle=s*(.476+.581*t+.143*n)
    a=a0*cos(angle)+a1*sin(angle)
    b=a1*cos(angle)-a0*sin(angle)
    # Quadrilateral spalls create four strong ridges on each sloping shaft.
    m=prop(t,[(0.,1.229),(.074,1.144),(.314,.839),(.74,.718),(.91,.762),(1.,1.011)])*w*scale
    return [tuple(p+a*(m*(.893+.101*cos(4*arg)+.021*cos(8*arg))*cos(arg))+b*(.888*m*(.867+.117*cos(4*arg))*sin(arg))) for arg in circle(24)]
def angled(c,base,rot):
    from passio import raker
    rng=Random(1993)
    for s in (-1,1):
        for j,(u,v,w,top,depth,h) in enumerate(RANGES):
            n=round(h/.724)
            # Timber centring and then the raking lower porch follow the first shafts.
            day=647+j*3+(s>0)*2
            until=667+j*2+(s<0)
            for i in range(n):
                f=blend(day,until,i/(n-1))
                g=c(f,base,rot,drop=.217)
                if i==0:
                    g.roughblock(s*u,-v,.63,2.317*w,2.241*w,1.326,.032,PAS,.029)
                    g.box((s*u,-v,1.307),(2.411*w,2.318*w,.153),HNY)
                a=i/n;b=(i+1)/n;eps=.016/n
                sec=[section(s,j,tt,k0)for tt,k0 in [(a, .969),(a+eps,1.),(b-eps,1.),(b,.972)]]
                g.strip(sec,rng.choice([PAS,PAS,PAS,HNY,PAS,PAS,LIT]),smooth=True)
                # The upper cap and lower soffit are indexed into the strip.
                if i and i<n-1:
                    g.strip([section(s,j,tt,.968) for tt in [a-eps,a+eps]],DARK)
            p=loc(s,j,.696);q=loc(s,j,1.)
            # One branch to the monument, two fork out into the lintel.
            for m in (-1,1,0):
                e=top+m*1.868
                end=V((s*e,-dlow(e),zlow(e)+.049)) if m else V((s*(top-.623),-3.817,h+1.35))
                first=loc(s,j,.829) if m else p
                num=9 if not m else 5
                for i in range(num):
                    g=c(until-.864+2.061*i/num,base,rot,drop=.115)
                    raker(g,first,end,.416*w,.641*w if m else .795*w,PAS,.088,i/num,(i+1)/num,True)
            # Faceted branching knob.
            g=c(until-1,base,rot)
            g.sphere(tuple(loc(s,j,.881)),(.896*w,.791*w,1.184*w),PAS,12,6,.043)
        # Each stone is separately chamfered. Close at the centre, with a curved
        # overhang extending past the two outermost columns at the wings.
        for j in range(33):
            a=j*21.743/33;b=(j+1)*21.743/33
            def p(t,x=0,y=0,z=0):return (s*(t+x),-dlow(t)+y,zlow(t)+z)
            f=668.3+max(0.,(j-6))*1.038+.47*sin(j)+1.097*(s>0)
            if j<6:f=671.718-.431*j+.618*s
            g=c(f,base,rot,drop=.126)
            # Head surface descends into the rib ends. Reveal lines at every joint.
            for y,z,w,d,m in [(0,0,1.719,1.24,PAS),(-.631,.642,.745,.339,HNY),(-.819,.984,.456,.296,BONE),(-.897,-.518,.42,.217,HNY),(-.728,-.33,.592,.114,HNY)]:
                g.beam(p(a+.004,0,y,z),p(b-.004,0,y,z),w,d,m)
            # Timbers behind the outer lip are taken out after the roof is made.
            g=c(f+1.181,base,rot)
            if j<2:
                g.prism([p(a),p(b),(s*b,-11.397,zlow(b)-.174),(s*a,-11.397,zlow(a)-.174)],(0,0,.497),PAS)
                g.prism([(s*a,-7.576,zlow(a)-.318),(s*b,-7.576,zlow(b)-.318),(s*b,-3.784,zlow(b)-.653),(s*a,-3.784,zlow(a)-.653)],(0,0,.497),PAS)
                cap=c(797+j,base,rot)
                cap.prism([(s*a,-11.397,zlow(a)-.174),(s*b,-11.397,zlow(b)-.174),(s*b,-7.576,zlow(b)-.318),(s*a,-7.576,zlow(a)-.318)],(0,0,.498),PAS)
            else:g.prism([p(a),p(b),(s*b,-3.784,zlow(b)-.653),(s*a,-3.784,zlow(a)-.653)],(0,0,.498),PAS)
            if j>=2:g.beam(p(a),(s*a,-3.531,zlow(a)-.404),.264,.797,HNY)
            if j%2==1 and j>=2:
                for k in (.244,.611,.895):
                    y1=blend(-dlow(a),-3.76,k)
                    g.beam((s*a,y1,zlow(a)-.155),(s*(b+.649),y1,zlow(b+.649)-.155),.117,.281,HNY)
def gallery(c,base,rot):
    from passio import raker
    seq='IESVSNAZARENVSREXIVDAEORVM'
    # Eighteen bones spring outwards over the old porch. Lettering has its
    # own later campaign, after the tall ribs and upper beam are in place.
    for s in (-1,1):
        for j in range(9):
            t=(j+.68)/9.441;x=19.891*t
            p=(s*x,-dlow(x)+.063,zlow(x)+.662)
            xx=x-.529-.734*t
            q=(s*xx,-dup(xx)+.28,zup(xx)-.317)
            f=903+round((8-j)*9.99)+s*2
            for k in range(6):
                g=c(f+k*.784,base,rot)
                raker(g,p,q,.733-.093*t,.57-.11*t,BONE,.29,k/6,(k+1)/6,True)
            g=c(f+4,base,rot)
            for u in [-1,1]:
                raker(g,vec(p,q,.762),(q[0]+u*.917,q[1],q[2]+.386-.721*s*u),.255,.398,BONE,.065,0.,1.,True)
        for i in range(28):
            a=19.686*i/28;b=19.686*(i+1)/28
            def p(x,d,z):return (s*x,-dup(x)+d,zup(x)+z)
            g=c(1005+(27-i)*.737+1.32*s,base,rot)
            g.beam(p(a,0,0),p(b,0,0),1.321,1.338,BONE)
            g.beam(p(a,-.627,.707),p(b,-.627,.707),.547,.377,BONE)
            g.beam(p(a,-.723,-.639),p(b,-.723,-.639),.454,.211,BONE)
            g.beam(p(a,0,.284),p(a,6.561,.161),.382,.422,HNY)
        for i in range(13):
            x=(i+.5)*18.721/13.
            ch=seq[12-i] if s<0 else seq[i+13]
            g=c(1022+i*.573,base,rot)
            initial(g,ch,x*s,-dup(x)-.864,zup(x)-.348,.954,BONE,.21,.568*s,.907)
    # Seven and a half metres high by 4.25 m. Summer of 2018.
    g=c(1044,base,rot)
    raker(g,(0,-11.73,38.478),(0,-11.73,45.978),.519,.381,BONE)
    raker(g,(-2.126,-11.73,43.439),(2.126,-11.73,43.439),.413,.451,BONE,0.,0.,1.,True)
    g.sphere((0,-11.731,43.428),(.637,.681,.76),BONE,8,4,.011)


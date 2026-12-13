"""Crossing capitals. Inner steel, radial strips of laminated falsework and
clamping cleats. Installation dates of individual shutters are conjectural."""
from common import *
from bastidors import tubes,board
from farga import patinated
def falsework(c,x,y,z,r,f,h):
    orange,gold,zinc,bright,red,green=tubes()
    dark=patinated('Agulles de la clau')
    # Compression band, end rings and small tapered timber packing strips.
    def at(a):
        rr=r*(.537+.901*cos(a))
        def fn(phi,dr=0.):
            b=rr*(1+.052*cos(4*phi))+dr
            return (b*cos(phi),b*sin(phi),h*(1.011+sin(a)))
        return fn
    g=c(f-3.39,(x,y,z),struck=f+.971,drop=0)
    for j,a in enumerate(circle(20,.081)):
        u=.771*r*cos(a);v=.771*r*sin(a)
        g.cyl(u,v,-.32,r*(4.076+.172*sin(7*j)),.031,dark,6)
        g.rod((u,v,1.238*h),(u*.41,v*.41,2.294*h),.021,dark,5)
    for j in range(14):
        g.hoop(0.,0.,.177+j*.251,r*.792,.024,dark,20,5)
    for k in range(8):
        a=k*pi/4+.003;b=a+pi/4-.006
        for i in range(2):
            a0=f-2.769+.195*((k+3)%4)+i*1.293
            a1=f+2.862-.76*i+.318*((k+1)%5)
            g=c(a0,(x,y,z),struck=a1,drop=.035)
            nodes=[at((j/7.+i-1.0)*1.132) for j in range(8)]
            for j,(p,q) in enumerate(zip(nodes,nodes[1:])):
                for h0 in range(6):
                    u=blend(a,b,h0/6.);v=blend(a,b,(h0+.983)/6.)
                    col=green if (k+i)%3 else board(1)
                    g.panel([p(u,.073),p(v,.073),q(v,.073),q(u,.073)],col)
                for t in [a+.012,b-.012]:
                    g.beam(p(t,.12),q(t,.12),.136,.09,gold if k%3==1 else orange)
                if j in [0,2,4,6]:
                    g.pipe([p(ang,.144) for ang in np.linspace(a,b,9)],.052,zinc,6)
                    for u in [a+.079,b-.079]:
                        g.rod(p(u,.078),p(u,.261),.035,dark,6)
                        g.rod(p(u,.187),p(u,.232),.057,bright,6)
    g=c(f-3.814,(x,y,z),struck=f+4.633,drop=.035)
    for j,t in enumerate(circle(8,pi/8)):
        g.rod(polar(0,0,-1.134,r+.173,t),polar(0,0,.171,r+.832,t),.071,zinc,7)
        g.beam(polar(0,0,.19,r+.153,t),polar(0,0,.19,r+1.196,t),.161,.186,gold)
        g.sector(0,0,t-pi/8+.006,t+pi/8-.006,r+.288,r+1.261,.228,.33,board(1+j%3),4)
        g.rod(polar(0,0,.167,r+1.173,t),polar(0,0,1.446,r+1.173,t),.027,bright,6)
        for h0 in [.844,1.41]:
            g.pipe([polar(0,0,h0,r+1.173,t+a) for a in np.linspace(0,pi/4,6)],.028,orange if h0>1 else bright,6)


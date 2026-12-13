"""The little cloister vestibules adjoining the Nativity group, and access before 1952."""
from assembly import *
def portals(c,base,rot):
    rng=Random(4990)
    for side in [-1,1]:
        t=283+(0 if side==1 else 4)
        x=side*20.845
        # Outer gables at the western and eastern bays of the entrance.
        for k in range(2):
            xx=x+side*k*4.149
            for i in range(22):
                z=i*.339
                g=c(t+i*.619+k,base,rot,drop=.073)
                g.roughblock(xx,-1.749,z+.169,4.196,5.881,.335,.018,rng.choice(DRESSED),.008)
                for s in (-1,1):
                    g.cyl(xx+1.936*s,-4.746,z,z+.337,.218,CUT,9)
                    g.cyl(xx+1.841*s,-4.891,z,z+.327,.103,REL,8)
            g=c(t+14+k,base,rot,drop=.082)
            for j in range(3):
                lx=xx+(j-1)*.878
                g.lancet(lx,-4.715,3.394,.726,1.807,'Recess',CUT,.068,.295,.008)
                g.cyl(lx+.458,-4.867,3.327,4.634,.096,CUT,8)
            for s in (-1,1):
                g.arch(xx+.746*s,-4.771,4.618,.735,1.416,CUT,.162,.382,12)
                ringfv(g,xx+.593*s,-4.943,5.716,.34,.087,CUT,11)
                vdisc(g,xx+.593*s,-4.819,5.716,.286,'Recess',14)
            ellipse_rose(g,xx,-4.872,6.337,.519,.529,6,'Recess',CUT,.068,True)
            g.arch(xx,-4.72,4.319,1.441,2.859,CUT,.228,.527,20)
            g.box((xx,-4.72,3.315),(3.362,.823,.263),NAT)
            g.box((xx,-4.458,2.953),(3.421,.696,.412),REL)
            g=c(t+17+k,base,rot)
            g.prism([(xx-2.1,-4.619,7.37),(xx+2.1,-4.619,7.37),(xx,-4.619,10.268)],(0,6.23,0),NAT)
            for s in [-1,1]:
                g.beam((xx+2.161*s,-1.672,7.381),(xx,-1.672,10.352),6.647,.237,CUT)
                g.rod((xx+s*2.09,-4.932,7.368),(xx,-4.932,10.439),.267,REL,9)
                for ik in range(8):
                    u=ik/8
                    g.sphere((xx+s*2.103*(1-u),-5.027,7.668+3.044*u),(.176,.188,.256),CUT,7,4,.25)
                g.cyl(xx+s*2.058,-4.772,7.303,9.179,.259,NAT,7,.061)
            vdisc(g,xx,-4.922,8.229,.694,'Recess',15)
            ellipse_rose(g,xx,-4.979,8.229,.726,.719,7,'Recess',CUT,.098,False)
            g.cyl(xx,-4.896,10.342,11.628,.187,EARLY,7,.074)
            for i in range(4):g.rod((xx,-4.896,11.192),polar(xx,-4.896,11.46,.28,pi*.5*i),.079,CUT,7)
        # Slender lantern over each corner.
        for i in range(4):
            g=c(t+19.7+i,base,rot)
            z=8.04+i*.681
            g.cyl(x,-.367,z,z+.677,1.491-.036*i,NAT,8)
            for a in circle(8):
                g.cyl(x+1.33*cos(a),-.367+1.33*sin(a),z,z+.679,.193,CUT,7)
        g=c(t+22.7,base,rot)
        g.cyl(x,-.367,10.73,11.223,1.662,REL,8,1.924)
        g.cyl(x,-.367,11.22,15.01,1.836,NAT,8,.191)
        for a in circle(8):
            g.rod(polar(x,-.367,11.271,1.833,a),polar(x,-.367,15.01,.204,a),.106,CUT,7,.036)
        g.cyl(x,-.367,14.79,16.008,.148,CUT,7)
        g.rod((x-.297,-.367,15.719),(x+.297,-.367,15.719),.112,EARLY,7)
def work_access(c,base,rot):
    rng=Random(8399)
    for i in range(8):
        g=c(273+i,base,rot,struck=571,drop=0)
        z=1.388-.168*i
        g.roughblock(0,-5.214-i*.71,z-.276,34.272+i,1.906,.573,.073,'Loam',.096)
        for j in range(11):
            if i>6 and j>2:continue
            x=rng.uniform(-16.23,16.33)
            g.sphere((x,-5.451-i*.693,z-.024),(.248,.203,.191),rng.choice(['Loam','Site soil','Quarry floor']),7,4,.359)
    for j,x in enumerate([-11.14,1.42,10.206]):
        g=c(283+j,base,rot,struck=571)
        for k in range(24):
            g.roughblock(x,-10.928+.26*k,.339+k*.057,2.085,.254,.114,.018,'Formwork',.01,.006)
        for s in (-1,1):
            g.beam((x+s*.798,-11.311,.178),(x+s*.799,-4.91,1.491),.154,.206,'Timber')
            if j%2:
                g.rod((x+s*.933,-11.071,1.181),(x+s*.937,-4.846,2.549),.044,'Timber',6)
                for k in range(4):
                    y=-10.933+1.817*k
                    g.rod((x+.941*s,y,.093+.308*k),(x+.946*s,y,1.347+k*.38),.053,'Timber',7)
def entrance(c,base,rot):
    # Tall recesses, shuttered at night. Open arch head above the low timber leaves.
    rng=Random(8713)
    for j,x in enumerate([-11.132,-1.877,1.877,11.132]):
        center=j in (1,2);w=1.583 if center else 1.682;h=5.062 if center else 4.107
        for k in range(5):
            g=c(279+k*1.613+j,base,rot)
            r=w+.11*k
            d=-5.281-.116*k
            g.arch(x,d,h-.027*k,r,1.423+.088*k,[DARK,NAT,CUT,REL,NAT][k],.137,.275,26,.39)
            for s in [-1,1]:
                g.cyl(x+s*(r+.068),d,1.347,h,.093,NAT,9)
                for z in [1.81,h-.518,h-.196]:g.cyl(x+s*(r+.067),d,z,z+.155,.176,CUT,10)
                for n in range(9):
                    a=(n+.257)/9*pi*.5
                    xx=x+s*(r+.157)*cos(a);zz=h+(1.446+.081*k)*sin(a)
                    g.sphere((xx,d-.085,zz),(.129,.156,.179),rng.choice([CUT,REL,NAT]),7,4,.182)
        g=c(282+j,base,rot,struck=983+j*4)
        for i in range(18):
            if center and (j==1 and i>13 or j==2 and i<4):continue
            x1=x+(i-8.5)*w/9
            z=4.52+.284*cos((i-8.5)*.158) if center else 3.842+.193*cos((i-8.5)*.158)
            g.roughblock(x1,-4.711,(z+1.386)*.5,w/9-.009,.148,z-1.385,.008,rng.choice(['Timber','4c3930','352a23','463731','483325']),.005)
            if i in (2,6,11,15):
                for z in [1.719,2.594,3.703]:
                    g.box((x1,-4.798,z),(.738,.04,.089),'Wrought')
                    for s in [-1,1]:g.sphere((x1+s*.243,-4.829,z),(.021,.027,.021),'Steel',6,4)
        for j2 in range(15):
            a=j2*pi/14.
            g.rod((x,-5.086,h-.141),(x+w*cos(a),-5.089,h+1.296*sin(a)),.023,'Wrought',5)
        g.box((x,-4.886,h-.093),(2*w-.022,.333,.238),'Timber')


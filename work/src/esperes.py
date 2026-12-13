"""Erection aids on inclined limbs. Top of each course, projecting bar,
colour-coded sectional form, clamps, board ends and steel straps.
These parts strike with completion of each shell."""
from bastidors import *
from farga import patinated

def tops(cat):
    rng=Random(18329)
    rust=patinated('Marques de ferralla')
    orange,gold,zinc,light,red,green=tubes()
    c=Course('Botxes, pinces i barres',cat)
    def collar(p,q,w,af,bf,formed=True):
        p=V(p);q=V(q)
        axis=(q-p).normalized()
        e1=axis.cross(V((0,1,0))).normalized()
        e2=axis.cross(e1)
        m=rng.choice([zinc,orange,light,zinc,red])
        # Unshuttered stone end. Rebar travels past the joint until the pour.
        def pt(t,theta,rad):
            return q+axis*t+(e1*cos(theta)+e2*sin(theta))*rad
        count=10 if w>.38 else 7
        h=rng.uniform(.798,1.699)
        start=round(af)
        if bf<=start:return
        g=c(start,None,0,bf,0)
        for i,t in enumerate(circle(count,.19)):
            top=h+.217*sin(1.072*i)
            g.rod(pt(-.163,t,w*.764),pt(top,t,w*.764),.024,rust,6)
        for i in range(round(h/.297)):
            g.pipe([pt(.112+.241*i,t,w*.773) for t in circle(count)],.0153,rust,5,True)
        if not formed or bf<start+3:return
        # Clamp ears at ±90 degrees. Timber shoes support the platform poles.
        phase=rng.uniform(.0,.613)
        scale=w+.129
        for k in [0,1]:
            g=c(start+int(k==1 and bf-start>=5),None,0,max(start+2,bf-1-k),0.)
            for j in range(6):
                u=phase+pi*k+j*pi/6
                v=u+pi/6-.008
                col=m if j%3 else orange
                g.strip([[pt(z,t,w1) for w1,t in [(scale-.071,u),(scale-.071,v),(scale,v),(scale,u)]] for z in [-1.037,.121]],col)
                g.rod(pt(-1.091,u,scale+.031),pt(.243,u,scale+.031),.028,zinc,6)
            for z in [-1.009,-.826,-.392,.019]:
                g.pipe([pt(z,phase+pi*k+pi*l/10.,scale+.026) for l in range(11)],.042,green if k==0 else zinc,7,False)
                q1=pt(z,phase+pi*k,scale+.013);q2=pt(z,phase+pi*k,scale+.126)
                g.beam(q1,q2,.093,.087,orange)
                g.rod(q2-.149*e2,q2+.149*e2,.026,'Wrought',6)
        if bf>=start+5 and rng.random()<.732:
            g=c(start+1,None,0,bf-1,.071)
            for k in [-1,1]:
                r=1 if q.x>0 else -1
                g.rod(pt(-.814,1.274,w),q+V((r*.95,k*.496,-2.316)),.047,orange,7)
                g.rod(q+V((r*.95,k*.496,-2.316)),pt(-2.813,1.589,w),.044,zinc,6)
                g.beam(q+V((-.81,k*.491,-2.237)),q+V((1.297,k*.491,-2.237)),.089,.097,gold)
                g.cyl(q.x+r*1.041,q.y+k*.483,q.z-2.341,q.z-.993,.032,zinc,6)
            for l in range(3):
                g.box(q+V((r*(.828+l*.229),0.,-2.157)),(.218,1.184,.076),board(rng.choice([0,2,4])))
            g.rod(q+V((r*1.046,-.581,-1.151)),q+V((r*1.045,.59,-1.151)),.035,orange,7)
    for sign in [-1.,1.]:
        for j,y in enumerate([-45.,-37.5,-30.,-22.5,-15.,-7.5,7.5,15.]):
            for u in [7.5,15.]:
                x=sign*u
                if j in (4,7) and u==15.:continue
                n=(6 if u==15. else 8) if j<4 else (12 if j in (5,6) and u==7.5 else 10)
                at=fust(j,u,sign)+(10.9 if j==0 and n==8 and x<0 else 0.)
                def local(a,b,z):return (x+sign*a,y+b,z)
                def end(i):return max(round(at+19),round(volta(j,sign,i)))
                if n==6:
                    for k,(a,b) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
                        collar(local(0.,0.,22.141),local(a*1.549,b*1.571,29.286),.439,at+16.15+k*.738,end(0),k%2==0)
                elif n==8:
                    for k,b in enumerate([-1,1]):
                        collar(local(-2.315,.17*b,34.671),local(-3.381,1.665*b,43.993),.509,at+19.371+.753*k,end(2)-1)
                        collar(local(-2.401,.422*b,35.644),local(-1.312,2.946*b,43.106),.305,at+21.197+.581*k,end(2)-1,k%2==0)
                    for k,(a,b) in enumerate([(1,-1),(-1,-1),(-1,1),(1,1)]):
                        collar(local(.816,0.,22.666),local(1.303+a*.643,b*1.836,29.617),.482,at+15.344+k*.891,end(0),k%2==1)
                else:
                    from nervis import ribs,lift_count,finish
                    for k,(af,p,q,r,w,tip,e,tipcollar) in enumerate(ribs(x,y,n,at)):
                        count=lift_count(p,q)
                        for i in range(count-1):
                            t=(i+1)/count
                            head=V(p).lerp(V(q),t)
                            axis=(V(q)-V(p)).normalized()
                            u=axis.cross(V((0,1,0))).normalized()
                            v=axis.cross(u)
                            radius=blend(r,w,t)
                            a=round(af)+i
                            g=c(a,None,0,a+1,0.)
                            # Upper rebars and hoops project out of the fresh lift.
                            def athead(z,b,t):return head+axis*z+b*(cos(t)*u+sin(t)*v)
                            cnt=10 if r>.46 else 8
                            for j,b in enumerate(circle(cnt)):
                                g.rod(athead(-.156,radius*.67,b),athead(.919+.181*sin(1.36*j),radius*.67,b),.021,rust,5)
                            for h0 in [.14,.445,.743]:
                                g.pipe([athead(h0,radius*.709,b) for b in circle(cnt)],.013,rust,5,True)
                            g=c(a,None,0,a+2,0.)
                            for h0 in [-.197,-.438,-1.384]:
                                g.pipe([athead(h0,radius*1.119+.047,b) for b in circle(12)],.043,zinc,5,True)
                            rings=[ [athead(h0,radius*1.116+.03,b) for b in circle(12)] for h0 in [-1.431,-.145]]
                            g.strip(rings,green if (k+i)%2 else orange,True,False)
                        collar(p,q,w*tip*.968,finish(af,p,q),e,k%3!=1)
    c.build()


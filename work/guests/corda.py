"""Custom pattern for fitted work gloves and the hand holding the tag line.
The guide point is returned along with the posed geometry, so it can be used by
the curve on the crane without a second keyframed approximation."""
import numpy as np
from sastre import H,unit,gauss,ease
from math import sin,cos,pi

def around(center,n,u,v,r,d=None,segments=20):
    a=np.arange(segments)*2*pi/segments
    return center+r*np.cos(a)[:,None]*u+(r if d is None else d)*np.sin(a)[:,None]*v

def ropehand(surf,frame,wrist,elbow,edge):
    W=wrist*H;E=edge*H
    axis=unit(W-E)
    up=unit(np.array([.037,-.123+.057*cos(.41*frame),1.]))
    direction=unit(np.array([-.73+.096*cos(.377*frame),-.671,.126]))
    n=unit(np.cross(up,direction))
    direction=unit(np.cross(n,up))
    D=W+.066*direction+.028*n+.019*up
    z=unit(up-np.dot(up,axis)*axis)
    b=unit(np.cross(axis,z))
    if b@n<0:b=-b
    # Twill, rib knit cuff and the start of the glove.
    def loop(t,r,d):
        return around(E+t*(W-E),axis,z,b,r,d)
    surf.ring(np.stack([loop(*k) for k in [
        (-.67,.056,.057),(-.42,.052,.049),(-.32,.052,.047),(-.271,.055,.048),
        (-.11,.051,.047),(.0,.053,.045),(.16,.047,.044),(.32,.044,.042),
        (.441,.047,.044),(.492,.043,.043),(.84,.034,.033),(1.08,.029,.027)]]),1)
    surf.ring(np.stack([loop(*k) for k in [(.43,.044,.046),(.462,.048,.046),(.534,.048,.046),(.61,.045,.044),
        (.696,.044,.043),(.844,.041,.038),(.97,.036,.032),(1.04,.035,.031)]]),5)
    surf.ring(np.stack([loop(*k) for k in [(.539,.0482,.0464),(.583,.0473,.0467),(.655,.046,.0451)]]),6)
    # Thumb passes over the index, fingers wrap round the rope. The centre
    # of the grip, rather than the back of the hand, drives the running line.
    back=[]
    for f,r,d in [(-.029,.028,.021),(.0,.036,.028),(.017,.041,.029),(.039,.048,.025),
                (.054,.047,.022),(.064,.047,.017),(.073,.044,.013),(.08,.033,.006)]:
        c=W+direction*f+up*f*.21+n*(.002-.0031*sin(f*43.))
        back.append(around(c,direction,up,n,r,d))
    surf.ring(np.array(back),5)
    for j in range(4):
        h=(1.55-j)*.0216
        r=[.0118,.0123,.0114,.0101][j]
        line=[]
        for t,rr in [(-2.212,.794),(-1.871,.93),(-1.437,1.),(-1.153,1.11),(-.73,.963),
                     (-.38,.941),(-.06,1.02),(.281,1.016),(.722,.916),(1.113,1.),(1.513,.928),
                     (1.923,.876),(2.196,.737),(2.366,.076)]:
            a=t-.104*j
            v=unit(cos(a)*direction+sin(a)*n)
            c=D+v*(.0204+.0012*sin(2.211*a+j))+up*(h-.0031*(a+1.5)+.0027*cos(a+.56*j))
            line.append(around(c,None,up,v,r*rr,r*rr*.96))
        surf.ring(np.array(line),5)
        # A suede reinforcement at the knuckle.
        surf.ring(np.array(line[1:6])*1.018-np.array(line[1:6]).mean(1,keepdims=True)*.018,6)
    A=W+.009*direction+.009*n+.022*up
    B=D+.016*direction+.007*n+.023*up
    thumb=[]
    for i in range(13):
        t=i/12
        c=A*(1.-t)+t*B+(up*.031+n*.014)*sin(pi*t)
        r=.0171-.0049*t
        if i==12:r=.0038
        a=unit(B-A+(up*.031+n*.014)*pi*cos(pi*t))
        arm=unit(np.cross(n,a));v=np.cross(a,arm)
        thumb.append(around(c,a,arm,v,r))
    surf.ring(np.array(thumb),6)
    return np.stack([D,up])/np.array([H,1.])[:,None]

def seam(seq,v,A,f,ma,mark,sign):
    # Three strips of piping at the folded hem, a two-tone yoke, an open
    # seam down the arms and creases ending before the shoulder blade.
    x,y,z=v.T
    a=np.arctan2(x-.141*np.sign(x),y-.024)
    bend=np.sin(22.78*z+14.*y+2.*x)
    face=v[f].mean(1)
    fx,fy,fz=face.T
    sleeve=A[f].mean(1)>.4
    fyoke=.77+.086*np.abs(fx)-.0066*np.sin(45*fy)
    on=(fz<fyoke)&(fz>fyoke-.031)&~sleeve&(fy>.021)&(fz<.852)
    ma[on]=1 if sign>0 else 0
    ma[on&(fz<fyoke-.023)]=6
    cuff=.604+.019*np.sin(7.331*fx-3.118*fy)
    ma[sleeve&(fz<cuff)&(fz>cuff-.012)]=6
    ma[sleeve&(fz<cuff-.012)&(fz>cuff-.03)]=1
    ma[sleeve&(fz<cuff+.016)&(fz>cuff+.012)]=7
    sh=.766+.021*np.sin(17.513*x+44.*y)
    v1=gauss((z-sh)/.003)*ease(y/.019)
    p1=np.sin((13.52*z+2.1*x-1.13*y+.173*bend)*2*pi)+.41*np.sin(z*206-311*y)
    p2=np.sin(119*z+7.76*a-7*y+1.06*bend)+.23*np.sin(z*283-37*y)
    t=(z-.555)/.281
    folds=gauss((z-.69)/.067)*A
    under=gauss((z-.598)/.044)*(~A)
    scapula=gauss((z-.719)/.045)*ease((.143-abs(x))/.029)*ease(y/.029)
    mass=(.00172*p1+.00151*p2)*folds+.0016*p1*under
    mass+=.00112*v1+.00183*scapula*np.sin(165*x+z*73+y*54)
    channel=gauss((x-.072*np.sign(x)-.019*bend)/.003)*under
    mass+=.00107*channel
    mark*=np.clip(.949+.092*np.sin(folds*73+y*114+z*53)*folds+.084*p1*under-.153*channel-.176*v1,.411,1.19)
    for i,p in enumerate(seq):
        n=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]])
        normal=unit(np.stack([np.bincount(f.ravel(),np.repeat(c,3),minlength=len(v)) for c in n.T],1))
        seq[i]=p+normal*(mass+.00109*folds*np.sin(a*4.+z*171+i*.261))[:,None]


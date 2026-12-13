"""A split mould at the spring of the first column. The four lugs, holding
fixtures, rigging path and worker cues are a reconstruction. Rebar and backing
are in place before the exposed plaster and stone geometry. See SF04 p.6
and the report on glass fibre and polyester moulds in production.md."""
from bastidors import *
from farga import patinated
from performance import play
from mathutils import Quaternion
X=-7.5;Y=-45.;Z=14.8
HINGE=5.732
# The hoist and the shell stay on the same transform, including any swing.
def cintra(g,theta,mode):
    orange,gold,steel,bright,red,green=tubes()
    paint=patinated('Matriu • acer baix')
    fibre=mat('Motlles • fibra','537265',.448,.147)
    shell=board(1) if mode==2 else fibre
    def p(t,z,r):return (r*cos(t),r*sin(t),z)
    def profile(a,z):
        r=1.033
        r=.7*(.537+.901*sqrt(max(.04,1.-((z-1.479)/1.464)**2)))
        return .134+r*(1.+.052*cos(4*a))
    def b(a,h,t=.0):return p(a,h,profile(a,h)+t)
    for k in range(3):
        a=theta+k*pi/6+.006
        az=a+pi/6-.012
        t=np.linspace(a,az,7)
        zz=np.linspace(.152,2.826,18)
        g.strip([[b(q,z,.021) for q in t]+[b(q,z,-.057) for q in reversed(t)] for z in zz],shell,True,True)
        for s in [a,az]:
            g.strip([[b(s+d,z,r) for d,r in [(-.006,.0),(.006,.0),(.006,.117),(-.006,.117)]] for z in zz],gold if k==0 and s==a else paint)
            for z in [.279,.658,1.068,1.661,2.042,2.58]:
                g.rod(b(s-.029,z,.083),b(s+.036,z,.083),.023,bright,6)
        for i,z in enumerate([.186,.387,.932,1.798,2.508,2.761]):
            g.strip([[b(q,z+h,r) for h,r in [(-.036,.016),(.036,.016),(.036,.096),(-.036,.096)]] for q in t],orange if i in (0,5) else steel)
        if k==1:
            a=.5*(a+az)
            g.rod(b(a,1.019,.004),b(a,1.816,.043),.24,shell,12,.23)
            g.rod(b(a,1.481,.013),b(a,1.481,.128),.396,paint,18)
            g.rod(b(a,1.481,.118),b(a,1.481,.141),.333,green,18)
            g.rod(b(a,1.481,.136),b(a,1.481,.152),.181,shell,18)
            g.rod(b(a,1.481,.122),b(a,1.481,.223),.044,bright,7)
        if k==0:
            g.beam(b(a,.231,.137),b(a,2.664,.162),.153,.097,gold)
            for z in [.251,1.724,2.619]:
                g.beam(b(a,z,.06),b(a,z,.286),.086,.114,steel)
    # Four lifting ears. The return chord is outside the neck of the casting.
    a=theta+pi/4
    e1=p(a,2.653,1.091);e2=p(a,2.963,1.121)
    g.beam(e1,e2,.152,.06,orange)
    for z in [2.541,2.699]:
        g.beam(b(a,z,.021),p(a,z,1.091),.072,.104,bright)
    g.rod(p(a-.08,2.878,1.111),p(a+.08,2.878,1.111),.034,steel,9)
    g.box(p(a,.094,.773),(.226,.193,.181),orange,a)
def ground(cat):
    g=Geo((1.294,-48.718,.011))
    for k in [-1,1]:
        g.box((k*.84,.0,.089),(.241,2.386,.161),board(3))
    g.box((0,0,.175),(2.446,2.517,.053),board(1))
    for k in [-1,1]:
        g.box((k*1.13,.0,.187),(.057,2.516,.081),'Steel')
    g.make('Suport del motlle',cat,724,759)
def wait(cat,hook):
    ground(cat)
    orange,gold,steel,bright,red,green=tubes()
    for j in range(4):
        g=Geo((0.,0.,-HINGE))
        a=j*pi/2.
        cintra(g,a,j)
        o=g.make('Petxina • en vol',cat,735,748,parent=hook)
        dupe(o,'Petxina • premuntatge',cat,(1.294,-48.718,5.941),.127,1.,724,735)
        b=757+(1,2,0,3)[j]
        sit=dupe(o,'Petxina • en repòs',cat,(X,Y,Z+HINGE),0.,1.,748,b+1)
        v=V((cos(a+pi/4),sin(a+pi/4),.015))
        anim(sit,'location',[(b-1,(X,Y,Z+HINGE)),(b,V((X,Y,Z+HINGE))+v*.219)])
    g=Geo()
    g.beam((-1.031,0,-1.96),(1.031,0,-1.96),.151,.173,gold)
    for k in [-1,1]:
        g.rod((0.,0.,-.742),(.938*k,0,-1.911),.032,'Cable',9)
        g.rod((-.056*k,.013,-.733),(.891*k,.013,-1.939),.021,bright,7)
        g.box((.917*k,0.,-1.987),(.112,.213,.222),steel)
        g.beam((.849*k,-.875,-1.977),(.849*k,.875,-1.977),.104,.144,orange)
        for side in [-1,1]:
            g.rod((.849*k,0.,-1.883),(.849*k,.792*side,-1.98),.038,bright,6)
            g.rod((.849*k,.776*side,-2.017),(.788*k,.788*side,2.891-HINGE),.029,'Cable',7)
            g.rod((.846*k,.779*side,-2.473),(.788*k,.788*side,2.854-HINGE),.044,orange,8)
            g.sphere((.788*k,.784*side,2.873-HINGE),(.055,.055,.071),steel,9,4)
    g.make('Balancí • quatre cadenes',cat,734,762,parent=hook)
def platform(cat,x,y,at,j):
    # The near deck is braced to the outer shoring tower and tied into
    # the reinforced shaft. The toe guard has no cantilever through the stone.
    steel=patinated('Senyals • acer dolç')
    orange,gold,zinc,bright,red,green=tubes()
    hi=(j==0 and x<0)
    s=-1 if x<0 else 1
    base=round(at+8)
    end=round(at+(32 if hi else 19))
    # Set the springing steel, pipe cage, column-head cheeks and temporary shoes.
    c=Course('Capçal • muntatge',cat)
    g=c(base+1,(x,y,Z),0,749 if hi else round(at+12),.0)
    for k,a in enumerate(circle(18,.42)):
        d=.47+.07*(k%2)
        r=.51 if k%2==0 else .412
        g.rod((r*cos(a),r*sin(a),-.696),(d*cos(a),d*sin(a),2.375+.157*sin(4.132*k)),.028,steel,6)
    for i in range(9):g.hoop(0,0,.129+.252*i,.569,.019,steel,18,5)
    for t in [-1,1]:
        # Diagonal bracing under the catwalk.
        p=c(base-1,(x,y,Z),0,end+1,.0)
        p.beam((s*2.46,t*1.486,-.239),(-s*1.954,t*1.486,-.239),.142,.196,gold)
        p.rod((s*.845,t*1.437,-2.96),(-s*1.842,t*1.484,-.267),.065,steel,7)
        p.rod((s*2.381,t*1.453,-2.836),(s*1.187,t*1.486,-.241),.064,red,7)
        p.beam((-s*1.814,t*1.947,-.131),(-s*1.814,-t*.01,-.131),.086,.111,red)
        p.beam((s*1.364,t*1.948,-.131),(s*1.364,-t*.021,-.131),.085,.112,red)
        for k in range(4):
            z=-.038
            plate(p,-s*.061,t*(1.201+.207*k),z,3.791,.201,board((k+j)%4),hi)
        for k in range(3):
            p.box((t*(1.294+.218*k),0.,-.052),(.207,2.333,.062),board((2*k+1)%4))
        for u in [-1.84,-.63,.681,1.887]:
            p.cyl(u,t*1.864,-.165,1.108,.026,red if u<0 else bright,7)
        for u in [.491,1.063]:
            p.rod((-1.892,t*1.873,u),(1.896,t*1.873,u),.026,bright,7)
            if t==-1:p.rod((1.876,t*1.873,u),(1.876,-t*1.873,u),.027,orange,7)
        p.box((0.,t*1.879,.076),(3.744,.048,.137),board(1))
    if not hi:
        for k in range(4):
            g=c(base+2,(x,y,Z),0,round(at+13.621)+int(k%2),.0)
            cintra(g,k*pi*.5,(k+j)%4)
    c.build()
    if hi:
        # Two different motion capture performances on the same deck.
        play(cat,(x+1.563,y-.474,Z+.009),-1.891,'vsignal',1.736,742,761,742,16.)
        play(cat,(x-1.596,y-.657,Z+.009),1.911,'wlook',1.628,742,760,742,15.)
    else:
        role=['vlook','vhammer','wduck','wsignal'][int(j+(s>0))%4]
        play(cat,(x-s*1.554,y+.514,Z+.009),s*1.378,role,1.791 if role.startswith('v') else 1.648,base+1,end,base+1,end-base-1)
def supports(cat):
    for j in range(3):
        for s in [-1,1]:
            at=fust(j,7.5,s)
            platform(cat,7.5*s,-45.+7.5*j,at,j)


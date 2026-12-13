"""Moving cranes. Frame units are compressed time. Hooks and sheaves share a kinematic path."""
from parvis import *
def tower_crane(cat,foot,top,L,start,end,controls=None,az=0,span=1.51,period=55,color='Yellow',heavy=False,old=False,load=True,install=0,scale=1.,pendant=3.85,climb=None):
    x,y,z=foot
    a=start;b=end;H=top-z
    # Under-hook heights are absolute elevations. A moving short inner mast
    # travels in the tower below the head. The new outer sections are wrapped
    # around it while its lower end is still deep in the previous mast.
    def zslew(f):return top if not climb else prop(f,climb)
    def make_rise(o):
        if climb:anim(o,'location',[(f,h-top+o.location.z) for f,h in climb],index=2)
        return o
    pitch=2.26 if heavy else 1.587 if old else 1.781
    W=pitch*.5
    d=.104 if heavy else .071
    mast=Course('Torre de gelosia',cat,finish=b)
    n=max(2,round((H-1.31)/(W*2.22)))
    for i in range(n):
        z1=blend(0,H-1.31,i/n);z2=blend(0,H-1.31,(i+1)/n)
        if climb:
            if z2+z<=climb[0][1]-1.31:at=max(1,a-install+int((z2/(climb[0][1]-z))*install))
            else:at=next((f for f in range(a,b) if zslew(f)>=z2+z+.968),b)
        else:at=max(1,a-install+int(i*install/n))
        g=mast(at,foot,drop=0)
        for j in range(4):
            u=V((W*(1 if j in [1,2] else -1),W*(1 if j in [2,3] else -1),0))
            v=V((-u.y,u.x,0));q=V((0,0,z1));r=V((0,0,z2))
            g.beam(u+q,u+r,d*2,d*2,color)
            g.rod(u+q,v+q,d*.717,color,6)
            if (i+j)%2:g.rod(u+q,v+r,d*.663,color,6)
            else:g.rod(v+q,u+r,d*.663,color,6)
            if i%3==0:g.rod(u+q,u+q+V((0,0,.284)),d*1.722,color,6)
        if i%3==0:
            g.box((0,0,z1+.068),(pitch*.873,pitch*.891,.112),'Steel')
            g.box((.39,0,z1+.131),(.372,.415,.103),'Cable')
        for s in [-1,1]:
            g.cyl(.191*s,.28,z1,z2,.026,'Steel',6)
        for j in range(7):g.rod((-.193,.28,z1+(z2-z1)*j/7),(.193,.28,z1+(z2-z1)*j/7),.022,'Steel',5)
    mast.build()
    g=Geo(foot)
    g.box((0,0,.135),(pitch*2.75,pitch*2.91,.456),'Wrought')
    for u in [-1,1]:
        for v in [-1,1]:
            g.beam((u*pitch*1.271,v*pitch*1.239,.224),(u*W,v*W,3.741),.202,.217,color)
            g.box((u*pitch*1.324,v*pitch*1.32,.269),(1.171,1.226,.586),'Basalt')
    g.make('Base lastrada',cat,max(1,a-install),b)
    g=Geo((x,y,top))
    g.box((0,0,-1.136),(pitch+.779,pitch+.791,.453),color)
    g.cyl(0,0,-.924,-.749,W+.477,'Wrought',24)
    g.cyl(0,0,-.731,-.291,W+.466,color,24)
    if climb:
        # Laced climbing core and bolting platform with a double guard rail.
        for j in range(4):
            u=V((.686*W*(1 if j in [1,2] else -1),.686*W*(1 if j in [2,3] else -1),0.))
            v=V((-u.y,u.x,0.))
            g.beam(u-V((0,0,7.446)),u-V((0,0,.971)),.118,.122,color)
            for k in range(6):
                q=V((0.,0.,1.186+k*1.052))
                g.rod(u-q,v-q,.054,color,6)
                g.rod(u-q,v-q-V((0,0,1.052)),.055,color,6)
            g.rod(u*2.751-V((0,0,1.291)),u*2.751-V((0,0,.131)),.051,'Steel',7)
            for q0 in [.162,.623]:
                g.rod(u*2.751-V((0,0,q0)),v*2.751-V((0,0,q0)),.033,'Steel',5)
        g.box((0,0,-1.261),(3.041,3.04,.128),'Steel')
    make_rise(g.make('Slew ring',cat,a,b))
    swivel=make_rise(empty('Giratòria',cat,(x,y,top)))
    g=Geo()
    Y=.843 if heavy else .655
    apex=11.794 if heavy else 7.567 if old else 8.371
    tail=min(L*.378,18.73 if heavy else 14.322)
    g.box((-.726,0,-.244),(4.341,2.588,.263),color)
    for s in (-1,1):
        for u in (-1,1):
            g.rod((u*W,s*.974,-.183),(0,s*.204,apex),.114,color,7)
            for j in range(7):
                f=j/7
                g.rod((u*W*(1-f),s*(.974-.77*f),f*apex),(-u*W*(1-f-.125),s*(.974-.77*(f+.125)),(f+.125)*apex),.043,color,6)
        for x0 in (.625*L,.878*L,-.887*tail):g.rod((.019,s*.19,apex),(x0,s*Y,1.059 if x0>0 else .664),.044,'Cable',7)
        g.beam((-tail,Y*s,-.02),(L,Y*s,-.02),.149,.129,color)
        g.rod((-tail,.879*s,.391),(-.904,.879*s,.391),.054,color,7)
        g.rod((-tail,.879*s,1.368),(-.904,.879*s,1.368),.037,'Steel',6)
        for i in range(12):
            xx=-tail+i*(tail-1)/11
            g.rod((xx,.879*s,.102),(xx,.879*s,1.391),.033,'Steel',6)
    g.box((-tail*.5,0,.155),(tail,2.049,.233),color)
    h=1.62 if heavy else 1.213
    g.rod((.3,0,h),(L,0,h),.084,color,8)
    n=max(6,int(L*.66))
    for k in range(n):
        p1=L*k/n;p2=L*(k+1)/n
        xm=(p1+p2)*.5
        for s in (-1,1):
            g.rod((p1,s*Y,.027),(xm,0,h),.046,color,6)
            g.rod((xm,0,h),(p2,s*Y,.027),.046,color,6)
            g.rod((p1,s*Y,.027),(p2,-s*Y,.027),.033,color,5)
        g.rod((p1,Y,0),(p1,-Y,0),.041,color,5)
    g.box((L-.216,0,.372),(.429,1.519,.773),color)
    for s in (-1,1):
        for j in range(5):
            x0=-tail+.508+j*.638
            g.box((x0,s*.581,-.283),(.588,1.126,2.867),'a69f8f' if j%2 else '8e8879')
            g.box((x0,s*.581,1.188),(.217,.325,.119),'Steel')
    g.box((-tail*.479,0,.701),(2.554,1.482,.883),'Steel')
    for j in range(12):
        g.rod((-tail*.49-.114*j,-.816,.688),(-tail*.49-.114*j,.814,.688),.046,'Cable',6)
    g.box((.271,-1.388,.832),(2.516,1.533,2.229),'Cream' if not old else color)
    g.box((.47,-1.394,1.128),(2.273,1.622,1.497),'Glass')
    g.box((.499,-1.391,1.969),(2.557,1.841,.158),color)
    for u in [-.638,.642,1.594]:
        g.box((u,-2.211,1.148),(.073,.114,1.526),'Steel')
    g.box((.75,-1.45,-.383),(3.459,1.779,.145),color)
    g.rod((-.836,-.919,apex-1.533),(0,-.144,apex+.244),.039,'Steel',6)
    beacon=mat('Obstacle • red','d02d16',.261,.03,1.593)
    g.sphere((0,0,apex+.153),(.134,.134,.161),beacon,8,5)
    g.sphere((L-.261,0,.936),(.112,.116,.14),beacon,8,5)
    g.make('Ploma i contrapès',cat,a,b,parent=swivel)
    if controls is None:
        controls=[]
        for f in range(max(1,a-1),min(b+6,1447),3):
            ph=T*(f-a)/period
            t=.5-.5*cos(ph*1.147-.24)
            rot=az+span*sin(ph+.31)+.169*sin(ph*2.112+.515)
            R0=L*(.261+.535*(.5-.5*cos(ph*.774+.695)))
            hook=zslew(f)-(5.697+min(H*.431,33.37)*t)
            controls.append((f,rot,R0,hook,-.623*rot+.108*sin(ph*1.74)))
    # Interpolate at integer samples, deriving line drop from the hook. Motion blur reads both transforms.
    anim(swivel,'rotation_euler',[(f,q) for f,q,d,h,k in controls],index=2)
    crab=empty('Carretó',cat)
    crab.parent=swivel
    anim(crab,'location',[(f,d) for f,q,d,h,k in controls],index=0)
    g=Geo()
    g.box((0,0,-.136),(1.363,Y*2+.344,.281),color)
    for u in (-1,1):
        for v in (-1,1):
            g.rod((u*.459,v*Y-.114,-.053),(u*.459,v*Y+.114,-.053),.17,'Steel',10)
    g.make('Trolley',cat,a,b,parent=crab)
    g=Geo()
    for u in [-1,1]:
        for v in [-1,1]:
            g.cyl(.148*u,.087*v,-1,0,.0295 if not heavy else .0376,'Cable',6)
    wires=g.make('Cable • variable height',cat,a,b,parent=crab)
    anim(wires,'scale',[(f,max(.27,zslew(f)-h)) for f,q,d,h,k in controls],index=2)
    hook=empty('Ganxo',cat);hook.parent=crab
    anim(hook,'location',[(f,h-zslew(f)) for f,q,d,h,k in controls],index=2)
    anim(hook,'rotation_euler',[(f,k) for f,q,d,h,k in controls],index=2)
    g=Geo()
    g.rod((0,-.086,0),(0,.086,0),.184,'Steel',12)
    for u in [-1,1]:
        g.box((0,u*.139,-.062),(.482,.097,.632),color)
        for j in range(3):g.beam((-.223,u*.196,-.295+j*.169),(.223,u*.196,-.114+j*.169),.074,.013,'292826')
    g.rod((0,0,-.19),(0,0,-.593),.087,'Steel',8)
    ringfv(g,0,0,-.663,.167,.059,'Steel',12,1.113)
    g.make('Pasteca i ganxo',cat,a,b,parent=hook)
    if load:
        g=Geo()
        for u in [-1,1]:
            g.rod((0,0,-.761),(1.218*u,0,-1.971),.031,'Cable',7)
            for v in [-1,1]:
                g.rod((1.171*u,0,-2.01),(u*1.186,v*.505,-pendant),.024,'Cable',6)
        g.box((0,0,-1.99),(2.783,.247,.266),color)
        g.box((0,0,-pendant-.221),(2.84,1.174,.651),LIT if not old else 'Formwork')
        g.make('Eslingues i palet',cat,a,b,parent=hook)
    return hook
def rig_controls(foot,points):
    # Input absolute target rotations. Unwrap to avoid a full turn at ±π.
    result=[];p=None
    for fr,x,y,z,ang in points:
        d=hypot(x-foot[0],y-foot[1])
        a=atan2(y-foot[1],x-foot[0])
        if p is not None:a=p+((a-p+pi)%T-pi)
        result.append((fr,a,d,z,ang-a));p=a
    return result
def braced(cat,foot,target,z,start,end):
    g=Geo()
    p,q=V((foot[0],foot[1],z)),V((target[0],target[1],z))
    u=(q-p).normalized().cross(V((0,0,1)))
    for s in (-1,1):
        g.beam(p+u*s*1.161,q+u*s*3.913,.424,.487,'Steel')
        g.beam(p+u*s*1.161,q-u*s*.77,.295,.328,'Steel')
    g.box(p,(3.166,3.198,.644),'Steel')
    g.make('Arriostrament',cat,start,end)


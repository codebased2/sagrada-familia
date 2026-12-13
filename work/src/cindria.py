"""Timber centres below the former apse sanctuary, and shoring in the ambulatory."""
from assembly import *
from performance import play,pailbridge
from envellit import oak
from random import Random
def grade(c,start,laid,left,right,k,main,index):
    # Foot points at the ribs themselves, including the compression block between
    # shoring and the lower of the two edge plates. The same arc is in assembly.rib.
    axis=math.acos(.65/1.65)
    rng=Random(index*174+91 if main else int(left.x*63+left.y*177))
    a0=start-10
    g=c(a0,None,0,laid+6,0)
    def contact(u,v,t):
        p=u.lerp(v,(1-cos(axis*t))*1.65)
        p.z=blend(u.z,v.z,sin(axis*t)/sin(axis))-(.424 if main else .337)
        return p
    def xy(p,z):return (p.x,p.y,z)
    tangent=V((k.y-left.y,left.x-k.x,0.)).normalized()
    f=[contact(left,k,t) for t in ([.249,.481,.711,.883] if main else [.379,.738])]
    for i,p in enumerate(f):
        h=.487 if main else .31
        g.rod((p.x+.042,p.y-.06,-10.013),p,.105 if main else .073,'Timber',7,.086 if main else .064)
        g.beam(p-tangent*h,p+tangent*h,.126,.164,'Formwork')
        g.box((p.x,p.y,p.z+.108),(.263,.279,.102),'Timber')
        if i:
            for dz in [-6.19,-3.83,-2.387] if main else [-7.01,-4.629]:
                if dz+.44<min(p.z,f[i-1].z):
                    g.rod(xy(f[i-1],dz),xy(p,dz+.113),.056,'Formwork',6)
            if main:
                g.rod(xy(f[i-1],-5.4),p,.068,'Timber',6)
                g.rod(xy(p,-6.19),xy(f[i-1],-4.129),.061,'Timber',6)
                g.beam(f[i-1]-V((0,0,.786)),p-V((0,0,.084)),.098,.117,'Timber')
        if main and i>0:
            for side in [-1,1]:
                g.rod(xy(p,p.z-.82),p+tangent*(.391*side),.052,'Timber',6)
                for j in range(2):
                    g.hoop(p.x,p.y,p.z-.122-.039*j,.129,.022,'Rope',10,4)
    if main:
        g.rod(xy(f[-1],-1.881),k-V((0,0,.56)),.104,'Timber',7)
    for sign in (-1,1):
        points=[contact(left,k,i/16)+tangent*(sign*.119)+V((0,0,.137)) for i in range(17)]
        for u,v in zip(points,points[1:]):g.beam(u,v,.084,.217 if main else .154,'Formwork')
    # Cut a thin parting joint between consecutive voussoirs. Their outer
    # half-round moulding continues up to each joint, including the crown.
    materials=[CUT,EARLY] if not main else [DRESSED[0],DRESSED[1],CUT,DRESSED[4]]
    count=14 if main else 6
    for i in range(count):
        f0=(i+.012)/count;f1=(i+1.-.012)/count
        g=c(start-3+round(5*i/(count-1)),drop=.07)
        rib(g,left,k,.293 if main else .18,rng.choice(materials),f0,f1,3,radius2=.082 if main else .051)

def cierres(cat,points):
    # Continuous timbers up from the floor and a braced collar before the
    # thirteen radial ribs meet. The centre is propped until the keystone holds.
    rng=Random(811)
    c=Course('Cíndria • puntals i lligades',cat,finish=165)
    base=(0,23.5,0)
    poles=[(-.48,-.465),(.482,-.465),(.482,.464),(-.48,.464)]
    for j,(x,y) in enumerate(poles):
        g=c(117+j,base,drop=0)
        g.rod((x,y,-10.071),(x*.97,y,.291),.114,'Timber',8)
        g.box((x,y,-9.944),(.671,.459,.131),'Formwork')
        x1,y1=poles[(j+1)%4]
        for i in range(5):
            z=-9.703+i*1.966
            g=c(119+j+.426*i,base,drop=0)
            g.beam((x,y,z),(x1,y1,z+.003),.139,.157,'Timber')
            g.rod((x,y,z),(x1,y1,z+1.942),.064,'Timber',5)
    g=c(124,base,drop=0)
    for i in range(4):g.box((0,(i-1.5)*.32,.296),(1.788,.308,.208),'Formwork')
    g.cyl(0,0,.369,.49,.613,'Timber',14)
    # A radial gallery at shoulder height beneath the principal vault bays.
    vec=[atan2(p[1]-23.5,p[0])%T for p in points]
    for i,a in enumerate(vec):
        b=vec[(i+1)%len(vec)]
        if b<a:b+=T
        arrival=117+round(abs(3-i)*.9)
        z=-1.858-.311*(i%4==2)
        end=163+(i%4)
        def pt(r,t,h):return polar(0.,23.5,h,r,t)
        for rr in (2.316,4.331):
            g=c(arrival,None,0,end+2,0)
            p0=pt(rr,a,-10.025);top=pt(rr,a,z+.066)
            g.rod(p0,top,.09,'Timber',6)
            for zz in [-7.703,-5.036,-3.112,z]:
                g.rod(pt(rr,a,zz),pt(rr,b,zz),.079,'Timber',6)
            g.rod(pt(rr,a,-6.376),pt(rr,b,z),.062,'Timber',5)
            g.rod(pt(rr,a,-8.316),pt(rr,b,-5.397),.071,'Formwork',6)
            g.beam(pt(2.047,a,z),pt(4.627,a,z),.169,.141,'Timber')
            g.beam(pt(2.047,b,z),pt(4.627,b,z),.169,.141,'Timber')
        for j in range(8):
            r=2.311+j*.281
            g=c(arrival+1+round(j*.271),None,0,end,0)
            g.beam(pt(r,a-.011,z+.109),pt(r,b+.011,z+.109),.269,.082,'Formwork')
        if i in [1,3,5,7,9,11]:
            f=arrival+4
            e=[0,137,0,135,0,139,0,143,0,146,0,145][i]
            rx=(a+b)*.5
            # Tangential bearing toward the live rib. Real lifts and stoops
            # timed to the arrival of its upper courses.
            rp=3.226 if i!=3 else 3.592
            alpha=rx-pi*.5+(.61 if i%4==1 else -.58)
            ox,oy,oz=pt(rp,rx,z+.15)
            label=['cduckcycle','clift','cstrike'][i%3]
            if e-f>4:
                ob,data=play(cat,(ox,oy,oz),alpha,label,rng.uniform(1.591,1.771),f,e,f-1,e-f+1,False,rng.choice(['644a32','76624a','4a4640','6c6855']),costume=i%5)
                if label=='clift':pailbridge(cat,ob,data,f-1,e-f+1,f,e)
            for j in range(4):
                g=c(arrival+3+j%2,None,0,e+3-j,0)
                x,y,z1=pt(2.379+(j%2)*.321,rx,z+.254+j//2*.164)
                g.roughblock(x,y,z1,.241,.414,.164,.013,rng.choice(DRESSED),.011,rx)
    c.build()
def finished(c,cat):
    """Carried haunches and thin pavement laid in staggered concentric courses."""
    rng=Random(1044)
    for j in range(11):
        r=j*.768;r1=r+.768
        n=2+3*j
        for i in range(n):
            a=i*pi/n;b=(i+1)*pi/n;mid=(a+b)/2
            source=162+round((10-j)*.476+2.67*(.5+.5*cos(mid))+.74*sin(5.32*mid+j*.26)+.346*sin(i*2.32))
            # low wedge above the infill. Dry joints and two different bedding depths
            g=c(source,drop=.073)
            g.sector(0,Y0,a,b,max(.001,r),r1,.973,1.297,'Mortar',3)
            g=c(source+1+(i%6==0),drop=.064)
            z=1.499+rng.uniform(-.006,.008)
            g.sector(0,Y0,a+.006/max(.2,r1),b-.006/max(.2,r1),r+.004,r1-.005,1.287,z,rng.choice([CUT,CUT,EARLY,DRESSED[1],DRESSED[4],DRESSED[6]]),4)
    for i,(a,b) in enumerate([(1.13,1.68),(.326,.826),(2.371,2.818)]):
        f=156+2*i;e=172+i
        p=aps_xy(9.167,a,.079);q=aps_xy(9.234,b,.081)
        from pedrera import move
        move(cat,p,q,'cwalk',1.69+.033*i,f,e,cap=['615b4b','7f5a44','655133'][i],costume=i+1)
    for i,(a,r,f,e) in enumerate([(1.31,7.276,160,166),(2.51,6.07,158,166),(2.293,6.317,168,190),(.752,6.51,169,194),(1.321,4.793,170,192)]):
        z=1.513 if f>=168 else 1.249
        who=['clift','cduckcycle','clook','clift','csweepcycle'][i]
        ob,data=play(cat,aps_xy(r,a,z),a-pi*.5,who,1.692+.039*(i%3),f,e,f-3,e-f+3,False,'644b38',costume=(i+2)%6)
        if who=='clift':pailbridge(cat,ob,data,f-3,e-f+3,f,e)
    for i in range(7):
        a=(i+.26)*pi/7
        for j in range(4):
            x,y,z=aps_xy(7.683+(j%2)*.346,a,1.594+(j//2)*.23)
            g=c(165+i%2+j//2,None,0,174+i+j,.09)
            g.roughblock(x,y,z,.299,.512,.208,.013,rng.choice(DRESSED),.009,a)

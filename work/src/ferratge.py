"""Dorsal attachment, steel gate, locking sleeve, webbing, identification
flag, and energy-absorbing lanyard. Custom shape keys in the wearer's frame.
"""
from common import *
from mathutils import Vector as V
def build(p,sign,h,collection):
    zinc=mat('Dorsal • acer setinat','b1aaa1',.328,.839)
    polish=mat('Dorsal • acer polit','d4d5d1',.216,.82)
    blue=mat('Dorsal • acer pavonat','393a3d',.372,.713)
    black=mat('Dorsal • poliuretà','27282a',.62,.082)
    carbon=mat('Dorsal • poliamida','46464a',.77,.0)
    thread=mat('Dorsal • fil','90846c',.8)
    saffron=mat('Dorsal • Poly','dd8f23' if sign>0 else 'c14717',.61,.07)
    ruby=mat('Dorsal • virolla','bc3916' if sign>0 else '237f88',.277,.551)
    ivory=mat('Dorsal • tinta','d7cdb3',.694)
    nylon=mat('Dorsal • Kernmantel','b78834' if sign>0 else '892a20',.718)
    seq=p['co'];body=int(p['body']);parts=[]
    X=V((1,0,0));Y=V((0,1,0));Z=V((0,0,1))
    def cintes(seq):
        # Derive a moving local basis from the two webbing centrelines.
        parts=[]
        for j in (body,body+888):
            strip=seq[j:j+392].reshape(49,8,3)
            parts.append(strip[:,3:5].mean(1))
        a,b=parts
        center=V((a[25]+b[25])*.5)
        v=V(a[28]+b[28]-a[21]-b[21]).normalized()
        x=V(a[28]-a[22]+b[22]-b[28]).normalized()
        y=v.cross(x).normalized()
        x=y.cross(v).normalized()
        if y.y<0:x.negate();y.negate()
        return center,x,y,v
    for j,c in enumerate(seq):
        g=Geo()
        A,x,y,z=cintes(c)
        def P(i,k,l):return A+(x*i+y*k+z*l)/h
        def pos(i,k,l):return P(.001*i,.001*k,.001*l)
        def line(pts,r,M,closed=False,n=9):
            g.pipe([pos(*q) for q in pts],r*.001/h,M,n,closed)
        def belt(xc,yc,zc,w,d,H,M):
            loops=[[pos(xc+u*w,yc+v*d,zc+t*H) for u,v in ((-.45,-.5),(.45,-.5),(.5,-.25),(.5,.25),(.45,.5),(-.45,.5),(-.5,.25),(-.5,-.25))] for t in (-.5,.5)]
            g.strip(loops,M)
        # A broad moulded spreader at the crossing, with relief, fasteners and
        # two folded tape loops. Distances below in mm, not scene units.
        corners=[(-43,-32),(-39,-44),(-20,-46),(0,-37),(20,-46),(39,-44),(43,-32),(34,0),(41,34),(35,42),(20,45),(0,38),(-20,45),(-35,42),(-41,34),(-34,0)]
        g.strip([[pos(i*scale,o,k*scale) for i,k in corners] for o,scale in [(0,.93),(5,1.),(9,1.),(10,.935)]],black)
        line([(i*.891,10,k*.891) for i,k in corners],1.,carbon,True)
        belt(0,13,-3,60,8,51,black)
        for side in [-1.,1.]:
            for v in [-1.,1.]:
                i=27*side;k=29*v
                g.rod(pos(i,9,k),pos(i,12.6,k),.0031/h,zinc,12)
                g.rod(pos(i,12.2,k),pos(i,12.97,k),.0014/h,blue,6)
            # Stainless retaining guides with one edge under the strap.
            line([(side*38,2,29),(side*45,6,28),(side*50,7,34),(side*38,8,50),(side*29,7,50),(side*24,4,41)],2.83,zinc)
            belt(22*side,18,4,9,8,34,carbon)
            belt(21*side,22,4,3,2,32,saffron)
        belt(0,18,-19,41,5,14,carbon)
        for l in range(6):
            belt(-14+l*5.4,21,-19,3.91,1.2,1.71,thread)
        # Forged D ring tipped outward. Attach the actual oval at the crown.
        angle=.21+.23*sin(.21*j+sign)
        loop=[(-26,17,4),(26,17,4),(29,18,6),(30,19,9)]
        loop+=[(30*cos(t),19+(19+7*angle)*sin(t),9+31*sin(t)) for t in np.linspace(.074,pi-.074,24)]
        loop+=[(-30,19,9),(-29,18,6)]
        line(loop,4.76,polish,True,12)
        belt(0,14,5,33,18,22,black)
        belt(0,24,5,22,2,8,carbon)
        for n in range(4):belt(-7+n*4,25,5,2,1.72,5,ivory if n==2 else black)
        a=pos(-sign*4,39+angle*6,41)
        b=V((-.676*sign,.57,1.714))/h
        # Twist of the gate is relative to the moving lay of the rope.
        axis=((b-a)+V((-.117*sign,.043,-.219))*pi/h).normalized()
        wid=axis.cross(x).normalized()
        if wid.dot(z)<0:wid.negate()
        wid=(.729*wid+.26*z+.013*sign*x).normalized()
        wid=(wid-wid.dot(axis)*axis).normalized()
        side=axis.cross(wid)
        def hook(k,l,q=.0):return a+(k*axis+l*wid+q*side)*(.001/h)
        outline=[]
        for t in np.linspace(1.54,4.769,14):
            outline.append(hook(14+25*cos(t),24*sin(t)))
        for t in np.linspace(-1.607,1.606,13):
            outline.append(hook(78+20*cos(t),18*sin(t)-5))
        g.pipe(outline,.00483/h,zinc,11,True)
        lo=hook(21,22.6);hi=hook(67,14.3)
        g.rod(lo,hi,.00627/h,polish,12)
        g.rod(lo.lerp(hi,.064),lo.lerp(hi,.756),.00828/h,ruby,14)
        for k in range(7):
            u=.153+.079*k
            g.rod(lo.lerp(hi,u),lo.lerp(hi,u+.037),.00886/h,blue if k==5 else ruby,14)
        g.rod(hook(68,14,-7),hook(68,14,7),.00437/h,blue,9)
        # Thimbled eye slips over the end of the steel clip.
        eye=[hook(107+22*cos(t),-5,13*sin(t)) for t in circle(25)]
        g.pipe(eye,.0059/h,nylon,11,True)
        for k in [0,1]:
            g.rod(hook(103,-5,(-1 if k else 1)*12),hook(151,-5,(-1 if k else 1)*3),.00595/h,nylon,10)
        g.rod(hook(127,-5),hook(171,-5),.00906/h,black,13)
        for t in (131,138,146,154):g.rod(hook(t,-5),hook(t+2,-5),.00977/h,carbon if t!=154 else saffron,12)
        q=hook(165,-5)
        # Recover the actual point of the scaffold portal as the body sways.
        pth=[];s1=[];s2=[];s3=[]
        prev=wid.copy()
        for i in range(122):
            t=i/121.
            d=V((-.092*sign,.071,-.204))+(x*.011+y*.013)*sin(5*t+j*.207)
            L=q.lerp(b,t)+d*(sin(t*pi)/h)
            fwd=(b-q+d*pi*cos(t*pi)/h).normalized()
            up=(prev-fwd*prev.dot(fwd)).normalized();prev=up
            normal=fwd.cross(up)
            pth.append(L)
            for k,array in enumerate((s1,s2,s3)):
                ph=2*pi*(21*t+k/3.)
                array.append(L+(normal*cos(ph)+up*sin(ph))*.00521/h)
        g.pipe(pth,.0058/h,nylon,9)
        g.pipe(s1,.00079/h,thread,4)
        g.pipe(s2,.00072/h,black,4)
        g.pipe(s3,.00076/h,saffron,4)
        g.rod(b,b-X*.025*sign,.013/h,zinc,10)
        # Small loop-bound care marking on one shoulder. Silk screen flashes
        # in profile, no floating text or sticker in front of the garment.
        kk=body+(888 if sign<0 else 0)
        curve=c[kk:kk+392].reshape(49,8,3);u0=34 if sign<0 else 33
        def label(a,t):
            i=int(t);r=t-i
            lo=V(curve[i,1]).lerp(V(curve[i,6]),a)
            hi=V(curve[i+1,1]).lerp(V(curve[i+1,6]),a)
            return lo.lerp(hi,r)+Y*.0028
        for k in range(u0,u0+4):
            g.panel([label(u,t) for u,t in [(0,k),(1,k),(1,k+1),(0,k+1)]],carbon)
        for i,l in enumerate([.56,.33,.71,.46,.687,.288]):
            t=u0+.58+i*.441
            g.rod(label(.15,t)+Y*.0005,label(.15+l,t)+Y*.0005,.000401,ivory,4)
        parts.append(g)
    ob=parts[0].make('Assegurança • mosquetó i corda',collection)
    for j,g in enumerate(parts):
        assert len(g.v)==len(parts[0].v) and g.mi==parts[0].mi,(len(g.v),len(parts[0].v))
        k=ob.shape_key_add(name='Cinta · %d'%(1179+j),from_mix=False)
        if not j:ob.data.shape_keys.use_relative=False
        k.data.foreach_set('co',np.asarray(g.v,dtype='f').ravel());k.interpolation='KEY_LINEAR'
    sk=ob.data.shape_keys
    anim(sk,'eval_time',[(1179,sk.key_blocks[0].frame),(1202,sk.key_blocks[-1].frame)])
    return ob

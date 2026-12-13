"""Topmost crew. Each actor carries a CMU pose track, hard hat, gloves,
worn jacket, reflective stripes, double lanyard or harness, and an articulated
head. They are an interpretation of the work, not portraits of site personnel.
"""
from ajust import *
from bastida_alta import protective
from mathutils import Matrix,Quaternion
PEOPLE=CT+'/28   Muntadors a la coberta'
COS=PEOPLE+' / Personal'
DISGUISE=[('283141','203249','293447','df4d12','e6e6d5'),
          ('242833','e05222','414348','2e2621','ecebdd'),
          ('272929','344451','182530','e79733','eaf1ee'),
          ('2e2f35','66964a','192633','dadd31','bcdb29'),
          ('3d4246','b95136','35302a','d37c25','ed6f2e'),
          ('373b46','38403b','1c2531','ec4917','fff5db'),
          ('2d3438','aeb832','313439','48332b','ccdb34'),
          ('1c2938','1f5092','183376','d97031','f4f1de'),('25272d','304f8f','1c386a','b34614','eae6de')]
@lru_cache(None)
def vest(style,i):
    colors=DISGUISE[style]
    swatch=(*colors[:3],'4c3627','242126','343437','2d2c29',colors[3],'261e19','c8c8bc','acaaa7')[i]
    name='Equip • roba %d.%d'%(style,i)
    m=mat(name,swatch,.647 if i!=9 else .374,.0 if i!=9 else .321)
    nt=m.node_tree
    bs=nt.nodes['Principled BSDF']
    tex=nd(nt,'ShaderNodeTexCoord',-978,-211)
    n=noise(nt,tex.outputs['Generated'],18.121,-766,154,4,.719,.136)
    tint=ramp(nt,n,[(.22,'1c1817'),(.403,swatch),(.626,swatch),(.793,'a3907a')],-541,356)
    creases=nd(nt,'ShaderNodeAttribute',-522,8);creases.attribute_name='Plec'
    edge(nt,mix(nt,tint,creases.outputs['Fac'],'MULTIPLY',.922,-268,371),bs.inputs['Base Color'])
    bs.inputs['Sheen Weight'].default_value=.147
    return m
def keep(ob,cat):
    for c in list(ob.users_collection):c.objects.unlink(ob)
    group(cat).objects.link(ob)
def crew(p,ang,label,height,arrive,leave,seed,guiding=None):
    actor=np.load(BASE/'guests'/'altura'/(label+'.npz'))
    who='Muntador %02d • '%(seed+1)+label
    cat=COS
    style=(seed*17+4)%7
    seq=actor['co'];j=len(seq)
    tag=(seed*7+4)%j
    # Oscillate the original non-looping poses without a jump at the seam.
    def tracks(t):
        speed=.641+.247*(1.+sin(seed*2.391))
        t=tag+(t-arrive)*speed
        a=(t/(j-1.))%2.
        return (1.-abs(a-1.))*(j-1.)
    source=tracks
    actor=transfer(actor,arrive,leave,seed,source,guiding)
    seq=actor["co"];j=len(seq)
    tracks=lambda t:t-arrive+1
    frames=list(range(arrive-1,leave+1))
    def key(o):
        block=o.data.shape_keys
        block.animation_data_clear()
        anim(block,'eval_time',[(f,tracks(f)*10.) for f in frames])
        keep(o,cat)
    mesh=posed(who,seq,actor['f'],actor['m'],actor['t'],begin=arrive)
    key(mesh);show(mesh,arrive,leave)
    mesh.location=p;mesh.rotation_euler.z=ang;mesh.scale=(height,)*3
    for i in range(11):mesh.data.materials[i]=vest(style,i)
    g=Geo()
    hat(g,False,seed)
    head=g.make('Protecció • '+who,cat,arrive,leave,parent=mesh)
    for i,m in enumerate(head.data.materials):
        if m.name.startswith('Protecció • casc'):
            head.data.materials[i]=mat('Muntador • casc %d'%style,DISGUISE[style][4],.323,.044)
    face=obj('Retrat • '+who,rostres.visage((seed*5+2)%6),cat)
    face.parent=head;show(face,arrive,leave)
    loc=[];rot=[];pr=None
    heads=actor['head'];rot0=actor['rot']
    for f in frames:
        a=tracks(f);i=min(int(a),j-2);u=a-i
        r=Matrix(rot0[i]).to_quaternion().slerp(Matrix(rot0[i+1]).to_quaternion(),u)
        # The riggers look up at the arrival and return to the connection.
        raise0=prop(f,[(1247,-.116),(1254,-.352),(1260,-.187),(1267,.014),(1273,.177),(1280,.16)])
        look=Quaternion((0.,0.,1.),.147*sin(f*.144+seed*4.78))@Quaternion((1.,0.,0.),raise0+.061*sin(f*.166+seed))
        r=look@r
        if pr and r.dot(pr)<0:r.negate()
        pr=r
        loc.append((f,tuple(V(heads[i]).lerp(V(heads[i+1]),u))));rot.append((f,r))
    head.rotation_mode='QUATERNION'
    anim(head,'location',loc);anim(head,'rotation_quaternion',rot)
    # A folded lanyard hooked up at the back, with the swivel and gate.
    grid=[]
    for lo,hi in actor['ring']:
        g=Geo()
        a=V(lo);b=V(hi)
        g.rod(a,b,.008,'Steel',8)
        for d in (-1.,1.):
            last=b
            for i in range(1,13):
                w=i/12.
                P=b.lerp(a,w)+V((d*.024,.026,-.146))*sin(pi*w)
                g.rod(last,P,.005,'Steel',6)
                last=P
        grid.append(g.v)
    f=[(tri[0],tri[i],tri[i+1]) for tri in g.f for i in range(1,len(tri)-1)]
    cord=posed('Cinta • '+who,np.array(grid),np.array(f,dtype='i'),None,None,arrive,mat('Corretja • lona','947447',.61))
    cord.parent=mesh
    key(cord);show(cord,arrive,leave)
    if guiding:
        # Re-sample the captured palm using the identical time transform and
        # basis as the jacket. This is the contact for the guide rope, in world space.
        hand,solveF=guiding
        v0=actor[hand]
        q0=Quaternion((.0,.0,1.),ang)
        palm={}
        for f in frames:
            a0=tracks(f);i=min(int(a0),j-2);u=a0-i
            palm[f]=p+q0@(V(v0[i]).lerp(V(v0[i+1]),u)*height)
        solveF(palm,seed,p)
    return mesh
def rails(g,A,X,z,h,d1,d2,side):
    # Inset mesh on the guard rail, safety kickboard, staggered diagonal
    # scaffolding bridging to the lower platform at the 162 m level.
    y,red,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    scrim=protective()
    def pt(t,b,w=0.):return A*t+X*side*(h+w)+ZZ*(z+b)
    for d in [d1,d1+.841,d1+1.624,d2]:
        g.rod(pt(d,-.248),pt(d,1.414),.033,zinc,9)
        for v in [0.,.527,1.071]:g.rod(pt(d,v-.054),pt(d,v+.054),.044,rail,7)
    for k in range(12):
        a,b=blend(d1,d2,k/12.),blend(d1,d2,(k+1)/12.)
        def drape(t):return pt(t,.116,.017),pt(t,.556,.021+.014*sin(6.18*t)),pt(t,1.119,.017)
        u,v=drape(a),drape(b)
        g.panel([u[0],v[0],v[1],u[1]],scrim)
        g.panel([u[1],v[1],v[2],u[2]],scrim)
    # Wrap the end rail and pinch the mesh tight to each upright.
    for a in range(5):
        def end(x,b):return pt(d2+.011+.026*sin(x*pi),b,-h*x)
        q0=a/5.;q1=(a+1)/5.
        g.panel([end(q0,.116),end(q1,.116),end(q1,1.053),end(q0,1.053)],scrim)
        g.rod(end(q0,1.041),end(q1,1.041),.009,zinc,6)
    for d in (d1+.121,d2-.141):
        p=pt(d,-.104)
        g.rod(p,p-A*.243-ZZ*.437,.044,iron,9)
    g.beam(pt(d1,.063),pt(d2,.063),.051,.148,rust if A.x<0. or X.x*side>0. else zinc)
    for i in range(13):
        p=pt(blend(d1,d2,(i+.113)/13.),.063,.031)
        g.rod(p,p+X*side*.024,.023,rail,6)
def stair(g,A,X,t,z,depth,rng):
    _,red,rust,iron,blue,cobalt,cement,foil,alert,zinc,rail=paint()
    cloth=protective()
    def p(a,b,c):return A*(t+a)+X*(1.862+b)+ZZ*(z+c)
    for a in (-.779,.778):
        for b in (-.453,.453):
            g.rod(p(a,b,-depth-.147),p(a,b,.478),.033,zinc,8)
    for k in range(5):
        h=-depth+k*depth/4.
        for a in (-.776,.776):
            g.rod(p(a,-.451,h),p(a,.451,h),.026,rail,7)
        g.rod(p(-.774,.452,h),p(.774,.452,h),.031,zinc,7)
        if k==4:continue
        step=depth/4.
        s=-1 if k%2==0 else 1
        for l in (-1.,1.):
            g.rod(p(-.772*s,.451*l,h),p(.772*s,.451*l,h+step),.011,iron,7)
            g.beam(p(-.772*s,.38*l,h),p(.772*s,.38*l,h+step),.066,.092,rail)
        for d in range(7):
            v=d/7.;a=blend(-.704*s,.704*s,v)
            g.box(p(a,.0,h+step*v+.034),(.186,.732,.046),zinc if d%4 else iron,atan2(A.y,A.x))
        if rng.random()<.663:
            g.panel([p(a,.473,h+d) for a,d in [(-.772,.0),(.772,.0),(.772,step),(-.772,step)]],cloth)
        g.rod(p(-.772,.442,h+step),p(.772,.442,h),.024,rail,6)


def transfer(src,arrive,leave,seed,keys,lead):
    # A short step into the hoist or away from the sling. Anchor the sole
    # that bears weight, bend the knee in swing and shift the centre of mass.
    frames=list(range(arrive-1,leave+1))
    def sample(x):
        v=np.array([keys(t) for t in frames])
        l=np.floor(v).astype(int);u=np.minimum(l+1,len(x)-1)
        w=(v-l).astype('f').reshape((-1,)+(1,)*(x.ndim-1))
        return (x[l]*(1.-w)+x[u]*w).astype('f')
    out={k:src[k] for k in src}
    for key in ('co','head','rot','ring','lhand','rhand'):
        out[key]=sample(src[key])
    forward=seed%3!=0 or bool(lead)
    length=.147 if lead else .122 if seed%4==1 else .057 if seed%4==2 else .093
    length*=1. if forward else -1.
    bias=1. if seed%2 or seed==4 else -1.
    lean=-.063 if lead else -.048 if seed%5!=4 else .027
    f0=arrive+((seed*11+2)%15 if arrive>=1250 else (seed*5+3)%9)
    dt=9.26 if length>.09 else 8.61
    def ease1(t):
        u=np.clip(t,.0,1.);return u*u*(3.-2.*u)
    for m,f in enumerate(frames):
        u=(f-f0)/dt
        a=ease1(u)
        b=ease1((u-.81)*.967)
        push=ease1((u+.39)*.693)
        body=a*.63+b*.37
        sway=-bias*.039*sin(pi*clamp(u+.32))+bias*.035*sin(pi*clamp(u-.52))
        toward=ease1((u-.074)*.787)-.51*ease1((u-1.17)*.841)
        def displacement(x,w):
            # The soles are assigned to a side in the pre-step pose. The
            # pelvis carries the lateral weight transfer, the head anticipates it.
            s=ease1((bias*x+.011)/.032)
            hip=ease1((w-.047)/.449)
            lift=(np.sin(pi*(s*a+(1.-s)*b)))
            shin=ease1((.366-w)/.196)
            dx=sway*hip*(1.-.311*ease1((w-.67)/.267))
            stride=(s*a+(1.-s)*b)*(1.-hip)+hip*body
            dy=-length*stride+lean*ease1((w-.391)/.443)*toward
            dy-=.037*lift*np.exp(-((w-.266)/.121)**2)
            dz=.0327*lift*shin-(.0149*sin(pi*a)+.019*sin(pi*b)+.0173*toward)*hip
            return np.stack([dx,dy,dz],axis=-1)
        for k in ['co','head','ring','lhand','rhand']:
            v=out[k][m]
            v+=displacement(v[...,0],v[...,2])
    return out


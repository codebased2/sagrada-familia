"""Timeline poses for the working floors and processions.
Motion derived from Carnegie Mellon Graphics Lab data in guests/poses.
Absolute keys keep the mix local to the adjacent two samples. Units in statures."""
from company import *
import rostres
@lru_cache(72)
def samples(label):
    a=np.load(BASE/'guests'/'poses'/(label+'.npz'))
    return {k:a[k] for k in a.files}
def cylinder(pts):
    if pts:
        for c in pts:
            c.modifiers.new('CYCLES')
def repeat(ob,props):
    for cu in channels(ob):
        if cu.data_path in props:cu.modifiers.new('CYCLES')
@lru_cache(None)
def performance(label,phase,duration,loop,costume):
    a=samples(label);xyz=a['co'];count=len(xyz)
    who=str(a['actor'])
    if label in ('cseat','creceive','cpush','crebedor'):
        from indians import sastre
        me,xyz=sastre(label)
    else:me=asset(who)[0].copy()
    if label not in ('cseat','creceive','cpush','crebedor') and costume is not None and who in (SAPPER,'mestre'):
        from linen import dress
        dress(me,who,costume)
    if label not in ('cseat','creceive','cpush','crebedor') and rostres.use(label) and who=='mestre':
        xyz=rostres.base_garment(me,who,xyz)
    me.name='Coreografia • '+who+' / '+label+' • CMU '+str(a['take'])
    cat=D.collections.new('Motion source • '+label)
    tmp=obj('Muntatge • '+label,me,cat)
    # The skin is solved offline per pose rather than with runtime drivers.
    for i,q in enumerate(xyz):
        k=tmp.shape_key_add(name='%s   %02d'%(label,i),from_mix=False)
        if i==0:me.shape_keys.use_relative=False
        k.data.foreach_set('co',q.astype('f',copy=False).ravel())
        k.interpolation='KEY_LINEAR'
    sk=me.shape_keys
    anim(sk,'eval_time',[(phase,sk.key_blocks[0].frame),(phase+duration,sk.key_blocks[-1].frame)])
    if loop:repeat(sk,['eval_time'])
    D.objects.remove(tmp,do_unlink=True);D.collections.remove(cat)
    return me
def wardrobe(label,beard,cap,scarf=None):
    g=Geo()
    if rostres.use(label):
        rostres.boina(g,cap,scarf if label!='cpush' else None)
        if label=='cpush':
            # Folded cotton kerchief fills the recess behind the portrait.
            dark=rostres.wool('50322c')
            stripe=rostres.wool('695042')
            def band(t,j):
                rr=.0435+.0015*j+.00175*cos(j*1.91+sin(t)*2)+.0023*sin(5*t-.46*j)
                return (rr*cos(t),.019+.0018*j+rr*1.019*sin(t),-.067-j*.0039+.005*sin(t+.13*j)+.0021*cos(3*t+.283*j))
            g.strip([[band(t,j) for t in circle(48)] for j in range(10,-1,-1)],dark,True,True,True)
            for j in [1,3,7]:
                g.pipe([band(t,j) for t in circle(48)],.00068,stripe,5,True)
        return g
    if cap:
        g.sphere((.0,.011,.047),(.0642,.0734,.039),cap,16,8)
        g.sphere((0,-.049,.039),(.0541,.0571,.008),cap,15,6)
        g.cyl(0,.011,.085,.088,.007,cap,6)
        g.lathe(0,.009,[(.029,.0636),(.036,.0644),(.042,.0627)],cap,16)
    if scarf:
        g.sphere((0,.023,-.093),(.068,.071,.026),scarf,16,8)
    if beard:
        g.sphere((0,-.049,-.043),(.043,.037,.037),beard,12,9,.156)
    return g
def play(cat,p,ang,label,height,start,end,phase=None,duration=None,loop=False,cap=None,parent=None,walk=None,scarf=None,beard=None,costume=0):
    a=samples(label)
    if phase is None:phase=start
    if duration is None:duration=end-start
    if walk is not None:
        r=(V(walk)-V(p)).length
        duration=(end-start)*float(a['period'])*height/max(.012,r)
        ang=atan2(walk[0]-p[0],p[1]-walk[1]);loop=True
    me=performance(label,phase,duration,loop,costume)
    o=obj('Ofici • '+label+' / '+str(a['take']),me,cat)
    if parent:o.parent=parent
    o.location=p;o.scale=(height,)*3;o.rotation_euler.z=ang
    if walk is not None:anim(o,'location',[(start,p),(end,walk)])
    show(o,start,end)
    real=rostres.use(label) and str(a['actor'])=='mestre'
    if real or cap or scarf or beard:
        g=wardrobe(label,beard,cap,scarf)
        if not(cap or scarf) and real:
            hat=empty('Roba • '+label,cat);hat.parent=o
        else:
            hat=g.make('Roba • '+label,cat,start,end,parent=o)
        if real:
            head=obj('Seguidor • '+label,rostres.visage(rostres.number(label,costume)),cat)
            head.parent=hat;show(head,start,end)
        hat.rotation_mode='QUATERNION';loc=[];rot=[];q0=None
        for j,pt in enumerate(a['head']):
            f=phase+(duration*j/(len(a['head'])-1))
            q=Matrix(a['headrot'][j]).to_quaternion()
            if real:
                before=q.copy()
                q=rostres.aim(label,j,len(a['head']),q)
                pivot=V((-.0015,-.003,-.063))
                pt=V(pt)+(before@pivot)-(q@pivot)
            if q0 and q.dot(q0)<0:q.negate()
            q0=q
            loc.append((f,V(pt)));rot.append((f,q))
        anim(hat,'location',loc);anim(hat,'rotation_quaternion',rot)
        if loop:repeat(hat,['location','rotation_quaternion'])
    return o,a
def pailbridge(cat,o,a,phase,duration,begin,end,material='Formwork',d=.287):
    # A low timber mortar tub carried in both hands.
    g=Geo()
    for s in [-1,1]:
        g.box((s*.142,0,0),(.014,.214,.135),material)
        g.box((0,s*.101,0),(.276,.019,.136),material)
        for j in range(5):g.box((0,s*.098,-.063+j*.028),(.281,.026,.007),'Timber')
        g.box((s*.167,.002,.011),(.054,.038,.024),'Timber')
    g.box((0,0,-.057),(.269,.187,.019),material)
    g.box((0,0,-.019),(.27,.179,.017),'b5a382')
    ob=g.make('Pastera de morter',cat,begin,end,parent=o,bevel=.0029)
    centres=(a['lhand']+a['rhand'])*.5
    q=a['lhand']-a['rhand']
    j0=int(centres[:,2].argmin())
    loc=[];rot=[]
    for i,p in enumerate(centres):
        f=phase+duration*i/(len(centres)-1)
        j=max(i,j0)
        pt=V(centres[j]);pt.z=.0675+max(0.,pt.z-centres[j0,2])
        loc.append((f,pt));rot.append((f,atan2(q[j,1],q[j,0])))
    anim(ob,'location',loc);anim(ob,'rotation_euler',rot,index=2)
    return ob
def move(cat,p,q,label,height,a,b,cap=None,**more):
    return play(cat,p,0,label,height,a,b,walk=q,cap=cap,**more)[0]

"""Small articulated ensembles for working floors, rigging crews and streets."""
from castlib import *
VEST='man-in-waistcoat'
WORK='construction-worker-character'
WOMAN='female-construction-worker'
GREEN='gardener-character'
PULL='man-pulling-a-rope'
SAPPER='carpenter-character'
def soft(v,a,b):
    x=np.clip((v-a)/(b-a),0.,1.)
    return x*x*(3-2*x)
def pivot(pt,yc,zc,amount,weight):
    a=amount*weight;y=pt[:,1]-yc;z=pt[:,2]-zc
    c=np.cos(a);s=np.sin(a)
    pt[:,1]=yc+y*c-z*s;pt[:,2]=zc+y*s+z*c
def rotatez(pt,xc,yc,angle):
    x=pt[:,0]-xc;y=pt[:,1]-yc
    pt[:,0]=xc+x*np.cos(angle)-y*np.sin(angle)
    pt[:,1]=yc+x*np.sin(angle)+y*np.cos(angle)
def deform(name,role,phi,vertices,reach=0):
    xyz=vertices.copy();x,y,z=vertices.T
    if role=='trot':
        # Offset the fore/hind hoof cycles, with a small lift in the swing phase.
        for ft,zc,rad in [(-.545,.665,.115),(.078,.543,.091)]:
            a=phi+(0. if ft<0 else pi*.58)
            fore=soft(z,.686,.39)*soft(abs(y-ft),.15,.065)
            if ft>0:fore*=soft(abs(x),.30,.19)
            offset=np.where(x>=0,0.,pi)
            c=np.cos(a+offset);s=np.sin(a+offset)
            xyz[:,1]+=fore*s*rad*soft(z,.65,0)
            xyz[:,2]+=fore*np.maximum(0.,c)**1.75*.063
        for yc,zc,r in [(.155,.292,.189),(.686,.337,.264)]:
            mask=(np.hypot(y-yc,z-zc)<r+.014)&(abs(x)>.265)&(z<.59)
            pivot(xyz,yc,zc,-phi*1.74,mask)
        pivot(xyz,-.54,.75,.052*sin(phi*2+.48),soft(-y,.43,.72)*soft(z,.57,.84))
        return xyz
    if role=='tug':
        mask=soft(z,.63,1.03)
        pivot(xyz,.33,.87,-.12*sin(phi),mask)
        xyz[:,1]+=.081*sin(phi)*mask;xyz[:,2]-=.048*cos(phi)*soft(z,.34,.95)
        return xyz
    h=vertices[:,2].max();xyz/=h;x,y,z=(vertices/h).T
    # Alternate stance and recovery with heel lift. In bind pose the face looks along negative Y.
    stride=role in ['walk','basket','haul','usher','push']
    if stride:
        for sign in (-1,1):
            alpha=(phi+(pi if sign==1 else 0.))%T
            phase=alpha/pi
            stance=phase<1
            u=phase%1
            foot=(u-.5) if stance else .5-ease(u)
            lift=0. if stance else sin(pi*u)**1.22
            leg=soft(x*sign,-.012,.029)*soft(z,.536,.407)
            heel=soft(z,.475,.02)
            xyz[:,1]+=leg*(.362*foot*heel-.049*lift*np.sin(np.pi*heel))
            xyz[:,2]+=leg*(.059*lift*soft(z,.455,.083)+.009*abs(foot))
            pivot(xyz,.006,.047,.30*lift*(1-u),leg*soft(z,.12,.04))
            if role in ('walk','usher') and name not in (VEST,'man-in-black-suit'):
                arm=soft(x*sign,.112-.028*soft(z,.56,.75),.132-.019*soft(z,.56,.75))*soft(z,.36,.404)*soft(z,.855,.735)
                pivot(xyz,0,.798,-foot*.84,arm)
        upper=soft(z,.12,.57)
        xyz[:,2]-=(.015+.012*cos(2*phi))*upper
        xyz[:,0]+=sin(phi)*.016*upper
        rotatez(xyz,0,0,cos(phi)*.065*soft(z,.50,.77))
    lean={'stoop':.74,'stone':.42,'chisel':.50,'sweep':.23,'tend':.17,'guide':.16,'basket':.12,'talk':.04,'watch':-.018,'survey':.018}.get(role,.092)
    amt={'stoop':.31,'stone':.21,'chisel':.085,'tend':.15,'sweep':.22,'guide':.062,'watch':.014,'talk':.034,'survey':.016}.get(role,.025)
    phi2=sin(phi)*.8+.2*sin(2*phi+.72)
    bend=lean+amt*phi2
    pivot(xyz,0,.49,bend,soft(z,.435,.623))
    pivot(xyz,-sin(bend)*.36,.49+cos(bend)*.36,-.23*bend+.04*cos(phi+.52),soft(z,.834,.922))
    if role in ('stoop','stone','guide','tend','chisel','sweep'):
        # Transfer weight through the knees and articulate the arm beyond the elbow.
        if role in ('stoop','stone','chisel'):
            xyz[:,2]-=(.092+.023*sin(phi))*soft(z,.08,.52)
            xyz[:,1]-=.079*np.exp(-np.square((z-.27)/.135))
        if name not in (VEST,'man-in-black-suit'):
            for sg in (-1,1):
                arm=soft(sg*x,.113-.021*soft(z,.56,.75),.132-.018*soft(z,.56,.75))*soft(z,.352,.401)*soft(z,.85,.735)
                extension={'chisel':.29+.41*sin(2*phi) if sg<0 else .28,'guide':.915+.086*sin(phi+.56*sg),'tend':.69,'sweep':.18,'stone':.38,'stoop':.24}[role]
                pivot(xyz,-.30*sin(bend),.49+.292*cos(bend),extension,arm)
                if role=='guide':pivot(xyz,-.18,.695,.37,arm*soft(z,.69,.59))
        else:
            xyz[:,1]-=(reach+.038+.031*phi2)*soft(-y,.055,.106)*soft(z,.4,.56)*soft(z,.78,.636)
    if role=='push':
        # His hands close over the centre of the oak handle. The wrist extends from the folded waistcoat pose.
        weight=soft(-y,.032,.089)*soft(z,.465,.55)*soft(z,.697,.625)
        xyz[:,1]-=(.071+.003*sin(phi))*weight
        xyz[:,2]+=(.032+.012*cos(2*phi))*weight
    if role in ('talk','survey','watch'):
        rotatez(xyz,0,0,.255*sin(phi)*soft(z,.82,.95))
        xyz[:,1]-=.019*phi2*soft(-y,.045,.093)*soft(z,.48,.61)*soft(z,.82,.636)
    xyz[:,2]-=min(np.min(xyz[:,2]),.012)
    return xyz*h
@lru_cache(None)
def motion(name,role,period,phase=0):
    me,d,v=asset(name);data=me.copy();data.name='Action • '+role+' / '+name
    cat=D.collections.new('motion • '+data.name);tmp=obj('Animation source: '+role,data,cat)
    count=12 if role in ('walk','trot','basket','usher','haul','chisel','push') else 8
    tmp.shape_key_add(name='Bind')
    for i in range(count):
        k=tmp.shape_key_add(name='Pose %02d • '%(i+1)+role,from_mix=False)
        new=deform(name,role,T*i/count,v);k.data.foreach_set('co',np.float32(new).ravel())
        for dt,val in ((-1,0.),(0,1.),(1,0.)):
            k.value=val;k.keyframe_insert(data_path='value',frame=phase+(i+dt)*period/count)
        # Extend anchors through a full period so the two end poses interpolate without a pause.
        if i>1:
            k.value=0;k.keyframe_insert(data_path='value',frame=phase)
        if i<count-1:
            k.value=0;k.keyframe_insert(data_path='value',frame=phase+period)
        if i==0:
            k.value=1;k.keyframe_insert(data_path='value',frame=phase+period)
            k.value=0;k.keyframe_insert(data_path='value',frame=phase+period-period/count)
            k.value=0;k.keyframe_insert(data_path='value',frame=phase+period+period/count)
            k.value=0;k.keyframe_delete(data_path='value',frame=phase-period/count)
            k.keyframe_delete(data_path='value',frame=phase+period+period/count)
    curves=channels(data.shape_keys)
    for cu in curves:
        for kp in cu.keyframe_points:kp.interpolation='LINEAR'
        cu.modifiers.new('CYCLES')
    D.objects.remove(tmp,do_unlink=True);D.collections.remove(cat)
    return data
def player(cat,p,a=0,role='tend',name=VEST,height=1.72,start=1,end=1441,period=23,phase=0,walk=None,cap=None,parent=None):
    d=asset(name)[1]
    me=motion(name,role,period,phase)
    o=obj(role.capitalize()+' • '+name,me,cat)
    if parent:o.parent=parent
    o.location=p;o.rotation_euler.z=a;o.scale=(height/d[2],)*3
    if walk is not None:
        dist=(V(walk)-V(p)).length
        a=atan2(walk[0]-p[0],-(walk[1]-p[1]));o.rotation_euler.z=a
        anim(o,'location',[(start,p),(end,walk)])
    show(o,start,end)
    if cap is not None and name==VEST:
        g=Geo();h=d[2]
        g.sphere((0,.024,.979*h),(.122,.138,.061),cap,14,6)
        g.sphere((0,-.071,.957*h),(.103,.121,.013),cap,12,5)
        hat=g.make('Wool cap',cat,start,end,parent=o)
        pts=[];rot=[]
        for i in range(13):
            ph=i/12*T
            verts=asset(name)[2]
            v=verts[np.linspace(0,len(verts)-1,550,dtype=int)]
            v=np.vstack([v,[[0,.02,.979*h],[0,.02,.90*h],[0,.02,h]]])
            sampled=deform(name,role,ph,v)
            ca=sampled[-3];cb=sampled[-2];da=atan2(cb[1]-ca[1],ca[2]-cb[2])
            pts.append((phase+period*i/12,tuple(ca-Quaternion((1,0,0),da)@V((0,.024,.979*h)))))
            rot.append((phase+period*i/12,da))
        anim(hat,'location',pts);anim(hat,'rotation_euler',rot,index=0)
        for fc in channels(hat):
            if not fc.data_path.startswith('hide_'):fc.modifiers.new('CYCLES')
    return o
def transit(cat,p,q,a,b,name,h=1.73,role='walk',period=17,**kw):
    # Trim the track: a planted foot should stay nearly fixed for half the gait.
    v=V(q)-V(p);n=2*.362*h*(b-a)/v.length
    if 5.5<n<41:period=round(n)
    return player(cat,p,role=role,name=name,height=h,start=a,end=b,period=period,walk=q,**kw)
def travel(cat,name,p,q,start,end,length,curvature=0):
    angle=atan2(q[0]-p[0],-(q[1]-p[1]))
    ob=put(name,cat,p,angle,start=start,end=end,length=length)
    d=V(q)-V(p)
    side=V((-d[1],d[0],0)).normalized()
    anim(ob,'location',[(start,p),((start+end)*.5,V(p)+d*.5+side*curvature),(end,q)],'BEZIER' if curvature else 'LINEAR')
    if curvature:
        a=atan2(3*curvature,d.length)
        anim(ob,'rotation_euler',[(start,angle+a),(end,angle-a)],index=2)
    return ob


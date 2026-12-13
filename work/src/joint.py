"""Contact mechanics for the block and its crew."""
from company import *
def masonry_bed(cat):
    # Continuous raked bed with a damp edge spreading on impact. Sling gaps remain clear.
    rng=random.Random(621435)
    g=Geo()
    m=pbr('Wet lime • coarse sand','908779','gravel_ground_01',.192,.58,.0067,.452,.739,.0019)
    k=np.load(BASE/'surf/lime2.npz')
    me=D.meshes.new('Raked and dressed')
    v=k['v'];mesh=me.from_pydata(v.tolist(),[],k['f'].tolist())
    nt=m.node_tree;bs=nt.nodes['Principled BSDF']
    bs.inputs['Specular IOR Level'].default_value=.431
    damp=nd(nt,'ShaderNodeAttribute',-744,1264);damp.attribute_name='Water'
    col=bs.inputs['Base Color'].links[0].from_socket
    tone=ramp(nt,damp.outputs['Fac'],[(0.,(.95,.936,.903)),(.42,(.82,.763,.721)),(1.,(.532,.512,.487))],-435,1174)
    edge(nt,mix(nt,col,tone,'MULTIPLY',.925,142,1141),bs.inputs['Base Color'])
    edge(nt,ramp(nt,damp.outputs['Fac'],[(0.,(.536,)*3),(1.,(.268,)*3)],-342,1491),bs.inputs['Roughness'])
    x,y,z=v.copy().T
    wet=soft(-y,.318,.471)*soft(z,.019,.084)*(.676+.204*np.sin(x*74)+.112*np.sin(117.*z-21.*x))
    me.attributes.new('Water','FLOAT','POINT').data.foreach_set('value',wet.astype('f'))
    me.materials.append(m)
    me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),dtype=np.bool_))
    me.update()
    o=obj('Lime putty • yielding around the edges',me,cat)
    o.shape_key_add(name='Raked')
    key=o.shape_key_add(name='Bedded')
    x,y,z=v.copy().T
    near=soft(abs(y),.185,.427)
    v[:,0]*=1.+.027*soft(abs(x),.38,.541)
    v[:,1]+=near*(.035+.023*np.sin(np.pi*soft(z,.012,.113))+.013*np.cos(x*26.)+.004*np.sin(x*42.5))*np.sign(y)
    v[:,2]=np.minimum(.1018+.004*np.cos(y*54+x*46),z*(.874-.090*near))
    # Let the tongue of lime onto the two removals, then roll its front over
    # under its own weight. The close end remains irregularly patched.
    tongue=soft(-y,.318,.421)*soft(z,.026,.112)*soft(abs(x),.362,.501)
    v[:,1]-=(.008+.012*np.sin(x*37+z*46.)**2)*tongue
    v[:,2]-=(.0117+.011*np.sin(x*73+2.41)**2)*tongue
    key.data.foreach_set('co',v.ravel())
    for f,val in [(1,0),(48,0),(50,.21),(53,.932),(58,1)]:
        key.value=val;key.keyframe_insert(data_path='value',frame=f)
    lip=o.shape_key_add(name='Última caiguda del morter')
    lip.relative_key=key
    fall=soft(-y,.299,.432)*np.exp(-((x-.493)/.035)**2-((z-.069)/.053)**2)
    v[:,0]+=.015*fall
    v[:,1]-=.029*fall
    v[:,2]-=.019*fall
    lip.data.foreach_set('co',v.ravel())
    anim(lip,'value',[(1,0),(51,0),(53,.146),(55,.629),(58,.989),(67,1.)])
def release(ob,amount=1):
    ob.shape_key_add(name='Under load')
    key=ob.shape_key_add(name='Load transferred to masonry')
    ar=np.empty(len(ob.data.vertices)*3,dtype='f')
    ob.data.vertices.foreach_get('co',ar);v=ar.reshape((-1,3));x,y,z=v.copy().T
    fraction=np.clip((z-.608)/1.185,0.,1.)
    # Sling runs settle over arrises while the purchase pays out above.
    lateral=np.sin(np.pi*fraction)
    v[:,2]-=amount*(.131*soft(z,.64,1.92)+.0036*soft(z,.42,.61))
    v[:,1]+=amount*(.137*lateral*np.sign(y)+.0135*soft(z,.62,1.8)+np.sin(np.clip(z/.61,0.,1.)*pi)*.049*np.sign(y))
    v[:,0]+=amount*(.224*lateral*np.sign(x)-.056*soft(z,.614,1.9)+.034*np.sin(np.clip(z/.634,0,1)*pi)*np.sign(-x))
    key.data.foreach_set('co',np.float32(v).ravel())
    for f,val in [(1,0),(52,0),(56,.14),(63,.86),(68,1),(70,.98)]:
        key.value=val;key.keyframe_insert(data_path='value',frame=f)
    # At the second pendular half cycle the fore falls have gone slack.
    # The iron pins remain on the previous track, the offset is in the fibres.
    tail=ob.shape_key_add(name='Joc del cànem')
    tail.relative_key=key
    low=soft(z,.039,.216)*(1.-soft(z,.533,.967))
    v[:,0]+=.0217*low*np.sin(5.973*z+.822)*np.sign(x)
    v[:,1]+=.0136*low*np.cos(8.236*z+.681)*np.sign(y)
    v[:,2]-=.0079*low
    tail.data.foreach_set('co',v.astype('f').ravel())
    anim(tail,'value',[(1,0),(52,0),(57,.073),(62,.914),(66,.757),(70,.836)])
scale_vector=scale
def sidecrew(cat,root):
    # Puller faces the rear bight; the visible end of his line follows the same lift trajectory.
    name=PULL;me,ext,verts=asset(name);v=verts.copy()
    o=obj('Ground crew • holding the tag line',me.copy(),cat)
    m=me.materials[0].copy();o.data.materials[0]=m
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    hs=next(k for k in nt.nodes if k.type=='HUE_SAT')
    hs.inputs['Saturation'].default_value=.89;hs.inputs['Value'].default_value=.456
    tex=hs.outputs[0]
    sep=nd(nt,'ShaderNodeSeparateColor',-155,-80);edge(nt,tex,sep.inputs[0])
    ratio=nd(nt,'ShaderNodeMath',105,-139);ratio.operation='DIVIDE'
    edge(nt,sep.outputs[1],ratio.inputs[0]);edge(nt,sep.outputs[0],ratio.inputs[1])
    frac=ramp(nt,ratio.outputs[0],[(.117,(1.,1.,1.)),(.32,(.00,.00,.00)),(.88,(.01,.01,.01)),(1.,(.69,.69,.69))],304,-247)
    tone=nd(nt,'ShaderNodeRGBToBW',-233,408);edge(nt,tex,tone.inputs[0])
    plain=mix(nt,scale_vector(nt,tone.outputs[0],1.32,49,390),srgb('423b31'),'MIX',.76,341,412)
    faded=mix(nt,tex,plain,'MIX',frac,660,229)
    edge(nt,mix(nt,faded,srgb('deb782'),'MULTIPLY',.62,761,109),bs.inputs['Base Color'])
    bs.location=(912,183);nt.nodes.get('Material Output').location=(1273,168)
    bs.inputs['Roughness'].default_value=.89
    # The rope is part of the original skin. Extend the free end as a deforming lead.
    o.location=(-2.368,2.244,.014);o.rotation_euler.z=.884
    scale=1.77/ext[2];o.scale=(scale,)*3
    o.shape_key_add(name='Rest')
    rot=Matrix.Rotation(o.rotation_euler.z,3,'Z')
    base=V(o.location)
    strain=[(1,-.065),(14,.006),(24,.006),(32,-.021),(41,.066),(48,.038),(54,.068),(63,.126),(70,.22)]
    h=Geo()
    h.sphere((0,0,.008),(.139,.164,.078),'473832',24,10,.025)
    h.sphere((0,-.104,-.039),(.122,.114,.016),'51473b',22,8,.03)
    h.sphere((-.001,-.005,.086),(.011,.014,.007),'342b24',9,5)
    cap=h.make('Cloth • peak',cat,parent=o)
    pts=[];angles=[]
    for index,(f,theta) in enumerate(strain):
        sc.frame_set(f)
        key=o.shape_key_add(name='Tending the line / '+str(f),from_mix=False)
        pkt=V(root.location)+root.rotation_euler.to_matrix()@V((-.343,.42,.493))
        target=np.array(rot.inverted()@((pkt-base)/scale))
        p=v.copy();x,y,z=v.T
        upper=soft(z,.36,.96)
        look=.232+.114*ease((f-15)/34)
        pivot(p,.598,1.588,look,soft(z,1.532,1.655))
        pivot(p,.292,.871,theta,upper)
        p[:,2]-=upper*(theta+.09)*.25
        p[:,1]-=upper*theta*.465
        p[:,0]+=.041*upper*sin(f*.064)
        hand_zone=soft(y,.259,-.11)*soft(z,.914,1.013)*soft(z,1.43,1.26)
        elbow=soft(abs(x),.104,.21)*soft(z,1.018,1.194)*soft(z,1.608,1.31)
        skew=np.tanh(x*26)*hand_zone
        p[:,1]+=skew*(.048+.017*sin(.094*f+.41))
        p[:,2]+=skew*(.035+.012*sin(.094*f+.41))+.043*elbow*cos(.129*f)
        p[:,0]+=np.sign(x)*elbow*(.026+.029*sin(.12*f))
        p[:,1]-=.078*elbow*ease((f-52)/18)
        crown=V((0,.598,1.588))+Matrix.Rotation(look,3,'X')@V((0,.032,.272))
        new=V((0,.292,.871))+Matrix.Rotation(theta,3,'X')@(crown-V((0,.292,.871)))
        pts.append((f,new+V((.041*sin(f*.064),-theta*.465,-(theta+.09)*.25))))
        angles.append((f,theta+look-.025))
        # No influencing the shoes or torso when elongating the line.
        mask=(y<-.138)&(np.abs(x)<.028)&(z>.512)&(z<1.085)
        t=np.clip((-.152-y[mask])/.619,0,1)[:,None]
        origin=np.array([.002,-.152,1.043])
        hand=origin.copy();hand[0]+=.041*sin(f*.064)
        hand[1]-=theta*.66;hand[2]-=(theta+.09)*.25+theta*.395
        sag=.018+.182*ease((f-51)/17)
        zoff=z[mask]-(1.043+.757*(y[mask]+.152))
        p[mask]=hand+(target-hand)*t
        p[mask,0]+=x[mask]-.002
        p[mask,2]+=zoff-.99*sag*np.sin(pi*t[:,0])
        key.data.foreach_set('co',np.float32(p).ravel())
        for j in (index-1,index,index+1):
            if j<0 or j>=len(strain):continue
            key.value=float(j==index)
            key.keyframe_insert(data_path='value',frame=strain[j][0])
    for f in o.data.shape_keys.animation_data.action.fcurves:
        for kp in f.keyframe_points:kp.interpolation='LINEAR'
    anim(cap,"location",pts);anim(cap,"rotation_euler",angles,index=0)
    return o
def grit(cat,origin,t0=53):
    r=random.Random(621);puffs=[]
    for i in range(11):
        g=Geo()
        for k in range(155):
            x=r.gauss(0,.081);y=r.gauss(0,.025);z=r.gauss(0,.017)
            v=r.uniform(.00021,.00116)
            g.sphere((x,y,z),(v*1.306,v*.89,v*.533),r.choice(['bca78a','978a76','d0bc9f','9d907a']),5,3,.366)
        loc=V((r.uniform(-.536,.541),-.396,.025))+V(origin)
        ti=t0+r.randint(-1,2)
        o=g.make('Quicklime • expelled air',cat,ti,ti+14)
        accel=V((r.uniform(-.078,.08),r.uniform(-.152,-.025),r.uniform(.022,.057)))
        anim(o,'location',[(ti,loc),(ti+5,loc+accel*.71),(ti+13,loc+accel+V((0,-.06,-.118)))],'BEZIER')
        anim(o,'scale',[(ti,(.6,.6,.6)),(ti+15,(1.5,1.9,1.9))])


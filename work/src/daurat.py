"""The first footing, dressed arrises, and two oak packers for an extreme close view."""
from common import *

def llosa(cat,parent,stone):
    a=np.load(BASE/'surf/llosa.npz')
    v=a['v'];f=a['tri']
    me=D.meshes.new('Montjuïc · a mà')
    me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
    me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel())
    me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
    me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=np.bool_))
    me.update(calc_edges=True)
    me.attributes.new('Cleaved','FLOAT','POINT').data.foreach_set('value',a['fresh'])
    # Dry, fresh sandstone is cooler and paler at the spalls. Preserve the bedding.
    m=stone.copy();m.name='Tall de picapedrer'
    nt=m.node_tree;p=nt.nodes['Principled BSDF']
    fromc=p.inputs['Base Color'].links[0].from_socket
    a0=nd(nt,'ShaderNodeAttribute',517,1786);a0.attribute_name='Cleaved'
    tint=ramp(nt,a0.outputs['Fac'],[(0,(.97,.904,.823)),(.18,(1.28,1.23,1.21)),(.59,(1.61,1.633,1.658)),(1.,(1.731,1.791,1.832))],811,1693)
    edge(nt,mix(nt,fromc,tint,'MULTIPLY',.897,1163,1411),p.inputs['Base Color'])
    me.materials.append(m)
    ob=obj('Carreu • escapçat a la pedrera',me,cat)
    ob.parent=parent
    return ob

def board(j):
    m=mat('Estella de roure · '+str(j),'927253',.798)
    nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.location=(977,308)
    nt.nodes['Material Output'].location=(1337,201)
    p.inputs['Specular IOR Level'].default_value=.181
    def op(co,typ,v,x,y):
        a=nd(nt,'ShaderNodeVectorMath',x,y);a.operation=typ
        a.inputs[1].default_value=v;edge(nt,co,a.inputs[0]);return a.outputs[0]
    co=nd(nt,'ShaderNodeTexCoord',-2234,251).outputs['Object']
    local=op(co,'SUBTRACT',(.5767*j,-.421-j*.0075,.014),-1995,254)
    r=nd(nt,'ShaderNodeVectorRotate',-1778,251)
    r.rotation_type='Z_AXIS';r.inputs['Angle'].default_value=-.01-j*.0286
    edge(nt,local,r.inputs[0]);uv=r.outputs[0]
    # The pith sits outside one offcut. Natural undulation along the log and
    # one localised knot interrupt the same growth field through the side and end.
    d=op(uv,'SUBTRACT',(.051*j,.083+.036*j,.019+.028*j),-1542,857)
    mag=nd(nt,'ShaderNodeVectorMath',-1329,849);mag.operation='LENGTH'
    edge(nt,op(d,'MULTIPLY',(1.,.236,1.),-1542,1124),mag.inputs[0])
    kk=ramp(nt,mag.outputs['Value'],[(.001,'423123'),(.009,'947153'),(.011,'b1946d'),(.014,'5d4d3e'),(.021,'c3a379'),(.034,'ffffff')],-1093,972)
    pith=op(uv,'ADD',(-.0467*j,-.0436,.0573-j*.0231),-1541,589)
    wobble=op(pith,'MULTIPLY',(1.,.047,1.182-.107*j),-1328,533)
    wave=nd(nt,'ShaderNodeTexWave',-1054,515)
    wave.wave_type='RINGS';wave.rings_direction='Y'
    for k,v in [('Scale',21.422+2.379*j),('Distortion',2.173+j*.241),('Detail',5.7),('Detail Scale',1.13),('Detail Roughness',.593)]:
        wave.inputs[k].default_value=v
    edge(nt,wobble,wave.inputs['Vector'])
    rings=ramp(nt,wave.outputs['Fac'],[(.011,'745038'),(.148,'896446'),(.334,'997352'),(.705,'a58260'),(.961,'a8865d')],-788,637)
    fibre=op(uv,'MULTIPLY',(1.,.018,1.18),-1319,-174)
    v=noise(nt,fibre,166.183,-1062,-213,4.11,.624,.583)
    u=noise(nt,fibre,416.41,-1061,-498,4.733,.535,.218)
    fleck=noise(nt,uv,382.8,-1047,-791,3,.686,.23)
    tint=noise(nt,op(uv,'MULTIPLY',(1.,.301,1.08),-1315,164),19.351,-1058,113,5,.616,.242)
    dark=ramp(nt,tint,[(.262,'45372c'),(.413,'987751'),(.522,'e7d6bc'),(.661,(1.486,1.371,1.196)),(.759,(1.782,1.586,1.441))],-777,126)
    g=mix(nt,v,u,'MIX',.378,-753,-241)
    body=mix(nt,rings,dark,'MULTIPLY',.534,-432,388)
    speck=ramp(nt,g,[(.21,'2f241c'),(.409,'775c43'),(.539,'e0caaf'),(.688,(1.718,1.634,1.512))],-473,-122)
    paint=mix(nt,mix(nt,body,speck,'MULTIPLY',.503,-141,316),kk,'MULTIPLY',.82,89,482)
    edge(nt,paint,p.inputs['Base Color'])
    a=mix(nt,g,fleck,'MIX',.264,-346,-632)
    ht=mix(nt,a,wave.outputs['Fac'],'MIX',.083,-77,-459)
    b=nd(nt,'ShaderNodeBump',318,-332);b.inputs['Distance'].default_value=.000791;b.inputs['Strength'].default_value=.75
    edge(nt,ht,b.inputs['Height']);edge(nt,b.outputs['Normal'],p.inputs['Normal'])
    return m

def check(g,timber,j):
    # End checking exposes darker radial fibres. An impact split continues
    # from the same notch along the upper arris and rolls a sliver into light.
    rng=random.Random(92139+j)
    col=mat('Roures · esquerda','382719',.949)
    x0=.041*j
    for n in range(19):
        h=.022+.00323*n
        x=.015*j+(x0-.015*j)*n/18.+.00087*sin(.63*n+.426)+.00017*rng.random()
        w=.00027+n*.000071
        if n:
            g.rod(last,(x,-.00047,h),w,col,5,w*1.064)
            g.rod((last[0]+w,last[1]-.00048,last[2]),(x+w,-.0012,h),w*.274,'b68a61',5,w*.141)
        last=(x,-.00047,h)
    for k in range(10):
        t=.0139*k
        g.rod((x-.0071*k/10.,t,.08223),(x-.0071*(k+1)/10.,t+.0141,.08223),.00157*(1.-k/11.),col,6,.00124*(1.-k/11.))
    for i in range(5):
        x0=x+.0016*(i-3)
        g.pipe([(x0,.042,.0811),(x0+.00019,.009,.08263),(x0+.00074,-.004,.0843),(x0+.0012,-.0117,.08512+rng.uniform(.001,.0043))],[.00147,.00117,.00073,.000117],timber,5)


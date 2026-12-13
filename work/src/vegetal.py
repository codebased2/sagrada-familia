"""Botanical props for street and garden work, in 1-metre normalized master objects."""
from assembly import *
from groves import garden_mat,FOLIAGE

@lru_cache(None)
def plant_shader(name,albedo,tone):
    leaf='leaves' in albedo
    fn=BASE/'surf'/name/albedo
    ma=mat('Fulla · '+fn.stem[:34]+' · '+str(tone),'4e6231' if leaf else '69492e',.667 if leaf else .72)
    nt=ma.node_tree
    out=nt.nodes['Material Output'];out.location=(1191,311)
    bs=nt.nodes['Principled BSDF'];bs.location=(215,231)
    diff=pic(nt,fn,-1167,367).outputs[0]
    if not leaf:
        edge(nt,diff,bs.inputs['Base Color'])
        nor=pic(nt,fn.with_name(fn.name.replace('_diff_','_nor_gl_')),-1226,-80,True)
        mp=nd(nt,'ShaderNodeNormalMap',-481,-189)
        edge(nt,nor.outputs[0],mp.inputs['Color']);mp.inputs['Strength'].default_value=.62
        edge(nt,mp.outputs[0],bs.inputs['Normal'])
        return ma
    # Tint varies both from shoot to shoot on the original atlas and from plant to plant.
    info=nd(nt,'ShaderNodeObjectInfo',-1086,754)
    factor=ramp(nt,info.outputs['Random'],[(0,'bac9ae'),(.52,'e2dfc6'),(1,'ffe8c3')],-674,691)
    g=mix(nt,diff,factor,'MULTIPLY',.894,-335,569)
    h=nd(nt,'ShaderNodeHueSaturation',-609,321)
    edge(nt,g,h.inputs['Color']);h.inputs['Color'].default_value=(.5,.5,.5,1)
    h.inputs['Saturation'].default_value=.834
    # Fall colours in Mediterranean light are muted, evergreens keep their cool olive tone.
    if tone==0:
        anim(h.inputs['Hue'],'default_value',[(f,.517-.146*j) for f,j in FOLIAGE])
        anim(h.inputs['Value'],'default_value',[(f,1.047+.168*j) for f,j in FOLIAGE])
        anim(h.inputs['Saturation'],'default_value',[(f,.783+.284*j) for f,j in FOLIAGE])
    else:
        h.inputs['Hue'].default_value=.524;h.inputs['Value'].default_value=.864
    edge(nt,h.outputs[0],bs.inputs['Base Color'])
    bs.inputs['Specular IOR Level'].default_value=.365
    tr=nd(nt,'ShaderNodeBsdfTranslucent',223,461)
    edge(nt,h.outputs[0],tr.inputs['Color'])
    leaves=nd(nt,'ShaderNodeMixShader',624,355)
    edge(nt,bs.outputs[0],leaves.inputs[1]);edge(nt,tr.outputs[0],leaves.inputs[2]);leaves.inputs[0].default_value=.255
    alf=pic(nt,fn.with_name(fn.name.replace('_diff_','_alpha_')),-206,-326,True)
    # A cutout to retain the incised twig outlines, no partially transparent surfaces.
    mask=nd(nt,'ShaderNodeMath',572,-11)
    mask.operation='GREATER_THAN';edge(nt,alf.outputs[0],mask.inputs[0]);mask.inputs[1].default_value=.337
    shader=nd(nt,'ShaderNodeMixShader',846,254)
    edge(nt,nd(nt,'ShaderNodeBsdfTransparent',452,626).outputs[0],shader.inputs[1])
    edge(nt,leaves.outputs[0],shader.inputs[2]);edge(nt,mask.outputs[0],shader.inputs[0]);edge(nt,shader.outputs[0],out.inputs[0])
    return ma

@lru_cache(None)
def stock(name,tone):
    with np.load(BASE/'surf'/name/'arbre.npz') as a:
        f,v,u,m,images=(a[x] for x in ('f','v','uv','m','images'))
    title='El Poblet   ·   '+name+'   •   '+('hivern' if tone else 'fulla caduca')
    me=D.meshes.new(title)
    me.vertices.add(len(v))
    me.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
    me.loops.add(f.size)
    me.loops.foreach_set('vertex_index',np.ascontiguousarray(f,dtype='i').ravel())
    me.polygons.add(len(f))
    me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
    for a in images:me.materials.append(plant_shader(name,str(a),tone))
    me.polygons.foreach_set('material_index',np.ascontiguousarray(m,dtype='i'))
    uv=me.uv_layers.new(name='Branch and leaf atlas',do_init=False)
    uv.data.foreach_set('uv',np.ascontiguousarray(u[f.reshape(-1)],dtype='f').ravel())
    me.polygons.foreach_set('use_smooth',np.ones(len(m),dtype=np.bool_))
    me.update(calc_edges=True)
    o=obj(title,me,D.collections.new('Reference • plançons '+name+' '+str(tone)))
    return o

@lru_cache(None)
def cipres(variant=0,coarse=False):
    """Vertical cypress shoots with dense overlapping, scale-like fans. Avoid a continuous
    closed volume, keeping the broken contour and glimpses of light through the interior."""
    rng=Random(43981+variant*614)
    g=Geo();hue=['192115','27331b','364923','415629','535d32','69713d','78844c']
    m=[mat('Xiprer  •  brot '+str(i),s,.691) for i,s in enumerate(hue)]
    bark='65513d';n=86 if coarse else 139
    g.pipe([(0,0,-.035),(.001,-.002,.132),(-.006,0,.585),(.006,.004,.787),(.005,.003,.997)],[.016,.015,.009,.006,.0011],bark,9)
    for i in range(n):
        a=i*2.399+rng.uniform(-.261,.268)
        t=(i+.4)/n
        z=.089+.845*t
        radius=(.098+.016*sin(pi*t))*(1-.85*t**2.478)*rng.uniform(.627,1.178)
        if variant==1:radius*=.858
        p=V((.005*sin(t*T),.002*cos(t*4.),z))
        towards=V((cos(a),sin(a),0))
        side=V((-sin(a),cos(a),0))
        ht=min(1.011-z,rng.uniform(.139,.232))
        centre=p+towards*(radius*.636)+V((0,0,.323*ht))
        tip=p+towards*radius+V((0,0,ht))
        g.pipe([p,centre,tip],[.0035,.00181,.00049],bark,5)
        for j in range(7 if coarse else 17):
            f=rng.uniform(.13,.92);q=centre.lerp(tip,f)
            s=side*rng.uniform(-.052,.052)*(1-t**2.5)
            dr=towards*rng.uniform(-.028,.026)*(1-t*t)
            shoot=q+s+dr+V((0,0,rng.uniform(.024,.062)*(1-t*t*.751)))
            ll=V((rng.uniform(-.013,.013),rng.uniform(-.015,.015),.024))
            m0=rng.choice([0,1,1,2,3])
            sz=rng.uniform(.006,.015)*(1.-.49*t**3)
            for l in range(2 if coarse else 4):
                axis=(side*cos(l*1.537)+towards*sin(l*1.537))*sz
                mid=q.lerp(shoot,.454)+.251*ll
                r=g.verts([q-.27*axis,mid-axis,mid+ll*.38,mid+axis,shoot+.43*ll,q+.45*axis])
                g.fc((r,r+1,r+2,r+5),m[m0])
                g.fc((r+2,r+3,r+5),m[m0+1])
                g.fc((r+1,r+4,r+2),m[m0+1])
                g.fc((r+2,r+4,r+3),m[rng.randrange(m0+1,m0+4)])
                q+=.18*axis
    tmp=D.collections.new('Reference • viver dels xiprers '+str(variant)+' '+str(int(coarse)))
    return g.make('Xiprer • feixos',tmp)
def trunk(kind,x,y,far=False):
    d=hypot(x,y)
    if kind%5==4:
        if d<200:return cipres(1 if x<0 else 0,d>138)
    elif d<209 and (not far or d<186):
        return stock('tree_small_02' if kind%5 in (0,2,3) else 'jacaranda_tree',int(kind%5==3))
    from groves import cluster
    return cluster(kind,True if d>188 else far)

"""Constrained, survey-aligned stone. All coefficients are intrinsic contrast relative
to neutral, incident flux and direction are always calculated in Cycles."""
from stage import *
def math_input(nt,op,input,k,x,y,b=None):
    q=nd(nt,'ShaderNodeMath',x,y);q.operation=op
    for i,u in enumerate([input,k,b]):
        if u is None:continue
        if isinstance(u,bpy.types.NodeSocket):edge(nt,u,q.inputs[i])
        else:q.inputs[i].default_value=float(u)
    return q.outputs[0]
def sgraffito(materials,single=False):
    for m in materials:
        if m.get('Sgraffito'): continue
        m['Sgraffito']=True
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        val=None
        for i,name in enumerate(('high',) if single else ('high','low')):
            u=nd(nt,'ShaderNodeUVMap',676,-841-i*681)
            u.uv_map='Pedra '+name
            t=pic(nt,BASE/'surf/portals'/(name+'.png'),944,-826-i*681,True)
            t.interpolation='Linear';t.extension='EXTEND'
            t.label='Microrelleu · '+('Sf_gp' if i==0 else '76779066')
            edge(nt,u.outputs[0],t.inputs[0])
            w=nd(nt,'ShaderNodeAttribute',926,-1102-i*681)
            w.attribute_name='Relleu '+name
            raw=math_input(nt,'SUBTRACT',t.outputs[0],128./255,1272,-853-i*681)
            b=math_input(nt,'MULTIPLY',raw,w.outputs['Fac'],1475,-798-i*681)
            val=math_input(nt,'ADD',val,b,1651,-859) if val is not None else b
        bias=float(option('carving','1.593')) if not single else 2.31
        light=math_input(nt,'MULTIPLY_ADD',val,bias,1856,-549,1.)
        dye=bs.inputs['Base Color'].links[0].from_socket
        edge(nt,mix(nt,dye,light,'MULTIPLY',1.,2106,133),bs.inputs['Base Color'])
        b=nd(nt,'ShaderNodeBump',2091,-558)
        b.inputs['Strength'].default_value=.534
        b.inputs['Distance'].default_value=.0195 if not single else .025
        edge(nt,val,b.inputs['Height'])
        if bs.inputs['Normal'].links:edge(nt,bs.inputs['Normal'].links[0].from_socket,b.inputs['Normal'])
        edge(nt,b.outputs[0],bs.inputs['Normal'])
        bs.location=(2352,237)
        nt.nodes.get('Material Output').location=(2806,246)

def voussoirs(c,frame):
    from campanes import gres
    a=np.load(BASE/'surf/portals/casquet.npz')
    v,uv,tri,m,t=(a[k] for k in ('v','high','f','m','when'))
    t[t<=frame]=1
    hues=[]
    for i,j in enumerate((1,7,4,0,12,3)):
        mat0=gres()[j].copy();mat0.name='Gris i or • cimal %02d'%i
        hues.append(mat0)
    sgraffito(hues,True)
    for n in sorted(set(t.tolist())):
        sel=t==n;idx=tri[sel]
        pp,f=np.unique(idx.ravel(),return_inverse=True)
        lab='Medallons i gablets • %d'%n
        me=D.meshes.new(lab)
        for mat in hues:me.materials.append(mat)
        me.vertices.add(len(pp))
        me.vertices.foreach_set('co',np.ascontiguousarray(v[pp],dtype='f').ravel())
        me.loops.add(len(f))
        me.loops.foreach_set('vertex_index',np.ascontiguousarray(f,dtype='i'))
        me.polygons.add(len(idx))
        me.polygons.foreach_set('loop_start',np.arange(0,len(f),3,dtype='i'))
        me.polygons.foreach_set('material_index',np.ascontiguousarray(m[sel],dtype='i'))
        me.polygons.foreach_set('use_smooth',np.ones(len(idx),dtype=np.bool_))
        layer=me.uv_layers.new(name='Pedra high',do_init=False)
        layer.data.foreach_set('uv',np.ascontiguousarray(uv[idx.ravel(),:2],dtype='f').ravel())
        w=me.attributes.new('Relleu high','FLOAT','POINT')
        w.data.foreach_set('value',np.ascontiguousarray(uv[pp,2],dtype='f'))
        me.update(calc_edges=True)
        ob=obj(lab,me,c.cat)
        ob['Adapted from']='Sf_gp.jpg • Wjh31 CC BY 3.0 / fitted lithography on solid stone'
        show(ob,int(n),None)
        if n>1:drop(ob,n+1,.063,2,(.012,.006))


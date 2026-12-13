"""Close range materials and keyed mesh for the belfry receiver."""
from common import *
@lru_cache(None)
def fiber(i):
    swatches=[('Pana','454149'),('Cotó','ddd6c2'),('Armilla','5b4c39'),('Cuir','533d29'),('Sola','2d231b'),('Mans','a77962'),('Ungla','bb8974')]
    name,h=swatches[i];skin=i>=5
    m=mat('L’ofici  ·  '+name,h,[.834,.826,.783,.612,.899,.621,.475][i])
    nt=m.node_tree;bs=nt.nodes['Principled BSDF'];bs.location=(664,298);nt.nodes['Material Output'].location=(1160,254)
    bs.inputs['Specular IOR Level'].default_value=.238 if i<=2 else .351
    if i<3:bs.inputs['Sheen Weight'].default_value=.19
    if skin:
        bs.inputs['Subsurface Weight'].default_value=.138
        bs.inputs['Subsurface Scale'].default_value=.0031
    co=nd(nt,'ShaderNodeTexCoord',-1663,654).outputs['Generated']
    rough=nd(nt,'ShaderNodeAttribute',-1103,934);rough.attribute_name='Plec'
    tone=noise(nt,co,14.173,-1266,436,4.12,.67,.21)
    edge0=noise(nt,co,255.,-1231,-181,2,.661,.018)
    fleck=noise(nt,co,79.488,-842,-534,4.1,.517,.263)
    uv=noise(nt,co,2.613,-1526,-548,3.64,.647,.687)
    grit=mix(nt,tone,uv,'MIX',.377,-756,378)
    ton=ramp(nt,grit,[(.18,'69493c'),(.331,'9b7862'),(.431,'c3a896'),(.516,'dfcdb7'),(.609,'ede1d2'),(.752,'ffeed9')],-545,368)
    tea=mix(nt,srgb(h),ton,'MULTIPLY',.605 if not skin else .51,-254,356)
    dust=ramp(nt,fleck,[(.246,'40281b'),(.549,'bb9979'),(.722,'f5e7c6')],-521,-547)
    patina=mix(nt,tea,dust,'MULTIPLY',.279,-43,356)
    patina=mix(nt,patina,rough.outputs['Fac'],'MULTIPLY',.792,192,477)
    edge(nt,patina,bs.inputs['Base Color'])
    b=nd(nt,'ShaderNodeBump',227,-333)
    b.inputs['Distance'].default_value=.0008 if not skin else .00034
    b.inputs['Strength'].default_value=.53
    edge(nt,edge0,b.inputs['Height']);edge(nt,b.outputs[0],bs.inputs['Normal'])
    return m
def sastre(label='cseat'):
    with np.load(BASE/'guests'/({'cpush':'empeny','cseat':'sastre','creceive':'peo','crebedor':'rebedor'}[label]+'.npz')) as a:
        co,f,m,t=(a[k] for k in ('co','f','m','t'))
    me=D.meshes.new('Plec del vestuari')
    me.vertices.add(co.shape[1]);me.vertices.foreach_set('co',np.ascontiguousarray(co[0]).ravel())
    me.loops.add(f.size);me.loops.foreach_set('vertex_index',np.ascontiguousarray(f,dtype='i').ravel())
    me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3,dtype='i'))
    for i in range(7):me.materials.append(fiber(i))
    me.polygons.foreach_set('material_index',m.astype('i'))
    me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=np.bool_))
    me.attributes.new('Plec','FLOAT','POINT').data.foreach_set('value',t)
    me.update(calc_edges=True)
    return me,co


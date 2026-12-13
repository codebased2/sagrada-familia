"""Period clothing studies. Worn linen, indigo and charcoal cotton at the elbows, boots and knees."""
from company import *
@lru_cache(None)
def cloth(name):
    key='Lli • '+name
    me,d,v=asset(name)
    m=me.materials[0].copy();m.name=key
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    orig=bs.inputs['Base Color'].links[0].from_socket
    c=nd(nt,'ShaderNodeVertexColor',-535,-156);c.layer_name='Vestuari'
    co=nd(nt,'ShaderNodeTexCoord',-1148,-627).outputs['Generated']
    # Unchanging rest-space gradients plus high-frequency cloth grain.
    fine=noise(nt,co,256.,-767,-753,2.147,.542)
    dye=noise(nt,co,13.186,-732,-472,3.744,.677,.519)
    r=ramp(nt,dye,[(.217,'959386'),(.5,'d8cfc9'),(.885,'fff5f1')],-401,-531)
    tone=mix(nt,c.outputs['Color'],r,'MULTIPLY',.865,11,-265)
    material=mix(nt,orig,tone,'MIX',c.outputs['Alpha'],254,43)
    bs.location=(628,117);nt.nodes.get('Material Output').location=(1013,102)
    edge(nt,material,bs.inputs['Base Color'])
    bump=nd(nt,'ShaderNodeBump',246,-496)
    edge(nt,fine,bump.inputs['Height'])
    bump.inputs['Distance'].default_value=.00116;bump.inputs['Strength'].default_value=.317
    edge(nt,bump.outputs[0],bs.inputs['Normal'])
    bs.inputs['Sheen Weight'].default_value=.086
    bs.inputs['Specular IOR Level'].default_value=.152
    bs.inputs['Roughness'].default_value=.849
    return m
@lru_cache(32)
def bias_map(name,costume):
    v=asset(name)[2]
    x,y,z=(v/v[:,2].max()).T
    w=abs(x)
    rng=np.random.default_rng(1894)
    pants,shirt,jacket,leather=[
       ('433730','f0e3cd','56483c','825333'),('333541','d1ba97','c7b292','523020'),
       ('53463d','97a2a6','524036','735032'),('434041','dccdc1','302929','573527'),
       ('4b4a52','9c8576','92806a','604939'),('45382f','bebbb1','a5927a','674731')][costume%6]
    c=np.zeros((len(x),4),dtype='f')
    def add(mask,col,power):
        c[mask]=[*srgb(col)[:3],power]
    body=(w<.123-.023*soft(z,.584,.709))&(z>.553)&(z<.848)
    roll=(w>.095)&(z>.59)&(z<.802)
    add((z<.512)&(z>.078)&(w<.139),pants,.868)
    add((z>.41)&(z<.574)&(w>.068)&(w<.155)&(y<-.017),leather,.641)
    add((z>.53)&(z<.867),shirt,.938)
    add((w<.055)&(z>.846)&(y<-.021),'b37c61',.803)
    add(((w>.126)&(z<.596)&(z>.394))|((w>.13)&(z<.53)&(z>.36)&(x<0)),'a97056',.288)
    # Neck has a V opening narrowing symmetrically. Keep bare arms clear of the edge.
    torso=(w<.100+.002*soft(z,.81,.73)-.012*soft(z,.64,.551))
    tab=torso&(z>.54)&(z<.837)&((y>.015)|(z<.724+w*1.803))
    add(tab,jacket,.967)
    add(tab&(z<.573),'3c2e27',.836)
    add((z>.857)&(w<.067)&(y>-.023),'735341',.438)
    add((z>=.849)&(w<.046)&(y<-.012),'966743',.376)
    add((z<.087),'382c23',.639)
    # Light stone dust on boots, cuffs, seat and knees.
    f=(np.exp(-np.square((z-.274)/.052))*.26+np.exp(-np.square((z-.065)/.042))*.24+np.exp(-np.square((z-.608)/.017))*.24)
    noise0=(np.sin(y*491+np.sin(z*87)*8.771+x*182)*.238+.634)
    c[:,:3]+=np.where((w>.014)&(z<.789),f*noise0,0)[:,None]*np.array([.42,.36,.295])
    c[:,:3]*=1.+rng.normal(0.,.038,(len(v),1))
    return c.ravel()
def dress(me,name,costume):
    me.materials.clear();me.materials.append(cloth(name))
    data=me.color_attributes.new('Vestuari','FLOAT_COLOR','POINT')
    data.data.foreach_set('color',bias_map(name,costume))
    return me

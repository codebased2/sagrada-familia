"""Crystalline marble cut for the lion. A tool-stippled mane and a honed muzzle."""
from common import *
from patines import exposure
def planes(ob,tag):
    h=exposure(ob,tag,92,.388,.00017)
    # The sky contribution is the zero-frequency visibility, with an
    # up-facing lobe. Very local accessibility catches tooling undercuts.
    ambient=np.clip(h[:,0]/.2820947918,.0,1.)
    access=np.clip(.762*ambient+.238*h[:,9],.0,1.)
    warm=np.clip((1.-access)*1.043,.0,1.)
    scatter=np.clip(.786+.279*h[:,2]/.4886025119,.0,1.)
    mesh=ob.data
    w=np.zeros((len(h),3),dtype='f')
    mesh.vertices.foreach_get('co',w.ravel())
    x,y,z=w.T
    mask=np.clip((np.abs(x)-.743)*2.735,.0,1.)
    mask=np.maximum(mask,np.clip((y+1.576)*2.821,.0,1.))
    mask=np.maximum(mask,np.clip((3.-z)*2.184,.0,1.))
    grain=np.clip(.523+.442*mask+.252*warm,.0,1.)
    for key,amount in [('Encast',warm),('Sisell',grain),('Pols',scatter)]:
        a=mesh.attributes.new(key,'FLOAT','POINT')
        a.data.foreach_set('value',np.ascontiguousarray(amount,dtype='f'))
    m=mat('Tassos • lleó de Marc','ede9e3',.476)
    nt=m.node_tree;ps=nt.nodes['Principled BSDF']
    ps.inputs['Subsurface Weight'].default_value=.101
    ps.inputs['Subsurface Scale'].default_value=.0119
    ps.inputs['Subsurface Radius'].default_value=(.741,.619,.524)
    ps.inputs['Coat Weight'].default_value=.053
    ps.inputs['Coat Roughness'].default_value=.233
    co=nd(nt,'ShaderNodeTexCoord',-1540,0).outputs['Object']
    def attribute(n,y):
        v=nd(nt,'ShaderNodeAttribute',-814,y)
        v.attribute_name=n
        return v.outputs['Fac']
    brush=attribute('Sisell',721);dust=attribute('Pols',953);cav=attribute('Encast',1004)
    base=noise(nt,co,3.159,-1177,341,4.,.681,.219)
    coarse=noise(nt,co,39.73,-1178,141,4.,.619,.065)
    grains=noise(nt,co,142.159,-1179,-145,3.6,.624,.031)
    colour=ramp(nt,base,[(.233,'b9b5ae'),(.361,'d3d1ce'),(.617,'e8e8e6'),(.741,'e2dcd3')],-931,478)
    fleck=ramp(nt,grains,[(.136,'694e42'),(.257,'cfcac0'),(.431,'edebe2'),(.651,'fefdf8'),(.823,'e0d7d1')],-936,153)
    tone=mix(nt,colour,fleck,'MULTIPLY',.341,-421,591)
    tone=mix(nt,tone,(.299,.237,.184,1.),'MULTIPLY',cav,-185,643)
    tone=mix(nt,tone,(1.032,1.014,1.,1.),'MULTIPLY',dust,6,614)
    edge(nt,tone,ps.inputs['Base Color'])
    edge(nt,mix(nt,(.373,.373,.373,1.),(.713,.713,.713,1.),'MIX',brush,-237,345),ps.inputs['Roughness'])
    nr=nd(nt,'ShaderNodeBump',-405,-129)
    nr.inputs['Distance'].default_value=.0213
    edge(nt,brush,nr.inputs['Strength'])
    edge(nt,coarse,nr.inputs['Height'])
    nr1=nd(nt,'ShaderNodeBump',-103,-218)
    nr1.inputs['Distance'].default_value=.0024
    nr1.inputs['Strength'].default_value=.642
    edge(nt,grains,nr1.inputs['Height']);edge(nt,nr.outputs[0],nr1.inputs['Normal'])
    edge(nt,nr1.outputs[0],ps.inputs['Normal'])
    for i,material in enumerate(mesh.materials):
        if material.name.startswith('Marbre de Tassos'):mesh.materials[i]=m
    note('Tassos relief',np.round(np.percentile(access,[2,24,50,90,98]),3).tolist())


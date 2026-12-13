"""Crossing stone. Pale limestone at the nodes, a polished rose shaft with
pale inclusions below. See SF09 pp. 6–8, 197452340 and 175879188."""
from common import *
@lru_cache(None)
def loadstone():
    stone=pbr('Porphyry','8c7177','marble_01',1.873,.229,.0016,.226,.284,.00033)
    if stone.get('Pòrfir'):return stone
    stone['Pòrfir']=True
    nt=stone.node_tree;bs=nt.nodes.get('Principled BSDF')
    bs.location=(1684,270);nt.nodes.get('Material Output').location=(2006,266)
    co=nd(nt,'ShaderNodeTexCoord',-728,1750).outputs['Object']
    oxide=noise(nt,co,1.316,-456,1490,4,.491,.17)
    chip=noise(nt,co,121.35,-441,1049,2,.526)
    ox=ramp(nt,oxide,[(.193,'aa9399'),(.521,'977679'),(.709,'87696f'),(.828,'75565a')],-142,1488)
    speck=ramp(nt,chip,[(.312,'3a2c30'),(.347,'755852'),(.552,'987576'),(.624,'b79a93'),(.651,'e4d5c6')],-145,1124)
    tint=mix(nt,ox,speck,'MIX',.527,185,1462)
    prior=bs.inputs['Base Color'].links[0].from_socket
    edge(nt,mix(nt,prior,tint,'MIX',.608,1187,606),bs.inputs['Base Color'])
    bs.inputs['Specular IOR Level'].default_value=.384
    bs.inputs['Coat Weight'].default_value=.096
    bs.inputs['Coat Roughness'].default_value=.264
    return stone
@lru_cache(None)
def ivori():
    return pbr('Nus • calcària polida','c0b39f','grey_plaster_02',1.327,.253,.00355,.374,.264,.0011)

def section_bed(g,n,t,z,xy,h):
    """Shallow bedding lines follow the helicoid rather than penetrating the shaft."""
    c=1-.0231*ease(t)
    m=mat('Junt de pòrfir' if n==12 else 'Junt de columna','695855' if n==12 else '665e54',.527)
    rings=[]
    for k,d in [(.997,-.0065),(1.00151,-.00327),(1.00141,.0026),(.996,.0096)]:
        rings.append([(x*c*k,y*c*k,z+t*h+d) for x,y in xy])
    g.strip(rings,m,True,False)

def lit(symbol,early):
    # The central encaustic design is below a polished curved face with
    # an internal light. The border remains a separate relief and bezel.
    m=D.materials.get('Gres • '+symbol)
    if not m or m.get('Fita'):return
    m['Fita']=True
    nt=m.node_tree;b=nt.nodes.get('Principled BSDF')
    src=nt.nodes.get('Image Texture').outputs[0]
    # Preserve the dark outline in the enamel, including at extreme angles.
    if not early:
        gamma=nd(nt,'ShaderNodeGamma',-318,-329)
        gamma.inputs['Gamma'].default_value=1.769
        edge(nt,src,gamma.inputs[0])
        src=gamma.outputs[0]
    edge(nt,src,b.inputs['Emission Color'])
    e=b.inputs['Emission Strength']
    if early:anim(e,'default_value',[(836,.016),(840,.071),(842,1.629),(843,2.271),(844,2.491)])
    else:anim(e,'default_value',[(844,2.491),(856,1.394),(864,.976),(889,.889)])
    b.inputs['Roughness'].default_value=.207
    b.inputs['Coat Weight'].default_value=.267
    b.inputs['Coat Roughness'].default_value=.143
    for node in nt.nodes:
        if node.type=='BUMP':
            node.inputs['Strength'].default_value=.043
            node.inputs['Distance'].default_value=.002


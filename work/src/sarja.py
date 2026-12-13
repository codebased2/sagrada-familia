"""Workwear for the landing shot. Distances in the pattern are in metres.
Both the weave and the dirt follow reference-space darts at every pose.
"""
from common import *
def field(nt,key,x,y,k='Vector'):
    q=nd(nt,'ShaderNodeAttribute',x,y);q.attribute_name=key
    return q.outputs[k]
def op(nt,mode,a,b,x,y):
    q=nd(nt,'ShaderNodeMath',x,y);q.operation=mode
    for j,z in enumerate((a,b)):
        if isinstance(z,bpy.types.NodeSocket):edge(nt,z,q.inputs[j])
        else:q.inputs[j].default_value=z
    return q.outputs[0]
def samarreta(i,label,nt,bs):
    blue=label=='ajustador'
    if i in [1,2]:tint='293748' if blue else '49433c'
    elif i==7:tint='df4a12' if blue else 'f99b23'
    elif i==8:tint='291e1a'
    elif i==10:tint='403837'
    else:tint='282422' if blue else '302e2b'
    p=field(nt,'Trama',-2620,100)
    dust=noise(nt,p,44.6,-2370,641,3.1,.672,.21)
    stain=noise(nt,p,9.1,-2381,352,4.1,.639,.44)
    grain=noise(nt,p,463.,-2374,-352,2.3,.578,.127)
    xs=nd(nt,'ShaderNodeSeparateXYZ',-2323,-612);edge(nt,p,xs.inputs[0])
    # Bias-cut diagonal rib, with a 1.32 mm repeat. Soften where fibres
    # converge below the lens pixel footprint.
    diag=op(nt,'MULTIPLY_ADD',xs.outputs['X'],.373,-2093,-607)
    edge(nt,xs.outputs['Z'],diag.node.inputs[2])
    phase=op(nt,'ADD',diag,xs.outputs['Y'],-1898,-563)
    rib=op(nt,'SINE',op(nt,'MULTIPLY',phase,4758.,-1685,-631),0.,-1491,-707)
    cloth=op(nt,'ADD',grain,op(nt,'MULTIPLY',rib,.087,-1276,-721),-1052,-485)
    signs=mix(nt,stain,dust,'MIX',.59,-2083,578)
    marks=ramp(nt,signs,[(.171,'606365'),(.446,'dbd8d8'),(.596,'fff8ee'),(.802,'ffffff')],-1843,656)
    patch=ramp(nt,signs,[(.423,(0.,0.,0.)),(.61,(.003,.003,.003)),(.723,(.062,.062,.062)),(.878,(.20,.2,.2))],-1568,521)
    if i in [1,2]:
        z=field(nt,'Canesú',-2510,1327,'Fac')
        # An overlap seam and a fine exposed reflective bead on a folded
        # reverse facing. Tiny stitch ridges catch specular sunlight.
        pal=['3b5065','172330','183048','2f4155','393d3c','b7bdbe','a1a9a8','182031','233144'] if blue else ['5d584e','242528','383737','42413d','70624e','bcb796','ada88d','242828','403c36']
        dye=ramp(nt,z,list(zip([.279,.282,.293,.435,.437,.442,.485,.487,.494],pal)),-2165,1391)
        mir=ramp(nt,z,[(.436,'080808'),(.44,'e0e0e0'),(.483,'ffffff'),(.487,'080808')],-1862,1068)
        rough=mix(nt,(.82,)*4,(.34,)*4,'MIX',mir,-1151,1003)
        edge(nt,rough,bs.inputs['Roughness'])
        edge(nt,mix(nt,(.014,)*4,(.341,)*4,'MIX',mir,-838,1138),bs.inputs['Metallic'])
        welt=ramp(nt,z,[(.268,'393939'),(.277,'ffffff'),(.284,'0b0b0b'),(.294,'555555'),(.423,'474747'),(.435,'222222'),(.441,'d3d3d3'),(.489,'cdcdcd'),(.49,'121212'),(.498,'424242')],-1831,1527)
        cloth=mix(nt,cloth,welt,'MIX',.68,-708,-506)
        bs.inputs['Sheen Weight'].default_value=.144
    elif i in (7,8,10):
        weave=field(nt,'Cintes',-2574,1486)
        x=nd(nt,'ShaderNodeSeparateXYZ',-2358,1451);edge(nt,weave,x.inputs[0])
        width=x.outputs[0];u=x.outputs[1]
        frame=op(nt,'ABSOLUTE',op(nt,'SUBTRACT',width,.5,-2123,1377),0.,-1896,1350)
        v=op(nt,'FRACT',op(nt,'MULTIPLY',u,147.71,-2121,1671),0.,-1898,1712)
        seam=ramp(nt,frame,[(.335,'000000'),(.344,'7e7e7e'),(.358,'eeeeee'),(.364,'000000'),(.392,'0a0a0a'),(.402,'999999'),(.415,'eeeeee'),(.423,'000000')],-1643,1333)
        thread=ramp(nt,v,[(.1,'000000'),(.246,'ffffff'),(.752,'e7e7e7'),(.862,'000000')],-1614,1751)
        stitch=mix(nt,seam,thread,'MULTIPLY',.979,-1287,1620)
        sel=ramp(nt,frame,[(.021,tint),(.272,tint),(.299,'f16325' if blue else 'efa83a'),(.313,tint),(.423,tint),(.448,'902d14' if blue else 'a54c16'),(.451,'32211b'),(.476,'221c1c'),(.497,'543d32')],-1275,1252) if i==7 else srgb(tint)
        dye=mix(nt,sel,srgb('daa266' if i==7 else '665546'),'MIX',stitch,-954,1381)
        cloth=mix(nt,cloth,stitch,'MIX',.38,-717,-547)
        bs.inputs['Sheen Weight'].default_value=.066
        bs.inputs['Roughness'].default_value=.68
    else:dye=srgb(tint)
    dye=mix(nt,dye,marks,'MULTIPLY',.916,-889,626)
    dye=mix(nt,dye,srgb('ab9f8b'),'MIX',patch,-642,704)
    return dye,cloth
def attach(me,name):
    with np.load(BASE/'guests'/'cenyit'/(name+'.npz')) as p:
        for tag,kind,key in [('Trama','FLOAT_VECTOR','matco'),('Cintes','FLOAT_VECTOR','surf'),('Canesú','FLOAT','dist')]:
            flat=np.ascontiguousarray(p[key],dtype='f').ravel()
            me.attributes.new(tag,kind,'POINT').data.foreach_set('vector' if kind=='FLOAT_VECTOR' else 'value',flat)

"""Graded Montjuïc ashlar for the church, distinguishing tool and quarry tones.
Smudges flow along the bedding. During the film the accumulated deposits darken the surface."""
from envellit import lime_rind
from assembly import *
def llevant():
    for j,(k,col) in enumerate(zip(DRESSED,[ 'b6a58e','b9a590','bfae99','a69281','cdb89e','b9a68e','b29d88'])):
        lime_rind(k,col,.812,.721+.125*j)
    for k,col,amt,size in [(EARLY,'ad9883',.92,.769),(CUT,'c4b198',.85,.862),(NAT,'b49e86',.892,.919),(REL,'a28e77',1.017,1.106),(DARK,'847569',.97,.873),(OCC,'756153',.855,.966)]:
        m=lime_rind(k,col,amt,size);t=m.node_tree
        if m.get('weathered'):continue
        m['weathered']=True
        p=t.nodes.get('Principled BSDF')
        old=p.inputs['Base Color'].links[0].from_socket
        coord=nd(t,'ShaderNodeTexCoord',-988,1705).outputs['Object']
        pos=nd(t,'ShaderNodeSeparateXYZ',-624,1891)
        edge(t,coord,pos.inputs[0])
        field=nd(t,'ShaderNodeVectorMath',-691,1572);field.operation='MULTIPLY'
        field.inputs[1].default_value=(1.41,1.243,.121);edge(t,coord,field.inputs[0])
        grime=noise(t,field.outputs[0],.946,-390,1593,6,.665,.376)
        soiling=ramp(t,grime,[(.223,'413023'),(.37,'796857'),(.479,'a28f85'),(.529,'c1b4a6'),(.619,'e5d6bc'),(.717,'f9f4ea')],-119,1598)
        q=nd(t,'ShaderNodeValue',397,1108)
        anim(q.outputs[0],'default_value',[(1,.095),(305,.152),(396,.211),(441,.286),(526,.409),(703,.52),(806,.612),(884,.713),(1435,.671)])
        color=mix(t,old,soiling,'MULTIPLY',q.outputs[0],857,649)
        edge(t,color,p.inputs['Base Color'])


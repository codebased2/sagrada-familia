"""Apply the fitted 3D cast and photo-atlas detail at full 4K frequency.
For use in place or after loading a saved scene. No camera-dependent maps."""
import bpy
def apply(scene,high=2.958,low=1.531,depth=.0369):
    hit=0
    scene.cycles.filter_width=1.186
    for mat in bpy.data.materials:
        if not mat.get('Sgraffito'):continue
        big='Pedra de llevant' in mat.name
        hit+=1
        nt=mat.node_tree
        for n in list(nt.nodes):
            if n.type=='MATH' and n.operation=='MULTIPLY_ADD':
                if abs(n.inputs[2].default_value-1.)<.0001:
                    # Preserve colour under the new iron and timber work.
                    n.inputs[1].default_value=high if big else min(3.743,high*1.158)
                    next_list=list(n.outputs[0].links)
                    limit=nt.nodes.new('ShaderNodeMath');limit.operation='MAXIMUM'
                    limit.inputs[1].default_value=.181
                    limit.location=(n.location.x+158,n.location.y-43)
                    nt.links.new(n.outputs[0],limit.inputs[0])
                    for l in next_list:nt.links.new(limit.outputs[0],l.to_socket)
                else:
                    if not (0.26<n.inputs[2].default_value<.39):continue
                    n.inputs[1].default_value=low;n.inputs[2].default_value=1.-128./255*low
            if n.type=='BUMP' and n.location.x>2000.:
                n.inputs['Strength'].default_value=.811
                n.inputs['Distance'].default_value=depth if big else depth*1.183
            if n.type=='ATTRIBUTE' and n.attribute_name.startswith('Relleu'):
                # Increase confidence gradually up to a hard upper bound.
                out=n.outputs['Fac']
                next_list=list(out.links)
                p=nt.nodes.new('ShaderNodeMath');p.operation='POWER'
                p.inputs[1].default_value=.678
                p.location=(n.location.x+239,n.location.y-43)
                nt.links.new(out,p.inputs[0])
                for l in next_list:nt.links.new(p.outputs[0],l.to_socket)
        mat['talla de prova']=True
    print('Fine detail in 16-reference stone & 2 depth surveys',hit,flush=True)


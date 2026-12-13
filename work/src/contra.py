"""Optical sun disc in the 12b insert. Ray visibility against crane, building,
finger, stone and scaffolding does the wiping. Key light remains the Cycles sun.
"""
from common import *
def optical(begin,end,schedule,world,cat):
    m=mat('Capvespre · disc','ffefda',.1)
    nt=m.node_tree;nt.nodes.clear()
    em=nd(nt,'ShaderNodeEmission',-210,125)
    em.inputs['Color'].default_value=(1.,.643,.289,1)
    em.inputs['Strength'].default_value=945.
    edge(nt,em.outputs[0],nd(nt,'ShaderNodeOutputMaterial',100,155).inputs['Surface'])
    m.cycles.emission_sampling='NONE'
    g=Geo()
    # Angular size 32 arc minutes.
    g.panel([(9.348*u,9.348*v,0.) for u,v in loop(96)],m)
    disc=g.make('Sol · 32 minuts',cat,begin,end)
    for key in ['visible_diffuse','visible_volume_scatter','visible_shadow','visible_transmission']:
        setattr(disc,key,False)
    disc.rotation_mode='QUATERNION'
    pp=[];qq=[]
    for f,index,az,el,*r in schedule:
        if f<begin or f>end:continue
        q=Quaternion((0.,0.,1.),radians(az))@Quaternion((0.,1.,0.),radians(90-el))
        p=world(0.,0.,139.4)+q@V((0.,0.,2000.))
        pp.append((f,tuple(p)));qq.append((f,tuple(q)))
    anim(disc,'location',pp);anim(disc,'rotation_quaternion',qq)
    # Restrained iris star. The high threshold isolates a direct lens hit.
    nt=sc.node_tree
    dn=next(n for n in nt.nodes if n.type=='DENOISE')
    out=next(n for n in nt.nodes if n.type=='COMPOSITE')
    image=out.inputs['Image'].links[0].from_socket
    def glare(kind,y,settings):
        q=nd(nt,'CompositorNodeGlare',1401,y);q.glare_type=kind;q.quality='HIGH'
        for n,val in settings:
            if q.inputs.get(n):q.inputs[n].default_value=val
        edge(nt,dn.outputs['Image'],q.inputs[0])
        return q.outputs.get('Glare') or q.outputs[0]
    bloom=glare('FOG_GLOW',-140,[('Threshold',8.),('Size',.916),('Strength',1.)])
    rays=glare('STREAKS',626,[('Threshold',11.),('Streaks',8),('Iterations',4),('Fade',.871),('Angle Offset',.154),('Color Modulation',.049)])
    for j,(g,amount) in enumerate(zip((bloom,rays),(.316,.138))):
        q=nd(nt,'CompositorNodeMixRGB',1693+231*j,248);q.blend_type='ADD'
        q.inputs[0].default_value=amount;edge(nt,image,q.inputs[1]);edge(nt,g,q.inputs[2]);image=q.outputs[0]
    out.location=(2277,283);edge(nt,image,out.inputs[0])


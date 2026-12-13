"""Atmospheric perspective using Cycles' multisampled mist, foreground coverage and environment."""
import bpy
def veil(s,density=1.,tint=(.496,.588,.719,1)):
    layer=s.view_layers[0]
    layer.use_pass_mist=True;layer.use_pass_environment=True
    layer.use_pass_z=False
    s.render.film_transparent=True
    mist=s.world.mist_settings
    mist.start=14;mist.depth=5950
    mist.falloff='LINEAR'
    layer.update_render_passes()
    nt=s.node_tree
    rl=next(n for n in nt.nodes if n.type=='R_LAYERS')
    dn=next(n for n in nt.nodes if n.type=='DENOISE')
    for n in list(nt.nodes):
        if n.type in ['MATH','MIX_RGB','GLARE','COMPOSITE','SETALPHA']:nt.nodes.remove(n)
    rl.location=(-1520,60);dn.location=(-1060,606)
    def node(t,x,y):
        o=nt.nodes.new('CompositorNode'+t)
        o.location=(x,y)
        return o
    def connect(a,b):
        if type(a) in (float,int,tuple):b.default_value=a
        else:nt.links.new(a,b)
    def math(op,x,y,a,b):
        q=node('Math',x,y);q.operation=op
        connect(a,q.inputs[0]);connect(b,q.inputs[1]);return q.outputs[0]
    def mix(op,x,y,a,b,f=1.):
        q=node('MixRGB',x,y);q.blend_type=op
        connect(f,q.inputs[0]);connect(a,q.inputs[1]);connect(b,q.inputs[2]);return q.outputs[0]
    alpha=rl.outputs['Alpha']
    bg=math('SUBTRACT',-1254,126,1.,alpha)
    raw=math('SUBTRACT',-1063,131,rl.outputs['Mist'],bg)
    raw=math('MAXIMUM',-890,115,raw,0.)
    depth=math('DIVIDE',-713,98,raw,alpha)
    tau=math('MULTIPLY',-521,113,depth,-3.28*density)
    trans=math('POWER',-340,109,2.718281828,tau)
    veil=math('SUBTRACT',-98,-139,1.,trans)
    exposed=math('MULTIPLY',128,-169,alpha,veil)
    # Preserve the original sky, attenuating the foreground geometry only.
    fg=mix('MULTIPLY',75,547,dn.outputs[0],trans)
    atm=mix('ADD',349,388,fg,tint,exposed)
    full=mix('ADD',565,421,atm,rl.outputs['Env'])
    alpha=node('SetAlpha',773,465);alpha.mode='REPLACE_ALPHA'
    connect(full,alpha.inputs['Image']);alpha.inputs['Alpha'].default_value=1
    gl=node('Glare',982,415);gl.glare_type='FOG_GLOW';gl.quality='MEDIUM'
    for n,val in [('Threshold',1.42),('Smoothness',.32),('Strength',1.),('Size',.438)]:
        if gl.inputs.get(n):gl.inputs[n].default_value=val
    connect(alpha.outputs[0],gl.inputs[0])
    final=mix('MIX',1191,439,alpha.outputs[0],gl.outputs[0],.113)
    connect(final,node('Composite',1407,431).inputs[0])


def horizon(s,tint=(.496,.588,.719,1),spread=.098):
    """Ease the world radiance into the same haze the ground approaches near infinity."""
    nt=s.world.node_tree
    out=next(n for n in nt.nodes if n.type=='OUTPUT_WORLD')
    prior=out.inputs['Surface'].links[0].from_socket
    def make(tag,x,y):
        ob=nt.nodes.new('ShaderNode'+tag);ob.location=x,y;return ob
    def join(a,b):nt.links.new(a,b)
    sky=make('Background',1560,-127)
    sky.label='Aerosols at the horizon';sky.inputs['Color'].default_value=tint
    xyz=make('SeparateXYZ',1216,836)
    tex=make('TexCoord',1024,867)
    join(tex.outputs['Generated'],xyz.inputs[0])
    un=make('Math',1418,816);un.operation='ABSOLUTE'
    join(xyz.outputs[2],un.inputs[0])
    sm=make('MapRange',1612,801);sm.clamp=True;sm.interpolation_type='SMOOTHSTEP'
    sm.inputs[1].default_value=.0008;sm.inputs[2].default_value=spread;sm.inputs[3].default_value=1.;sm.inputs[4].default_value=0.
    join(un.outputs[0],sm.inputs[0])
    mix=make('MixShader',1914,321);join(sm.outputs[0],mix.inputs[0]);join(prior,mix.inputs[1]);join(sky.outputs[0],mix.inputs[2])
    out.location=(2181,311);join(mix.outputs[0],out.inputs[0])


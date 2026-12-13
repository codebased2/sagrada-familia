from common import *
SKIES=['qwantani_sunrise_puresky','kloofendal_38d_partly_cloudy_puresky','qwantani_late_afternoon_puresky','kloofendal_misty_morning_puresky','qwantani_dusk_1_puresky','qwantani_dawn_puresky']
def sunlight(schedule):
    world=sc.world=D.worlds.new('Air over the Eixample')
    world.use_nodes=True;nt=world.node_tree;nt.nodes.clear()
    a=nd(nt,'ShaderNodeTexCoord',-1400,520).outputs['Generated']
    props=json.loads((BASE/'surf/light.json').read_text())
    colorrot=nd(nt,'ShaderNodeMapping',-1180,510);edge(nt,a,colorrot.inputs['Vector'])
    ends=[l[0]-1 for l in schedule[1:]]+[1440]
    sun=lamp('Sun / one moving azimuth','SUN',(0,0,12),(0,0,0),4,'fff3dd',.015)
    sun.rotation_mode='QUATERNION';cursky=None;out=None
    def sequence(index,fn=lambda a:a):
        return [(f,fn(v[index])) for v in schedule for f in [v[0]]]
    def sp(x):return x%360
    def rot(v):
        return Quaternion((0,0,1),radians(v[2]))@Quaternion((0,1,0),radians(90-v[3]))
    def phase(v):return radians(props[SKIES[v[1]]][2]-v[2])
    # Mathutils reduces axis angles across the ±180° meridian. Keep consecutive
    # quaternion keys in a common hemisphere to avoid a midday plunge at sunset.
    anchors=[]
    for v in schedule:
        q=rot(v)
        if anchors and q.dot(anchors[-1][1])<0:q.negate()
        anchors.append((v[0],q))
    anim(sun,'rotation_quaternion',anchors)
    anim(sun.data,'energy',sequence(4))
    anim(sun.data,'color',sequence(5,lambda c:srgb(c)[:3]))
    anim(sun.data,'angle',sequence(6,lambda a:radians(a)))
    anim(colorrot.inputs['Rotation'],'default_value',[(v[0],phase(v)) for v in schedule],index=2)
    gain=nd(nt,'ShaderNodeValue',-982,-43)
    anim(gain.outputs[0],'default_value',sequence(7))
    for j,k in enumerate(sorted(set(v[1] for v in schedule))):
        path=BASE/'surf'/(SKIES[k]+'.hdr');med=props[SKIES[k]][0];y=1240-j*404
        sky=nd(nt,'ShaderNodeTexEnvironment',-830,y);sky.image=D.images.load(str(path),check_existing=True)
        edge(nt,colorrot.outputs['Vector'],sky.inputs['Vector'])
        cap=nd(nt,'ShaderNodeVectorMath',-502,y);cap.operation='MINIMUM'
        cap.inputs[1].default_value=(med*9,med*9,med*9)
        edge(nt,sky.outputs[0],cap.inputs[0])
        mul=scale(nt,cap.outputs[0],1./max(med,.01),-292,y)
        light=nd(nt,'ShaderNodeBackground',-78,y)
        edge(nt,mul,light.inputs[0]);edge(nt,gain.outputs[0],light.inputs[1])
        if out is None:out=light.outputs[0]
        else:
            mixw=nd(nt,'ShaderNodeMixShader',152+j*180,y+265)
            edge(nt,out,mixw.inputs[1]);edge(nt,light.outputs[0],mixw.inputs[2])
            anim(mixw.inputs[0],'default_value',sequence(1,lambda a:float(a==k)))
            out=mixw.outputs[0]
    end=nd(nt,'ShaderNodeOutputWorld',1390,142)
    edge(nt,out,end.inputs['Surface'])
    world.mist_settings.start=18;world.mist_settings.depth=32000
    world.mist_settings.falloff='LINEAR'
    sc.view_layers[0].use_pass_mist=False;sc.view_layers[0].use_pass_z=True
def atmosphere(interior=False,glow=.089,haze=1.):
    sc.use_nodes=True
    nt=sc.node_tree;nt.nodes.clear()
    sc.cycles.use_denoising=False
    sc.view_layers[0].cycles.denoising_store_passes=True
    sc.view_layers[0].update_render_passes()
    rl=nd(nt,'CompositorNodeRLayers',-1225,300)
    image=rl.outputs['Image']
    dn=nd(nt,'CompositorNodeDenoise',-892,537)
    dn.use_hdr=True;dn.prefilter='ACCURATE'
    edge(nt,image,dn.inputs['Image'])
    for key in ('Normal','Albedo'):
        if rl.outputs.get('Denoising '+key):edge(nt,rl.outputs['Denoising '+key],dn.inputs[key])
    image=dn.outputs['Image']
    if not interior:
        # A mild atmospheric veil confined to real geometry, leaving the skydome intact.
        mn=nd(nt,'CompositorNodeMath',-483,-20);mn.operation='MULTIPLY';mn.inputs[1].default_value=.000422*haze
        edge(nt,rl.outputs['Depth'],mn.inputs[0])
        cut=nd(nt,'CompositorNodeMath',-485,-203);cut.operation='LESS_THAN';cut.inputs[1].default_value=24999
        edge(nt,rl.outputs['Depth'],cut.inputs[0])
        mul=nd(nt,'CompositorNodeMath',-245,-32);mul.operation='MULTIPLY'
        # Smooth distance response, no horizon discontinuity within the terrain.
        ex=nd(nt,'CompositorNodeMath',-244,-285);ex.operation='ADD';ex.inputs[1].default_value=1.
        edge(nt,mn.outputs[0],ex.inputs[0])
        de=nd(nt,'CompositorNodeMath',-140,-192);de.operation='DIVIDE'
        edge(nt,mn.outputs[0],de.inputs[0]);edge(nt,ex.outputs[0],de.inputs[1])
        edge(nt,de.outputs[0],mul.inputs[0]);edge(nt,cut.outputs[0],mul.inputs[1])
        fog=nd(nt,'CompositorNodeMixRGB',-20,230);fog.blend_type='MIX'
        edge(nt,mul.outputs[0],fog.inputs[0]);edge(nt,image,fog.inputs[1])
        fog.inputs[2].default_value=(.404,.479,.56,1)
        image=fog.outputs[0]
    if glow>0:
        gl=nd(nt,'CompositorNodeGlare',188,128);gl.glare_type='FOG_GLOW';gl.quality='HIGH'
        for name,val in [('Threshold',1.35),('Smoothness',.34),('Strength',1.),('Size',.44)]:
            if gl.inputs.get(name):gl.inputs[name].default_value=val
        edge(nt,image,gl.inputs[0])
        add=nd(nt,'CompositorNodeMixRGB',472,266);add.blend_type='MIX'
        add.inputs[0].default_value=glow;edge(nt,image,add.inputs[1]);edge(nt,gl.outputs[0],add.inputs[2])
        image=add.outputs[0]
    edge(nt,image,nd(nt,'CompositorNodeComposite',735,278).inputs[0])
def basic_sky(i=2,az=-52,alt=22,power=6,col='ffdfaf',radius=.8,strength=.295):
    s=(i,az,alt,power,col,radius,strength)
    sunlight([(1,*s),(1440,*s)])
    atmosphere()
def check(f,w=1024,spp=8,prefix='test',ext='jpg',height=None):
    sc.frame_set(int(f));bpy.context.view_layer.update()
    sc.render.resolution_x=w;sc.render.resolution_y=height or round(w*9/16)
    sc.cycles.samples=spp;sc.cycles.adaptive_min_samples=max(1,min(spp//2,8))
    sc.render.image_settings.color_depth='8';sc.render.image_settings.file_format='JPEG' if ext=='jpg' else 'PNG'
    sc.render.image_settings.quality=97
    sc.render.filepath=str(BASE/'tests'/('%s_%04d.%s'%(prefix,f,ext)))
    note('Test',sc.render.filepath,len(sc.objects),'objects',sum(len(m.polygons) for m in D.meshes),'faces',sc.camera.name)
    bpy.ops.render.render(write_still=True)
def save(name='Film',frame=1407,pack=False,folder='3d'):
    sc.frame_set(frame);bpy.context.view_layer.update()
    if pack:bpy.ops.file.pack_all()
    for screen in D.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                s=a.spaces.active;s.region_3d.view_perspective='CAMERA'
                s.clip_end=18000;s.overlay.show_overlays=False
                s.shading.color_type='MATERIAL';s.shading.light='STUDIO'
                s.shading.show_cavity=True;s.shading.cavity_type='BOTH'
    out=BASE/folder/(name+'.blend')
    sc.render.filepath='//renders/frame_'
    note('Save',out,len(sc.objects),sum(len(m.polygons) for m in D.meshes))
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=True)
def finish(name='wip',frames='1407',frame=1407):
    if 'save' in args:save(name,frame,'pack' in args,option('dir','3d'))
    if 'norender' not in args:
        for f in option('f',frames).split(','):
            check(int(f),int(option('w',1088)),int(option('s',8)),option('prefix',name))


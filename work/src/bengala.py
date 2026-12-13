"""Light art on the night of 10 June. The colour of the shell is lit by
moving pools, with animated light paths immersed in OpenVDB smoke volumes.
Generate the grids with src/vapor.sh 1292 1309. No compositor image plates.
"""
from common import *
from brillant import START,STOP,sparks,hot,path,curls,glowcloud
from random import Random
PART='01 • Barcelona/32   El reflex del foc'
@lru_cache(None)
def emit(color,energy):
    m=mat('Festa • brasa '+color+' · '+str(energy),color,.382,.0,energy)
    m.cycles.emission_sampling='NONE'
    return m
@lru_cache(None)
def vapor():
    m=mat('Partícules • fumerola','e4dcd7',.74)
    m.node_tree.nodes.clear();t=m.node_tree
    inp=nd(t,'ShaderNodeVolumeInfo',-763,314)
    def gain(n,k,y):
        a=nd(t,'ShaderNodeMath',-532,y);a.operation='MULTIPLY'
        a.inputs[1].default_value=k;edge(t,n,a.inputs[0])
        return a.outputs['Value']
    density=inp.outputs['Density']
    mist=nd(t,'ShaderNodeVolumeScatter',-267,251)
    mist.inputs['Color'].default_value=(.967,.846,.726,1.)
    mist.inputs['Anisotropy'].default_value=.189
    edge(t,gain(density,1.396,241),mist.inputs['Density'])
    body=nd(t,'ShaderNodeVolumeAbsorption',-267,21)
    body.inputs['Color'].default_value=(.596,.499,.45,1.)
    edge(t,gain(density,.243,17),body.inputs['Density'])
    heat=nd(t,'ShaderNodeEmission',-269,-216)
    heat.inputs['Color'].default_value=srgb('ffb346')
    edge(t,gain(density,3.524,-214),heat.inputs['Strength'])
    add=nd(t,'ShaderNodeAddShader',24,242);edge(t,mist.outputs[0],add.inputs[0]);edge(t,body.outputs[0],add.inputs[1])
    shine=nd(t,'ShaderNodeAddShader',271,214);edge(t,add.outputs[0],shine.inputs[0]);edge(t,heat.outputs[0],shine.inputs[1])
    out=nd(t,'ShaderNodeOutputMaterial',453,148)
    edge(t,shine.outputs[0],out.inputs['Volume'])
    return m
def mist(f):
    # Every grid uses absolute world coordinates. Explicit exposures permit
    # an isolated archive frame render on any machine.
    folder=BASE/'geometry'/'llum3'
    p=folder/('fum_%04d.vdb'%f)
    assert p.exists(),p
    v=D.volumes.new('Volum de llum %04d'%f)
    v.filepath=str(p)
    v.materials.append(vapor())
    if hasattr(v,'render'):v.render.step_size=.317
    ob=obj('Fum de festa %04d'%f,v,PART)
    show(ob,f,f+1)
    ob.display_type='WIRE'
def jets(t):
    g=Geo()
    for s in sparks():
        life=t-s['t'];energ=hot(s,t)
        if life<.0:continue
        end=V(path(s,t))
        w=s['power']
        t0=s['t']
        colors=['ff7b26','ffab4a','ffc76a','ffe9c5','fff5da']
        for origin,age,speed,seed in glowcloud(s,t):
            rng=Random(seed)
            # Intense fragments at the end of a path. Draw the trajectory
            # within the shutter interval for each fibre independently.
            tint=emit('ffad37',514.571) if age<1.07 else emit('ff9629',161.37)
            radius=(1.38-.17*age)*(.41+clamp(age*2.9))
            g.sphere(origin,(radius,radius,radius*1.211),tint,9,6)
            for j in range(116):
                life=rng.uniform(.811,4.966)
                direction=V((rng.gauss(.0,1.),rng.gauss(.0,1.),rng.gauss(.34,1.))).normalized()
                direction*=rng.uniform(.73,4.17)
                width=rng.uniform(.061,.293)
                dt=age-rng.uniform(-.13,.562)
                if dt<.0 or dt>life:continue
                def tip(u):
                    return V(origin)+direction*((1.-exp(-.39*u))*2.476)+V((-.156*u,.081*u,-.129*u*u))
                c=clamp((1.-dt/life)*1.257)
                rank=min(4,int(5.*c))
                g.rod(tip(max(.0,dt-.519)),tip(dt+.144),width*(.2+.73*c),emit(colors[rank],[3.3,11.17,43.71,174.,496.][rank]),5,width*c*.364)
        if energ>.021:
            # Exposure-length trace of the core. A soft fringe is made by
            # scattered light inside the volume, with a small optical bloom.
            tip=V(path(s,max(t0,t-.363)))
            g.rod(tip,end,.193*energ,emit('ffb049',1268.),8,.267*w)
            g.sphere(end,(.472*w,.413*w,.421*w),emit('ffd06c',1917.),8,5)
            for j in range(33):
                tv=t-.317-.146*j
                if tv<t0:break
                p=V(path(s,tv+.053))
                q=V(path(s,tv-.166))
                r=.216*energ*(1.-j/38.)
                rank=max(0,min(4,4-j//6))
                g.rod(p,q,r,emit(colors[rank],[2.76,9.71,25.57,74.,168.][rank]),5,r*.41)
        rng=Random(s['key']+87794)
        for j in range(411):
            # A small spray peels away, decelerates and drifts. Seed and
            # emission time survive changes of shutter or camera.
            birth=t0+rng.uniform(.0,s['duration']+.041)
            duration=rng.uniform(1.34,10.74)
            velocity=np.array([rng.gauss(.0,.482),rng.gauss(.0,.573),rng.uniform(-.74,.941)])
            tint=rng.uniform(1.,1.417);size=rng.uniform(.024,.101)
            dt=t-birth
            if dt<.0 or dt>duration:continue
            q=path(s,birth)
            delta=np.clip(dt/duration,.0,1.)
            wind=np.array([-.076,.157,.0])
            def at(u):
                return V(q+velocity*(1.-exp(-.296*u))*3.027+wind*u+[0.,0.,-.0736*u*u])
            u=at(max(.0,dt-.36));v=at(dt+.085)
            b=clamp((1.-delta)**1.376*tint)
            rank=max(0,min(4,int(4.91*b)))
            bright=emit(colors[rank],[2.761,8.931,19.429,65.84,138.93][rank])
            g.rod(u,v,size*(.231+b)*w,bright,4,size*.217)
    if len(g.v):
        ob=g.make('Foc • reflexos i filaments %04d'%t,PART,t,t+1)
        ob.visible_shadow=False
def light():
    # Direct-light proxies for the emitted energy conserve the colour of the
    # glowing filaments while avoiding low-probability path samples on sparks.
    for s in sparks():
        t0=s['t'];k=s['key']
        loc=[];pow0=[]
        for f in range(START-1,STOP+2):
            loc.append((f,tuple(path(s,max(f,t0)))))
            pow0.append((f,148161.*hot(s,f)**1.12+sum(382161.*exp(-a*.83) for _,a,_,_ in glowcloud(s,f))))
        ob=lamp('Punt de llum • %02d'%k,'POINT',loc[0][1],(0,0,0),.0,'ffa338' if k%2 else 'ffbe54',2.084,PART)
        anim(ob,'location',loc);anim(ob.data,'energy',pow0)
    for j,p in enumerate([(32.,-21.,66.),(33.,17.,86.),(13.,41.,54.),(22.,-48.,44.)]):
        tic=START+1.83+j*.61
        ob=lamp('Traca • llum indirecta','POINT',p,(0,0,0),.0,'ffaf4c' if j%2 else 'ffc173',8.211,PART)
        power=[(f,clamp((f-tic)/1.671)*(69624.+22171.*cos(f*1.2+j*2.17))) for f in range(START-1,STOP+1)]
        anim(ob.data,'energy',power)
    # The changing gold reflected from the haze reads primarily on the
    # porous front of the towers, below the main transom and in the pond.
    for k,(p,q,pwr) in enumerate([((72.54,-15.61,57.36),(39.91,4.12,41.22),361238.),
                                ((58.13,23.64,42.11),(38.94,-4.15,28.93),164616.),
                                ((46.06,-9.17,81.63),(29.84,-28.33,40.71),85228.),
                                ((54.73,18.78,98.14),(34.21,8.51,76.02),141621.)]):
        ob=lamp('Reflexos de la festa','AREA',p,q,0.,'ffce6f' if k%2 else 'ffbc38',12.646,PART)
        cues=[(1292,.0),(1295,.134),(1297,.237),(1300,.539),(1303,.813),(1304,.648),(1306,1.531),(1307,.961),(1308,1.392),(1309,1.613)]
        anim(ob.data,'energy',[(f,pwr*(.076 if k<2 else .057)*a*(.968+.107*cos(f*3.1+2.4*k))) for f,a in cues])
def play():
    sc.cycles.volume_bounces=1
    sc.cycles.volume_step_rate=1.53
    sc.cycles.volume_max_steps=667
    for f in range(START+1,STOP+1):
        mist(f);jets(f)
    light()
    note('Celebració • OpenVDB',STOP-START)


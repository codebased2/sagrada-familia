"""Construction yard surface, masonry debris and working stations."""
from assembly import *
from furrows import spoil as mound
def age_period():
    for name in [SAPPER,'farmer-in-overalls',GREEN,'lumberjack','factory-worker-character',VEST,'tailor-character']:
        source=asset(name)[0].materials[0]
        nt=source.node_tree;bs=nt.nodes.get('Principled BSDF')
        hue=next(node for node in nt.nodes if node.type=='HUE_SAT')
        hue.inputs['Saturation'].default_value=.126 if name!=VEST else .537
        hue.inputs['Value'].default_value=.57
        col=mix(nt,hue.outputs[0],srgb('dbb688' if name in (GREEN,SAPPER) else 'd1beb3'),'MULTIPLY',.514,53,232)
        if name in (SAPPER,'farmer-in-overalls'):
            col=mix(nt,col,srgb('5c4b37' if name==SAPPER else '433c34'),'MIX',.36,217,118)
        var=nd(nt,'ShaderNodeObjectInfo',-423,710).outputs['Random']
        tint=ramp(nt,var,[(.021,(.376,.294,.227)),(.344,(1.421,1.286,1.157)),(.523,(.737,.735,.813)),(.732,(.611,.515,.423)),(.953,(1.674,1.632,1.433))],-101,651)
        changed=mix(nt,col,tint,'MULTIPLY',.939,376,499)
        edge(nt,changed,bs.inputs['Base Color'])
        bs.inputs['Roughness'].default_value=.879
def packed_earth(g,x,y,rx,ry,swivel,col,rng,level=0):
    # Chips and mule-drawn wear, layered in the actual earth shader.
    g.frame((x,y,level),swivel)
    for i in range(41):
        xx=rng.uniform(-rx,rx)
        yy=rng.gauss(0,ry*.328)
        h=rng.uniform(.008,.087)
        g.sphere((xx,yy,.007),(h*1.651,h*.881,h*.613),rng.choice([EARLY,'Loam','Site soil','Quarry floor']),5,3,.33,rng.random()*T)
    g.frame()
def works(cat,lo=71,hi=270,period=True):
    rng=Random(82138)
    if period:age_period()
    # Broken stones, battens, drays, stacks and sawdust to replace bare soil around the cut.
    g=Geo()
    for i in range(67):
        side=rng.choice([-1,1])
        x=side*rng.uniform(30.41,55.24);y=rng.uniform(-14.84,48)
        if i>52:
            x=rng.uniform(-41,34);y=rng.uniform(-22,1.88)
        if i%4==0 and y<-7:
            h=rng.uniform(.406,1.084)
            mound(g,x,y,2.14*h+1.35,1.27*h+.42,h,rng.uniform(-.93,.72),rng.choice(['Loam','Site soil','Cut','Quarry floor']))
        if i%3:
            packed_earth(g,x,y,rng.uniform(1.8,4.91),rng.uniform(1.6,3.9),rng.random()*T,rng.choice(['Quarry floor','Loam','Cut','Quarry floor','Site soil']),rng)
        chips(g,x,y,.033,9.62,7.741,52,.227,'Rough • 1')
    g.make('Ragstone, spoil and heaps of sand',cat,lo,hi)
    for i,(x,y,ang) in enumerate([(-25.4,3.1,-.17),(-32.32,24.61,.26),(29.6,20.96,1.451),(18.89,-4.6,.25),(-7.,-.43,.057),(26.17,-8.,-.4),(-15.47,4.6,.472),(5.101,-1.318,-.245),(17.712,49.71,.53),(-9.564,50.42,.428)]):
        g=Geo((x,y,.095),ang)
        g.box((0,0,.003),(4.758,.584,.194),'Timber')
        for side in (-1,1):g.box((1.708*side,0,.125),(.281,3.226,.22),'Timber')
        for j in range(rng.randrange(25,52)):
            g.box((rng.uniform(-.67,.68),j%6*.39-1.044,.25+.11*(j//6)),(rng.uniform(4.47,6.21),.367,.101),'Formwork',rng.uniform(-.012,.012))
        for j in range(6):
            d=rng.uniform(-2.113,1.864)
            g.beam((d,-2.121+rng.uniform(-1.71,.16),.074),(d+.16,-.827,.91),.179,.151,'Timber')
        for j in range(rng.randint(2,6)):g.cyl(2.65+.793*j,-1.774+rng.uniform(-.2,.23),.08,rng.uniform(.628,1.037),.294,'Timber',9)
        g.make('Piled boards • '+str(i),cat,lo,hi)
    g=Geo()
    for i,(p,q,a,b) in enumerate([((-52.2,-39,.063),(-49.21,34.72,.063),lo,lo+65),((43.25,-5.89,.05),(-46.714,-7.27,.05),lo+14,lo+107),((48.318,43,.05),(50.72,-43.1,.05),lo+52,lo+138),((-43.,-23.93,.064),(46.95,-23.48,.063),lo+80,lo+167)]):
        if b>hi:continue
        o=transit(cat,p,q,a,b,'horse-cart',2.086,'trot',13)
    for i in range(41):
        side=rng.choice([-1,1])
        x=side*rng.uniform(29,48);y=rng.uniform(-21,36)
        if i>25:x,y=rng.uniform(-40,40),rng.uniform(-27,-.82)
        a=rng.randint(lo-11,hi-39);b=min(hi,rng.randint(a+25,a+77))
        name=rng.choice([VEST,GREEN,'farmer-in-overalls','lumberjack',SAPPER])
        transit(cat,(x,y,.064),(x+rng.uniform(-4.6,4.6),y+rng.choice([-1,1])*rng.uniform(5.9,12.37),.051),a,b,name,rng.uniform(1.651,1.796),'walk',period=rng.choice([8,11,13]))
def floorwork(cat):
    rng=Random(7008)
    g=Geo()
    for i in range(20):
        x=rng.uniform(-14.83,16.4);y=rng.uniform(9.3,32.1)
        packed_earth(g,x,y,rng.uniform(.8,2.631),rng.uniform(1.,1.718),rng.uniform(-.7,.8),rng.choice(['Loam','Site soil','Quarry floor']),rng,-10.)
        if i%3==1 and not (abs(x+7.37)<2.7 and 21.48<y<28.63):mound(g,x,y,.982,.83,.625,rng.uniform(-1,1),rng.choice(['Cut','Site soil'] ),-10.)
        chips(g,x,y,-9.968,4.85,3,20,.087,'Rough • 1')
    g.make('Lime dust, cart tracks',cat,71,141)

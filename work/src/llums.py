"""Electric light in the district after sunset. Masks are assigned per parcel
and storey on the actual cadastral walls. Window occupation, lamp models,
traffic and switch-on order are impressionistic."""
from common import *
from random import Random
from barcelona import level,urban
EIX='01 • Barcelona/10   Posta de sol'
DUSK=[(1013,0.),(1068,0.),(1071,.0),(1074,.0),(1075,.0),(1077,0.),(1090,0.),(1093,.047),(1095,.114),(1097,.254),(1099,.437),(1100,.559),(1101,.677),(1102,.789),(1103,.837),(1104,.864),(1105,.874),(1107,.924),(1110,.989),(1115,1.),(1116,.013),(1117,0.),(1273,0.),(1282,.336),(1289,.835),(1295,1.),(1296,0.),(1368,0.),(1369,.86),(1379,.763),(1387,.544),(1393,.264),(1399,.069),(1405,.0),(1440,.0)]
@lru_cache(None)
def lights():
    members=[]
    for i,col in enumerate(['ffdfb6','ffb774','ffedca','ffac6c','ffe8bf','adccdc','e7efe4','ffda89','fffcde','9ebdd6','cfb683','ff8061']):
        m=mat('Eixample • llum domèstica '+str(i+1),'53493a',.468,.114)
        bs=m.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Emission Color'].default_value=srgb(col)
        p=[.84,.61,1.094,1.258,.296,.212,.382,1.872,1.913,.387,.766,1.112][i]
        anim(bs.inputs['Emission Strength'],'default_value',[(f,max(0.,p*t*(1+.15*sin(f*17+i)))) for f,t in DUSK])
        m.cycles.emission_sampling='NONE'
        members.append(m)
    return members
def lit_era(first,last):
    # Exclude luminous window geometry entirely while the sunlight is up.
    return [(1092,1116)] if first<1113 else [(1281,1296)] if first<1296 else [(1369,1405)]
def bind(g,first,last,title):
    group1=None
    for a,b in lit_era(first,last):
        if a>last or b<=first:continue
        if not group1:group1=g.make(title,EIX,a,b)
        else:
            obj2=group1.copy();group(EIX).objects.link(obj2)
            obj2.animation_data_clear();show(obj2,a,b)
def homes(first,last,rmax=2704.):
    from heretat import limit_height
    lamps=lights();g=Geo();total=0
    for idx,year,n,xy in urban['parts']:
        x=sum(t[0] for t in xy)/len(xy);y=sum(t[1] for t in xy)/len(xy)
        r=hypot(x,y)
        if r>rmax or (abs(x)<63 and abs(y+8)<64) or n<2:continue
        if last<=1161 and x>.061*r and y>0:continue
        if r>2134:continue
        rng=Random(str(idx)+' vespre')
        if rng.random()<.109:continue
        nr=limit_height('late',idx,year,n,r,x,y)
        z=level(x,y)
        h=3.19 if year>1958 else 3.49
        for (x1,y1),(x2,y2) in zip(xy,xy[1:]+xy[:1]):
            dx=x2-x1;dy=y2-y1;L=hypot(dx,dy)
            if L<6.2 or (-x*dy+y*dx)<.013*r*L:continue
            if r>923 and rng.random()<.39:continue
            g.frame((x1,y1,z),atan2(dy,dx))
            span=max(2,round(L/3.426));pitch=L/span
            if r<577 and rng.random()<.407:
                from fanal import bulb
                m=bulb(rng.randrange(0,11),True)
                for k in range(span):
                    if rng.random()<.412:continue
                    a=(k+.161)*pitch;b=(k+.831)*pitch
                    bt=.416+max(.0,rng.uniform(-.392,.416))
                    ht=rng.uniform(2.162,2.924)
                    g.panel([(a,-.104,bt),(b,-.104,bt),(b,-.104,ht),(a,-.104,ht)],m)
            for j in range(1,nr):
                low=j*h+rng.uniform(.639,1.171)
                if rng.random()<.296:continue
                col=rng.choice(lamps)
                for k in range(span):
                    if rng.random()>(.315 if r<644 else .249):continue
                    w=min(pitch*.357,rng.uniform(.456,.811))
                    x0=(k+.503)*pitch
                    b=low+rng.uniform(-.092,.136)
                    t=b+rng.uniform(.832,1.697)
                    m=col if rng.random()<.752 else rng.choice(lamps)
                    if r<407:
                        for s in [-1,1]:
                            xstart=x0+.035*s;end=x0+w*s
                            g.panel([(xstart,-.139,b),(end,-.139,b),(end,-.139,t),(xstart,-.139,t)],m if s<0 or rng.random()<.793 else lamps[4])
                    else:
                        g.panel([(x0-w,-.059,b),(x0+w,-.059,b),(x0+w,-.059,t),(x0-w,-.059,t)],m)
                    total+=1
    g.frame();bind(g,first,last,'Llums de les cases • Eixample')
    note('Finestres al vespre',total)
    from fanal import roads
    roads(first,last)
def blue_hour(scene):
    world=scene.world.node_tree
    horizon=next(obj for obj in world.nodes if obj.label=='Aerosols at the horizon')
    color=horizon.inputs['Color']
    comp=next(n for n in scene.node_tree.nodes if n.type=='MIX_RGB' and n.blend_type=='ADD' and not n.inputs[2].is_linked)
    shift=[(f,(*V((.481,.577,.733)).lerp(V((.026,.038,.082)),min(1.,t*1.139)),1.)) for f,t in DUSK]
    anim(comp.inputs[2],'default_value',shift);anim(color,'default_value',shift)
    for n in scene.node_tree.nodes:
        if n.type=='GLARE' and n.inputs.get('Threshold'):
            anim(n.inputs['Threshold'],'default_value',[(f,1.42-.948*t) for f,t in DUSK])
    glow=next(n for n in scene.node_tree.nodes if n.type=='MIX_RGB' and n.blend_type=='MIX' and n.inputs[2].is_linked and n.inputs[2].links[0].from_node.type=='GLARE')
    anim(glow.inputs[0],'default_value',[(f,.113+.203*t) for f,t in DUSK])


"""Inlaid paving. Pattern inferred from the view of the central aisle (bancs.jpg).
The coloured inserts share the same joints, surface and polish as the slabs."""
from vidre import *
from random import Random
def craft(name,col,i,shine=.166):
    m=pbr(name,col,'marble_01',2.609+.193*i,.296,.000313,shine+.006*i,.127,.000038)
    nt=m.node_tree;ps=nt.nodes.get('Principled BSDF')
    ps.inputs['Coat Weight'].default_value=.374
    ps.inputs['Coat Roughness'].default_value=.079 if 'gent' in args else .127
    ps.inputs['Specular IOR Level'].default_value=.449
    # Little shifts between slabs broaden the reflections of the lamps.
    prior=ps.inputs['Roughness'].links[0].from_socket
    edge(nt,mix(nt,prior,(shine,shine,shine,1.),'MIX',.611,541,-382),ps.inputs['Roughness'])
    if 'visit' in args or 'gent' in args:
        # Keep grazing contact shadows at polished floor level.
        ao=nd(nt,'ShaderNodeAmbientOcclusion',-386,-861)
        ao.samples=6
        ao.inputs['Distance'].default_value=.652
        col=ps.inputs['Base Color'].links[0].from_socket
        occ=nd(nt,'ShaderNodeMath',218,-836);occ.operation='POWER'
        edge(nt,ao.outputs['AO'],occ.inputs[0]);occ.inputs[1].default_value=2.718
        edge(nt,mix(nt,col,occ.outputs[0],'MULTIPLY',.819,596,-841),ps.inputs['Base Color'])
    return m
def marble():
    g=Geo()
    rng=Random(1242010)
    work=[craft('Paviment · crema '+str(i),s,i,.186 if 'gent' in args else .245) for i,s in enumerate(['ccbda4','c7b99e','baad94','c4b59f','b6afa2'])]
    frame=[craft('Paviment · gris '+str(i),s,i,.209) for i,s in enumerate(['a9a598','b1aca2','989996'])]
    wine=[craft('Paviment · grana '+str(i),s,i) for i,s in enumerate(['8d5546','854537','8e594b','92544b'])]
    gray=mat('Paviment • junt','3d281e',.478,.046)
    g.box((0,-4.76,-.118),(105,130,.215),gray)
    # Base slabs. The crossing marks use the same 7.5 m module as the columns.
    for j in range(-45,35):
        y=j*1.25+.625
        for i in range(-29,29):
            x=i*1.25+.625
            if abs(x)>22.53 and abs(y)>16.73 or y>31.56 and abs(x)>16.13:continue
            m=rng.choice(work)
            if abs(x)<1.25 and y<8.25 and y>-46:continue
            mark=abs(y)<1.26 and abs(x)<21.
            if mark:m=rng.choice(frame)
            if mark and (i%6==1 or i%6==4):m=rng.choice(wine)
            g.box((x,y,-.024),(1.2475,1.2475,.049),m)
    # Interlocked diagonals at the foot of each bay in the centre aisle.
    for j in range(-37,7):
        for sign in [-1,1]:
            y=j*1.25
            def pt(a,b):
                return (sign*(.0014+1.2468*a),y+.0014+1.2468*b,.00063)
            def setstone(pts,m):
                a=np.array([pt(u,v) for u,v in pts],np.float64)
                c=a[:,:2].mean(0);a[:,:2]=c+(a[:,:2]-c)*.9981
                if sign<0:a=a[::-1]
                g.panel([tuple(p) for p in a],m)
            gray=rng.choice(frame);red=rng.choice(wine);cream=rng.choice(work)
            if j%6 in [0,5]:
                p=[(0.,0.),(1.,1.),(.39,1.),(.0,.61)]
                q=[(0.,0.),(.58,0.),(1.,.42),(1.,1.)]
                r=[(0.,.61),(.39,1.),(.0,1.)];s=[(.58,0.),(1.,0.),(1.,.42)]
                def reverse(t):return [(u,1.-v) for u,v in t][::-1] if j%6==5 else t
                setstone(reverse(p),red);setstone(reverse(q),gray)
                setstone(reverse(r),gray);setstone(reverse(s),cream)
            else:
                setstone([(.0,.0),(.597,.0),(.597,1.),(.0,1.)],red)
                setstone([(.597,.0),(1.,.0),(1.,1.),(.597,1.)],cream)
    g.make('Marbres i rombes',WINDOWS)


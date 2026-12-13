"""Hoisting the Thassos marble head of Mark. Reference image qa/tasso/10.jpg
shows a yellow spreader, orange double slings, hoists at the cheeks, ratchets
and two guide lines. The sling contact and release times are interpreted."""
from tetramorf import *
from mathutils import Quaternion
X=V((1.,.0,.0));Y=V((.0,1.,.0));Z=V((.0,.0,1.))
def mosaic(g,f,letter):
    data=json.loads((BASE/'type/marc.json').read_text())[letter]
    pal=[mat('Mc • mosaic '+s,s,.237+.017*i,.118) for i,s in enumerate(('5c2930','802433','763134','772226','963235','501620','8e2733','6d2628'))]
    grout=mat('Mc • lletada','c8b9aa',.73,.076)
    for tri in data['base']:
        g.panel([f(a,b,.012) for a,b in tri],grout)
    for k,z,triangles in data['top']:
        for tri in triangles:
            g.panel([f(a,b,z+.00071*cos(a*63+b*9)) for a,b in tri],pal[k])
release={1142:(-.207,.0,1.041),1143:(-.336,.257,1.433),1144:(-.157,.739,.841)}
def foot(level,free,s,d):
    hinge=X*(1.47*s)+Y*(-1.083 if d<0 else .861)+Z*(3.437+.131*d)
    eye=Z*(6.586+level-.173)+X*(1.674*s)+Y*(.187*d-.036)
    # Left line drops clear first. The eye moves outward, then over the
    # inner flank of the wing, with differing fore and aft pendulum phases.
    u=min(1.,free*(1.27 if s<0 else .72)*(.91 if d>0 else 1.23))
    q=eye-Z*2.912+X*(.022*s)+Y*(-.903 if d<0 else .57)
    return hinge.lerp(q,u)+X*(s*(.032+.079*d)*sin(pi*u))+Y*(.132*s*sin(pi*u))
def pulleys(hook):
    strap=mat('Marc • lona de taronja','c0471a',.557,.0)
    tape=mat('Marc • passador','df7132',.419,.093)
    yellow=mat('Marc • pòrtic','e4af32',.472,.165)
    iron=mat('Marc • ferro','41403f',.297,.681)
    sheave=mat('Marc • politja','736853',.271,.632)
    glove=mat('Marc • reforç tèxtil','383034',.643)
    blue=mat('Marc • camisa','2b4552',.719)
    white=mat('Marc • fil de vora','d8c492',.586)
    def rig(level,free,slack):
        g=Geo((0.,.0,-DROP-level))
        beam=Z*(6.586+level)-Y*.036
        fast=beam+Z*.111
        high=Z*(DROP-.767+level)
        g.beam(beam-X*1.89,beam+X*1.89,.224,.217,yellow)
        for d in [-.101,.101]:
            g.beam(beam-X*1.914+Z*d,beam+X*1.914+Z*d,.267,.033,yellow)
        for d in [-.114,.114]:
            g.beam(beam-Y*d-.629*X,beam-Y*d+.629*X,.039,.164,yellow)
            for i in range(19):
                x=(i-9)*.186
                for b in [-.069,.069]:
                    g.rod(beam+X*x+Z*b-Y*d*.95,beam+X*x+Z*b-Y*d*1.271,.017,sheave,6)
        # Short chain above the bridle, a softener under each upper thimble.
        p=beam+Z*2.232
        g.rod(p,high,.046,iron,12)
        g.rod(high-.286*Z,high-.076*Z,.092,yellow,11)
        for j in range(25):
            q=high-Z*(.097*j+.044)
            a=X if j%2 else Y
            g.pipe([q+a*.041*sin(t)+Z*.086*cos(t) for t in circle(14)],.012,iron,6,True)
        for s in [-1.,1.]:
            beamend=fast+X*1.547*s
            g.box(beamend-Z*.073,(.219,.293,.347),iron)
            g.rod(beamend-.229*Y,beamend+.212*Y,.056,sheave,12)
            for d in [-1.,1.]:
                a=beamend+Y*.079*d
                g.beam(a,p+Y*d*.039,.123,.033,strap)
                g.beam(a,a.lerp(p,.121),.143,.041,tape)
                g.rod(a,a+Z*.183,.057,glove,8)
                for f in [.094,.631,.766,.889]:
                    b=a.lerp(p,f)
                    g.rod(b,b+(p-a)*.034,.083,sheave if f==.631 else tape,9)
                g.rod(a.lerp(p,.124)+Y*.084*d,a.lerp(p,.82)+Y*.084*d,.051,strap,10)
                eye=beam+X*(1.674*s)+Y*.187*d-Z*.173
                g.rod(eye-Y*d*.21,eye+Y*d*.062,.051,iron,12)
                g.rod(eye+Z*.071,eye+Z*.236,.061,tape,9)
                g.rod(eye,eye-.114*Z,.036,sheave,9)
                # The lifting caps contact the two flanks, outside the ears.
                base=foot(level,free,s,d)
                inter=base+Z*.083+X*.212*s
                g.rod(base-X*s*.228,base+X*s*.123,.091,iron,12)
                g.rod(base+X*s*.069,base+X*s*.128,.137,sheave,16)
                g.rod(base,inter,.068,iron,10)
                for u in [-.047,.047]:
                    q=inter+Y*u
                    g.rod(q,q+Z*.142,.038,tape,9)
                g.rod(inter+Z*.147-Y*.078,inter+Z*.147+Y*.078,.039,iron,9)
                def at(t,x=0.):
                    return (inter+Z*.143).lerp(eye-Z*.061,t)+(X*(s*.087)+Y*(d*.173-s*.054))*(sin(t*pi)*(1.+slack*(1.14+.31*s)))+Y*x
                for j in range(16):
                    t=j/16;u=(j+1)/16.
                    a,b=at(t),at(u)
                    n0=tape if j in (2,13) else strap
                    if j in (0,1,14,15):n0=glove
                    # Follow the twist of the loose web. A visible line of stitching.
                    def point(v,w):
                        return at(v,.0)+V((.072*sin(v*1.66+d*.29),.072*cos(v*1.66+d*.29),.0))*w
                    g.panel([point(t,-1),point(t,1),point(u,1),point(u,-1)],n0)
                    for w in [-1.,1.]:
                        g.rod(point(t,w),point(u,w),.011,n0,6)
                        g.rod(point(t,w*.76),point(u,w*.76),.003,white,5)
                    g.rod(at(t,.064),at(u,.064),.013,iron,8)
                    if j in (4,8,9):
                        g.rod(a,b,.029,sheave,7)
                if d==1:
                    g.rod(base,at(.254),.022,iron,10)
                    g.beam(at(.242),at(.316),.17,.134,blue)
                    g.rod(at(.291)-X*.12,at(.291)+X*.12,.067,sheave,12)
                    # A narrow hoist chain folded under the flank of the head.
                    anchor=at(.313)+X*(.053*s)
                    pivot=anchor-X*(.037*s)
                    for i in range(41):
                        v=i/40.
                        q=pivot-Z*(.061*i)+X*(.113*s*sin(v*2.174))+Y*(.017*sin(v*5.787))
                        m=X if i%2==0 else Y
                        g.pipe([q+m*.022*sin(t)+Z*.046*cos(t) for t in circle(9)],.008,iron,5,True)
                        pivot+=Y*(.0008*sin(v*2.4))
                else:
                    q=at(.673)
                    g.rod(q-X*.088,q+X*.092,.106,glove,16)
                    g.rod(q-X*.109,q+X*.111,.075,sheave,14)
                    for i in range(7):
                        g.rod(q*.645+at(.195)*.355+Z*.052*i,q*.645+at(.195)*.355+Z*(.052*i+.024),.074,iron,9)
        return g
    g=rig(.0,.0,.0)
    ob=g.make('Marc • balancí i cingles',DECK,1133,1145,parent=hook)
    ob.shape_key_add(name='Tensió',from_mix=False)
    for f,(h,v,slack) in release.items():
        b=rig(h,v,slack)
        assert len(g.v)==len(b.v)
        sk=ob.shape_key_add(name='Retorn %s'%f,from_mix=False)
        sk.data.foreach_set('co',np.asarray(b.v,dtype='f').ravel())
        anim(sk,'value',[(f-1,.0),(f,1.)]+([(f+1,.0)] if f<1144 else []))


def braces():
    # The two diagonal tag lines are sampled on the same points as the
    # webbing attachment and the actor's hands. Slack leaves a slight bow.
    from performance import samples
    ochre=mat('Balancí • corda de maniobra','a87a51',.711)
    brown=mat('Balancí • nus','583d33',.51)
    dark=mat('Balancí • acer','655344',.321,.61)
    tracks=[(1.,-1.017,'lift',.91,'rhand'),(-1.,-2.136,'signal',2.1,'lhand')]
    from muntadors import transfer
    hands={}
    for s,t,who,off,id in tracks:
        data=np.load(BASE/'guests'/'altura'/(who+'.npz'))
        n=len(data['head'])
        seed=72 if s>0 else 75
        def pose(f):
            t=(seed*7+4)%n+(f-1133)*(.641+.247*(1.+sin(seed*2.391)))
            return (1.-abs((t/(n-1.))%2.-1.))*(n-1.)
        hands[who]=transfer(data,1133,1145,seed,pose,None)[id]
    pieces=[]
    for frame,x,y,z,rotation in lio():
        if frame<1133:continue
        g=Geo()
        for s,t,who,off,id in tracks:
            # Hero figure and bridle share the pivot under load.
            high=V((x,y,z-DROP))
            R=Quaternion(Z,rotation)
            drop,free,_=release.get(frame,(.0,.0,.0))
            tail=foot(drop,free,s,-1.)+Z*.083+X*.212*s-Z*drop
            pin=high+R@tail
            a=azimuth('K')
            ang=a+t-pi/2+off*.136
            p=V(polar(*XY['K'],124.954,3.491,a+t))
            local=V(hands[who][frame-1132])
            grip=p+Quaternion(Z,ang)@local*(1.69+.13*sin(t))
            pts=[]
            for j in range(41):
                v=j/40.
                r=pin.lerp(grip,v)
                slack=sin(v*pi)
                seat=clamp((frame-1138.)/4.)
                r+=slack*R@V((.211*s+.064*cos(4.6*v+frame*.711),-.269-.253*seat,-.137-.324*seat-.111*s*free))
                pts.append(r)
            basepin=V((p.x,p.y,p.z+.017))
            pts.extend([grip.lerp(basepin,.13),grip.lerp(basepin,.47)+R@V((-.063*s,-.031,.0)),basepin])
            g.pipe(pts,.0162,ochre,8)
            for j in range(3):g.rod(pts[j],pts[j+1],.024 if j==0 else .019,dark if j==0 else brown,9)
            g.sphere(pin,(.054,.062,.072),dark,9,7)
            tag=R@X
            up=(pts[1]-pin).normalized()
            tag=up.cross(tag).normalized()
            g.pipe([pin+up*(.102+.104*cos(t))+tag*.063*sin(t) for t in circle(13)],.022,dark,6,True)
            for i in range(6):
                q=pin+up*(.246+i*.019)
                g.rod(q,q+up*.016,.033 if i<5 else .041,brown,7)
            g.pipe([pin+up*.313+tag*.036,pin+up*.537+tag*.061,pin+up*.648+tag*.087],.013,ochre,6)
        pieces.append((frame,g))
    g=pieces[0][1]
    ob=g.make('Evangeli • caps de guia',DECK,1133,1145)
    for n,(f,b) in enumerate(pieces):
        sk=ob.shape_key_add(name='Frenada • %04d'%f,from_mix=False)
        if not n:ob.data.shape_keys.use_relative=False
        assert len(b.v)==len(g.v)
        sk.interpolation='KEY_LINEAR'
        sk.data.foreach_set('co',np.array(b.v,'f').ravel())
    sh=ob.data.shape_keys
    anim(sh,'eval_time',[(f,k.frame) for (f,b),k in zip(pieces,sh.key_blocks)])


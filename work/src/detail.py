from common import *
from company import *
from stage import *
from joint import *
from cordage import rigged,wedging
from scanned import *
from mathutils import noise as bnoise
from random import Random
# Cut units have unbroken strata. Masonry maps are reserved for bonded walls.
for ii,(k,col) in enumerate([('Rough • 0','998776'),('Rough • 1','bf9b77'),('Rough • 2','d2b998'),('Rough • 3','a98d6c')]):
    SURF[k]=(col,'sandstone_cracks',1.10+.3*ii,.22,.012,.815,.73,.0022)
SURF['Mortar']=('9d8f74','gravel_ground_01',.74,.36,.006,.73,.69,.0017)
SURF['Lime chips']=('d1b99a','rock_face_03',2.9,.16,.006,.8,.5,.0015)
S='02 • 1882 / Primeres pedres'
def hemp(g,points,radius=.022,twist=True,shade='Rope',detailed=True):
    pts=[V(a) for a in points]
    if not twist:g.pipe(pts,radius,shade,10);return

    trail=[];s=0;axis=None
    for p,q in zip(pts,pts[1:]):
        n=max(1,math.ceil((q-p).length/(radius*.44)))
        axis=(q-p).normalized()
        for j in range(n):trail.append((p.lerp(q,j/n),axis,s+(q-p).length*j/n))
        s+=(q-p).length
    trail.append((pts[-1],axis,s))
    g.pipe([p for p,z,d in trail],radius*.652,shade,9)
    lines=[[] for k in range(3)];ropemat=[pbr('Flax • '+col,col,'medieval_wood',.028,.35,.0012,.93,.81,.0005) for col in ('947250','ae8e63','97815f')]
    strands=[[] for _ in range(6)]
    u=None
    for p,z,d in trail:
        if u is None:u=z.orthogonal().normalized()
        if abs(u.dot(z))>.97:u=z.orthogonal().normalized()
        v=z.cross(u).normalized();u=v.cross(z).normalized()
        for k,line in enumerate(lines):
            a=d/(radius*5.05)*T+k*T/3+.16*sin(d*18.4+1.21*k)+.142*cos(d*9.6+k)
            t=u*cos(a)+v*sin(a)
            line.append(p+t*(radius*(.519+.026*sin(43*d+k))))
            if detailed:
                for j in (0,1):
                    s1=-d/(radius*1.725)*T+j*pi
                    linep=line[-1]+(u*cos(s1)+v*sin(s1))*(radius*.492)
                    strands[k*2+j].append(linep)
    for i,l in enumerate(lines):g.pipe(l,radius*.51,ropemat[i],7)
    if detailed:
        for i,l in enumerate(strands):g.pipe(l,radius*.073,'907c5d',4)
def limestone(g,pos,d,m='Rough • 1',step=.017,seed=167):
    # Each face is sampled in object space. Shared boundary samples round to the same arris.
    rng=Random(seed)
    v=np.array(pos);D0=np.array(d)/2
    edge=.0085
    n=[math.ceil(k/step) for k in d];C=np.maximum(D0-edge,.0001)
    share={}
    nicks=[]
    for i in range(54):
        ids=rng.sample(range(3),3)
        pp=D0.copy()
        pp[ids[0]]*=rng.choice([-1,1]);pp[ids[1]]*=rng.choice([-1,1]);pp[ids[2]]*=rng.uniform(-1,1)
        radius=rng.uniform(.009,.059)
        nicks.append((pp,radius))
    w=np.array([it[0] for it in nicks]);rad=np.array([it[1] for it in nicks])
    def vert(u):
        k=tuple(u)
        if k in share:return share[k]
        pp=D0*(np.float64(u)*2/n-1)
        clipped=np.clip(pp,-C,C);diff=pp-clipped;diff/=np.linalg.norm(diff)
        q=V(pp);broad=bnoise.noise(q*7.3+V((.25,.81,1.65)),noise_basis='PERLIN_ORIGINAL')
        fine=bnoise.noise(q*54.52,noise_basis='PERLIN_ORIGINAL')
        nicks=max(0.,float((rad-np.linalg.norm(w-pp,axis=1)).max()))
        # Overlapping cold-chisel marks stay shallow, with a few lost corners.
        tool=.00176*(abs(sin(134*pp[0]+94*pp[2]+1.3*broad))**8)*(.68+.32*sin(21*pp[0]+5*pp[2]))
        chisel=bnoise.noise(V((q[0]*22+q[2]*21,q[1]*31,q[2]*8.3)),noise_basis='PERLIN_ORIGINAL')
        strength=.0042*broad+.00135*fine+.0024*chisel+tool-.443*nicks
        p=clipped+diff*(edge+strength)+v
        idx=len(g.v);share[k]=idx;g.v.append(g.local(tuple(p)));return idx
    for axis in range(3):
        i=(axis+1)%3;j=(axis+2)%3
        for s in (-1,1):
            uv=[0,0,0];uv[axis]=n[axis] if s>0 else 0
            rows=[]
            for row in range(n[i]+1):
                ar=[];uv[i]=row
                for col in range(n[j]+1):
                    uv[j]=col;ar.append(vert(uv))
                rows.append(ar)
            for a,b in zip(rows,rows[1:]):
                for c in range(n[j]):
                    order=(a[c],b[c],b[c+1],a[c+1])
                    g.fc(order if s>0 else order[::-1],m,True)
def beam_wood(g,p,q,diam=.155,n=13):
    p,q=V(p),V(q);axis=(q-p).normalized()
    u=axis.orthogonal().normalized();v=axis.cross(u)
    sections=[]
    seed=R.random()
    for i in range(8):
        t=i/7
        r=diam*(.532-.067*t)
        center=p.lerp(q,t)+u*(diam*.058*sin(pi*t*3+seed*3))+v*(diam*.031*sin(pi*t*2.5))
        sections.append([tuple(center+(u*cos(a)+v*sin(a))*r*(1+.037*sin(7*a+seed*23)+R.uniform(-.029,.03))) for a in circle(n)])
    g.strip(sections,'Timber',smooth=True)
def chips(g,x0,y0,z,w,d,n,size=.07,cat='Rough • 2',outside=None):
    for i in range(n):
        x=x0+R.uniform(-w/2,w/2);y=y0+R.uniform(-d/2,d/2)
        if outside and not outside(x,y):continue
        a=size*(.064+.94*R.random()**3.4)
        b=a*R.uniform(.46,.98);h=b*R.uniform(.38,.92)
        clr=R.choice([cat,'Rough • 3','Rough • 0','8d7564','766251','d1bfa9'])
        sides=R.randrange(4,7);off=R.random()*T
        rings=[]
        for r,zz in ((.94,-.12),(.97,.22),(.625,.71),(.22,1)):
            rings.append([(x+u*a*r*R.uniform(.61,1.3),y+v*b*r*R.uniform(.68,1.28),z+zz*h*R.uniform(.78,1.32)) for u,v in loop(sides,off)])
        g.strip(rings,clr)
def dust(cat,where,count=600,range_=3.5,zrange=3.,f1=1,f2=70,splash=False):
    rng=Random(8938+f1)
    for i in range(9):
        g=Geo()
        for k in range(count//9):
            x=where[0]+rng.uniform(-range_,range_);y=where[1]+rng.uniform(-range_,range_);z=where[2]+rng.random()*zrange
            if splash:y=where[1]+rng.uniform(-.08,.1)
            r=rng.uniform(.0003,.0019) if not splash else rng.uniform(.001,.0041)
            g.sphere((x,y,z),(r,r*.88,r*.87),rng.choice(['e6c8a1','c2a88b','e3d9c0','9b8d79']),5,3,.36)
        start=f1+(rng.randrange(0,5) if splash else 0)
        ob=g.make('Airborne lime',cat,start,f2)
        dx=rng.uniform(.07,.49);dy=rng.uniform(.01,.15);z=rng.uniform(.12,.51)
        if splash:anim(ob,'location',[(start,(0,0,0)),(start+6,(dx*.4,-dy,.035+z*.37)),(f2,(dx,-2*dy,-z))],'BEZIER')
        else:anim(ob,'location',[(f1,(-dx,-dy,z)),(f2,(dx,dy,-z))])
def volume_slab(cat,name,center,size,density=.004,color='f6e6d0',anis=.31):
    m=D.materials.new(name);m.use_nodes=True;tree=m.node_tree;tree.nodes.clear()
    sh=nd(tree,'ShaderNodeVolumeScatter',-310,60);sh.inputs['Color'].default_value=srgb(color)
    sh.inputs['Density'].default_value=density;sh.inputs['Anisotropy'].default_value=anis
    node=nd(tree,'ShaderNodeOutputMaterial',170,60);edge(tree,sh.outputs[0],node.inputs['Volume'])
    g=Geo();g.box(center,size,m);return g.make(name,cat)
def first():
    R.seed(1882);bnoise.seed_set(1882)
    # The detail stage uses local zero at the base of the crypt trench, ten metres below the church floor.
    cat='02 • 1882/01   The foundation course'
    g=Geo();g.box((0,0,-.151),(44,36,.302),'Site soil')
    g.box((0,0,-.035),(4.89,4.12,.103),'Quarry floor')
    g.make('Footing • floor of the cut',cat)
    # Rough bedding and two thin wedges leave room to strike the slings.
    wedging(cat)
    # Preserve the distribution of unrelated background boards.
    orig=Geo()
    for j in (-1,1):orig.roughblock(.567*j,-.01,.06,.147,.835,.095,.004,'Formwork',.002)
    masonry_bed(cat)
    g=Geo();chips(g,0,-.44,.017,3.68,2.7,2500,.012,'Lime chips',lambda x,y:abs(x)>.74 or abs(y)>.431)
    chips(g,0,.72,0.,9,6.7,2240,.043,'Rough • 2',lambda x,y:abs(x)>.86 or abs(y)>.9)
    g.make('Broken bedding, stone dust',cat)
    for name in ('wooden_bucket_02','stone_01','rock_07','namaqualand_stones_01','wine_barrel_01'):prop_group(name)
    for i in range(156):
        x=R.uniform(-1.94,1.48);y=R.uniform(-1.47,.74)
        if abs(x)<.79 and y>-.451:continue
        scan(R.choice(['stone_01','stone_01','rock_07','namaqualand_stones_01']),cat,(x,y,.013),T*R.random(),w=R.uniform(.028,.095),tilt=R.random()*.15)
    scan('wooden_bucket_02',cat,(-1.41,-.84,.016),1.13,h=.344)
    for i,xy in enumerate([(-2.56,1.45),(-3.62,3.51),(3.73,2.4)]):scan('wine_barrel_01',cat,(*xy,.015),i*2.49,.814)
    scan('wooden_bucket_02',cat,(.468,1.47,.016),-2.8,h=.35)
    # Surface finish built around friable edges, pitting and tool strokes.
    m=pbr('Montjuïc • quarry face','ab9b82','sandstone_cracks',.65,.419,.0055,.913,.921,.0036)
    tree=m.node_tree;bs=tree.nodes.get('Principled BSDF')
    co=next(n for n in tree.nodes if n.type=='TEX_COORD').outputs['Object']
    va=nd(tree,'ShaderNodeVectorMath',-870,1398);va.operation='MULTIPLY'
    va.inputs[1].default_value=(1.287,1.72,4.108);edge(tree,co,va.inputs[0])
    patina=noise(tree,va.outputs[0],5.2,-630,1270,7,.67,.58)
    col=ramp(tree,patina,[(.21,(.24,.20,.14)),(.39,(.66,.584,.46)),(.56,(1.13,1.11,1.065)),(.81,(1.36,1.36,1.23))],-351,1213)
    prev=bs.inputs['Base Color'].links[0].from_socket
    shade=mix(tree,prev,col,'MULTIPLY',.81,265,958)
    speck=noise(tree,co,81,-450,1663,5,.74)
    grime=ramp(tree,speck,[(.27,(.19,.15,.11)),(.39,(.63,.59,.53)),(.69,(1.41,1.39,1.38))],-175,1640)
    edge(tree,mix(tree,shade,grime,'MULTIPLY',.74,526,1101),bs.inputs['Base Color'])
    from daurat import llosa
    lifted=empty('Sling and ashlar • 1882',cat)
    stone=llosa(cat,lifted,m)
    # Three-laid hemp with hand-seized terminations through a wooden lifting block.
    g=Geo()
    for s in (-1,1):
        x=s*.341
        path=[(x*.1,.003,1.92),(x*.29,-.086,1.641),(x*.66,-.269,1.014),(x,-.413,.602),(x,-.411,.062),(x,-.407,-.003),(x,-.359,-.026),(x,.345,-.026),(x,.403,-.005),(x,.42,.051),(x,.419,.574),(x*.72,.299,1.024),(x*.25,.084,1.65),(x*.16,.02,1.92)]
        rigged(g,path,.0272,seed=27+s*17)
        for ii in range(890):
            z=R.uniform(.012,.607);a=R.random()*T
            p=(x+.025*cos(a),-.413+.025*sin(a),z)
            g.rod(p,(p[0]+R.uniform(.001,.005)*cos(a),p[1]+R.uniform(.001,.004)*sin(a),z+R.uniform(-.018,.025)),.00015,R.choice(['c7aa80','765138','b99d71']),4,.00009)
    g.hoop(0,0,1.852,.094,.012,'Wrought',14,6)
    g.roughblock(0,.006,2.061,.258,.156,.35,.024,'Timber',.003)
    for y in (-.087,.087):
        g.box((0,y,2.061),(.057,.011,.39),'Wrought')
        g.rod((0,y-.026,2.065),(0,y+.026,2.065),.043,'Wrought',12)
    release(g.make('Bridle • four falls of hemp',cat,parent=lifted))
    for dx in (-.075,.075):
        g=Geo();hemp(g,[(dx,.012,2.161),(dx,.012,4.22)],.023,True,'Rope',False);release(g.make('Reeving',cat,parent=lifted))
    anim(lifted,'location',[(1,(-.033,.044,1.064)),(12,(-.017,.013,.836)),(27,(.0097,-.012,.524)),(38,(.008,0,.288)),(48,(.0019,.003,.138)),(51,(.0002,.0004,.1019)),(53,(0,0,.09666)),(55,(0,0,.09641)),(60,(0,0,.096)),(70,(0,0,.096))],'BEZIER')
    anim(lifted,'rotation_euler',[(1,(.019,-.027,.067)),(18,(-.009,.019,.036)),(35,(.005,-.007,-.015)),(49,(-.0019,.0024,.004)),(52,(-.00095,.00112,.00065)),(54,(.0,-.00018,.00026)),(57,(0,0,0))],'BEZIER')
    g=Geo()
    for i in (-1,1):
        x=i*1.386
        limestone(g,(x,.10,.29),(1.293,.841,.561),m if i>0 else 'Rough • 3',.0093,20+i)
        for y in ((1.6,2.7) if i>0 else (3.8,4.6)):
            g.roughblock(x,y,.228,1.29,.78,.44,.018,R.choice(['Rough • 1','Rough • 0']),.007)
    g.make('Return stones',cat)
    form='02 • 1882/02   Timber and hand tools'
    g=Geo()
    for i in range(73):
        x=R.uniform(-8.7,7.4);y=R.uniform(3.5,12);h=R.uniform(.28,.71)
        g.roughblock(x,y,h*.5,R.uniform(.62,1.8),R.uniform(.5,1.14),h,.031,R.choice(['Rough • 1','Rough • 2','Rough • 0']),.012,R.uniform(-.4,.46))
    for x in [-16.4,16.5]:g.box((x,4,4.7),(.91,27.5,9.6),'Cut')
    g.box((0,11.1,4.7),(34,1,9.6),'Cut')
    for k in range(8):
        x=-6.64+k*1.91;top=4.9+R.uniform(-.41,.71)
        beam_wood(g,(x,6,-.01),(x+.08,6,top),.186)
        beam_wood(g,(x,8,-.01),(x-.14,8,top),.16)
        beam_wood(g,(x,6,.48),(x+1.96,6,3.7),.13)
        for z in (2.1,4.24):
            g.box((x+.67,6,z),(2.94,.126,.135),'Timber')
            for j in range(4):g.box((x+.91,6.38+j*.394,z+.13),(1.913,.355,.119),'Formwork')
    for x,y in [(-2.1,-.615),(1.87,-.32),(-.9,3.2)]:
        beam_wood(g,(x,y,0),(.07,.05,3.9),.189)
        g.box((x,y,.026),(.485,.473,.052),'Timber')
    for i in range(12):
        hemp(g,[(R.uniform(-4,4),5.1,0.),(R.uniform(-4,4),5.2,7.)],.012,False)
    for i in range(9):
        a=i*.112;g.box((-3.25,2.73,.05+a),(2.75,.54,.11),'Formwork',a*.094)
    g.make('Timber shear legs and bench',form)
    g=Geo()
    for k,x in enumerate([-.6,.089,1.054,1.312,2.029,3.227,3.549,4.82,5.334,6.365]):
        g.box((x,2.1,4.88),(.22 if k%2 else .36,10.89,.086),'Formwork',.24)
    g.box((3.456,.842,4.55),(10,.249,.123),'Timber',-.30)
    g.box((4.056,-1.794,4.52),(10,.198,.138),'Timber',-.19)
    g.make('Skips and intermittent shade from the platform',form)
    g=Geo()
    pts=[(-1.09+(.271+.051*sin(4*a))*cos(a),-.78+.15*sin(a),.041+.004*sin(5*a)) for a in circle(56)[:38]]
    hemp(g,pts,.014,True,'Rope',False)
    g.rod((1.71,-1.122,.042),(2.096,-1.361,.062),.025,'Timber',10,.026)
    g.roughblock(2.096,-1.361,.062,.095,.204,.09,.008,'Wrought',.006,.37)
    g.rod((1.674,-1.713,.034),(1.903,-1.664,.037),.018,'Steel',8,.011)
    g.make('Coils, hammer and chisel',form,bevel=.003)
    team='02 • 1882/03   Ground crew'
    sidecrew(team,lifted)
    player(team,(1.33,3.591,.017),-.74,'tend',VEST,1.723,period=49,cap='46433e')
    transit(team,(3.05,4.696,.009),(-3.1,4.8,.009),-16,109,'gardener-character',1.664,'walk')
    grit(team,(0,0,0))
    dust(team,(.06,.42,0.),820,2.4,2.7)
    # Individual grit follows gravity and remains at rest after contact.
    rng=Random(45818)
    for i in range(77):
        g=Geo();r=rng.uniform(.00057,.0038)
        g.sphere((0,0,0),(r*.878,r*1.48,r*.692),rng.choice(['a69683','b7a48b','9e805e','8e7555','d0c2a7']),6,4,.246,rng.uniform(0,T))
        t0=52+rng.randrange(5);p0=np.array([rng.uniform(-.568,.572),-.434+rng.uniform(-.051,.053),rng.uniform(.029,.086)])
        o=g.make('Grains of sand • resting',team,t0,74)
        vx=rng.uniform(-.133,.245);vy=rng.uniform(-.262,-.079);vz=rng.uniform(.196,.889)
        keys=[];bounce=0;dt=1/24
        z0=.01658+r*.751
        for f in range(t0,72):
            keys.append((f,tuple(p0)))
            p0+=np.array([vx,vy,vz])*dt
            p0[2]-=.5*9.81*dt*dt
            vz-=9.81*dt
            if p0[2]<z0:
                bounce+=1;p0[2]=z0
                vx*=.43;vy*=.431;vz*=-.283
                if bounce==2:
                    keys.append((f+1,tuple(p0)));break
        anim(o,'location',keys)
        anim(o,'rotation_euler',[(t0,(0,0,0)),(keys[-1][0],(rng.uniform(-4,4),rng.uniform(-4,4),rng.uniform(-3.1,3.1)))])
    
    # The dolly descends with the block and settles a fraction of a second behind it.
    def view(t):
        k=ease(t*.88+.06)
        return ((.633+1.047*k,-3.466+.752*t,1.599-.972*k),(-.056+.116*t,-.203,.692-.388*ease(t*1.05+.045)),54.1+1.78*t)
    eye=camera('01   Pedra   •   1882',1,70,view,stop=2.36,focus=lambda t:((V(view(t)[0])-V((.095,-.405,view(t)[1][2]))).length+.018))
    anim(eye.data.dof,"aperture_fstop",[(1,1.24),(24,1.41),(44,2.67),(70,2.37)],"BEZIER")
    basic_sky(1,-22,43,6.82,'ffefd5',1.321,.344)
    fill=lamp('Limestone bounce','AREA',(-2.1,-1.77,2.1),(0,0,.43),77,'afd3ff',4.2)
    sc.frame_end=70


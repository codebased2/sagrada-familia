"""Early aerial rushes. Dress the bent foliage on the north bank, change
the gantry traverse, course the haunches, and improve atmospheric depth."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
import common
name=common.option('from','02_Cindria')
openfile(name)
from stage import *
from barcelona import level
from random import Random
from assembly import Course,aps_xy
import bmesh
def curve(ob,prop,i):
    return next(c for c in channels(ob) if c.data_path==prop and c.array_index==i)
def adjust(ob,prop,axis,fn):
    c=curve(ob,prop,axis)
    v=[fn(*k.co) for k in c.keyframe_points]
    for k,value in zip(c.keyframe_points,v):
        k.co_ui=(k.co[0],value)
    c.update()
def giny():
    # Give the stone a single descending path. The maximum is reached
    # outside the close-up. The engagement and hand targets don't move.
    c=D.objects['Biga en moviment.002']
    q=D.objects['Quadernals.002']
    h=D.objects['Corriola del ternal.002']
    rope=D.objects['Gafes i eslingues.002']
    rock=D.objects['Tambor de la cripta • dovella']
    sc.frame_set(76);bpy.context.view_layer.update()
    assert q.parent==c and abs(rock.location.x+7.352)<.015
    assert abs(h.location.z+6.312)<.013 and abs(rock.location.z+8.258)<.017
    origin=curve(rock,'location',2)
    zcurve=[(54,-9.821),(60,-9.42),(64,-7.84),(68,-7.456),(71,-7.462),
        (74,-7.483),(77,-7.518),(80,-7.558),(82,-7.677),(83,-7.789),(84,-7.938),(85,-8.084)]
    depth={f:prop(f,zcurve)-origin.evaluate(f) for f in range(56,85)}
    for obj in [c,h,rope,rock]:
        adjust(obj,'location',1,lambda t,y:y if t<64 or t>85 else 27.0405-2.511*(1.-ease((t-70.)/15.)))
    for obj in [h,rope,rock]:
        adjust(obj,'location',2,lambda t,z:z+depth.get(round(t),0.))
    adjust(q,'scale',2,lambda t,z:z-depth.get(round(t),0.))
    for obj in [rope,rock]:
        for j in range(3):
            adjust(obj,'rotation_euler',j,lambda t,q:q*(.46+.54*ease((t-80)/5)) if 65<=t<=85 else q)
    ca=sc.camera
    adjust(ca,'location',2,lambda t,z:z+1.162*(1.-ease((t-70.)/10.)))
    # This is a smooth lift following an already suspended load; the
    # camera itself must also keep climbing, without turning back.
    cz=curve(ca,'location',2)
    xs=[(i,cz.evaluate(i)) for i in range(71,89)]
    z0=xs[0][1];z1=xs[-1][1]
    def smoothcam(t,z):
        if t<71:return z0+(t-71)*.04
        if t>88:return z
        u=(t-71.)/17.
        return blend(z0,z1,.209*u+.82*u*u-.029*u**3)
    adjust(ca,'location',2,smoothcam)
    for t in (71,76,79,83,86,89):
        sc.frame_set(t)
        note('Drop',t,list(rock.location),ca.name,ca.location.z,h.location.z+q.scale.z)
        assert abs(h.location.z+q.scale.z+2.203)<.001
def plants():
    rng=Random(9107)
    pal=['333c20','4c552b','5e6a36','65733d','6f7641','7b8143','455734','516744','536038','766443','8c774f']
    mats=[]
    for i,col in enumerate(pal):
        m=mat('Col de paperina • fulla '+str(i),col,.677)
        t=m.node_tree.nodes.get('Principled BSDF')
        t.inputs['Subsurface Weight'].default_value=.041
        t.inputs['Subsurface Scale'].default_value=.0014
        t.inputs['Sheen Weight'].default_value=.047
        mats.append(m)
    # Lobed leaf with curved midrib, two side veins and an asymmetrical drooping tip.
    def cabbage(g,x,y,z,size,count):
        tint=rng.randrange(5);phase=rng.random()*T
        for i in range(count):
            a=phase+i*2.39996+rng.uniform(-.31,.31);ca=cos(a);sa=sin(a)
            scale=size*rng.uniform(.77,1.094)
            ext=1.-.71*i/count
            L=scale*ext;h=scale*(1.03-.343*ext)
            sag=rng.uniform(.43,.93)*ext
            breadth=scale*rng.uniform(.188,.338)
            m=mats[(tint+rng.randrange(4))%9 if rng.uniform(0,1)>.099 else rng.randrange(9,11)]
            bend=rng.uniform(-.29,.31)
            rows=[(0,.111),(.23,.372),(.561,.931),(.79,1.),(.949,.546),(1.,.012)]
            idx=len(g.v)
            for s,(u,span) in enumerate(rows):
                curve=(.57*L*u*u+.43*L*u)
                up=z+h*(1.71*u-.53*u*u-sag*u**3)
                for k in (-1,0,1):
                    delta=breadth*(span*k*(1.+rng.uniform(-.11,.11))+bend*u*u)
                    g.v.append((x+ca*curve-sa*delta,y+sa*curve+ca*delta,up+abs(k)*breadth*span*rng.uniform(.087,.36)))
                if s:
                    for j in range(2):
                        q=idx+3*s+j
                        g.fc((q-3,q,q+1,q-2),m,True)
        if count>6:
            g.sphere((x,y,z+size*.668),(.287*size,.33*size,.298*size),mats[6+tint%3],7,4,.114,phase)
    def tussock(g,x,y,z,r,h,num):
        for i in range(num):
            a=rng.random()*T;ca=cos(a);sa=sin(a)
            bx=x+r*rng.uniform(-1.,1.);by=y+r*rng.uniform(-1.,1.)
            k=rng.uniform(.34,1.21);length=h*rng.uniform(.21,.834)*k
            width=h*rng.uniform(.008,.049)
            m=mats[rng.choice([0,2,3,4,5,8,9,9,10])]
            ix=len(g.v)
            for j,(u,th) in enumerate([(0.,.53),(.54,1.),(.883,.543),(1.0,.012)]):
                for side in (-1,1):
                    g.v.append((bx+ca*length*u**1.8-sa*width*th*side,by+sa*length*u**1.8+ca*width*th*side,z+(1.43*u-.515*u**2)*h*k))
                if j:
                    v=ix+j*2
                    g.fc((v-2,v,v+1,v-1),m,True)
    for ob in [ob for ob in sc.objects if ob.name.startswith('Feixes de Sant Martí')]:
        old=ob.data
        bm=bmesh.new();bm.from_mesh(old)
        bm.faces.ensure_lookup_table()
        veg={i for i,m in enumerate(old.materials) if m.name.startswith('Green •')}
        rm=[];seeds={};grasses=[]
        for poly in bm.faces:
            if poly.material_index not in veg:continue
            vs=poly.verts
            if len(vs)==4:
                mid=(vs[0].co+vs[1].co)*.5
                seeds[tuple(round(c,2) for c in mid[:2])]=tuple(mid)
            if len(vs)==3:
                mid=(vs[0].co+vs[1].co)*.5
                grasses.append((mid.x,mid.y,mid.z))
            rm.append(poly)
        bmesh.ops.delete(bm,geom=rm,context='FACES')
        bm.to_mesh(old);bm.free();old.update()
        note(ob.name,'replace',len(seeds),len(grasses))
        g=Geo()
        for j,(x,y,z) in enumerate(seeds.values()):
            if rng.uniform(0,1)<.123:continue
            detail=y<101 and -124<x<113
            if not detail and rng.random()<.414:continue
            dense=1+(rng.random()<.683) if detail else 1
            for d in range(dense):
                yy=y+rng.uniform(-.066,.076)+.528*d;xx=x+rng.uniform(-.089,.097)
                s=rng.uniform(.261,.549) if detail else rng.uniform(.347,.581)
                cabbage(g,xx,yy,z-.023,s,rng.randint(7,13) if detail else rng.randint(3,6))
        for x,y,z in grasses:
            if rng.random()<.68:tussock(g,x,y,z,.134+rng.random()*.31,rng.uniform(.15,.6),rng.randint(8,25))
        # Broken irregular soil edges, modest bare patches and windblown straw.
        for j in range(85):
            x=rng.uniform(-122,118);y=rng.uniform(63.49,89.7)
            if rng.random()<.469:y=65.6+rng.gauss(0,.61)
            for k in range(rng.randint(1,6)):
                u=x+rng.gauss(0,.69);v=y+rng.gauss(0,.33)
                tussock(g,u,v,level(u,v)-.078,.073+rng.random()*.165,rng.uniform(.151,.56),rng.randint(5,14))
        g.make('Sota els ametllers • cols i fonoll',ob.users_collection[0],1,272)
    # Add scattered seedlings, scrub and dark soil at the end of the plots.
    g=Geo()
    for j in range(193):
        x=rng.uniform(-119,116);y=64.16+.695*sin(x*.189)+rng.uniform(-.619,.314)
        a=[(x,y),(x+.41,y+.21),(x+.79,y+.177),(x+1.17,y)]
        for xx,yy in a:
            if rng.random()<.22:continue
            z=level(xx,yy)
            for p in range(8):
                u=xx+rng.uniform(-.66,.519);v=yy+rng.uniform(-.819,.797)
                g.sphere((u,v,z+rng.uniform(-.076,.005)),(rng.uniform(.092,.41),rng.uniform(.087,.291),rng.uniform(.049,.136)),rng.choice(['635240','6b5e41','72603d','6e663d','80724d']),6,3,.33)
            if rng.random()<.74:tussock(g,xx,yy,z-.03,.171,rng.uniform(.208,.68),rng.randrange(7,31))
    g.make('Pedres a la vora del camí','01 • Barcelona/05   Horts particulars',1,272)

if name=='02_Peo':
    giny()
    finish(option('take','PeoE'),'71,76,80,83,86,89,93',79)
def arcs():
    rng=Random(1641)
    new=Course("Rajola • omplir els ronyons","03 • 1883 — 1889/03   Abans de tancar les voltes",finish=185)
    old=[]
    for ob in sc.objects:
        if not ob.name.startswith('Counterthrust • ambulatory') or ob.type!='MESH':continue
        bm=bmesh.new();bm.from_mesh(ob.data);bm.verts.ensure_lookup_table()
        # Identify only the vertical haunch fill sharing the working elevation
        # 1.142. Keep every sandstone rib, key, springer and pavement in place.
        cap=set()
        for poly in bm.faces:
            if len(poly.verts)!=4:continue
            m=ob.data.materials[poly.material_index].name
            if m not in ['Ochre','Gres rosat','Gres fumat','Rajola']:continue
            if all(abs(v.co.z-1.142)<.001 for v in poly.verts):
                cap.update(poly.verts)
        low={l.other_vert(v) for v in cap for l in v.link_edges if l.other_vert(v).co.z<1.141}
        if len(cap):
            assert len(low)==len(cap)
            old.append(len(cap)//4)
            bmesh.ops.delete(bm,geom=list(cap|low),context='VERTS')
            bm.to_mesh(ob.data);ob.data.update()
        bm.free()
    note('Rebuilt at old contacts',sum(old),old)
    assert sum(old)>500
    # Placed in short lifts of rubble between intersecting webs. Terra-cotta
    # fragments at the toe of a lift and course changes mostly perpendicular
    # to the rise of the back. Compact by sectors, not a triangular pyramid.
    pts=[V(aps_xy(8.16,a*pi/7,-3.416)) for a in range(8)]
    pts+=[V(q) for q in [(-8.16,18.69,-3.416),(-5.22,17.765,-3.613),(0,17.715,-3.68),(5.22,17.765,-3.618),(8.16,18.69,-3.416)]]
    centre=V((0,23.5,.885))
    palette=[pbr('Revoltó • argila vella %d'%i,hue,'dirt_aerial_03',.843,.486,.027,.834,.389,.0051)for i,hue in enumerate(['9e734e','9c6549','745340','a6704f','9a8267','af7951','a98f6c'])]
    lime=pbr('Llit de morter • voltes','806b54','dry_ground_rocks',1.09,.534,.029,.857,.732,.0045)
    def cell(g,verts,b,h,m,taper=.0):
        c=sum((q for q in verts),V((0,0,0)))/4.
        lip=min(.014,h*.17)
        loops=[]
        for z,w in [(b,1.003),(b+h-lip,1.-taper),(b+h,.937-taper)]:
            loops.append([(c.x+(p.x-c.x)*w,c.y+(p.y-c.y)*w,z) for p in verts])
        g.strip(loops,m)
    count=0
    for j,left in enumerate(pts):
        right=pts[(j+1)%len(pts)]
        offset=[-12,-10,-8,-6,-9,-13,-7,-4,-2,0,-1,-5,-9][j]
        span=(right-left).length
        N=max(3,round(span/.389))
        for ii in range(N):
            v=left.lerp(right,(ii+.5)/N)
            rise=(1-(2*(ii+.5)/N-1)**2)**.638
            crown=blend(v.z,.885,.716*rise)
            a0=left.lerp(right,ii/N);a1=left.lerp(right,(ii+1)/N)
            for h in range(17):
                u=h/17.;v=(h+1)/17.
                patch=[p.lerp(centre,z) for p,z in [(a0,u),(a1,u),(a1,v),(a0,v)]]
                sill=blend(crown,.885,min(1.,(u+.04)**.542))+.04
                high=1.142
                if high-sill<.204:continue
                if (patch[1]-patch[0]).cross(patch[2]-patch[0]).z<.0:patch.reverse()
                count+=1
                L=high-sill
                n=max(2,math.ceil(L/rng.uniform(.152,.217)))
                # The load is taken first by the vault on the permanent centring.
                # The treads below the deck are built before the turning course.
                build=147+offset+j%3+round(16*(.63*u+.37*rise))
                finish=162+round(u*3.249)+j%2+round(offset*.577)+round(.67*sin(ii*4.271+.639*j)+1.023*cos(.527*h+1.36*j))
                span0=2+min(5,L/.713)+rng.uniform(-.45,.62)
                phase=build-.13+1.442*sin(1.071*ii+.774*h+.813*j)+.853*cos(h*.643+j)
                phase=clamp(phase,build-1.,finish-2.196)
                done=min(phase+span0+rng.uniform(-.623,.734),finish-.627)
                for part in range(n):
                    t=part/(n-1)
                    at=blend(phase,done,t)+.24*sin(part*2.669+h)
                    z=sill+part/n*L
                    g=new(at,drop=.023)
                    step=L/n
                    cell(g,patch,z-.007,step+.005,lime if part%4==3 else rng.choice(palette),.019)
                    if part==n-1 or step<.06:continue
                    if rng.random()<.36 and h<12:
                        v0,v1,v2,v3=patch
                        b=blend(v0,v1,rng.uniform(.09,.9));e=blend(v3,v2,rng.random())
                        p=blend(b,e,rng.uniform(.11,.84));a=rng.uniform(.038,.114)
                        g.sphere((p.x,p.y,z+step+.002),(a,.71*a,a*.436),rng.choice(palette),6,3,.37)
    note('Block subdivisions',count,len(new.bins))
    new.build()
    # Short temporary landings on the outer gallery. Timbers bearing on the
    # upper haunch are stacked for the next bay. A clear line over the steps.
    c=Course('Passeres de paleta','03 • 1883 — 1889/04   Mestre de cases')
    for j in range(9):
        a=.172+j*.352
        f=131+abs(5-j)*2+int(4*sin(a*3.));end=166+int(j*.594)
        g=c(f,None,0,end,0)
        X=cos(a);Y=sin(a)
        for k in range(3):
            u=a+.037*(k-1)
            g.beam(aps_xy(8.349,u,.221),aps_xy(9.646,u,.218),.244,.092,'Formwork')
        for k in range(2):
            u=a+.146
            for l in range(6):
                r=9.27+.19*(l%2)
                p=aps_xy(r,u+.0383*(l//2),.185+.131*k)
                g.roughblock(*p,.197,.336,.13,.008,rng.choice(palette),.005,a)
        if j%2:
            p=aps_xy(9.622,u+.089,.132)
            g.cyl(p[0],p[1],.194,.541,.19,'Timber',11,.221)
            g.cyl(p[0],p[1],.531,.556,.19,lime,12)
    c.build()
def still_air():
    # Stray smooth mica highlights must not create pixels hotter than the
    # sun. The city used no electric exterior lighting during this shot.
    sc.cycles.sample_clamp_direct=5.198
    sc.cycles.sample_clamp_indirect=3.241
    sc.cycles.filter_width=1.221
    # Remove the razor-thin specular spike on the backs of remote windows.
    for ob in sc.objects:
        if not ob or ob.type!='MESH' or not ob.name.startswith(('Vapor ','Parcel fabric','Mas •','The old city','Block fabric')):
            continue
        for m in ob.data.materials:
            if not m or not m.use_nodes:continue
            bs=m.node_tree.nodes.get('Principled BSDF')
            if bs and not bs.inputs['Roughness'].is_linked and bs.inputs['Roughness'].default_value<.435:
                bs.inputs['Roughness'].default_value=.453
                bs.inputs['Specular IOR Level'].default_value=.331
    if name=='03_Absis':
        for n in sc.node_tree.nodes:
            if n.type=='GLARE':
                for k,v in [('Threshold',2.619),('Strength',.477)]:
                    if n.inputs.get(k):n.inputs[k].default_value=v
        # Catch the last 8% of radiance at the skyline before grading.
        for n in sc.node_tree.nodes:
            if n.type=='MATH' and n.operation=='MULTIPLY' and not n.inputs[1].is_linked and n.inputs[1].default_value<-.5:
                if n.inputs[1].default_value<-1.:
                    target=n.inputs[1]
                    note('Distant optical depth',target.default_value)
                    anim(target,'default_value',[(186,-5.13),(220,-5.36),(247,-5.74),(260,-5.347),(269,-4.963)])
if name in ('03_Absis','02_Cindria'):
    plants();still_air()
    if name=='02_Cindria':arcs()
    finish(option('take','FeixesG'),'147,166' if name=='02_Cindria' else '211,260',157 if name=='02_Cindria' else 219)


"""Festival from the park. Wave slope and phase use deep-water dispersion
for the short wind ripples. The shore, hedge, crowd and distant faces stay
in world space, with primary rays, reflections and transmitted light.
"""
from common import *
from eixos import roadbase
from random import Random
RIBA='01 • Barcelona/31   Festa a l’estany'
ETA=roadbase(126.,.0)+.2138
def ripple():
    # Sample the built rim, down to the last centimetre, in polar rings.
    old=next(o for o in sc.objects if o.name.startswith('Estany • aigua'))
    mat0=old.data.materials[0]
    m=mat0.copy()
    for layer in m.node_tree.nodes:
        if layer.type=='BUMP':
            layer.inputs['Strength'].default_value=.124
            layer.inputs['Distance'].default_value=.032
        elif layer.type=='BSDF_PRINCIPLED':
            layer.inputs['Roughness'].default_value=.051
            layer.inputs['Coat Weight'].default_value=.276
            layer.inputs['Coat Roughness'].default_value=.054
    m.name='Estany • petites ones'
    rim=np.array([tuple(old.matrix_world@v.co) for v in old.data.vertices])
    centre=np.array([126.17,1.069,ETA+.001])
    z=float(rim[:,2].mean())
    c=len(rim)
    a=np.arange(0,c,1/8.)
    R,L=167,len(a)
    rho=1.-np.arange(R)/R
    rim=np.stack([np.interp(a,np.arange(c+1),np.r_[u,u[0]]) for u in rim.T],axis=1)
    v=((rim-centre)[None,:,:]*rho[:,None,None]+centre[None,None,:]).reshape(-1,3)
    v=np.vstack([v,centre]).astype('f')
    v[:,2]=z+.0017
    u=np.arange((R-1)*L)
    w=np.where(u%L==L-1,u-L+1,u+1)
    f=np.stack((u,w,w+L,u+L),axis=1)
    faces=f.tolist()+[[j+(R-1)*L,((j+1)%L)+(R-1)*L,R*L] for j in range(L)]
    me=D.meshes.new('Làmina de la plaça de Gaudí')
    me.from_pydata(v.tolist(),[],faces);me.materials.append(m)
    me.polygons.foreach_set('use_smooth',np.ones(len(faces),'?'))
    me.update()
    if me.polygons[0].normal.z<0.:me.flip_normals()
    surface=obj('Làmina • garbí de juny',me,RIBA)
    base=surface.shape_key_add(name='Calma',from_mix=False)
    # Short-crested interference on top of three broader wave groups.
    # cos(kx-wt) = cos(kx)cos(wt) + sin(kx)sin(wt).
    # A wavelength should cover > 4 subdivisions for legible evolving ridges.
    X,Y=v[:,:2].T
    shore=np.r_[np.repeat(np.clip((1.-rho)*19.,0.,1.),L),1.]
    for k,(wavelength,angle,amp) in enumerate([(1.437,.181,.00271),(1.01,-.423,.00192),(.796,.317,.00211),
                                  (1.247,1.987,.00197),(2.641,2.16,.00264),(.634,1.459,.00164),(3.581,.586,.00389)]):
        k0=T/wavelength
        phase=k0*(X*cos(angle)+Y*sin(angle))+.872*np.sin(X*.49+Y*.567+k*3.17)
        omega=sqrt(9.81*k0*np.tanh(k0*.69))
        envelope=(.611+.259*np.cos(.404*Y-.213*X+.437*k)+.119*np.cos(.831*Y+.537*X+k))*amp*shore
        for f,fn in enumerate((np.cos,np.sin)):
            sk=surface.shape_key_add(name='Onatge %d / %d'%(k+1,f+1),from_mix=False)
            q=v.copy();q[:,2]+=envelope*fn(phase)
            sk.data.foreach_set('co',q.ravel())
            sk.slider_min=-1.
            anim(sk,'value',[(t,float(fn(omega*(t-1278.)/24.+k*2.61))) for t in range(1277,1311)])
    D.objects.remove(old,do_unlink=True)
    note('Curt onatge',c,len(v),np.round(v.min(0),2),np.round(v.max(0),2),z)
def shore():
    # Shrub groups. Build a small library of dense foliage, with individual
    # leaflets folded around a midrib to carry light out into the silhouetted fringe.
    rng=Random(8601)
    hues=['465027','675e31','7e8d44','596831','36422e','77783a','93a458','596a30']
    leafs=[]
    for i,s in enumerate(hues):
        m=mat('Canya • vent '+str(i),s,.435)
        ps=m.node_tree.nodes.get('Principled BSDF')
        ps.inputs['Sheen Weight'].default_value=.169
        ps.inputs['Coat Weight'].default_value=.224
        ps.inputs['Coat Roughness'].default_value=.276
        leafs.append(m)
    eta=ETA+.061
    plants=[]
    for j in range(8):
        g=Geo()
        for h in range(32 if j>3 else 13):
            a=rng.uniform(.0,T)
            r=rng.uniform(.061,.493);le=rng.uniform(.477,1.239)*(1.-r*.641)
            root=V((r*cos(a)*.73,r*sin(a)*.73,-.093))
            end=V((r*cos(a),r*sin(a),le))
            bark='7c5e39' if j<4 else '635333'
            g.rod(root,end,.019,bark,5,.0047)
            for m in range(rng.randint(6,17)):
                la=(m+.32)*2.411+a
                p=root.lerp(end,rng.uniform(.317,1.014))
                u=V((cos(la),sin(la),.0))
                v=V((sin(la),-cos(la),rng.uniform(-.487,.738)))
                extent=rng.uniform(.064,.261)
                z=V((.0,.0,extent*rng.uniform(.121,1.33)))
                dx=u*extent
                mid=p+dx*.491+z*.796
                tip=p+dx+z*.665
                dy=extent*rng.uniform(.106,.298)*v
                m0=rng.choice(leafs)
                for s in (-1.,1.):
                    edge=mid+dy*s-V((.0,.0,.039))
                    g.panel([p,edge,tip,mid],m0)
        first=g.make('Canyís • espiga '+str(j),RIBA)
        plants.append(first)
    for j in range(334):
        if j<211:
            y=rng.uniform(-25.,16.736)
            x=max(98.17,126.19-sqrt(max(.5,(26.214+rng.uniform(.0,3.727))**2-(y-1.14)**2)))
            x-=2.913 if y>2. else .86
            z=eta-.053
            size=rng.uniform(.421,1.09)
        else:
            x=rng.uniform(84.74,87.36)
            y=rng.uniform(-46.,39.1)
            z=eta-.051
            size=rng.uniform(1.246,1.837)
        ref=rng.choice(plants)
        ob=obj('Canyís • riba',ref.data,RIBA)
        ob.location=x,y,z;ob.rotation_euler.z=rng.random()*T
        ob.scale=(size*rng.uniform(.854,1.391),size*rng.uniform(.8,1.488),size)
    for ob in plants:D.objects.remove(ob,do_unlink=True)
    # The low island and vegetation at the right edge of the view.
    g=Geo()
    for j in range(21):
        a=rng.random()*T;r=rng.uniform(.0,1.017)
        x=112.46+r*.671*cos(a);y=-5.353+r*1.391*sin(a)
        g.sphere((x,y,ETA-.012),(.37,.59,rng.uniform(.081,.206)),rng.choice(['857d67','737361','525043','6b5843']),9,6,.124)
    g.make('L’illa dels ànecs',RIBA)
def audience():
    from silenci import observe
    names=['man-in-denim-jacket','middle-aged-man','young-man-in-leather-jacket','man-in-sweater','man-in-bomber-jacket','woman-in-winter-coat']
    # Shared gestures with different heights and azimuths, offset over small clusters.
    rng=Random(163341)
    src=[]
    for i,name in enumerate(names*3):
        ref=observe(name,0.,0.,.0,1.,1601+i,rng.uniform(.488,.69))
        for c in channels(ref.data.shape_keys):
            for key in c.keyframe_points:
                key.co.x=1288.+.384*(key.co.x-912.)+rng.uniform(-5,5)
            c.update()
        src.append(ref)
    seats=[];count=0
    zinc=mat('Tanca de la plaça','574a41',.471,.537)
    g=Geo()
    for i in range(4):
        y1=-43.776+20.7*i
        for h in (.367,.956):g.rod((82.264,y1,ETA+h),(82.264,y1+20.731,ETA+h),.037,zinc,7)
        for k in range(13):
            u=y1+k*20.7/13.
            g.cyl(82.264,u,ETA,ETA+1.037,.031,zinc,7)
    g.make('Cordonada',RIBA)
    for j in range(779):
        if j<271:
            y=rng.uniform(-27.797,18.014)
            x=95.449-.044*(y+6.)**2/17.+rng.uniform(-1.002,1.423)
            if y<-12.:x-=.126*(-y-12.)
            z=ETA+.047
        elif j<591:
            x=rng.uniform(78.983,82.041);y=rng.uniform(-43.,32.)
            z=roadbase(x,y)+.228
        else:
            x=rng.uniform(69.114,75.983);y=rng.uniform(-44.,38.)
            z=roadbase(x,y)+.097
        if any((x-u)**2+(y-v)**2<.404 for u,v in seats):continue
        seats.append((x,y))
        ob=rng.choice(src)
        height=rng.uniform(1.483,1.913)
        c=obj('Mirada • plaça',ob.data,RIBA)
        c.location=(x,y,z)
        c.rotation_euler.z=-pi/2+atan2(y,x)+rng.uniform(-.617,.593)
        c.scale=V(ob.scale)*height
        count+=1
    for ob in src:D.objects.remove(ob,do_unlink=True)
    note('Festival',count,'espectadors')
def amber():
    from barcelona import level
    rng=Random(61424)
    for i,(x,y,e) in enumerate([(88.,-25.,112.),(89.1,-12.2,184.),(89.6,1.142,144.),(87.6,14.63,217.),(81.12,-33.56,294.),(75.23,18.93,342.),(71.914,-7.373,438.),(65.32,17.836,269.),(91.34,-37.544,161.),(117.443,-27.837,246.)]):
        z=level(x,y)+5.17
        g=Geo()
        g.cyl(x,y,z-5.279,z-.79,.074,'2c2e2d',9,.043)
        g.cyl(x,y,z-.93,z-.317,.049,'333736',9,.177)
        g.cyl(x,y,z-.313,z-.241,.237,'564e46',9,.296)
        bulb=mat('A la fira • òptica '+str(i),'e7d8b6',.33)
        bs=bulb.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Emission Color'].default_value=srgb('ffd197')
        anim(bs.inputs['Emission Strength'],'default_value',[(1280,.0),(1285,6.714),(1290,18.937)])
        g.sphere((x,y,z-.141),(.267,.267,.138),bulb,12,7)
        g.cyl(x,y,z-.034,z+.044,.353,'353431',12,.239)
        g.make('Fanal • parc',RIBA)
        ob=lamp('Parc • sodi','POINT',(x,y,z-.291),(0,0,0),e,'ffdfa7' if i%3 else 'ffd492',.354,RIBA)
        anim(ob.data,'energy',[(1280,.0),(1284,.31*e),(1288,e)])
    for s in [-1,1]:
        for j in range(6):
            x=94.-j*18.26
            y=(56.78 if s>0 else 59.412)*s
            z=12.38+5.1*rng.random()
            ob=lamp('Ponent • contorn','AREA',(x,y-s*17.,z-5.31),(x-1.317,y+s*16.,z),1611.,'ffbd86',11.734,RIBA)
            power=rng.uniform(1521.,3746.)
            anim(ob.data,'energy',[(1277,.0),(1283,.33*power),(1289,power)])
def riba():
    ripple();shore();audience();amber()


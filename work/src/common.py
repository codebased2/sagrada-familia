"""Casa de Llum. Metre-based mesh, physical material and animation primitives.
Keyframes persist in Blender. Nothing runs when opening a saved project.
"""
import sys,os,time,random,math,json,bpy
import numpy as np
from pathlib import Path
from math import pi,cos,sin,sqrt,hypot,tan,atan2,asin,radians,degrees,exp,log,floor,ceil
from mathutils import Vector as V, Matrix, Quaternion
from collections import defaultdict
from functools import lru_cache
T=2*pi
BASE=Path(__file__).resolve().parent.parent
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def option(k,default=''):
    return next((x[len(k)+1:] for x in args if x.startswith(k+'=')),default)
def blend(a,b,t):return a+(b-a)*t
def clamp(t,a=0,b=1):return min(b,max(t,a))
def ease(t):t=clamp(t);return t*t*(3.-2.*t)
def vec(a,b,t):return V(a).lerp(V(b),t)
def remap(t,l,h,a,b):return blend(a,b,clamp((t-l)/(h-l)))
def prop(t,keys):
    for (a,b),(c,d) in zip(keys,keys[1:]):
        if t<=c:return remap(t,a,c,b,d)
    return keys[-1][1]
def circle(n,off=0):return [T*i/n+off for i in range(n)]
def polar(x,y,z,r,a):return (x+r*cos(a),y+r*sin(a),z)
def srgb(s):
    if type(s)!=str:return (*s,1) if len(s)==3 else s
    return tuple(((int(s[i:i+2],16)/255+0.055)/1.055)**2.4 for i in (0,2,4))+(1.,)
def note(*a):print('  •',*a,flush=True)
R=random.Random(1882)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
sc.name='Sagrada Família   /   1882 — demà'
sc.render.fps=24;sc.render.fps_base=1
sc.frame_start=1;sc.frame_end=1440
sc.unit_settings.system='METRIC'
sc.render.use_file_extension=True
sc.render.resolution_percentage=100
sc.render.resolution_x=3840;sc.render.resolution_y=2160
sc.render.engine='CYCLES'
sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=0.
sc.cycles.samples=48;sc.cycles.use_denoising=True
sc.cycles.max_bounces=6
sc.cycles.diffuse_bounces=3
sc.cycles.glossy_bounces=3
sc.cycles.transmission_bounces=4
sc.cycles.transparent_max_bounces=5
sc.cycles.sample_clamp_indirect=5
sc.cycles.blur_glossy=1.1
sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'
sc.cycles.filter_width=1.33
sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.027
sc.cycles.adaptive_min_samples=6
sc.cycles.use_animated_seed=False
sc.render.use_motion_blur=True
sc.render.motion_blur_shutter=.36
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.compression=16
sc.render.image_settings.color_depth='16'
sc.render.image_settings.color_mode='RGB'
def device():
    try:
        p=bpy.context.preferences.addons['cycles'].preferences
        p.compute_device_type='METAL';p.get_devices()
        for d in p.devices:d.use=d.type=='METAL'
        if any(d.use for d in p.devices):
            sc.cycles.device='GPU'
            note('Cycles',[(d.name,d.type) for d in p.devices if d.use])
    except Exception as e:note('CPU fallback',e)
device()
D=bpy.data
@lru_cache(None)
def group(name):
    if not name:return sc.collection
    path,_,short=name.rpartition('/')
    c=D.collections.new(short)
    group(path).children.link(c)
    return c
def obj(name,data,cat):
    ob=D.objects.new(name,data)
    (group(cat) if isinstance(cat,str) else cat).objects.link(ob)
    return ob
def empty(name,cat,loc=(0,0,0)):
    a=obj(name,None,cat);a.location=loc;a.empty_display_size=.35;return a
def channels(ob):
    # 4.5 may attach a second object slot to a deformation action when
    # the character has expression keys. Resolve by RNA slot, not the
    # compatibility view of the first channelbag.
    data=ob.id_data.animation_data
    act=data.action
    if not act:return ()
    if len(act.slots)<2 or not data.action_slot:return act.fcurves
    slot=data.action_slot.handle
    return [c for layer in act.layers for strip in layer.strips for bag in strip.channelbags if bag.slot_handle==slot for c in bag.fcurves]
def anim(ob,prop,points,kind='LINEAR',index=-1):
    if not points:return ob
    for f,val in points:
        if index==-1:setattr(ob,prop,val)
        else:getattr(ob,prop)[index]=val
        ob.keyframe_insert(data_path=prop,index=index,frame=f)
    act=ob.id_data.animation_data.action
    if not act:return ob
    path=ob.path_from_id(prop) if ob!=ob.id_data else prop
    for c in channels(ob):
        if c.data_path!=path or not(index<0 or c.array_index==index):continue
        for k in c.keyframe_points:
            k.interpolation=kind
            if kind=='BEZIER':k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
    return ob
def show(o,a=None,b=None):
    if a is None and b is None:return o
    a=int(round(a or 1));b=int(round(b if b is not None else 1441))
    if b<=a:b=a+1
    points=[]
    if a>1:points.extend([(a-1,True),(a,False)])
    if b<=1440:points.extend([(b-1,False),(b,True)])
    if points:
        anim(o,'hide_render',points,'CONSTANT')
        anim(o,'hide_viewport',points,'CONSTANT')
    return o
def drop(o,frame,dist=.47,duration=3,drift=(.04,.03)):
    f=round(frame);p=V(o.location);dx,dy=drift
    anim(o,'location',[(f-duration,p+V((dx,dy,dist))),(f-1,p+V((dx*.12,dy*.12,dist*.1))),(f,p)],'BEZIER')
    return o
def nd(nt,typ,x,y):
    n=nt.nodes.new(typ);n.location=(x,y);return n
def edge(nt,o,i):nt.links.new(o,i)
def mat(name,color,rough=.68,metal=0,em=0):
    m=D.materials.get(name)
    if m:return m
    m=D.materials.new(name)
    m.diffuse_color=srgb(color);m.use_nodes=True
    tree=m.node_tree
    p=tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=m.diffuse_color
    p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if em:
        p.inputs['Emission Color'].default_value=m.diffuse_color
        p.inputs['Emission Strength'].default_value=em
    return m
def pic(nt,file,x,y,noncolor=False,box=False):
    node=nd(nt,'ShaderNodeTexImage',x,y)
    node.image=D.images.load(str(file),check_existing=True)
    if noncolor:node.image.colorspace_settings.name='Non-Color'
    if box:node.projection='BOX';node.projection_blend=.18
    return node
def mix(nt,a,b,mode,t,x,y):
    m=nd(nt,'ShaderNodeMixRGB',x,y);m.blend_type=mode
    for i,val in enumerate([t,a,b]):
        if isinstance(val,bpy.types.NodeSocket):edge(nt,val,m.inputs[i])
        else:m.inputs[i].default_value=val
    return m.outputs[0]
def noise(nt,co,s,x,y,detail=5,rough=.65,dist=0):
    n=nd(nt,'ShaderNodeTexNoise',x,y);edge(nt,co,n.inputs['Vector'])
    for i,v in [('Scale',s),('Detail',detail),('Roughness',rough),('Distortion',dist)]:n.inputs[i].default_value=v
    return n.outputs[0]
def ramp(nt,inp,colors,x,y):
    m=nd(nt,'ShaderNodeValToRGB',x,y);r=m.color_ramp
    for i,(pos,col) in enumerate(colors):
        el=r.elements[i] if i<2 else r.elements.new(pos);el.position=pos;el.color=srgb(col)
    edge(nt,inp,m.inputs['Fac']);return m.outputs['Color']
def scale(nt,co,s,x,y):
    n=nd(nt,'ShaderNodeVectorMath',x,y);n.operation='SCALE'
    n.inputs['Scale'].default_value=s;edge(nt,co,n.inputs[0]);return n.outputs[0]
def pbr(name,tint,key=None,width=3,body=.6,bump=.028,rough=.69,weather=0.3,pore=0,metal=0):
    if D.materials.get(name):return D.materials[name]
    m=mat(name,tint,rough,metal)
    nt=m.node_tree;bs=nt.nodes.get('Principled BSDF');bs.location=(890,160)
    nt.nodes.get('Material Output').location=(1260,160)
    co=nd(nt,'ShaderNodeTexCoord',-1540,0).outputs['Object']
    v=scale(nt,co,1/width,-1320,0)
    def texture(k,y,raw=False):
        path=BASE/'surf'/(key+'_'+k+'.jpg')
        if not path.exists():return None
        n=pic(nt,path,-1010,y,raw,True);edge(nt,v,n.inputs['Vector']);return n.outputs[0]
    c=srgb(tint)
    if key:
        clr=texture('Diffuse',365)
        if clr is not None:
            gray=nd(nt,'ShaderNodeRGBToBW',-645,580);edge(nt,clr,gray.inputs[0])
            mul=mix(nt,c,scale(nt,gray.outputs[0],3.5,-460,565),'MULTIPLY',body,-195,385)
            c=mix(nt,mul,clr,'MIX',body*.35,25,385)
        r=texture('Rough',-375,True)
        if r is not None:edge(nt,mix(nt,(rough,rough,rough,1),r,'MIX',.38,110,-550),bs.inputs['Roughness'])
        height=texture('Displacement',-780,True)
    else:height=None
    fn=noise(nt,co,3.6,-1270,-730,5,.68)
    if weather:
        col=noise(nt,co,.256,-970,845,6,.71,.45)
        col=ramp(nt,col,[(.22,(.17,.115,.085)),(.5,(.82,.763,.68)),(.74,(1.52,1.48,1.41))],-638,840)
        c=mix(nt,c,col,'MULTIPLY',weather,308,473)
        fine=ramp(nt,fn,[(.26,(.33,.27,.22)),(.59,(1.2,1.2,1.2))],-432,-116)
        c=mix(nt,c,fine,'MULTIPLY',weather*.65,540,305)
    if isinstance(c,bpy.types.NodeSocket):edge(nt,c,bs.inputs['Base Color'])
    normal=None
    for i,(h,amount,strength) in enumerate([(height if height is not None else fn,bump,.63),(None,pore,.4)]):
        if not amount:continue
        if h is None:h=noise(nt,co,74,-480,-970,3,.72)
        pn=nd(nt,'ShaderNodeBump',204+i*235,-218);pn.inputs['Strength'].default_value=strength
        pn.inputs['Distance'].default_value=amount;edge(nt,h,pn.inputs['Height'])
        if normal is not None:edge(nt,normal,pn.inputs['Normal'])
        normal=pn.outputs[0]
    if normal is not None:edge(nt,normal,bs.inputs['Normal'])
    return m
def image_mat(name,file,rough=.7,em=0,sat=1,value=1):
    if D.materials.get(name):return D.materials[name]
    m=mat(name,'aea187',rough);nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
    n=pic(nt,file,-780,150);h=nd(nt,'ShaderNodeHueSaturation',-426,150)
    edge(nt,n.outputs['Color'],h.inputs['Color'])
    h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=value
    edge(nt,h.outputs[0],bs.inputs['Base Color'])
    if em:edge(nt,h.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=em
    return m
def M(k):
    if type(k)!=str:return k
    m=D.materials.get(k)
    if m:return m
    if k in SURF:return pbr(k,*SURF[k])
    if k in SOLID:return mat(k,*SOLID[k])
    if len(k)==6:return mat(k,k)
    raise ValueError(k)
SURF={
'Montjuïc • early':('aa886a','old_sandstone_02',3.1,.54,.035,.76,.74,.003),
'Montjuïc • smoked':('77604f','large_sandstone_blocks',4.8,.61,.055,.83,.68,.004),
'Montjuïc • voussoir':('bc9b79','sandstone_cracks',1.2,.28,.016,.77,.57,.002),
'Nativity • honey':('a38a72','sandstone_blocks_05',3.05,.44,.036,.79,.86,.004),
'Nativity • relief':('94806c','rock_face_03',1.42,.52,.057,.78,.93,.005),
'Nativity • deep':('685043','rock_face_03',2.72,.37,.051,.85,.84,.004),
'Passion • ashlar':('d9bfa4','white_sandstone_blocks_02',4.48,.48,.035,.68,.53,.004),
'Passion • bone':('ede0c7','grey_plaster_02',2.8,.43,.012,.52,.38,.0016),
'Glory • pale':('e0ceaf','white_sandstone_blocks_02',4.1,.39,.026,.64,.49,.002),
'Lantern • Arenisca':('cfb093','sandstone_blocks_05',3.35,.34,.031,.69,.52,.003),
'Lantern • cream':('dfcfb6','white_sandstone_blocks_02',4.4,.47,.023,.68,.48,.002),
'Lantern • russet':('bb8f6f','sandstone_cracks',2,.49,.02,.63,.5,.003),
'Granite • quartz':('bcb7aa','grey_plaster_02',2.4,.39,.016,.41,.42,.003),
'Basalt':('827b72','granite_tile',3.7,.38,.013,.44,.44,.003),
'Porphyry':('92655a','rock_face_03',.62,.34,.006,.26,.47,.0012),
'Formwork':('94694a','weathered_brown_planks',1.6,.81,.009,.72,.35,.002),
'Timber':('79563c','medieval_wood',1.2,.56,.024,.78,.42,.002),
'Terracotta':('ad5e3d','brick_wall_001',2.5,.4,.019,.77,.46,.001),
'Cut':('815d43','excavated_soil_wall',6.1,.82,.16,.97,.82,.01),
'Site soil':('9b7451','dry_ground_rocks',3.2,.74,.071,.87,.72,.004),
'Loam':('815738','dirt_aerial_03',18,.7,.17,.92,.78,.009),
'Quarry floor':('b29776','gravel_ground_01',3.8,.75,.047,.78,.63,.008),
'Wrought':('5c5149','rusty_metal',2,.64,.014,.53,.48,.002,.5),
'Marble':('ddd6c5','marble_01',4.6,.52,.007,.29,.2,.001),
'Ochre':('c2a48b','clay_plaster',3.2,.49,.009,.67,.5,.002),
'Paving':('9f9993','brick_pavement',4.8,.37,.026,.64,.41,.001),
'Street':('48474b','asphalt_03',5.8,.38,.021,.65,.35,.001),
'Field':('7e7346','aerial_grass_rock',14,.72,.125,.81,.71,.005)
}
SOLID={'Gold':('e4ad45',.256,.76),'Bronze':('5e5946',.42,.69),'Rope':('aa865d',.83),'Steel':('6e7276',.34,.71),'Cobalt':('234362',.29,.25),'Glass':('24313a',.143,.39),'Recess':('241d19',.91),'Cable':('292523',.54,.54),'Yellow':('e59b24',.48,.36),'Cream':('eadfc4',.67),'Carmine':('9c3226',.53,.23),'Slate':('484950',.45,.25),'Glaze':('f6f6ed',.175,.19),'Smoke':('656463',.77),'Leaf':('354c23',.67),'Glass • pale':('8ebcc8',.152,.44),'Enamel':('f5eee4',.19,.18),'Brass':('a4814d',.37,.62)}
EARLY='Montjuïc • early';DARK='Montjuïc • smoked';CUT='Montjuïc • voussoir'
NAT='Nativity • honey';REL='Nativity • relief';OCC='Nativity • deep'
PAS='Passion • ashlar';BONE='Passion • bone';GLO='Glory • pale';LIT='Lantern • cream';HNY='Lantern • Arenisca';RUS='Lantern • russet'

dirs=tuple((x,y,z) for z in (-.5,.5) for x,y in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)))
faces_box=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
@lru_cache(None)
def loop(n,off=0):
    return tuple((cos(i*T/n+off),sin(i*T/n+off)) for i in range(n))
@lru_cache(None)
def sidefaces(n):
    return [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
class Geo:
    """Batch masonry wherever joints share a construction instant."""
    def __init__(self,offset=None,rotation=0):
        self.v=[];self.f=[];self.ms=[];self.mi={};self.sm=[];self.uv={}
        self.frame(offset,rotation)
    def frame(self,offset=None,rotation=0):
        self.off=offset;self.rot=rotation;self.ca=cos(rotation);self.sa=sin(rotation)
        return self
    def local(self,p):
        if self.off is None:return p
        x,y,z=p;ox,oy,oz=self.off
        return (ox+self.ca*x-self.sa*y,oy+self.sa*x+self.ca*y,oz+z)
    def verts(self,p):
        i=len(self.v)
        if self.off is None:self.v.extend(p)
        else:self.v.extend(map(self.local,p))
        return i
    def fc(self,ids,m,smooth=False,uv=None):
        if uv is not None:self.uv[len(self.f)]=uv
        self.f.append(ids)
        self.ms.append(self.mi.setdefault(m,len(self.mi)))
        self.sm.append(smooth)
    def panel(self,points,m,uv=None,smooth=False):
        i=self.verts(points);self.fc(tuple(range(i,len(self.v))),m,smooth,uv)
    def add(self,v,f,m,smooth=False):
        i=self.verts(v)
        j=self.mi.setdefault(m,len(self.mi))
        self.f.extend(tuple(idx+i for idx in q) for q in f)
        self.ms.extend([j]*len(f));self.sm.extend([smooth]*len(f))
    def box(self,p,d,m,a=0):
        x,y,z=p;dx,dy,dz=d
        if a:
            c=cos(a);s=sin(a)
            v=[(x+dx*c*i-dy*s*j,y+dx*s*i+dy*c*j,z+dz*k) for i,j,k in dirs]
        else:v=[(x+dx*i,y+dy*j,z+dz*k) for i,j,k in dirs]
        self.add(v,faces_box,m)
    def beam(self,p,q,width,depth,m,twist=0):
        start=V(p);end=V(q);axis=end-start
        if axis.length<.00001:return
        z=axis.normalized();u=z.cross(V((0,0,1)))
        if u.length<.00001:u=V((1,0,0))
        else:u.normalize()
        if twist:u=Quaternion(z,twist)@u
        v=z.cross(u)*(depth*.5);u*=width*.5
        self.add([tuple(w+b) for w in (start,end) for b in (-u-v,u-v,u+v,-u+v)],faces_box,m)
    def strip(self,loops,m,closed=True,caps=True,smooth=False):
        if len(loops)<2:return
        n=len(loops[0]);i=self.verts(loops[0])
        if caps:self.fc(tuple(range(i+n-1,i-1,-1)),m)
        for k in range(1,len(loops)):
            j=self.verts(loops[k])
            for a in range(n if closed else n-1):
                b=(a+1)%n; self.fc((i+a,i+b,j+b,j+a),m,smooth)
            i=j
        if caps:self.fc(tuple(range(i,i+n)),m)
    def cyl(self,x,y,z0,z1,r,m,n=12,r2=None,off=0,smooth=False):
        if r2 is None:r2=r
        pts=loop(n,off)
        self.strip([[(x+a*rad,y+b*rad,z) for a,b in pts] for rad,z in [(r,z0),(r2,z1)]],m,smooth=smooth)
    def lathe(self,x,y,levels,m,n=20,off=0,smooth=False):
        pts=loop(n,off)
        self.strip([[(x+a*rad,y+b*rad,z) for a,b in pts] for z,rad in levels],m,smooth=smooth)
    def rod(self,a,b,r,m,n=7,r2=None,smooth=True):
        if r2 is None:r2=r
        p=V(a);q=V(b);z=(q-p).normalized()
        if z.length<.0001:return
        if z.z>.999999:
            self.cyl(p[0],p[1],p[2],q[2],r,m,n,r2,smooth=smooth);return
        u=z.orthogonal().normalized();v=z.cross(u)
        xy=[u*i+v*j for i,j in loop(n)]
        self.strip([[tuple(point+vec*radius) for vec in xy] for point,radius in [(p,r),(q,r2)]],m,smooth=smooth)
    def pipe(self,pts,r,m,n=6,closed=False,smooth=True):
        if len(pts)<2:return
        a=[V(p) for p in pts]
        rings=[];u=None
        for i,p in enumerate(a):
            forward=a[(i+1)%len(a)] if closed or i<len(a)-1 else p
            back=a[i-1] if closed or i>0 else p
            z=(forward-back).normalized()
            if z.length<.001:continue
            if u is None or abs(u.dot(z))>.99:u=z.orthogonal().normalized()
            v=z.cross(u).normalized();u=v.cross(z).normalized()
            rad=r[i] if type(r) in [tuple,list] else r
            rings.append([tuple(p+u*(rad*ii)+v*(rad*jj)) for ii,jj in loop(n)])
        if closed and rings:rings.append(rings[0])
        self.strip(rings,m,smooth=smooth,caps=not closed)
    def hoop(self,x,y,z,rad,r,m,n=16,sides=5):
        self.pipe([(x+u*rad,y+v*rad,z) for u,v in loop(n)],r,m,sides,True)
    def sphere(self,p,d,m,n=10,k=6,rough=0,rot=0):
        x,y,z=p
        if isinstance(d,(int,float)):d=(d,d,d)
        dx,dy,dz=d
        c=cos(rot);s=sin(rot)
        rings=[]
        for i in range(k+1):
            a=(i/k-.5)*pi*.999;rad=cos(a)
            if rough:rings.append([(x+rad*(c*dx*aa-s*dy*bb)*R.uniform(1-rough,1+rough),y+rad*(s*dx*aa+c*dy*bb)*R.uniform(1-rough,1+rough),z+sin(a)*dz*R.uniform(1-rough,1+rough)) for aa,bb in loop(n)])
            else:rings.append([(x+rad*(c*dx*aa-s*dy*bb),y+rad*(s*dx*aa+c*dy*bb),z+sin(a)*dz) for aa,bb in loop(n)])
        self.strip(rings,m,smooth=rough<.12)
    def sector(self,x,y,a,b,r,rr,z,zz,m,n=5,delta=0):
        bands=[]
        for i in range(n+1):
            t=blend(a,b,i/n)
            bands.append([polar(x,y,z,r,t),polar(x,y,zz,r+delta,t),polar(x,y,zz,rr+delta,t),polar(x,y,z,rr,t)])
        self.strip(bands,m)
    def prism(self,points,axis,m):
        pts=[V(p) for p in points]
        self.strip([pts,[p+V(axis) for p in pts]],m)
    def arch(self,x,y,z,r,h,m,th=.16,depth=.35,n=18,point=.45):
        # Segmented pointed voussoirs in the X-Z plane.
        for s in (-1,1):
            for i in range(n//2):
                t0=2*i/n;t1=2*(i+1)/n
                def pt(t,b,v):
                    a=t*math.acos(point/(1+point))
                    u=((1+point)*cos(a)-point)*r
                    w=h*sin(a)/sin(math.acos(point/(1+point)))
                    return (x+s*u*(1+b/r),y+v*depth*.5,z+w*(1+b/h))
                self.add([pt(t,b,v) for t in (t0,t1) for b,v in [(0,-1),(th,-1),(th,1),(0,1)]],faces_box,m)
    def lancet(self,x,y,z,w,h,m,frame,side=.13,depth=.29,relief=.045):
        r=w*.5;bottom=h-w*.74
        self.box((x,y+relief,z+bottom*.5),(w,.09,bottom),m)
        for s in (-1,1):
            self.box((x+s*(r+side*.5),y,z+bottom/2),(side,depth,bottom),frame)
        self.arch(x,y,z+bottom,r,w*.74,frame,side,depth,14)
        shape=[(x+r*(1-abs(t)/9)**.74*(1 if t>0 else -1),y+relief-.045,z+bottom+w*.74*abs(t)/9) for t in []]
        for i in range(12):
            t=i/12;u=(i+1)/12
            a=[(x+s*r*(1-j**2)**.67,y+relief-.045,z+bottom+w*.74*j) for s,j in [(-1,t),(1,t),(1,u),(-1,u)]]
            self.panel(a if i<11 else a[:3],m)
    def roughblock(self,x,y,z,w,d,h,rm,m,jitter=0,a=0):
        v=[];c=cos(a);s=sin(a)
        for z1,trim in [(z-h/2,rm),(z-h/2+rm,0),(z+h/2-rm,0),(z+h/2,rm)]:
            u=w/2-trim;v1=d/2-trim;b=rm*.82
            ring=[]
            for dx,dy in [(-u+b,-v1),(u-b,-v1),(u,-v1+b),(u,v1-b),(u-b,v1),(-u+b,v1),(-u,v1-b),(-u,-v1+b)]:
                dx+=R.uniform(-jitter,jitter);dy+=R.uniform(-jitter,jitter)
                ring.append((x+c*dx-s*dy,y+s*dx+c*dy,z1+R.uniform(-jitter,jitter)))
            v.append(ring)
        self.strip(v,m)
    def make(self,name,cat,a=None,b=None,bevel=0,arrival=0,parent=None,save=True):
        if not self.f:return None
        mesh=D.meshes.new(name)
        mesh.from_pydata(self.v,[],self.f)
        for key in self.mi:mesh.materials.append(M(key))
        if len(self.mi)>1:mesh.polygons.foreach_set('material_index',np.asarray(self.ms,dtype=np.int32))
        if any(self.sm):mesh.polygons.foreach_set('use_smooth',np.asarray(self.sm,dtype=np.bool_))
        if self.uv:
            uv=mesh.uv_layers.new(name='Survey')
            arr=np.zeros((len(mesh.loops),2),dtype='f')
            for i,l in self.uv.items():
                face=mesh.polygons[i];arr[face.loop_start:face.loop_start+face.loop_total]=l
            uv.data.foreach_set('uv',arr.ravel())
        mesh.update()
        # Limit shared normals to continuous curved surfaces. Keep end grain planar.
        if any(self.sm):mesh.set_sharp_from_angle(angle=radians(55.45))
        ob=obj(name,mesh,cat)
        if parent:ob.parent=parent
        if bevel:
            mod=ob.modifiers.new('Weathered arris','BEVEL');mod.width=bevel;mod.segments=2;mod.use_clamp_overlap=True;mod.harden_normals=True
        fr=a
        if arrival and a and a>1:
            duration=3 if arrival<1.5 else 5
            if arrival<.36:
                # Mortar-bed settlement within one exposure, clearing the next lift.
                drop(ob,a,arrival*.58,2,(.016,.023));fr=round(a)-1
            else:
                drop(ob,a,arrival,duration);fr=round(a)-duration
        if a is not None:ob['laid_frame']=int(round(a))
        if b is not None:ob['struck_frame']=int(round(b))
        return show(ob,fr,b)
def dupe(orig,name,cat,p,a=0,s=1,begin=None,end=None,parent=None):
    ob=obj(name,orig.data,cat)
    ob.location=p;ob.rotation_euler.z=a;ob.scale=(s,s,s) if np.isscalar(s) else s
    if parent:ob.parent=parent
    return show(ob,begin,end)
def instance(cl,name,cat,loc,rot=0,s=1,a=None,b=None,parent=None):
    o=empty(name,cat,loc);o.instance_type='COLLECTION';o.instance_collection=cl
    o.rotation_euler.z=rot;o.scale=(s,s,s) if np.isscalar(s) else s
    if parent:o.parent=parent
    return show(o,a,b)
def ringfv(g,x,y,z,r,th,m,n=20,flat=1):
    g.pipe([(x+u*r,y,z+v*flat*r) for u,v in loop(n)],th,m,7,True)
def vdisc(g,x,y,z,r,m,n=24,flat=1):
    g.panel([(x+r*u,y,z+r*flat*v) for u,v in loop(n)],m)
def points2(x,y,ang,p):
    u,v,z=p;return (x+cos(ang)*u-sin(ang)*v,y+sin(ang)*u+cos(ang)*v,z)
def direction(angle,elevation):
    return V((cos(angle)*cos(elevation),sin(angle)*cos(elevation),sin(elevation)))
def track(p,q):
    return (V(q)-V(p)).to_track_quat('-Z','Y')
def camera(name,start,end,path,cat='00 • Photography',stop=5.6,focus=None):
    d=D.cameras.new(name);d.sensor_width=36;d.clip_end=25000;d.clip_start=.065
    ob=obj(name,d,cat);ob.rotation_mode='QUATERNION'
    d.dof.use_dof=bool(stop);d.dof.aperture_fstop=stop or 8;d.dof.aperture_blades=9;d.dof.aperture_ratio=1.09
    ls=[];qs=[];lens=[];fc=[];last=None
    for f in [n*.5 for n in range(2*start-4,2*end+5)]:
        t=(f-start)/max(end-start,1);p,q,l=path(t)
        rot=track(p,q)
        if last is not None and rot.dot(last)<0:rot.negate()
        last=rot
        ls.append((f,p));qs.append((f,rot));lens.append((f,l))
        fc.append((f,focus(t) if focus else (V(q)-V(p)).length))
    anim(ob,'location',ls);anim(ob,'rotation_quaternion',qs);anim(d,'lens',lens)
    anim(d.dof,'focus_distance',fc)
    mark=sc.timeline_markers.new(name,frame=start);mark.camera=ob
    if sc.camera is None:sc.camera=ob
    return ob
def lamp(name,typ,p,aim,energy,col,size,cat='00 • Photography/Light'):
    d=D.lights.new(name,typ);d.energy=energy;d.color=srgb(col)[:3]
    if typ=='SUN':d.angle=size
    elif typ=='AREA':d.shape='DISK';d.size=size
    else:d.shadow_soft_size=size
    ob=obj(name,d,cat);ob.location=p;ob.rotation_euler=track(p,aim).to_euler()
    return ob


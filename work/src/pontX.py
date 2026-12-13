"""A construction sequence for the four galleries at the crown.
Apply to CreuW.blend. This file only animates, no frame rendering.
"""
from pathlib import Path
import bpy,bmesh,math,sys,re,json,numpy as np
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
p=Path(__file__).resolve().parents[1]
D=bpy.data
O=D.objects
s=bpy.context.scene
Z=V((0,0,1));origin=V((.041,-.015,168.322))
assert Path(D.filepath).stem=='CreuW'
def channels(o,path=None):
 a=getattr(o,'animation_data',None)
 if not a or not a.action:return []
 return [c for l in a.action.layers for t in l.strips for b in t.channelbags if not a.action_slot or b.slot_handle==a.action_slot.handle for c in b.fcurves if path is None or c.data_path==path]
def animate(o,prop,keys,style='BEZIER'):
 for c in channels(o,prop):c.keyframe_points.clear()
 for t,x in keys:
  setattr(o,prop,x)
  o.keyframe_insert(data_path=prop,frame=float(t))
 for c in channels(o,prop):
  for k in c.keyframe_points:
   k.interpolation=style
   if style=='BEZIER':k.handle_left_type=k.handle_right_type='AUTO_CLAMPED'
  c.update()
def show(o,a,b=1314.):
 for prop in ('hide_render','hide_viewport'):
  animate(o,prop,[(1200.,True),(a,False),(b,True)],'CONSTANT')
def keyed(o,t):
 c=channels(o,'hide_render')
 return bool(c) and c[0].evaluate(t)<.5
def settle(o,t,delta,span=.94):
 a=o.location.copy()
 animate(o,'location',[(t-.15,a+delta),(t+.57*span,a+delta*.19),(t+span,a)])
def root_group(o): return [o,*o.children_recursive]
def keep_alive(o,a):
 # Continue captured body, helmet, tether and face tracks backwards through
 # arrival, with identical time at the join. No frozen crowd waiting for a cue.
 for item in root_group(o):
  targets=[item]
  if item.type=='MESH' and item.data.shape_keys:targets.append(item.data.shape_keys)
  for data in targets:
   for c in channels(data):
    if c.data_path not in ('eval_time','rotation_quaternion','location') or len(c.keyframe_points)<2:continue
    t=c.keyframe_points[0].co.x;span=c.keyframe_points[-1].co.x-t
    if t<=a or span<=1.:continue
    samples=[]
    for n in range(1,math.ceil(t-a)+3):
     previous=t+span-abs((n%(span*2))-span)
     samples.append((t-n,c.evaluate(previous)))
    for x,y in samples:
     key=c.keyframe_points.insert(x,y,options={'FAST'})
     key.interpolation='LINEAR'
    c.update()
def move_gang(o,a,end,steps):
 keep_alive(o,a)
 for ob in root_group(o):show(ob,a,end)
 animate(o,'location',steps)

# First scaffold grows in sectors from the level below. The screens are
# fixed to the outer uprights on a separate beat.
for o in list(s.objects):
 m=re.fullmatch(r'(Bastida|Malla) • nivell (1[567]) / (\d)',o.name)
 if not m:continue
 typ,h,j=m.groups()
 t=1247.42+(int(h)-15)*3.16+(.0,.84,1.56,2.23)[(int(j)-1+(int(h)%2))%4]+(.67 if typ=='Malla' else 0.)
 show(o,t)
 settle(o,t,Z*(-.34 if typ=='Bastida' else -.16))
o=O['Protecció i límit del replà'];show(o,1257.29);settle(o,1257.29,-.14*Z)
for i,n in enumerate(['Naixement','Passió','Absis','Glòria']):
 o=O['Unió '+n];show(o,1247.3+1.14*i,1441)
low=[25,27,29,30,31,32,33,37]
sidemen=sorted([o for o in list(s.objects) if not o.parent and o.name.startswith('Ofici • ') and o.location.z>143 and (keyed(o,1275) or keyed(o,1290) or keyed(o,1255))],key=lambda o:(o.location.z,o.name))
def step_out(o,a,b,depart=False):
 r=o.location.copy()
 u=V((r[0],r[1],0)).normalized()
 keys=[(a-.15,r-.41*u-1.86*Z),(a+.71,r-.26*u-.77*Z),(a+1.47,r-.172*u+.026*Z),(a+2.,r)]
 if depart:keys.extend([(b-1.98,r),(b-1.4,r-.21*u-.03*Z),(b-.6,r-.37*u-.88*Z),(b,r-.34*u-1.91*Z)])
 move_gang(o,a,b,keys)
for i,k in enumerate(low):
 o=next(x for x in s.objects if x.name.startswith('Muntador %02d • '%k))
 step_out(o,1256.84+1.19*i,1285.76+((i*5)%8)*.747,True)
counter=[0,0,0]
for o in sidemen:
 if keyed(o,1246) and not keyed(o,1270):
  z0=o.location.copy()
  n=counter[0];counter[0]+=1;t=1252.98+n*.98
  for item in root_group(o):
   for key in ('hide_render','hide_viewport'):
    for c in channels(item,key):
     for k in c.keyframe_points:
      if abs(k.co.x-1268)<.01:k.co_ui=(t,1.)
     c.update()
  animate(o,'location',[(t-1.86,z0),(t-1.01,z0-.32*Z),(t+.17,z0-1.83*Z)])
 elif not keyed(o,1246) and keyed(o,1270) and not keyed(o,1291):
  j=counter[1];counter[1]+=1;step_out(o,1254.77+j*1.22,1281.97+((5*j)%9)*.735,True)
 elif not keyed(o,1275) and keyed(o,1291):
  j=counter[2];counter[2]+=1;step_out(o,1281.05+j*.92,1314)
print('LOWER',counter,flush=True)
# All arms preserve their original fastening geometry. Split disconnected
# fabrications so panels arrive after posts, and planks after stringers.
segments=[('Naixement',(1,0,0),1249.27,1260.76,[(4,1259.03),(1,1262.69),(2,1266.36),(3,1271.22)]),
          ('Passió',(-1,0,0),1257.76,1269.75,[(10,1267.48),(11,1271.23),(8,1275.23)]),
          ('Absis',(0,1,0),1266.19,1276.51,[(22,1274.34),(23,1276.57),(20,1279.44),(21,1282.29)]),
          ('Glòria',(0,-1,0),1281.37,1288.09,[(14,1282.39),(13,1285.02),(16,1287.79),(18,1291.12)])]
def split_parts(o,A,X,start,stop):
 bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table()
 groups={}
 for v in bm.verts:
  if v.tag:continue
  indices=[];points=[];q=[v];v.tag=True
  while q:
   a=q.pop();indices.append(a.index);r=a.co-origin
   points.append((r.dot(A),r.dot(X),r.z))
   for e in a.link_edges:
    b=e.other_vert(a)
    if not b.tag:b.tag=True;q.append(b)
  arr=np.asarray(points)
  d0,x0,z0=arr.min(0);d1,x1,z1=arr.max(0);d,x,z=arr.mean(0)
  along=max(0,min(3,int((d-2.1)*.97)))
  if x>1.468 and d<4.35:
   # modular stair flights
   g=1+min(3,max(0,int((z+6.62)/1.64))) if z1-z0<5 else 0
  elif z0<-.58 or (z<-.15 and z1<.25):g=along//2
  elif z1<.16 and d1-d0>2:g=1+(x<0)
  elif x1-x0>2.05 and z1<.14:g=3+along
  elif z<.01:g=2+along
  elif z1-z0>1.03:g=6+along
  elif d1-d0>1.6:g=10+(x<0)
  elif len(points)==4:g=12+along
  elif z1<.423 and abs(x)<1.31:g=15
  else:g=8+along
  groups.setdefault(int(g),set()).update(indices)
 bm.free()
 assert sum(map(len,groups.values()))==len(o.data.vertices)
 count=0
 for stage,indices in sorted(groups.items()):
  ob=o.copy();ob.data=o.data.copy();ob.animation_data_clear()
  ob.name=o.name+'  /  %02d'%(stage+1);o.users_collection[0].objects.link(ob)
  m=bmesh.new();m.from_mesh(ob.data);m.verts.ensure_lookup_table()
  bmesh.ops.delete(m,geom=[v for v in m.verts if v.index not in indices],context='VERTS')
  m.to_mesh(ob.data);m.free();ob.data.update()
  count+=len(ob.data.polygons)
  t=start+(stop-start)*stage/15.
  show(ob,t);settle(ob,t,-A*.085+Z*(.155 if stage<6 else -.135),.76)
 assert count==len(o.data.polygons),(count,len(o.data.polygons))
 print('Walkway',o.name,count,len(groups),flush=True)
 O.remove(o,do_unlink=True)
for name,axis,a,b,gang in segments:
 A=V(axis);X=Z.cross(A);walkway=O['Passera • '+name]
 split_parts(walkway,A,X,a,b)
 for idx,(who,t) in enumerate(gang):
  body=next(x for x in s.objects if x.name.startswith('Muntador %02d • '%who))
  end=body.location.copy();facing=body.rotation_euler.copy()
  landing=origin+A*3.995+X*1.851
  if name=='Glòria':
   # Access over the inside junction from the finished arms.
   landing=origin+A*2.11+X*(1.04-.09*idx)
  along=landing-A*1.348 if name!='Glòria' else landing+X*.19
  mid=landing.lerp(end,.56)+Z*.038
  if name!='Glòria':mid-=X*.127
  move_gang(body,t,1314.,[(t-.15,along-Z*1.96),(t+.72,along.lerp(landing,.53)-Z*.835),
       (t+1.38,landing-Z*.048),(t+1.79,landing.lerp(mid,.44)+Z*.037),
       (t+2.13,mid-Z*.038),(t+2.55,mid.lerp(end,.48)+Z*.046),(t+3.15,end)])
  turn=facing.copy();turn.z+=1.23 if name!='Glòria' else -.412
  animate(body,'rotation_euler',[(t,turn),(t+1.46,turn),(t+2.93,facing)])

# The empty hook returns in a continuous swing. Retiming the entire crane
# preserves the changing luff angle, reeving and verticality of the tackle.
swivel=O['Gir • 710 HC-L']; hook=O['Aparell d’elevació • 64 t'];fall=O['Quatre ramals • acer']
for ob in [swivel,*swivel.children_recursive]:
 for c in channels(ob):
  if c.data_path not in ['scale','location','rotation_euler','rotation_quaternion'] or len(c.keyframe_points)<350:continue
  sample=[]
  for k in c.keyframe_points:
   t=k.co.x
   if not 1282.<t<1286.:continue
   u=(t-1282.)/4.
   u=u*u*(3.-2.*u)
   sample.append((k,t,c.evaluate(1285.+u)))
  for k,t,y in sample:k.co_ui=(t,y)
  c.update()
# An arm enters frame from overhead. At the end of the lateral lift,
# empty straps return with the unloaded hook. Leave the guards on the arm.
for n,enter,exit in [('Glòria • ramals en repòs',1268,1284.97),('Glòria • protecció de les vidrieres',1268,1282.057)]:
 show(O[n],enter,exit)
for o in list(s.objects):
 if o.name.startswith('Amarra • presa lateral'):show(o,1268.,1282.115)
def curve(t,steps):
 if t<=steps[0][0] or t>=steps[-1][0]:return 0.
 for (a,y),(b,v) in zip(steps,steps[1:]):
  if a<=t<=b:
   u=(t-a)/(b-a);return y+(v-y)*u
def extra(t):
 return (curve(t,[(1248.49,0),(1250.72,7.51),(1251.,6.31),(1251.82,2.49),(1252.61,.82),(1253.85,0)])+
         curve(t,[(1256.62,0),(1258.39,6.237),(1258.81,5.42),(1259.63,3.04),(1260.41,1.03),(1261.21,.22),(1262.,0)])+
         curve(t,[(1282.,0.),(1283.,2.9),(1284.,5.98),(1285.,7.46),(1286.,7.89),(1287.,6.25),
                  (1288.,4.34),(1289.,2.68),(1290.,1.38),(1291.,.51),(1292.,.117),(1293.,0.)]))
for ob,prop,sign in [(hook,'location',1),(fall,'scale',-1)]:
 c=next(c for c in channels(ob,prop) if c.array_index==2)
 for k in c.keyframe_points:
  t,y=k.co
  if extra(t):
   k.co_ui=(t,y+sign*extra(t))
   if sign<0:assert k.co.y>1.43,(t,k.co.y)
 c.update()
# First 17 rings run from lifting lug to glove, followed by crimp and two
# pin caps. Re-orient circular cross sections to the extended cable.
for j in range(4):
 ob=O['Guia • braç superior %d'%j]
 blocks=ob.data.shape_keys.key_blocks
 assert len(blocks)==29
 for i,block in enumerate(blocks):
  dz=extra(1286.+i)
  if dz==0:continue
  xyz=np.empty(len(block.data)*3,dtype='f')
  block.data.foreach_get('co',xyz)
  v=xyz.reshape(-1,3)
  line=v[:119].reshape((17,7,3));mid=line.mean(1)
  old=mid.copy()
  mid[:,2]+=dz*np.linspace(1,0,17)
  for h in range(17):
   j0=max(0,h-1);j1=min(16,h+1)
   rot=V(old[j1]-old[j0]).rotation_difference(V(mid[j1]-mid[j0]))
   line[h,:,:]=(line[h,:,:]-old[h])@np.array(rot.to_matrix()).T+mid[h]
  v[119:119+16+28,2]+=dz
  v[127:135,2]-=dz*.651/16.
  block.data.foreach_set('co',xyz)
  if i==0:ob.data.vertices.foreach_set('co',xyz)
 show(ob,1286.08+j*.139,1315.)

print('camera audit',flush=True)
for n,fr in [('Passió',[1250.79,1251.2,1252.3]),('Absis',[1258.44,1259.,1260.]),('Braç superior • 4,90 m',[1286.02,1286.5,1287.1,1287.75,1288.4,1289.,1290.,1292.])]:
 o=O['Elevació • '+n]
 for t in fr:
  s.frame_set(int(t),subframe=t-int(t))
  vals=np.array([world_to_camera_view(s,s.camera,o.matrix_world @ v.co) for v in list(o.data.vertices)[::120]])
  on=sum(not x.hide_render for x in s.objects if x.name.startswith('Muntador ') and x.location.z>165.)
  print(n,t,'xy',np.round(vals.min(0)[:2],2),np.round(vals.max(0)[:2],2),'crew',on,'chain',round(fall.scale.z,3),flush=True)
s.frame_set(1295)
for o in s.objects:
 if o.name.startswith('Muntador ') and o.location.z>165.:
  assert not o.hide_render and not any(x.hide_render for x in o.children_recursive)
s.frame_set(1291)
if "--saveX" in sys.argv:
 bpy.context.preferences.filepaths.save_version=0
 for screen in D.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active;r=sp.region_3d
    sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.shading.cavity_type='SCREEN'
    sp.overlay.show_overlays=False;sp.show_gizmo=False;sp.camera=s.camera
    sp.clip_end=10000;r.view_rotation=s.camera.matrix_world.to_quaternion();r.view_location=s.camera.matrix_world @ V((0,0,-30))
    r.view_distance=30.;r.view_perspective='CAMERA';r.view_camera_zoom=20.
 bpy.ops.wm.save_as_mainfile(filepath=str(p/'3d/CreuX.blend'),compress=True,relative_remap=False)
print('Model passed',flush=True)

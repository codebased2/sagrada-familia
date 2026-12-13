import bpy
s=bpy.context.scene;D=bpy.data
def curves(o):
 a=o.animation_data
 return [c for l in a.action.layers for t in l.strips for b in t.channelbags if not a.action_slot or b.slot_handle==a.action_slot.handle for c in b.fcurves] if a and a.action else []
for n in ['Punt d’eslinga • gir lliure','Aparell d’elevació • 64 t','Quatre ramals • acer','Muntador 02 • lift','Guia • braç superior 0','Passera • Naixement']:
 o=D.objects[n]
 print(n,'Children',[b.name for b in o.children])
 for c in curves(o): print(c.data_path,c.array_index,len(c.keyframe_points),[(round(x.co[0],2),round(x.co[1],2)) for x in c.keyframe_points[:3]])
 if o.type=='MESH' and o.data.shape_keys:
  b=o.data.shape_keys
  print('keys',len(b.key_blocks),b.use_relative,[(p.name,p.frame,p.data[0].co.z) for p in b.key_blocks[:3]])
  for c in curves(b):print(c.data_path,[(k.co[0],k.co[1]) for k in c.keyframe_points[:4]])
for o in D.objects['Punt d’eslinga • gir lliure'].children:
 print(o.name,[(k.co[0],k.co[1]) for c in curves(o) if c.data_path=='hide_render' for k in c.keyframe_points])
for t in range(1279,1295):
 s.frame_set(t)
 print(t,'Sling',list(round(v,2) for v in D.objects['Punt d’eslinga • gir lliure'].matrix_world.translation),'Chain',D.objects['Quatre ramals • acer'].scale.z)


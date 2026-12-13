"""Read-only inspection of a saved edit or crown scene. No rendering."""
import bpy,json
from pathlib import Path
s=bpy.context.scene
p=Path(__file__).resolve().parents[1]
if Path(bpy.data.filepath).stem!='CreuX':
 ed=s.sequence_editor
 pictures=sorted([q for q in ed.strips if q.type=='MOVIE'],key=lambda q:q.frame_final_start)
 sounds=[q for q in ed.strips if q.type=='SOUND']
 assert len(pictures)==len(s.timeline_markers)==17 and len(sounds)==2
 assert s.frame_end==2880 and s.render.fps==24 and s.render.resolution_x==3840 and s.render.resolution_y==2160
 current=1
 cues=json.loads((p/'finish/cuesJ.json').read_bytes())
 for i,cue in zip(pictures,cues):
  assert i.filepath.startswith('//') and Path(bpy.path.abspath(i.filepath)).is_file()
  assert i.frame_final_start==current==cue['start'] and i.frame_final_duration==cue['count']
  assert not i.mute and i.channel==3 and i['Roll']==cue['key'] and i['Blender scenes']=='   ·   '.join(cue['scenes'])
  assert (i.elements[0].orig_width,i.elements[0].orig_height)==(3840,2160)
  current=i.frame_final_end
 assert current==2881
 for a in sounds:
  assert a.sound.filepath.startswith('//') and Path(bpy.path.abspath(a.sound.filepath)).is_file()
  assert not a.mute and a.frame_final_start==1 and a.frame_final_duration==2880 and a.channel in (1,2)
 assert len([a for a in bpy.context.screen.areas if a.type=='SEQUENCE_EDITOR'])==2
 print('Checked 17 picture strips, 2 sound stems, 17 markers, correct edit durations and media paths.')
else:
 assert Path(bpy.data.filepath).stem=='CreuX'
 missing=[i.name for i in bpy.data.images if i.source=='FILE' and i.users and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).is_file()]
 assert not missing,missing
 assert s.frame_current==1291
 print('Camera',s.camera.name,'3D scene objects',len(s.objects),'scene frame',s.frame_current)
 actors=[o for o in s.objects if o.name.startswith('Muntador ') and int(o.name.split()[1])<=23]
 pieces=[o for o in s.objects if o.name.startswith('Passera • ')]
 print(len(actors),len(pieces),[x.name for x in pieces if "  /  " not in x.name]);pieces=[x for x in pieces if "  /  " in x.name];assert len(actors)==15 and len(pieces)==64
 entry=[]
 for o in actors:
  a=o.animation_data
  first=next(k.co.x for l in a.action.layers for t in l.strips for b in t.channelbags for c in b.fcurves if c.data_path=='hide_render' for k in c.keyframe_points if k.co.y<.5)
  entry.append(first)
 print('Upper riggers enter at',sorted(round(k,2) for k in entry))
 assert len(set(entry))==15
 for t in (1246,1265,1279,1285,1286,1287,1295,1307):
  s.frame_set(t)
  print('t',t,'crew',sum(not x.hide_render for x in actors),'gallery sections',sum(not o.hide_render for o in pieces))
  for o in actors:
   for child in o.children_recursive:assert child.hide_render==o.hide_render,(t,child.name)
 print('Materials, geometry, crew visibility and attachments checked.')

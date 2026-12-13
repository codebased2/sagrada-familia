"""Build an editable timeline, without rendering or changing preferences."""
import json,sys,os,bpy
from pathlib import Path
p=Path(__file__).resolve().parents[1]
final=p.parent/('Casa_de_Llum.blend' if '--proof' not in sys.argv else '.timeline-proof.blend')
cues=json.loads((p/'finish/cuesJ.json').read_bytes())
s=bpy.context.scene
s.name='Casa de Llum  ·  Sagrada Família'
s.frame_start=1;s.frame_end=2880
s.render.resolution_x=3840;s.render.resolution_y=2160;s.render.resolution_percentage=100
s.render.fps=24;s.render.fps_base=1.
s.render.pixel_aspect_x=s.render.pixel_aspect_y=1.
s.view_settings.view_transform='Standard';s.view_settings.look='None'
s.sequencer_colorspace_settings.name='sRGB'
s.render.use_sequencer=True;s.render.use_file_extension=True
s.render.image_settings.file_format='FFMPEG'
s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.audio_codec='AAC';s.render.ffmpeg.audio_bitrate=320
s.render.ffmpeg.constant_rate_factor='HIGH'
s.render.ffmpeg.audio_mixrate=48000
s.render.filepath='//outputs/Personal_edit_'
s.sync_mode='AUDIO_SYNC'
s['Timebase']='3840 × 2160   /   24 fps   /   48 kHz stereo'
s['3D scenes']='work/3d   ·   work/finish/visita.command'
s['Editorial index']='work/frame-index.csv'
s['Music']='The Miracle of Flight by Scott Buckley | www.scottbuckley.com.au | CC BY 4.0 | edited'
s['Titles']='F    /    DIN Condensed Bold    +    Berkeley Mono Medium'
ed=s.sequence_editor_create()
ed.use_prefetch=False
chapters=['','Score','City & construction','Picture']
for idx,text in enumerate(chapters):
 if idx:ed.channels[idx].name=text
assert not len(ed.strips)
prev=1
for j,c in enumerate(cues):
 start=c['start']
 assert start==prev
 name='%02d   %s    ·    %s'%(j+1,c['period'],c['title'])
 v=ed.strips.new_movie(name,str(p/'finish/Llevant'/(c['key']+'.mp4')),3,start,fit_method='ORIGINAL')
 v['Blender scenes']='   ·   '.join(c['scenes'])
 v['Roll']=c['key'];v['Source index']='work/frame-index.csv'
 assert v.frame_final_duration==c['count'] and v.frame_final_start==start,(v.name,v.frame_final_duration,c)
 v.color_tag='COLOR_%02d'%([3,3,3,3,2,2,1,5,5,6,6,4,4,4,4,7,7][j])
 prev=v.frame_final_end
 v.select=False;v.use_proxy=False
 s.timeline_markers.new(c['period']+'   /   '+c['title'],frame=start)
assert prev==2881
for chan,f,n,tag in [(1,'musica','The Miracle of Flight    /    Scott Buckley',8),(2,'ciutat','Barcelona    /    tools, city, stone and sky',9)]:
 a=ed.strips.new_sound(n,str(p/'audio/printK'/(f+'.wav')),chan,1)
 a.color_tag='COLOR_%02d'%tag;a.show_waveform=True;a.select=False
 assert a.frame_final_duration==2880,(a.name,a.frame_final_duration)
s.frame_set(411)
ed.active_strip=next(x for x in ed.strips if x.type=='MOVIE' and x.frame_final_start<=411<x.frame_final_end)
bpy.context.preferences.filepaths.save_version=0
tx=bpy.data.texts.new('READ ME   ·   Casa de Llum')
tx.write('CASA DE LLUM     /     BARCELONA 1882 — 2026\n\n')
tx.write('Launch Explore_in_Blender.command to open the set for any frame from the Casa de Llum menu.\n')
tx.write('Space starts playback. The arrow keys step one frame. Page Up and Page Down move between cuts.\n')
tx.write('All picture strips use the final typography and grade. Channels 1 and 2 are mixed at unity.\n')
tx.write('For the actual 3D sets, open the .blend files in work/3d or run work/finish/visita.command.\n')
tx.write('Detailed timecodes are in work/frame-index.csv. Keep the music credit with any upload.\n\n')
for c in cues:
 tx.write('%04d     %-10s     %-27s     %s\n'%(c['start'],c['period'],c['title'],', '.join(c['scenes'])))
tx.cursor_set(0,character=0)
for area in bpy.context.screen.areas:
 sp=area.spaces.active
 if area.type=='FILE_BROWSER':
  area.type='OUTLINER';area.spaces.active.display_mode='SEQUENCE'
 elif area.type=='SEQUENCE_EDITOR':
  sp.show_region_ui=False
  sp.show_region_toolbar=False
  if sp.view_type=='SEQUENCER':
   sp.show_region_channels=True
   region=next(r for r in area.regions if r.type=='WINDOW')
   with bpy.context.temp_override(area=area,region=region):
    if bpy.ops.sequencer.view_all.poll():bpy.ops.sequencer.view_all()
  elif sp.view_type=='PREVIEW':
   sp.show_overlays=False
   region=next(r for r in area.regions if r.type=='PREVIEW')
   with bpy.context.temp_override(area=area,region=region):
    if bpy.ops.sequencer.view_all_preview.poll():bpy.ops.sequencer.view_all_preview()
bpy.ops.wm.save_as_mainfile(filepath=str(final),compress=True,relative_remap=False)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_as_mainfile(filepath=str(final),compress=True)
print('TIMELINE',len(ed.strips),len(s.timeline_markers),s.frame_end,final,flush=True)

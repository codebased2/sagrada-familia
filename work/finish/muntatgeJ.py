"""Reconcile every exposure with its source roll and scene in the final edit."""
from vol import extended,part,cuts
from guio import root,timeline
from dates import anchors
from positiu import tracks,depth_source
import json,csv,numpy as np
from collections import Counter
names=['The first stone','The crypt','The vaults','The apse','The Nativity façade','Four bells','The workshop','The Passion façade','The nave rises','The dedication','Stained glass','The star of Mary','The lion of Mark','Hand to stone','Seven lifts','The celebration','A vision of completion']
d=extended()
base=root/'finish/Llevant'
def load(p):return json.loads(p.read_bytes())
def tc(f):return '%02d:%02d:%02d'%(f//1440,(f//24)%60,f%24)
rolls=[];expo=[];scenes=set();years=[];shots=Counter()
md="""# Casa de Llum · Sagrada Família

Open [the Blender edit](../Casa_de_Llum.blend) in Blender 4.5 LTS. The edit has 17 graded movie strips, separate music and sound effects, and shot markers. Frame 1 is the beginning. The file opens on the apse. Keep the folders together so that relative paths resolve.

[Screening room](../outputs/Casa_de_Llum.html) · [4K master](../outputs/Casa_de_Llum_4K.mp4) · [HD film](../outputs/Casa_de_Llum_X.mp4) · [Credits](../outputs/Credits.html)

To match a film frame to its set, double-click **[Explore in Blender](../Explore_in_Blender.command)**, move the playhead to a shot and choose **Casa de Llum → Open frame in 3D**. This loads its original camera at the precise animation time in a separate window. During a dissolve it opens the principal exposure. The 3D window uses solid shading for navigation. The edit carries the final sky, colour and lettering.

For screenshots, open the **[scene browser](finish/visita.command)**. It opens the Barcelona aerial in a clean camera view. The **Casa de Llum** menu at the top opens individual setups in new windows. The most recent crown shot is **[CreuX](3d/CreuX.blend)**. Frame 1291 shows the final section still suspended. The time in the Blender scene differs from the running time of the edit. Use the frame index below to match them.

## Picture

Timecode is minutes, seconds and frames at 24 fps. The edit starts at 00:00:00. The camera files overlap when a scene needed another physical setup. Each shot opens independently to keep the memory load manageable.

| In | Year | Sequence | Frames | Blender scenes |
| --- | --- | --- | ---: | --- |""".splitlines()
assert len(timeline)==len(names)
for k,name in zip(timeline,names):
    v=d[k];length=v['stop']-v['start']
    clip=load(base/(k+'.json'))
    assert clip['last']==length and clip['original_start']==v['start'] and clip['scene']==k
    docs=load(base/(k+'.cut.json'))
    if isinstance(docs,dict):docs=[docs]
    window=part(k) if k in cuts else [(None,1,length)]
    assert len(window)==len(docs)
    sources=[];times=[];i=0
    for (special,a,b),doc in zip(window,docs):
        assert doc['span']==[a,b]
        if not special:assert doc['takes']==[list(x) for x in tracks(k)]
        for n in range(a,b+1):
            act=next(x[0] for x in doc['takes'] if x[1]<=n<=x[2])
            pair=v['points'][i]
            meta=load(root/'edit'/act/'take.json')
            plan=load(root/'farm'/(act+'.json'))[str(n)]
            assert abs(pair[0]-plan[0])<.00001 and meta['first']<=n<=meta['last'],(k,n,pair,plan)
            scene=meta['scene']
            assert (root/'3d'/(scene+'.blend')).exists()
            y=int(np.floor(.5+np.interp(pair[0],*zip(*anchors[k])))) if k in anchors else 0
            years.append(y)
            if y and y not in times:times.append(y)
            if scene not in sources:sources.append(scene)
            z=special or depth_source(k,n) or k
            if k not in ('DD09','DG06','DM10'):
                assert (root/'finish/z2880'/z/(str(n)+'.z')).is_file(),(k,z,n)
            extra=''
            if k=='DN08' and n>=211:extra='EJ08'
            if k=='DH14' and n<=32:extra='EF13'
            if k=='DM10' and 61<=n<=76:extra='M10 + DM10'
            if extra and not extra.startswith('M10'):
                s=load(root/'edit'/extra/'take.json')['scene']
                if s not in sources:sources.append(s)
            expo.append([v['start']+i+1,tc(v['start']+i),y or 'Interpretation',k,i+1,act,n,scene,*plan,meta['spp'],extra])
            i+=1;shots[act]+=1
    assert i==length
    scenes.update(sources)
    period='–'.join(map(str,sorted(set(times[:1]+times[-1:])))) or 'Epilogue'
    row=dict(key=k,title=name,start=v['start']+1,count=length,period=period,scenes=sources)
    rolls.append(row)
    links=' · '.join(f'[{s}](3d/{s}.blend)' for s in sources)
    md.append(f'| {tc(v["start"])} | {period} | {name} | {length} | {links} |')
assert len(expo)==2880 and len(set((r[5],r[6])for r in expo))==2880
assert all(x<=y or y==0 for x,y in zip(years,years[1:]))
print(len(expo),'distinct base exposures across',len(scenes),'scenes',len(rolls),'cuts,',shots['DM10'],'pre-existing local frames')
(root/'finish/cuesJ.json').write_text(json.dumps(rolls,ensure_ascii=False,indent=2))
with (root/'frame-index.csv').open('w') as f:
    a=csv.writer(f)
    a.writerow(['Edit frame','MM SS FF','Calendar','Sequence','Sequence frame','Film roll','Roll frame','Scene','Animation frame','Shutter','Sample limit','Other exposure'])
    a.writerows(expo)
md.append("""
The [frame index](frame-index.csv) identifies all 2,880 distinct 3840 × 2160 Cycles frames. The camera and crane sample fractional animation frames. The first 60 stained-glass frames predate the move to GPU-only rendering on RunPod. The tracked visitor continues for 16 more frames using existing 4K images. The interior light change and the firework transition use overlapping moving images.

Treatment F pairs DIN Condensed Bold with Berkeley Mono Medium. [Title construction](finish/tallerTipus.py) and [year and caption placement](finish/foneria.py) use the fonts installed on this computer. Finished video strips do not require the fonts. The [crown animation script](src/pontX.py) starts with CreuW and rebuilds the scaffold assembly, crew entrances, hoist and four guide lines.

The original scenes above contain the geometry, rigs, lights and camera tracks. The strips in the Blender edit contain the finished 10-bit grades with the years and typography already applied. The earlier rolls are under [edit](edit/). To update the 3D work, replace the affected shot in the timeline after rendering.

## Sound and finishing

The sequence has a separate [music track](audio/printK/musica.wav) and [location and effects track](audio/printK/ciutat.wav). The [stereo master](audio/printK/estereo.wav) is 48 kHz, 24-bit PCM. The mix uses 178 events including 43 field recordings, matched tool impacts and synthesised reflections. There is no spoken narration. For public sharing, keep the music attribution in the proposed [post](../outputs/Post.txt) and make the [full attribution page](../outputs/Credits.html) available with the video.

The final shot durations come from [vol.py](finish/vol.py). Source assignments, lighting, titles and optical transitions live in [positiu.py](finish/positiu.py), [aspecte.py](finish/aspecte.py), [temps.py](finish/temps.py) and [llum.metal](finish/llum.metal). [llevant.py](finish/llevant.py) assembles the extended camera movements. [concert.py](finish/concert.py) performs the final conform. This cut uses the Llevant picture and K audio. Earlier previews are superseded.

## Historical interpretation

The [guide to dated evidence](../outputs/Research/History/visual-evidence.html) distinguishes drawings, photographed progress and later reconstructions. The year counter interpolates between milestones. The work crews, individual lifts, local buildings, weather and celebrations are dramatised. The projected Glory façade is separated from the 2026 sequence.

See the [production notebook](production.md) for geometry, sources and earlier studies. The project files and reference archive are for local use. Individual asset rights are described in the credits.
""")
(root/'README.md').write_text('\n'.join(md)+'\n')

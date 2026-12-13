# Open the film in Blender

[Film archive](../README.md) · [Scene downloads](https://github.com/krishnerkar/sagrada-familia/releases/tag/blender-studies) · [Frame pairs](../evidence/cameras.md)

## Start with the apse

Download [The_apse.blend](The_apse.blend?raw=true) and open it in **Blender 4.5 LTS**. It is a small, self-contained study of the shot at 00:16:15. Use **Numpad 0** to toggle camera view. Orbit to inspect the scaffolding, buttresses and the seven chapels. No plug-ins, downloads or script execution are needed once the file is open.

## Inspect the riggers

[Download The_last_lift_crew.blend](https://raw.githubusercontent.com/krishnerkar/sagrada-familia/main/blender/The_last_lift_crew.blend) · 12.8 MB · [Frame 2314](https://sagrada.krish.sh/watch?frame=2314) · [Mesh counts, sources and checks](../evidence/geometry/README.md)

These 15 workers are frozen in their poses at **01:36:09** and spaced apart for inspection. Worker 02 shows the wireframe. In the Outliner, right-click a worker’s collection, choose **Select Objects**, then press **Numpad /** to isolate the figure. Press **Numpad /** again to return. Each collection has a body, a head, a helmet and a lanyard. This separate study includes only the posed meshes and needs no external files.

## Edit the two-minute film

[Download the Blender edit with its media](https://github.com/krishnerkar/sagrada-familia/releases/download/v1.0.0/Casa_de_Llum_Edit.zip) · 1.68 GB. Unzip the package before opening `Casa_de_Llum.blend`. Keep its `work` folder alongside it. The small [timeline file](Casa_de_Llum.blend) in this directory is also available on its own for inspection, but needs that media to play.

| Channel | Material |
|---:|:---|
| 3 | Seventeen graded UHD movie strips with the year and title graphics baked in |
| 2 | Tools, bells, stone, street and crowd ambience |
| 1 | Edited music by Scott Buckley |

Press **Shift + Left Arrow** to start at frame 1, **Space** to play and **Page Up / Down** to move between cuts. The timeline opens at the apse. The [cue sheet](../work/finish/cuesJ.json) and [frame index](../work/frame-index.csv) map each cut to its set. Keep the [music and asset credits](../CREDITS.md) with the work.

## 19 camera studies

These untextured files preserve the camera and static mesh geometry sampled from the production sets. Each file has a single frame, with the original edit and animation times in the scene’s custom properties. The camera is the one used for the shot. The visible environment, lighting, people, textures, effects and moving rigs belong to the production sets and finished film. The scene names below identify those source sets.

[Extraction script](../tools/extract_study.py) · [Reopen checks](../tools/check_blend.py) · [Object counts](studies.json) · [SHA-256](../evidence/studies.sha256)

### DP01

**1882 · The first stone**

An ashlar, the hemp rig and a bed of lime establish the scale of the build.

* [The first stone · 66.3 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_first_stone.blend) · `00:02:01` · 01_Lloses · 12 objects

[Scene script](../work/src/feixes.py) · [Cut record](../work/finish/Llevant/DP01.cut.json)

### DP02

**1883–1884 · The crypt**

The trench curves around the ambulatory and its seven chapels.

* [The crypt · 17.2 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_crypt.blend) · `00:05:19` · PeoE · 176 objects

[Scene script](../work/src/crypt.py) · [Cut record](../work/finish/Llevant/DP02.cut.json)

### DC02

**1884–1889 · The vaults**

The vaults span the space above the crypt as the temporary supports change.

* [The vaults · 26.5 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_vaults.blend) · `00:09:22` · TerrersE · 953 objects

[Scene script](../work/src/crypt.py) · [Cut record](../work/finish/Llevant/DC02.cut.json)

### DA03

**1889–1893 · The apse**

The apse rises over allotments and narrow lanes on the edge of the Eixample.

* [The apse · 16.7 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_apse.blend) · `00:16:15` · MargesE · 1,284 objects

[Scene script](../work/src/marges.py) · [Cut record](../work/finish/Llevant/DA03.cut.json)

### DR04

**1893–1910 · The Nativity façade**

The camera follows a stone cart up to the scaffolding on the Nativity side.

* [Timber and stone · 65.1 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Timber_and_stone.blend) · `00:23:07` · RoserR · 1,767 objects

[Scene script](../work/src/llarg.py) · [Cut record](../work/finish/Llevant/DR04.cut.json)

### DT05

**1910–1934 · Four bells**

Paired sections from the survey define the changing radii of the hollow bell towers.

* [The bell towers · 75.4 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_bell_towers.blend) · `00:32:06` · RoserU · 2,682 objects

[Scene script](../work/src/bell.py) · [Cut record](../work/finish/Llevant/DT05.cut.json)

### DG06

**1936 · The workshop**

The camera leaves the skyline for a tabletop of fractured plaster and charred paper.

* [The workshop · 48.0 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_workshop.blend) · `00:33:23` · TaulerG · 17 objects

[Scene script](../work/src/tauler.py) · [Cut record](../work/finish/Llevant/DG06.cut.json)

### DV07

**1954–1977 · The Passion façade**

Timber shores carry the centre of the west portal while the permanent structure takes shape.

* [The Passion façade · 114.2 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_Passion_facade.blend) · `00:42:07` · PassioP · 734 objects

[Scene script](../work/src/travessa.py) · [Cut record](../work/finish/Llevant/DV07.cut.json)

### DN08

**1978–2009 · The nave rises**

The five naves and crossing take shape around elevated walkways.

* [Open to the sky · 146.8 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Open_to_the_sky.blend) · `00:58:05` · NausT · 2,643 objects

[Scene script](../work/src/naus.py) · [Cut record](../work/finish/Llevant/DN08.cut.json)

### DD09

**2010 · The dedication**

The lens follows the branching columns down from the vaults into the nave.

* [Looking up · 82.2 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Looking_up.blend) · `00:59:17` · 09_Dedicacio · 321 objects
* [The nave · 82.0 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_nave.blend) · `01:04:20` · 09_Dedicacio · 62 objects

[Scene script](../work/src/dedicacio.py) · [Cut record](../work/finish/Llevant/DD09.cut.json)

### DM10

**2014 · Stained glass**

A change of light across the glass carries the eye toward the exterior.

* [Stained glass · 82.0 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Stained_glass.blend) · `01:08:14` · RosassaN · 62 objects

[Scene script](../work/src/rosassa.py) · [Cut record](../work/finish/Llevant/DM10.cut.json)

### DS11

**2016–2021 · The star of Mary**

The camera pulls back from the panel as the star is raised above Mary’s tower.

* [The star · 161.6 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_star.blend) · `01:19:08` · SerenaM · 1,614 objects

[Scene script](../work/src/ascensor.py) · [Cut record](../work/finish/Llevant/DS11.cut.json)

### DL11

**2022 · The lion of Mark**

Morning light picks up the carved lion above the city.

* [The lion of Mark · 185.8 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_lion_of_Mark.blend) · `01:25:08` · MarbreU · 1,973 objects

[Scene script](../work/src/matinada_marc.py) · [Cut record](../work/finish/Llevant/DL11.cut.json)

### DW12

**2024 · Hand to stone**

A close view of work high on the central tower brings back the scale of the first stone.

* [Hand to stone · 223.0 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Hand_to_stone.blend) · `01:28:08` · CotaM · 2,057 objects

[Scene script](../work/src/cota.py) · [Cut record](../work/finish/Llevant/DW12.cut.json)

### DX13

**2025–2026 · Seven lifts**

The final lift brings the cross, guide lines, scaffold decks and crew into one moving shot.

* [The last lift · 224.4 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_last_lift.blend) · `01:36:09` · CreuX · 2,376 objects

[Scene script](../work/src/pontX.py) · [Cut record](../work/finish/Llevant/DX13.cut.json)

### DE13

**2026 · The celebration**

The view moves to the pond in Plaça de Gaudí for the June celebration.

* [Fire over the pond · 182.1 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Fire_over_the_pond.blend) · `01:43:09` · EstanyR · 2,146 objects

[Scene script](../work/src/estany.py) · [Cut record](../work/finish/Llevant/DE13.cut.json)

### DH14

**Epilogue · A vision of completion**

The projected Glory façade and the finished skyline are an interpretation. No date is assigned.

* [Barcelona at night · 245.2 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/Barcelona_at_night.blend) · `01:52:13` · RamblesU · 2,548 objects
* [First light · 245.3 MB](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/First_light.blend) · `01:56:23` · 14_Gloria · 2,548 objects

[Scene script](../work/src/gloria.py) · [Cut record](../work/finish/Llevant/DH14.cut.json)

## Geometry credits

The Nativity surface incorporates the [9of9 survey](https://sketchfab.com/3d-models/sagrada-familia-nativity-facade-3af286db94cf4caf81aa4d2b30728ab0). The [interior study](https://sketchfab.com/3d-models/63504a8567a64befa946f5bbc1c48578) and [ICGC LiDAR](../outputs/Research/Survey/README.md) informed the reconstruction. The surveys were registered, clipped and adapted by date. The public meshes have been evaluated at a single time with materials removed. See [full attribution](../CREDITS.md) for all sources and their separate terms.

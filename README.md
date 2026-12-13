[![Sagrada Família · Casa de Llum · 1882–2026](docs/assets/cover.jpg)](https://sagrada.krish.sh/)

# Sagrada Família · Casa de Llum

**144 years of construction in two minutes.** A stone settles into a bed of lime. Beyond the worksite, fields give way to the blocks of Barcelona’s Eixample. By the time the final section of the cross swings into place, the city fills the horizon.

[**Watch the film**](https://sagrada.krish.sh/watch) &nbsp; · &nbsp; [**Download 4K**](https://github.com/krishnerkar/sagrada-familia/releases/download/v1.0.0/Casa_de_Llum_4K.mp4) &nbsp; · &nbsp; [**Open a Blender scene**](https://raw.githubusercontent.com/krishnerkar/sagrada-familia/main/blender/The_apse.blend) &nbsp; · &nbsp; [**12 camera pairs**](evidence/cameras.md) &nbsp; · &nbsp; [**Downloads**](https://github.com/krishnerkar/sagrada-familia/releases)

*Blender 4.5 LTS · Cycles · 3840 × 2160 · 24 fps · 17 sequences · 2,880 frames*

Music by [Scott Buckley](https://www.scottbuckley.com.au/) · [The Miracle of Flight](https://www.scottbuckley.com.au/library/the-miracle-of-flight/), edited and mixed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Full credits](CREDITS.md)

## The last lift

At [**01:36:09**](https://sagrada.krish.sh/watch?frame=2314), the upper section is still suspended. Look at the guide lines leading back to the scaffold. The crew, platform and load each have their own timing.

| Film frame | Same camera in Blender |
|:---|:---|
| [![The last lift in the finished film](docs/assets/12-film.jpg)](docs/assets/12-film.jpg) | [![The last lift in the original Blender scene](docs/assets/12-viewport.webp)](docs/assets/12-viewport.webp) |

[Open all 15 riggers in Blender](https://raw.githubusercontent.com/krishnerkar/sagrada-familia/main/blender/The_last_lift_crew.blend) · [Mesh counts and sources](evidence/geometry/README.md) · [Inspect the people and the basilica](https://sagrada.krish.sh/#geometry)

Follow [the section geometry](work/src/creu.py), [the scaffold and crew animation](work/src/pontX.py), [the camera record](work/qa/mirada/DX13.158-cam.json) and [the Cycles exposure](work/render/CX13/frames.jsonl#L17). [Download this camera study](https://github.com/krishnerkar/sagrada-familia/releases/download/blender-studies/The_last_lift.blend).

## Explore the build

| | |
|:---|:---|
| [![The Nativity façade behind timber scaffolds](docs/assets/07-film.jpg)](work/src/llarg.py) | [![A view through the crossing vaults](docs/assets/04-film.jpg)](work/src/pont_de_llum.py) |
| **[Timber and stone](work/src/llarg.py)** · From the cart to the towers | **[Looking up](work/src/pont_de_llum.py)** · The camera enters the nave |
| [![The city around the basilica at first light](docs/assets/05-film.jpg)](work/src/eixample.py) | [![The June celebration reflected in the pond](docs/assets/02-film.jpg)](work/src/estany.py) |
| **[The Eixample](work/src/eixample.py)** · The changing neighbourhood | **[Across the water](work/src/estany.py)** · A view from Plaça de Gaudí |

- **[Interactive film](https://sagrada.krish.sh/)** — Compare the 12 cameras, inspect the 2022 LiDAR survey and browse 132 historical and modern references. [Run the website locally](tools/site.md).
- **[Blender files](blender/README.md)** — Explore 19 camera studies, starting with the 17 MB apse. [Download the Blender edit with its media](https://github.com/krishnerkar/sagrada-familia/releases/download/v1.0.0/Casa_de_Llum_Edit.zip) to work with the full two-minute timeline.
- **[Production code](work/README.md)** — A shot-by-shot route through the geometry, construction, character movement, Cycles lighting, compositing and sound.
- **[Evidence](evidence/README.md)** — Matched views, source catalogues, measured sections, camera registrations, render records and file hashes.
- **[The changing worksite](outputs/Research/History/visual-evidence.md)** — Photographs, surveys and design drawings, with notes on conflicting dates.

## Find any frame

From the repository root, run these commands with Python 3. No packages or cloud account are required.

```sh
python3 tools/frame.py 01:36:09
python3 tools/frame.py --verify
```

The first command maps edit frame **2,314** to animation frame **1293.45863** in `CreuX`. The second checks every principal exposure against the [edit index](work/frame-index.csv), [cut list](work/finish/cuesJ.json) and [render logs](work/render/). The timecode format is minutes, seconds and frames. The edit starts at frame 1.

## From the archive

[![Historical contact sheet of the Sagrada Família](evidence/plates/01.jpg)](evidence/plates/README.md)

[Four reference plates](evidence/plates/README.md) · [Source credits](evidence/plates/source-credits.csv) · [Photographic registration](outputs/Research/Modern/registration.md) · [2022 LiDAR survey](outputs/Research/Survey/README.md)

This is an independent animated reconstruction. The year counter interpolates between milestones. Individual workers, construction choreography, weather and street life are dramatised. At **01:43:16** the film enters an imagined future. The finished Glory façade and skyline are an architectural interpretation.

The [original 4K file on Drive](https://drive.google.com/file/d/1bCx9wBAwwn1btqdrE0ou9vik3wVD8w1W/view) is also available to download.

The public studies preserve editable geometry and camera positions. The timeline carries the finished pictures and sound. A full rerender needs additional working sets, textures, licensed models and local dependencies. Source material retains its own terms. See [credits and rights](CREDITS.md).

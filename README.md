# Cluj airport, 1917 to a 2030 forecast

A four-minute film of Cluj "Avram Iancu" International Airport, built in Blender and Cycles entirely from code.
One scene holds every era; one clock decides what exists in each frame. Blue hour, no voice, English subtitles.

The hook: *What do you do when there's a river parked on your runway?* The Someșul Mic crosses the line of the
runway about 160 m past its east threshold, and it is being moved so the runway can grow from 2,040 m to a planned
3,400 m.

> This branch (`cluj-airport-film`) lives in a fork of `krishnerkar/sagrada-familia` only as a place to keep it.
> It shares no history and no files with that project; see "How it was made".

**Status, 23 December 2026.** The scene, camera, score and subtitles are complete and have been through two
rounds of research and two independent reviews. The picture exists as a full-length *preview* only (480 x 270
draft frames at 12 fps, enlarged). Final 1080p frames have not been rendered. Nothing here has been published.

## What is in this repository

| Folder | What it holds |
| --- | --- |
| `film/` | The project: scene code, clock, camera, subtitles, score code, research, reviews. Start with `film/README.md` |
| `media/` | The two previews (round 1 and round 2), subtitles, the score, the Blender scene at the opening frame, a 1080p test frame |
| `earlier/01-stills/` | The first build: five 1080p stills of the 2024 terminal extension and two `.blend` files |
| `earlier/02-ten-second-proof/` | The ten-second construction timelapse that proved the method and the render times |

## Watch

`media/Cluj-Airport-Film-Preview-Round2.mp4` is the current cut. `media/Cluj-Airport-Film-Preview-Round1.mp4` is
the first cut, before the model was rebuilt from photographs and the official aeronautical charts; keep it for
comparison only. `film/release/Round2-changes.md` lists what changed between them.

## Render it

```bash
cd film
python3.13 -m venv .venv && source .venv/bin/activate
pip install bpy pillow numpy opencv-python
python3 film.py --still 0 test.png --w 1920 --h 1080 --spp 24 --device GPU --no-persist
python3 film.py --anim 0 5760 frames --w 1920 --h 1080 --spp 24 --device GPU --no-persist
python3 finish_film.py frames Cluj-Airport.mp4 --audio sound/master.wav
```

The sky and textures are in `film/assets/`, so nothing needs downloading. `sound/master.wav` is not stored here:
run `python3 sound/score.py` to make it, or convert `media/Cluj-Airport-Film-Score.flac`. Inside Blender instead:
`blender -b --factory-startup -P film.py -- --anim 0 5760 frames --w 1920 --h 1080 --spp 24 --device GPU --no-persist`.

Measured on an Apple M2 through Metal: about 18 s a frame for aerial shots and 25 s at the arcade at 1080p and
24 samples, so roughly 32 to 36 hours for all 5,760 frames. Frames are skipped if they exist, so the render can be
stopped and resumed, and `--step 4`, then `--step 2`, then `--step 1` gives a watchable film after the first pass.

## How it was made

- The method follows the idea of the public project `krishnerkar/sagrada-familia`: build the place in Blender from
  code and reveal it over time. That project carries no code licence, so nothing was copied from it.
- A director session wrote the clock, the shared scene library and the camera, and ran agents in parallel: four
  researchers, three scene builders, a composer, a subtitle and release writer, and two independent reviewers.
- `film/BRIEF.md` and `film/ROUND2.md` are the briefs they shared. `film/review/` holds what the reviewers found
  and what was done about it.

## What is real and what is not

- Footprints, runways, aprons, the river and stand markings come from OpenStreetMap. Stands, lights and obstacles
  follow AIP Romania (in force 26 November 2026). Building forms follow photographs where one was found.
- The project's owner flies from Cluj and corrected the model twice: nothing parks close to the yellow arcade, and
  boarding is by apron bus. The official chart lists the four stands in front of the arcade as live. The film keeps
  them empty from 2017 on; for 2017 to 2024 that is a choice, not a finding.
- Every building position before 1969, the arcade's scale and column count, crater positions, construction order
  and all vehicle movements are estimates or imagined. `film/README.md` has the full list.
- Everything after December 2026 is a forecast and says so on screen.
- Nobody has listened to the score. It was written and measured in code.

## Credits and licences

- Map data © OpenStreetMap contributors, Open Database Licence (`film/site/*.json`).
- Sky and textures from Poly Haven, CC0 (`film/assets/`).
- Contains modified Copernicus Sentinel data (2017, 2025) used to read positions; Landsat imagery courtesy of the
  U.S. Geological Survey. The image crops themselves are not stored here.
- Stand, light and obstacle data read from AIP Romania (ROMATSA). Photographs were consulted and described in
  words; none is reproduced here.
- No licence has been chosen for the code and media in this repository. Until one is added, all rights are
  reserved by the owner.

## Not in this repository

- Rendered frame folders (about 6,000 draft PNGs), render logs and scratch tests.
- The raw satellite crops used during research.
- The three source packs of the owner's earlier Cluj city film, which were only read for lessons.

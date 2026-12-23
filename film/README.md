# Cluj airport film: project folder

A 240-second film of Cluj "Avram Iancu" International Airport from 1917 to a forecast 2031. One Blender scene built
from code, one clock, blue hour, no voice, English subtitles. 5,760 frames at 24 fps, 16:9.

Status on 22 December 2026, round 2: the owner watched the first preview and asked for research on the airport's
design and on where aircraft park. Four researchers looked at old and new photographs and read the official
aeronautical publication (AIP Romania, in force 26 November 2026); their reports are in `research/round2/`. The
three scene modules, the arcade constants in `lib.py`, the camera, the clock (chapter c09) and the subtitles
(35 cues) were then rebuilt or revised from them; `ROUND2.md` holds the rules and the director's decisions, and
`release/Round2-changes.md` tells the owner what changed. The picture still exists only as a preview: every second
frame at 480 x 270 and 3 samples, 2,880 frames, about an hour on two CPU cores. The round 2 preview finished (2,880 frames, checked: no gaps, black frames or repeats) and was reviewed
independently (`review/REPORT_round2.md`, answered in `review/RESPONSE_round2.md`). Final frames have not been
rendered. On an Apple M2 (Metal) a 1080p frame at 24 samples takes about 18 s for aerial shots and 25 s at the
arcade with `--device GPU --no-persist`: about 32 to 36 hours for all 5,760 frames. In round 1 several aerial passages between 1945 and 1965 were dark and mostly grass; the camera
there was changed in round 2 and has not yet been judged on the new preview. The round 1 modules are kept beside
the new ones as `*_round1.py`.

## Render the final frames

You need Python 3.13, about 2 GB of disk for frames, and a GPU for a sensible render time.

```bash
cd Cluj-Airport-Film
python3.13 -m venv .venv && source .venv/bin/activate
pip install bpy pillow numpy opencv-python
bash fetch_assets.sh                                   # CC0 sky and textures from Poly Haven, about 30 MB

python3 film.py --still 0 test.png --w 1920 --h 1080 --spp 64 --device GPU      # one frame first; note the time it prints
python3 film.py --anim 0 5760 frames --w 1920 --h 1080 --spp 24 --device GPU --no-persist   # safe to stop and restart: finished frames are skipped
python3 finish_film.py frames Cluj-Airport.mp4 --audio sound/master.wav         # clock, passenger count, subtitles, sound
```

- `--device GPU` was tested on an Apple M2 through Metal. If it prints "no GPU found", the render runs on the CPU. `--no-persist` turns off Cycles' persistent data, which made frame times steadier there. 24 samples looked clean after denoising; 64 took three to five times longer.
- Inside Blender instead of the Python module: `blender -b --factory-startup -P film.py -- --anim 0 5760 frames --w 1920 --h 1080 --spp 24 --device GPU --no-persist`.
- To share the job between N machines, add `--slice I N` on machine I (0 to N-1) and copy the frame folders together.
- `--no-burn` leaves subtitles out of the picture. `new-en.srt` and `en.vtt` are written beside the MP4 either way.
- `sound/master.wav` is not in this folder's archive. Run `python3 sound/score.py` to make it again (about a minute), or use the copy sent with the preview.

## How it is put together

| File | Job |
| --- | --- |
| `BRIEF.md` | The film, the frame of reference, the owner's corrections, the module contract |
| `timeline.csv`, `clock.py` | The clock: chapter frames and the year at every frame. `screen_times.md` lists when each dated event appears |
| `lib.py` | Materials, mesh batcher, map loader, people, aircraft |
| `modules/mod_airfield.py` | Ground, river, runways and their lights, aprons, stands, light poles, buses and aircraft through time |
| `modules/mod_terminals.py` | Every building phase from the hangar row of the 1920s to the 2009 halls, the car park and the fire station |
| `modules/mod_extension.py` | The 2023-24 yellow arcade, bay by bay |
| `modules/NOTES_*.md` | Each builder's notes: what is seen in photographs, what is read, what is still an estimate |
| `camera.py` | The whole flight as one path. `python3 tests/check_camera.py` measures it |
| `film.py` | Loads the modules, sets the blue-hour look, renders numbered frames |
| `finish_film.py` | Year clock, passenger count, subtitles, encode, sound |
| `research/` | Dated facts with confidence and links, passenger figures, river geometry; `round2/` holds the four round 2 reports, and `facts.md` ends with what they corrected |
| `release/` | Subtitle sources and checks, field guide, a DRAFT description. Nothing is published |
| `sound/` | The score as code, its cue list and loudness check |
| `review/REPORT.md` | The independent review of round 1; `review/RESPONSE.md` lists what was changed because of it |

Every frame is computed from the year alone, so any frame renders by itself and nothing is keyframed. A saved
`.blend` is the scene at one frame, with the other years' objects present and hidden.

## What is real and what is not

- Footprints, runways, taxiways, aprons, the river and stand markings come from OpenStreetMap (ODbL). Runway length
  and lights, stand numbers, sizes and headings, and the 17 apron light poles come from AIP Romania (in force
  26 November 2026). Dates come from `research/facts.md` as corrected by the round 2 reports.
- Where aircraft park follows the evidence by year. Jets stand in front of the 2008 and 2009 halls, on stands 4, 5
  and 6, from May 2008; those were the airport's stands for larger jets until the first part of the east apron
  opened on 30 June 2014. They thin out to none by late 2017 (the taper is the film's assumption). From then on,
  including "tonight" and every forecast year, stands 4, 5 and 6 are empty and stand 23 is never used: that is the
  owner's observation for the arcade years (June 2024 on) and the director's choice for 2017 to 2024, where the
  evidence leans the other way, and the airfield module's sweep fails if an aircraft appears there. The stands themselves
  are real and are drawn with their paint and lights.
- The east apron (Apron 2) arrives in three steps: stands 10 and 11 (in use 30 June 2014), stands 13 to 18 (2017),
  stands 19 to 22 (29 February 2024). The airport has 23 stands on the official charts of July 2026.
- Boarding is mainly by apron bus, from stops on the mapped service road at the arcade's doors. The film does not
  say "never on foot": the official publication allows walking to stands 4, 5, 6 and 23 only, and no source was
  found saying whether those stands have been used since June 2024.
- Building forms checked against photographs: the row of seven hangars (1932 air photograph), the first station,
  the 1939 building, the timber station, the road front of the 1969 terminal, the tower (built 1964 to 1968) in its
  three states, the roofs of the 2008 and 2009 halls, and the arcade. Not checked: the eye-level facades of the
  2008 and 2009 halls, the other sides of the 1969 terminal, the arcade's west end and roof.
- Every position before 1969 is an estimate. So are all heights, the arcade's scale and column count (13 m soffit,
  6.4 m bays, 23 columns), the year each hangar and each light pole went up, crater positions, the build order of
  every structure and all vehicle movements.
- The arcade stands 13 m further from the stands than in round 1: the mapped edge turned out to be the roof edge.
- The line of approach lights across the river is real (900 m, since 2013). The paved end past the east threshold
  is not a stopway. How the lights are carried over the river is an estimate.
- The route of the new river channel east of the bend follows a mapped outline of the site, not a published plan.
  It is dug from summer 2021 in the film; the year-by-year spread, and the works after August 2025, are estimates.
- The loss of the hangars in September 1944 is shown with that of the 1939 building; sources confirm only the
  building. Ruins and craters are imagined.
- Everything after December 2026 is a forecast and says so on screen.
- No operator, airline, builder or brand name appears on any surface, and nothing carries lettering.
- The score was written and measured in code. Nobody has listened to it yet.

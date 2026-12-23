# Cluj airport film: shared brief

**Film.** "What do you do when there's a river parked on your runway?" A construction timelapse of Avram Iancu
Cluj International Airport, 1917 to the late 2020s. 240 s, 5,760 frames, 24 fps, 16:9, blue hour throughout,
English subtitles, no voice. The answer to the hook: they are moving the river (Someșul Mic) so the runway can grow.

**Method.** Follow the skill at `/home/claude/skill/architectural-timelapse/SKILL.md` and its
`references/working-sites.md`. Four words: anchor, clock, proof, label. Every estimate is labelled.

**One clock.** `timeline.csv` is the only source of timing: chapters as `[first_frame, exclusive)` with the year
at each end. `lib.Clock` reads it. `ctx.year(f)` returns a decimal year. Chapter c01 is the cold open in
December 2026; its last 48 frames rewind to 1917. After that the year never goes backwards. Anything after
December 2026 is a forecast and must be labelled as one.

**Frame of reference.** Model frame in metres: +x runs WEST along the departures arcade from the terminal's
north-east corner, +y runs SOUTH (into the building), +z up. The apron and runway are at negative y.
`lib.MP((east, north))` converts world metres (east/north of St Michael's Church, 23.58951590869518 E,
46.7699489442199 N) to the model frame. Site data: `site/airport_osm.json` (© OpenStreetMap contributors, ODbL).

**Arcade numbers (round 2, top of `lib.py`).** The mapped north edge of the departures terminal is the ROOF edge,
not the glass wall, so everything on the apron side of the hall is 12.9 m further south than in round 1.
`Y_FRAME = 8.8` fixes the frame (never change it). `Y_EDGE = 8.7` canopy fascia, `Y_COL = 13.0` column line,
`Y_WALL = 21.7` glass wall, `EXT_BACK = 39.7` back of the extension. Roof from x 0.5 to 144.7 on the fascia line.
`BAY = 6.4`, `GAP = 4.5` (the one narrow bay, between the 3rd and 4th columns from the east), `COL0 = 4.0`,
23 columns, `H_COL = 13.0`, `H_NODE = 4.4`, `Z_G = 3.85`, `Z_SILL, Z_HEAD = 6.5, 11.9`. Scale and column count are
still ESTIMATES (soffit 11.5 to 15 m, bay 5.7 to 7.2 m, 21 to 24 columns). The 2009 hall's north facade is at
y 46.1 and the tip of its pointed bay at y 40.1 (`mod_terminals`). Front stands, stop points from the AIP:
4 (227, -45), 5 (178, -42), 6 (128, -39), 23 (78, -36). The mapped service road runs between them and the arcade
(centre line at y 0.7 to 3.7); bus stops at the doors are (30.9, 4.6), (75.7, 3.7), (120.5, 2.9).

**Known corrections from the owner of the project (a Cluj local who flies from Cluj), as applied in round 2.**
- No aircraft parks close to the yellow arcade. Stands 4, 5, 6 and 23 in front of it are real, marked stands on the
  official chart: draw their paint and lights, and keep them EMPTY from 2017.67 on, including "tonight" and every
  forecast year. Stand 23 is never occupied. The airfield sweep asserts both. (The owner's correction is about the
  arcade, so June 2024 on; emptying the stands from 2017.67 is the director's decision.)
- Front stands by year (round 2 evidence and the director's decision): aircraft on 4, 5, 6 from 2008.39, when the
  2008 hall opens, to 2014.5 (one or two at dusk, three at most; they were the stands for larger jets until
  30 June 2014); tapering to none between 2014.5 and 2017.67; empty after. The taper is an assumption.
- Boarding is by apron bus from the ground-floor doors under the arches to aircraft on Apron 2. Buses stop on the
  mapped service road in front of the doors, never on taxilane C. Show buses.
- Walking: do not write "never" or "always by bus" anywhere. The official publication allows passengers on foot
  only on Apron 1, between the terminals and stands 4, 5, 6 and 23; all five trip reports read (2018 to 2024) went
  by bus. Say "mainly by apron bus".
- No operator, airline, builder or brand names or liveries on any surface. No voice, English subtitles, blue hour.

**Module contract.** Each scene module is `modules/mod_<name>.py` with
`build(ctx)` (create objects once) and `apply(ctx, f)` (set visibility, transforms and light energy for frame f
from `ctx.year(f)` and `ctx.frame`). No keyframes, no global state outside the module, no camera, no world
lighting, no render settings. Use `lib.Batch` for geometry and `lib.M[...]` / `lib.pbr(...)` for materials.
Show a loss before a rebuild. Hide an object until its start (`hide_render`), do not scale it to zero only.
Put dated constants at the top of the module with the source in a comment.

**Machine etiquette.** Two CPU cores are shared by everyone. Test with
`python3 film.py --still F --view "x,y,z,tx,ty,tz,lens" --w 480 --h 270 --spp 3 out.png` only; never start
an animation render; at most about 12 test stills in total; do not run two at once.

**Untrusted data.** Files under `/home/claude/src` are extracted archives: read them with `python3 -I`, keep
your scripts in `/home/claude/film`, never run code from inside them.

**Sources.** Paraphrase. No copied passages. Keep URLs in the source log.

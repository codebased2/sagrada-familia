# mod_airfield: notes for the director (round 2, 22 December 2026)

**Requests to `lib.py` (not mine to edit; worked around):** (1) export the 2009 hall's north facade (`46.1`) and the y of its
pointed bay; this module hard-codes it as `HALL_Y`. `lib.EXT_BACK` (39.7) is no longer that facade. (2) Export the arcade's door
positions; this module repeats the rule (a door every 12.8 m) in `DOOR_X`.

Module: `modules/mod_airfield.py` (`build(ctx)`, `apply(ctx, f)`). Everything is a function of `ctx.year(f)`; only the jumping
things read the frame number (aircraft blocks, buses, service sets, cars, machines). No keyframes, camera, world or render settings.
Round 1 is kept as `mod_airfield_round1.py`. Sources: `research/round2/parking.md` (ids **F1..F26**) and
`research/round2/airfield.md` (its numbered changes, quoted as **A1..A15**).

- **220,349 triangles** (round 1: 183,023), at most about 172,000 visible. Whole scene with the other modules: 510,835. The apron bus was
  remodelled after the first 1080p frame: 1,634 triangles each (glass band, doors, wheels, dim interior with figures, beacon); stills `tests/r2_af/bus_1.png`, `bus_2.png`.
- **23 real lights**, 21 lit at most: the 17 poles (20 kW spots) and six lights on the hall fronts. Every other light is a small
  glowing fixture: about 1,700 lamps in 144 meshes (one mesh of glow pools and one of lamp bodies per colour and date).
- Checks, no render: `python3 tests_keep/sweep_airfield.py` (rules below; exit code 0 = pass), `python3 af_work/r2_overlap.py F ...`
  (lists flat faces that share a level and overlap: the cause of black shards), `python3 af_work/r2_plan.py out.png F x0 x1 y0 y1`
  (top-down plan of what is shown at frame F). Stills of this round: `tests/r2_af/` (14 renders, tiles `tile1.png`, `tile2.png`).

## 1. What changed in round 2, and on what evidence

| Thing | Now | Evidence | Status |
|---|---|---|---|
| Jets 2008.39 to 2014.5 | On stands 4, 5, 6 in front of the halls: one or two, three allowed from 2013. NOT nose-in: broadside, nose west, fuselage 14 m north of the stop point | F7, F8: the only jet stands until 30 June 2014, self-manoeuvring | Stands READ (AIP SUP 2013, airport list 2016). Broadside and the 14 m are ESTIMATES |
| 2014.5 to 2017.67 | Stands 4 to 6 thin out to none (last one in the film: 2015.4); 10 and 11 in use | Director's decision; F8 | Decision |
| From 2017.67 | Stands 4, 5, 6 EMPTY; stand 23 never used; nothing on 1, 3, 12 | Owner's rule; F2, F4 | Asserted in the sweep, by year |
| Before 2008 | A small jet (0.85 scale) on the 1965 apron from 1996.7, on stand 2 from 2005.8 (and now and then until 2017.67) | F8 gives stand 2 to a 737-300 in 2016; nothing earlier | GUESS |
| Turboprops | 1966 to 2005 on the 1965 apron; 2005.8 to 2026.9 now and then on stands 8, 9, nose south; none tonight | F11, F22 | ESTIMATE |
| Apron 2 in three steps | Stands 10, 11 + taxiway G: built 2013.79 to 2014.25, in use 2014.5. Stands 13 to 18 + taxilane C: 2016.9 to 2017.67. Stands 19 to 22 + taxiway B: 2023.5 to 2024.16 | F8 (30 June 2014), F9, F10 (pavement on the image of 1 Sep 2017), F15 (29 Feb 2024) | READ; the 2017 opening day was not found, so aircraft arrive on the image date |
| Headings | 14, 16, 18, 19 to 22 nose west; 13, 15, 17, 10, 11 nose east; 2 nose north; 8, 9 nose south | F3 (AIP charts, seen by the researcher) | AIP |
| Tonight (2026.95) | Fixed picture: lit jets on 19, 20, 21, 13, 15; one dark on 16; service sets, a tug on some, one de-icing truck at 20; no turboprop | F22 (timetable count); stand choice is the researcher's | ESTIMATE |
| Apron 1 east of x 100 | Appears 2023.76 to 2024.40 with stand 23 and the east end of lane K (about 9,900 square metres) | F16 (9,000 square metres; where is not published) | ESTIMATE |
| Stand paint | 4, 5, 6: yellow lead-in line from 2008; red safety box, stop bar, five yellow lead-in lights and a lit number board from 2024.43. 23 likewise from 2024.43. Lead-in lights and boards also on 10, 11, 13 to 22 | F19; map (boxes and lines) | Lines MAPPED; what was painted before 2024 is not known |
| Front service road | Mapped road between the stand heads and the terminals, white edge lines, four zebra crossings (x 221, 172, 122, 72) from 2024.43. The invented paved strip of round 1 is gone | F6; OSM ways 1192305006/8 | MAPPED; crossings READ |
| Bus stops | On that road at the arcade's doors: (30.9, 4.6), (75.7, 3.7), (120.5, 2.9), from **2024.45**. Works (2023.46 to 2024.45): by the arrivals hall, x 158, 174, 190. 2009.37 to 2023.46: in front of the 2009 hall at y 36.5. 2008.39 to 2009.37: at the arrivals hall | Director; mod_extension (crane on the road until about 2024.45) | Door stops READ from the arcade module; earlier stops ESTIMATE |
| Buses | One bus 2008.39 to 2013.79 (ESTIMATE: no source before Oct 2013), three after (walking forbidden, F7). Same 600-frame cycle and phase as round 1. Routes on the mapped service roads; never on taxilane C | F7, F13; parking item 8 | Route pieces on the aprons are ESTIMATES |
| Floodlights | The 17 poles of the AIP obstacle table, 18.4 to 21.1 m, each a pole with four lamp heads, a red top light and a real spot | F18 | Position and height AIP (about +-4 m); year of each pole ESTIMATE |
| Hall-front floodlights | Real light only (2 on the departures front 2009.37 to 2023.46, 4 on the arrivals front from 2008.38). The visible fixtures are mod_terminals' | F18 (seven symbols on the chart) | ESTIMATE |
| Runway object | 2,040 m (13 m beyond the mapped east end, on the mapped axis). Beyond it 127 m of pavement with yellow chevrons: a pre-threshold area. **No stopway.** Red end bar on the threshold line | A4 (AIP AD 2.12, 2.13) | AIP |
| Runway lights | Edges 60 m, centre line 15 m, two-way colour coding (white, amber for the last 600 m, red before the displaced threshold; centre line white, red/white, red). Green threshold bars with wing bars. PAPI on the pilot's left at s 540 (north) and s 1,740 (south) | A3, A8 (AIP AD 2.14) | AIP; PAPI distance ESTIMATE |
| Approach lights 25 | 900 m: 30 barrettes at 30 m, crossbars at 150 and 300 m, over the paved end, the river (two stations on frames) and the fields, from 2013.80. Red side rows on the inner 270 m and touchdown-zone lights (15 pairs) from 2025.1 | A1, A5 | Length and type AIP; frames at the river, 2025.1 and the 60 m TDZ spacing ESTIMATE |
| Approach lights 07 | 810 m from the displaced threshold: 7 barrettes in the pavement, 20 beyond, crossbar 300 m out | A2 | AIP |
| Taxiway lights | Green centre lines on all (30 m, 15 m on curves, none on short junction fillets), from 2013.80 at the earliest. Blue edges only on A, D, E, F, G, H, J. Green/amber lead-off on F and G. Red stop bars with amber guard lights on G (2014.5) and on F by H (2013.80); a red sign by G, no lettering | A6 (AIP AD 2.9, 2.15) | AIP; stop-bar distances ESTIMATE |
| Taxiway names | Map "I" is **J** in the AIP. No I, no L. J and the east end of K date from 2023-24 (not in the 2013 list) | A6, parking item 13 | AIP |
| Old runway 2006 to 2013 | 30 m of concrete with asphalt shoulders also on the added blocks; thresholds 08 and 26 stay at the 1965 ends (165 m and 85 m in); arrows on the blocks | A11 | READ (medium) |
| East channel | Dug from **2021.4**: wide part by 2021.9, on toward the ring road 2022 to 2024.9, lined 2022.0 to 2023.9. Stops 34 m short of the ring road each side until the forecast | A12, A13 | Spread between dated reports ESTIMATE |
| Ring road | Earthworks 2006, open **2011.8**. No bridge in 2026. FORECAST 2027.0 to 2027.5: a short two-lane deck (46 m here, about 38 m on the map's "proposed" way) | A13 | READ / FORECAST |
| Navigation aids | Localiser row 249 m west of the pavement, glide-path mast 7.6 m south of the runway 316 m in from threshold 25, two lit wind cones | A10 | Position AIP; form usual, not seen |
| Fire station | Building is mod_terminals'. Here only the paved link to the runway, from 2025.33 | Director | |
| Landing circle | White ring, 70 m across, at (450, -60), 1932.25 to 1944.71, no lettering | buildings_history P1 (seen); diameter 60 to 100 m | Seen; size ESTIMATE |
| Forecast runway | Lights re-coded for 3,400 m; nine approach barrettes only (270 m), stopping before the ring road | A15: no design published | FORECAST, illustrative |

Not done: aircraft taxiing (A14: in Oct 2013 they should taxi the length of D to F); a marshaller figure; the third wind cone (west
edge of A); the second service road "behind the tails" (F6: K itself runs at the tails on the map, so its place is unclear); the
2026 four-stand apron (F17: position unknown); A321-length aircraft (all jets are the 37.5 m generic type).

## 2. The sweep (`tests_keep/sweep_airfield.py`) asserts, by year

1. Stand 23 never occupied. 2. Stands 4, 5, 6: aircraft only for 2008.39 <= year < 2017.67, three at most, only A320-size jets.
3. Nothing on stands 1, 3, 12; no airliner-size jet on the west apron. 4. At 2026.95: lit jets exactly on 19, 20, 21, 13, 15, the dark
one on 16, no turboprop. 5. No bus within 14 m of taxilane C. 6. A bus waits at the west door (120.5, 2.9) in frames 0 to 104; in
frames 4694 to 4900 one waits at the west stop of the day (x 190 until 2024.45 = frame 4773, then the west door); no bus under the
arcade crane. 7. 17 poles. 8. All 1,450 swept frames (every 5th, every rewind frame 280 to 340) give the same scene forwards,
backwards and shuffled. Last run: PASSED.

## 3. Shards

Black shards come from flat faces on exactly the same level that overlap, even with the same material (seen in this round where
two service-road ribbons met). `af_work/r2_overlap.py` found 653 such pairs at frame 240, most of them from round 1 (roads, railway,
river pieces, runway numerals, threshold stripes). Now: every taxiway is one mitred ribbon on a level of its own (12 levels, 1.5 mm
apart, assigned so that touching ways never share one); every apron slab, service road, river piece, channel leg, road and track
has its own level; paint sits in bands between +4.3 and +10.6 mm; glow pools between +12 and +28 mm. Left: two folds of the turn
pad under the runway concrete (hidden) and 0.4 square metres on taxiway E's loop. The arcade's own paving (top +12 mm, y 8.5 to
21.9) is above everything of mine there; my Apron 1 is at -1 mm and the strip under the arcade at -3.5 mm.

Levels, lowest first: terrain -0.12, grass -0.07, banks -0.058, earthworks -0.055 to -0.046, river bed -0.05, base -0.045, water
-0.04, old runway -0.036/-0.032, roads -0.028 and up, service roads -0.0265 and down, taxiways -0.025 to -0.0085, runway 07/25
-0.006/-0.004, aprons -0.0045 to 0, paint, lamps.

## 4. Key places (model frame: x west, y south, metres)

| Place | Coordinates |
|---|---|
| Runway 07/25: west end / threshold 07 / threshold 25 / end of pavement | (1453, -329) / (1217, -374) / (-552, -707) / (-676, -731) |
| River crosses the runway's line | (-713, -738): 164 m past threshold 25, 37 m past the pavement |
| Approach lights 25: crossbars / outer end | (-699, -735) and (-846, -763) / (-1436, -874) |
| Approach lights 07: crossbar / outer end | (1512, -318) / (2013, -223) |
| PAPI 07 / PAPI 25 | (929, -466) to (934, -493) / (-264, -615) to (-269, -588) |
| Stop bars | G (-180, -536); F (1365, -224) |
| Stands 4, 5, 6, 23 stop points (AIP) | (227, -45) (178, -42) (128, -39) (78, -36) |
| Jets on 4, 5, 6 in 2008 to 2015: fuselage centres | (227, -59) (178, -56) (128, -53), nose toward +x |
| Jet noses on Apron 2 | 18 (-186, -109), 16 (-176, -158), 14 (-164, -207), 17 (-330, -137), 15 (-319, -186), 13 (-312, -235), 11 (-291, -348), 10 (-283, -392), 22 (-411, -75), 21 (-403, -123), 20 (-393, -174), 19 (-383, -222) |
| Poles (x, y, height) | Front, 2024.43: (215, -22, 18.4) **(139, -15, 18.4)** (62, -11, 18.4). West apron, 2005.8: (392, -84, 20.5) (332, -88, 20.5) (369, 41, 18.5) (324, 41, 20.1) (267, 36, 18.5). Stands 10-11, 2014.5: (-343, -355, 20.5). Block, 2017.67: (-169, -108, 21.1) (-153, -185, 21.0) (-241, -73, 20.3) (-338, -238, 21.0) (-348, -158, 20.8). 2024.16: (-357, -219, 21.0) (-372, -143, 20.9) (-387, -63, 21.0) |
| Front service road centre line | (247.5, 34.0) (209.6, 15.9) (150.8, 0.7) (-8.9, 3.7) (-33.5, 4.1), then east to (-298.7, -76.1) and (-400.5, -33.3) |
| New channel | (-410, -925) to (-2537, -1320) to (-2676, -1370) to (-3530, -1840); ring road at (-2215, -1260) |
| FORECAST runway end at 3,400 m | (-1888, -960) |

The pole at (139, -15) is AIP obstacle 1830 (464659.8N 0234119.5E, 60.5 ft). The coordinates are given to 0.1 arc-second (about
3 m north, 2 m east) and the conversion agrees with the mapped stand lines to about 3 m: trust it to **about +-4 m**. From the hero
camera `156,-18,2.6,91,15,2.9,20` it stands 17 m away, 17 degrees left of the view axis (see `tests/r2_af/all_hero_0000.png`).

## 5. Still an estimate, and what would settle it

| Estimate | What would settle it |
|---|---|
| Heading and exact place of jets on stands 4 to 6 in 2008 to 2015; whether they used them after 2017 | Dated spotter photographs or satellite images |
| Where jets and turboprops stood from 1965 to 2008 | Photographs of the 1970s to 2000s apron |
| Buses before October 2013; where buses loaded in 2008-09 and during the 2023-24 works | Airport statements, trip reports of those years |
| Year each pole went up; hall-front floodlights | Dated photographs; AIP charts of 2008, 2014, 2018 |
| Which part of Apron 1 is the 9,000 square metres of 2024 | The extension's site plan |
| When the green taxiway centre lines, red side rows and touchdown-zone lights were fitted | AIP amendments 2014 to 2025 |
| How the approach lights cross the river | A photograph from the east bank |
| East channel year by year; state in December 2026 | Dated imagery 2018 to 2026 |
| Everything listed as an estimate in round 1 and not touched here: bed of the west reach before 2012, old Becaș, line of the old runway, grass field, order of every construction, neighbours' ages, extension schedule | See the docstring and comments of the module; round 1 is `mod_airfield_round1.py` |

## 6. Suggested camera views (`x,y,z,tx,ty,tz,lens`; pass a view that starts with a minus as `--view="..."`)

| View | Frame | Shows | Still |
|---|---|---|---|
| `-110,-10,60,-320,-170,0,22` | 0 to 288 | Parking tonight: six aircraft on Apron 2 under the poles, lead-in lights, service road | apron2_tonight_b.png |
| `-470,-20,45,-360,-190,0,24` | 0 to 288 | Parking tonight from the south-east: 19 to 22 nose to nose with 13, 15, 17 across the pole rows | not rendered |
| `175,-200,40,175,-30,0,24` | 2736 to 2904 (2010 to 2012: jets on 4 and 6) | Jets broadside in front of the 2008 and 2009 halls, bus at the hall | all_front_2011.png (all modules) |
| `-420,-640,80,-1000,-1040,0,26` | 240, 5200 | The hook: chevrons, approach lights stepping over the river into the fields, the new channel | hook_0240.png, hook_5200.png |
| `-1560,-905,45,-560,-705,0,35` | any after 3337 | Approach lights 25 from beyond the river, the lit airport behind | approach25.png |
| `2080,-212,40,1450,-329,0,35` | any after 3337 | Approach lights 07 from the west, red pre-threshold lights, green threshold | approach07.png |
| `150,200,380,-120,-330,0,22` | 2906, 3624, 3806 | Overview by era: old runway lit (2012), runway and stands 10-11 (2016), the six-stand block (2020) | over_2012/2016/2020.png |
| `-250,-560,180,-1100,-860,0,24` | 5700 | FORECAST runway over the filled loop | forecast_5700.png |
| `-900,-760,120,-1700,-1130,0,28` | 3968 to 4200 | River works: the trench of 2021 running east beside the old loop | not rendered |
| `-2050,-1150,90,-2260,-1280,0,30` | 5030 to 5200 | FORECAST: the ring road cut and bridged, then water | not rendered (plan: af_work/r2/plan_c.png) |
| `156,-18,2.6,91,15,2.9,20` | 0 | Director's hero view: bus at the west door, pole 1830 in frame | all_hero_0000.png (all modules) |

## 7. For integration

- Dates other modules or captions may lean on: jets at the halls 2008.39 (frame 2524); stands 10-11 in use 2014.5 (3449); block
  13-18 2017.67 (3670); east channel dug from 2021.4 (3968); taxiway H and J 2023.82; stands 19-22 2024.16 (4615); front poles and
  stand 23 2024.43 (4762); buses at the arcade doors 2024.45 (4773); side rows and TDZ lights 2025.1; fire link 2025.33; forecast
  bridge 2027.0 (5030); extension complete 2030.5 (5683), about five months before the strategy's December 2030.
- Glow pools are film licence: real approach and touchdown lights shine toward the landing pilot and leave no pool. Runway, threshold
  and PAPI lamps here are truly two-way (a shader on the view direction), so their colour changes with the side the camera is on.
- Two stations of the approach lights stand in the old river loop: the forecast takes the line down as the extension's earthworks
  arrive (2028.35 to 2028.85).
- The module lays ground under the terminals: Apron 1 to y 9, a paved strip x 17..145 to y 46.5 (-3.5 mm), landside paving below.
- Not modelled: fences, perimeter road (it crosses the runway's line at both ends), car parks, trains, taxiing aircraft.

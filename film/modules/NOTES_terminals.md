# mod_terminals: notes for the director (round 2, 22 December 2026)

**Requests to other builders (I could not edit their files):**
1. `mod_airfield.THEIRS`: add `w1336779798 w1495460400 w1495460401` (the 2025 bus terminal and its two roofs). They are
   now built here from 2024; the airfield scatter still draws them at a pseudo-random year between 1950 and 2015.
   Mine are drawn 0.25 m outside the mapped lines, so the two copies never share a plane, but there are two of them.
2. `mod_airfield.ROOF_FLOODS`: its three fixtures on the 2009 hall are at y = 38.6. The 2009 facade is now at y = 46.1
   with only the tip of the pointed bay at y = 40.1, so they hang 4 to 7.5 m in front of the wall. Move them to about
   (125, 45.0), (80, 41.3), (35, 45.0), or drop that table and set `FLOOD_LAMPS = True` here. This module draws its own
   fixtures (2 on the departures front, 4 on arrivals, 1 on the link: finding E1); `BUILDING_FLOODS = False` removes
   them. Keep one set, not both.
3. `mod_airfield.Y_FIRE` (paved link to the fire station) is 2025.5; the station is complete at 2025.33 here (D2).
4. The 1932 landing circle with the airport's name (P1) is on the grass, so it belongs to the airfield module:
   opposite the gap in the hangar row, about x 450, y -60, diameter 60 to 100 m (ESTIMATE).
5. Nothing was needed from `lib.py`.

Module: `modules/mod_terminals.py`, contract unchanged (`build(ctx)`, `apply(ctx, f)`, state from `ctx.year(f)` only;
people, crane jibs, smoke and fire flicker also read the frame). Round 1 copy: `mod_terminals_round1.py`.
124,658 triangles built (round 1: 105,663); at most about 37,000 visible on one frame. 10 real lights.

Checks: `python3 tests/tm_check.py` (about 60 s, no render): triangle count; the clock swept forwards and backwards
with the same visible state; 13 pairs of phases that must never show together; the 2009 north front hidden from
`Y_BOX`; no vertex of this module between `Y_EDGE` and `EXT_BACK` for x -4..148 from 2023.46; nothing lit before 1938.
`python3 tests/tm_preview.py out.jpg "YEAR|view|label" ...` draws a flat-shaded sketch with a depth buffer in OpenCV
(no Blender render, about 1 s a view); I used it to check every form before spending stills.

Evidence words: **SEEN** = a researcher looked at a photograph (finding id from `research/round2/buildings_history.md`
P1 to P12 or `buildings_now.md` B, C, D, E); **READ** = text or map only; **ESTIMATE** = no source.

## 1. Every building

| Structure | Box (x west, y south) | Top | On screen | Form | Position | Dates |
|---|---|---|---|---|---|---|
| Hangar row: double hangar (twin curved gables, pale roof), dark gabled hangar, small dark shed set back, two pale curved-roof hangars, two dark gabled hangars; half-round hardstanding at each door, pale track | x 320..600, y 45..79 (track y 31..35.5) | 9.1 to 9.5 m | 1918.2 to 1927.9, one by one; lost 1944.70 | SEEN P1 (count, order, roof forms); sizes by eye | ESTIMATE | build years ESTIMATE (three by 1920, all seven by 1928); "as photographed in 1932" |
| Lean-to with factory windows on the double hangar | x 316.6..319.9, y 50..76 | 3.9 m | 1919.0 | SEEN P2 | ESTIMATE | ESTIMATE |
| Two low sheds in the gap; two white two-storey buildings at the west end (one barrel-roofed) | x 437..468, y 58..66; x 606..632, y 50..70 | 3.9; 8.9 m | 1921 to 1930.8 | SEEN P1 | ESTIMATE | ESTIMATE |
| Three barrack sheds, white three-storey hip-roofed block | x 400..555, y 98..106; x 350..372, y 96..110 | 5.0; 14 m | 1920.4 to 1931.6 | SEEN P1 | ESTIMATE | ESTIMATE |
| First station 1932: white house, hipped tile roof, two chimneys, porch on two columns | x 303..315, y 63..71, porch to y 60.9 | 5.5 m | 1932.05 to 1932.45; lit from 1938.0 | SEEN P2 | ESTIMATE (also which side the porch is on) | 1 Apr 1932 READ; first light ESTIMATE |
| Airport building 1939: two-storey white flat-roofed block, semicircular glazed bay to the field, roof terrace, drum lantern, flagpole, long wing WEST of the bay, lower east wing | x 254..302, y 62..74, bay to y 57 | wings 7.2 and 8.0, bay 8.6, lantern 11.8, pole 16 m | ground 1937.30, bare shell with timber scaffold and site stair to 1938.75, render 1939.05, glazing 1939.2, lit 1939.455; lost 1944.70 | SEEN P3, P4 (sizes medium) | ESTIMATE (anywhere from here to 450 m east fits the evidence) | 1937 to 1939 READ; days low confidence |
| Ruins and cleared footings of all the above | same boxes | to 6 m | 1944.70 to 1946.6, footings to 1948.0 | ESTIMATE (no photograph of the damage exists in the sources) | as above | "destroyed by bombing, Sep 1944, the 1939 building completely" READ; what else was lost, and by whom, unsettled. Kept modest: embers and smoke at the 1939 building and at one hangar only |
| Timber station: one dark boarded building with a gabled centre and two wings, white window frames, brick chimneys; look-out cab on a trestle; radio mast and wind mast | x 320..352, y 55..65; cab x 312.6..316.4, y 56.6..60.4; masts (357.5, 61) and (310, 50) | ridge 5.0, cab 8.9, mast 18 m | 1947.7 to 1948.2; gone 1970.0 | SEEN P6 | ESTIMATE (unknown) | caption "1944-1960" and "1948 to 1959" READ; kept to 1970.0: ESTIMATE |
| Control tower: rectangular stone-clad shaft, small rectangular cab under an overhanging slab, balcony on the hall side | x 289.6..296.7, y 94.3..100.6 | shaft 13.0, cab roof 16.5 m | shaft 1964.5 to 1968.0, cab 1968.0 to 1968.3, lit 1969.70 | SEEN P8 | medium: landside-west corner (reasoned from P8, P10, P11) | 1964 to 1968 READ (annual report 2019) |
| Terminal of 1969 ("Aerogară veche"): landside front of three full-height glazed bays between two slender piers with white head bands, pale coursed stone either side, recessed strip of stacked windows | mapped w175699275, east of x 296.5 and south of y 62: x 257..296.5, y 62..101.4; front 34.7 m long | 8.6 m | ground 1965.8, frame 1966.1 to 1967.3, walls 1968.5, glazing 1968.9, open 1969.70 | front SEEN P8, C1; the other three sides ESTIMATE | mapped | opening 13 Sep 1969 or 21 May 1970: unresolved, READ; stages ESTIMATE |
| Larger cab: chamfered corners, outward-leaning glass, railed walkway, red and white mast | on the shaft | roof 16.75, mast 23.75 m | from 1985.0 | SEEN P9, P10, P11, C2, C3 | as tower | year ESTIMATE (between the 1970s and the 1990s) |
| 2000-01: two-storey west block; one-storey airside lounge with canopy; bronze-gold glazed landside front (two wings meeting at a shallow angle, gold grid 7 panes high, cream piers and cornice) | west block x 296.5..314.6, y 64.4..104.5; lounge x 257..292, y 56..62; gold front: triangle (261.8, 101.4) (276.2, 109.8) (287.2, 100.7) | 7.9; 4.45; 8.95 m | 2000.3 to 2001.0 | SEEN P10, P11, C3 | mapped; which mapped part is which: ESTIMATE | 2000 to 2001 READ; whether the gold glass is of 2001 is not established |
| Lawn with five flagpoles (airside); stone slab sign (blank), tall spruce, three flagpoles (landside) | x 263..291, y 41..52; sign x 270..278, y 119.6..120.1; spruce (265.5, 123) | 9; 2; 13 m | from 2001.0 | SEEN P10 (2005), P11, C3 | by eye | ESTIMATE |
| Arrivals hall 2008: pale cream flat roof, three small pyramid skylights; landside canopy rising outward on yellow posts, blank blue band | mapped w175699274: x 165..240, y 40..105 | eaves 11.0, roof 11.5 m | 2007.48 to 2008.39 | roof SEEN B2 (satellite); canopy B3 (thumbnail, low); facades ESTIMATE | mapped | 22 May 2008 READ |
| Departures hall 2009: dark flat roof, 8 pyramid skylights in a row, raised parapet lines, pointed central bay on the north front, landside lean-to canopy 72 x 12 m | mapped w175699273 south of y 46.1; bay feet x 54 and 94, tip (74, 40.1); x 5..142, y 40.1..100.2 | same | 2007.9 to 2009.37 | roof, pointed bay and canopy SEEN B1 (satellite); depth and width of the bay ESTIMATE; facades ESTIMATE | mapped | 15 May 2009 READ; start ESTIMATE |
| Landside link; glazed ribbed airside corridor | w325884941; w1192305005 | 9.8; 5.1 m | 2009.45 to 2009.85 | corridor SEEN B2; heights ESTIMATE | mapped | Nov 2009 READ |
| Floodlights on the fronts: 2 departures (west part), 4 arrivals, 1 link | roof edges | 12.2 m | from each opening; the departures pair leaves at 2023.46 | READ E1 (2026 chart) | chart, by eye | that they date from the openings: ESTIMATE |
| Power and heating plant: anthracite ribbed cladding, four slim silver flues, solar rows | mapped w277372322: x -19.4..-1.4, y 33..95 | 7.8, flues 11.6 m | 2008.0 to 2008.8 (round 1: 1968); solar 2024.45 | SEEN D5; solar READ A11 | mapped | ESTIMATE |
| Annex north of arrivals: white ribbed shed | mapped w1513977235: x 180..202, y 25.6..40 | 5.9 m | 2021.0 to 2021.5 (round 1: 2025.5) | SEEN B2 | mapped | "before June 2023" SEEN; year ESTIMATE |
| Fire station | mapped w1420692229: x -32..34, y -795..-769 | 8.3 m | 2024.6 to 2025.33 | ESTIMATE | mapped | complete 30 Apr 2025 READ D2 |
| Car park and bus terminal: two-level building, two roofs on posts, asphalt with about 300 drawn cars (of some 870 spaces), young trees, lamps | building x 732..768, y 77..113; roofs x 709..790, y 60..80 and x 735..769, y 110..135; surface x 622..864, y 4..144 | 12.3; 6.5; 12 m | earth 2023.7, asphalt 2024.6, open 2025.0 | READ D3; that the three mapped ways are the terminal: inference D4; layout ESTIMATE | mapped (building, roofs); surface ESTIMATE | Sep 2023 to Jan 2025 READ, opening day not confirmed |
| Service sheds, garages, depot group, fuel tank, east hangar, west cargo shed, water tanks | as round 1 (mapped) | 2.8 to 12.4 m | 1970 to 2008 as round 1; the three sheds at x 324..349, y 53..75 now 1971.0 to 1971.9 | ESTIMATE | mapped | ESTIMATE |

Removed: the two invented hangars and their years; the three-storey 1939 centre and glazed lookout; the three-shed
station; the octagonal cab on the north-west projection; the old terminal's "entrance canopy"; the 19 m flue; the lit
roof sign blocks on both halls (no sign of any kind now; the arrivals canopy has one dim blank blue band).
Left out on purpose: the "large workshop hangar" of the 1944 summary (text only, size and form unknown); all lettering
(the porch sign, the gable sign, the city name on the tower shaft, the lettered airside canopy, the stone sign's text).

## 2. Meeting the extension

- `YN = EXT_BACK + 0.4 = 40.1` is the tip of the pointed bay; the facade line is `YF = YN + 6.0 = 46.1` (ESTIMATE: the
  satellite image shows the bay, not its depth). North cladding, mullions and glass are separate objects, shown until
  `mod_extension.Y_BOX` (2023.70, read by import).
- From `Y_BOX` an infill (walls and a roof at 11.44 m) closes the strip between the old facade line and y = 40.1, so no
  slot opens between the extension's back wall and the hall roof. Its north face stays 0.2 m behind the extension's.
- Before 2023.46 the ground between y 39.7 and 46.1 either side of the bay is the airfield's landside paving, not its
  Apron 1 strip (that stops at `EXT_BACK`). Buses of the airfield module stand nose-in at y 33.7: clear of the tip.

## 3. Still an estimate, and what would settle it

| Estimate | What would settle it |
|---|---|
| Every position before 1969 | A 1941 Hungarian map sheet or a 1944 reconnaissance photograph (none found) |
| Build years of the hangars, fate of each after September 1944 | Dated photographs of 1917 to 1931 and of 1944 to 1948 (none found) |
| What the station was from 1960 to 1969 | The "first phase, 1960" picture turned out to be the 1937-39 site |
| Year of the larger cab; year of the gold glass | The four 2014 pictures and the "Decolarea" still, not viewed |
| North, east and west faces of the 1969 block before 2001 | A 1970s airside photograph |
| Depth and width of the 2009 pointed bay; all hall facades at eye level, colours, heights | Any apron-side or landside photograph of 2009 to 2022 at full size |
| Dates of the plant, annex and every service building | Dated air photographs |

## 4. Camera views (`x,y,z,tx,ty,tz,lens`); stills are in `tests/t2/`

| View | Chapter | Shows | Checked by |
|---|---|---|---|
| `285,5,1.8,400,60,4,28` | c02 | Along the hangar row from its east end, at eye level | still r01 (1932.6) |
| `300,-120,90,440,70,0,30` | c02 | The whole row, barracks and three-storey block from the air: the 1932 photograph's angle | still r02 |
| `296,40,1.7,312,66,2.5,35` | c03 | The first station with the double hangar and lean-to behind | sketch |
| `300,25,6,278,66,4,32` | c03 | The 1937-39 building site: bare shell, timber scaffold, site stair, spoil | sketch |
| `285,20,1.7,276,66,5,30` | c03 | The 1939 building from the field: bay, lantern, long wing to the right | still r03 |
| `240,0,40,285,68,3,35` | c03 | 1939 building, first station, double hangar, block behind | still r04 |
| `240,5,14,300,66,3,28` | c04 | The loss: ruins, embers, two smoke columns | still r05 (1944.77) |
| `300,25,1.8,334,60,4,30` | c05 | Timber station, look-out cab, masts | still r06 (1955) |
| `290,0,35,336,60,2,40` | c05 | The same from above | sketch |
| `262,150,1.8,280,100,7,30` | c05 | Tower standing, terminal in scaffold (1968.2) | sketch |
| `258,150,1.8,280,100,7,30` | c05, c06 | The 1970s photograph's angle: tower, stone, three glazed bays | still r07 (1975) |
| `225,-5,34,282,84,4,32` | c05 | Old terminal and tower from over the apron | still r14 (1970.5, all modules) |
| `262,140,1.8,290,100,12,45` | c06 | The larger cab of the 1990s | sketch |
| `262,150,1.8,284,104,7,28` | c06 | Landside about 2005: bronze-gold front, spruce, sign, flags, west block | still r08 |
| `285,10,1.8,280,58,5,30` | c06 | Airside 2005: lounge, canopy, lawn with flagpoles, tower to the right | sketch |
| `230,5,40,285,82,3,35` | c06 | The enlarged old terminal from the air | still r09 |
| `150,210,60,120,75,5,30` | c06 | Arrivals open, departures as a steel frame (2008.3) | sketch |
| `40,-25,2.5,92,46,6,24` | c07, c08 | The 2009 north front with its pointed bay, from the apron | still r10 (2012) |
| `60,-90,80,125,60,0,26` | c07, c08 | Both halls from above: 8 skylights, cream arrivals roof, link | still r11 (2012) |
| `52,140,3,110,92,6,22` / `250,150,3,205,104,6,26` | c06 to c10 | Departures / arrivals landside canopies | sketch |
| `150,-135,58,150,62,0,22` | c01, c10 | The whole row tonight from above the apron | still r12 (all modules) |
| `330,175,12,255,95,6,20` | c01 | Old terminal and tower tonight from the landside west | still r13 (all modules) |
| `--view="-70,20,25,-10,60,5,35"` | c09, c10 | Power plant: flues and solar rows | sketch |
| `740,250,90,745,80,0,30` | c10 | Car park and bus terminal | sketch |

Stills: 14 rendered (480 x 270, 3 samples, niced, one at a time), 11 with this module alone and 3 with all modules
(r12 to r14). The brief asked for eye level and aerial in eight eras (16); 1944 and 1955 have one view each.
Contact sheets `sheet1.png` to `sheet4.png`, sketches `pv_a.jpg` to `pv_d.jpg`. Two lit-window fractions (airside
corridor, annex) were lowered after the stills that show them and are checked by the sweep only.

Screen times with the present clock: first hangar 0:15.5, row complete 0:27.1, first station 0:32.1, 1939 building
0:38.3 to 0:44.6, loss 0:54.6, ruins cleared 1:05.2, timber station 1:07.0, tower 1:13.9 to 1:22.5, terminal open
1:26.6, larger cab 1:30.5, 2001 additions 1:33.9, arrivals 1:45.2, departures 1:50.9, annex 2:43.4, north front
hidden 3:01.8, car park open 3:21.9, fire station 3:23.1.

## 5. Text that is now wrong

- Cue 6: "The hangars shown are illustrative." Seven hangars in a row follow a 1932 photograph; sites and build years
  are estimates. For example: `Hangars from a 1932 photo; sites estimated`.
- Cue 9: "Its form and position are illustrative." The form is from two photographs; only the position is an
  estimate. For example: `Form from photographs; position estimated.`
- Cue 13: "The small station shown here is illustrative." It is one timber building from a photograph; only its site
  is unknown. For example: `1948. Flights resume at a timber station.` / `Its site is an estimate.`
- Cue 15: "Its form is an estimate." The front and tower follow a 1970s photograph, and the tower is older than the
  hall (1964 to 1968). For example: `By 1970 a new terminal is open,` / `beside a control tower built 1964 to 1968.`
- Cue 12 stays right (the ruins are imagined). Cue 11 says bombing destroys "the airport": sources agree only on the
  1939 building; the film shows the hangars lost too, which is an estimate.
- `release/Field-Guide.md` rows 0:14 to 1:29 ("a timber hangar", "an arched hangar", "station hut", "no photograph
  could be opened", "both hangars burn", "three sheds serve as the station", "the tower's shape") and its list of what
  is illustrative; `release/YouTube.txt` line 38 and `README.md` ("no building older than the 2024 arcade was checked
  against photographs"); `release/Caption-check.txt` event rows for 1918 and 1929.
- Still true and worth saying once: every position before 1969 is an estimate, and the eye-level facades of the 2008
  and 2009 halls were not checked against a photograph (their roofs were).

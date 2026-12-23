# NOTES: mod_extension.py and the arcade part of lib.py (round 2, 22 December 2026)

Requests to lib.py from this module: none (same owner). What changed in `lib.py` is listed at the end for the
other builders. Finding ids (A1 to A14, "change n") are those of `research/round2/buildings_now.md`.

## What the module is

The 2023-24 north extension of the departures terminal: a two-storey glazed volume behind a 13 m deep canopy
carried by 23 yellow columns with trussed, mesh-filled fins. `build(ctx)` once, `apply(ctx, f)` from `ctx.year(f)`
alone, no keyframes, no state. 167,000 triangles (round 1: 190,000), 46 lights (two per column).

Everything is derived from the arcade constants at the top of `lib.py`. No height or offset of the old
15 m / 7.2 m / y = -4.2 arcade is left in the module; change a constant in lib and the module follows.

| y (south) | what | source |
|---|---|---|
| `Y_EDGE` 8.7 | canopy fascia, on the mapped roof edge | READ (A13) |
| `Y_LAMP` 10.13 | soffit fixtures, one third of the way from fascia to column | SEEN (A8) |
| `Y_COL` 13.0 | column line (4.3 m behind the fascia; photo ratio 1 : 2.2 gives 4.1) | SEEN ratio (A2), metres ESTIMATE |
| `Y_COL+RECESS` 15.3 | fin tips: fins fold back toward the glass | fold SEEN (A1), 2.3 m ESTIMATE |
| `Y_WALL` 21.7 | curtain wall | director's decision from A11, A13 |
| `EXT_BACK` 39.7 (+0.2) | back wall, against the 2009 hall | director's decision |

x: roof from `X_TIP` 0.5 to `X_ROOF_W` 144.7 on the fascia line (READ), columns from `COL0` 4.0 to 142.9,
glass wall from `X0` 5.86 to `X1` 142.88.

## Seen in photographs (modelled as described)

- **Fins (A1, A2, change 2).** One round tube per support with a flat fin each side. `u_out(z)`: narrow at the
  soffit, a hollow flare down to the widest point at `H_NODE` = 0.34 H where neighbours touch, then a domed
  return to the foot, so each opening is a pointed arch on the ground storey with a V gap above. The exact
  curves are mine (flare exponent 2.0; arch exponent 2.4, which makes the two arcs meet at about 120 degrees).
- **Infill (A5).** Yellow expanded metal on trusses of rectangular hollow sections: an edge chord, 8 horizontals
  (`LEVELS`), single diagonals; a bolted ring on the column at every truss level; a small camera at 0.87 H on
  every fourth column. The mesh material is unchanged in behaviour: real diamond openings near the camera,
  fading between 22 and 50 m to its mean coverage (alpha 0.40), so it cannot shimmer.
- **One narrow bay without fins (A2)**, between the 3rd and 4th columns from the east; at ground level an open,
  unglazed dark recess with ceiling downlights and a yellow rail (A9). Recess depth 5 m is an ESTIMATE.
- **Wall (A6).** Ground glazing 0 to `Z_G`; pale band to `Z_SILL`; glazing two panes high to `Z_HEAD` with fine
  louvre lines in the top row; pale band to the soffit. Mullions every 0.19 bay, not on the column grid. One
  double sliding door per arch (21 doors), a stair visible behind each. Door 2.3 x 2.6 m from the 0.88
  proportion (A3); metres ESTIMATE.
- **Soffit and fascia (A7, change 14).** Flat soffit in rectangular panels, long side parallel to the front, the
  same yellow as the steel. Plain pale grey fascia 0.07 H deep with a thin coping. Solid parts are matt pale
  warm grey (fibre cement, A10), no longer metallic champagne.
- **Lights (A8, change 4).** One small white fixture per column, at the column's x, 1.43 m behind the fascia.
  Each is paired with a real spot light (1,600 W, 96 degree cone, neutral white). No strips. Round 1's warm
  mid-bay lights are gone.
- **East end (A9, change 5).** The roof runs 0.55 bay past the first column to a point at (0.5, 8.7); the east
  roof edge runs diagonally back to (8.1, 35.7), then follows the mapped line to the back. A pale grey panelled
  wall leans out to meet that edge: its foot runs from (5.86, 21.7) to (8.2, 35.7), its top is the roof edge.
- **Yellow (change 14).** `lib.YEL` is the sampled sRGB (235, 190, 15) in linear values. In the dusk test stills
  the soffit reads about (180, 135, 19) and the columns (211, 178, 100); the dusk photographs read (196, 146, 1)
  and (224, 183, 33). Columns are the brightest surface, as in the photographs.
- **No lettering, gate numbers or signs** anywhere (E2, change 15, and the director's rule).

## Read (map and text)

- Roof outline: OSM way w175699273 (A13), both diagonal ends. `lib.roof_xe(y)` and `lib.roof_xw(y)` give the east
  and west roof edge.
- Works start 20 June 2023 (`Y_START` 2023.46), opening early June 2024 (`Y_OPEN` 2024.43). Sources disagree on
  5 June against 31 May 2024; both round to 2024.42-2024.43.
- About 200 solar panels on the extension roof from `Y_OPEN` (A11 says about 270 on the terminal and power plant
  roofs together). Their layout is an ESTIMATE.

## Still an estimate (say so on screen or in the guide if it is ever claimed)

- Absolute scale: soffit 13 m (11.5 to 15), bay 6.4 m (5.7 to 7.2), 23 columns (21 to 24) (A3, A4). No
  photograph shows the whole front, so a second narrow bay further west cannot be ruled out.
- The end columns have no fin on their outer side. Not established either way: A1 says a fin on each side of
  each support, but an outer fin would stick out from under the mapped diagonal roof edge.
- East wall: A9 can also be read as an upright glazed east wall with a leaning panel only above it. I built the
  simple reading (one panelled wall, leaning 1.7 m at the glass line and upright from (8.1, 35.7) south, no
  glazing on it). `lib.LEAN` sets it.
- West end: not seen. An upright pale panelled wall under the mapped roof edge, nothing else.
- Roof top: not seen. Flat dark roof, 0.11 m coping, solar panels, no plant.
- Interior: floors, grid ceiling, white light panels, white columns, seats, stairs and 62 figures (46 upstairs,
  16 at the doors) are a stand-in. Only "stairs behind the doors" and a neutral white light are seen. Round 1's
  yellow interior walls and columns were not supported by anything and are gone.
- A hidden area light per column (`E_FILL`, 260 W, invisible to camera and reflections, 3 m in front of the
  fascia at ground level) stands in for light bounced off the apron, so the soffit glows as in the dusk
  photographs. It is not an uplight fitting. Set `E_FILL = 0` to remove it.
- Order of assembly, the crane, the scaffold and the crew: imagined.

## Clock (constants at the top of the module; other modules import them)

`Y_START, Y_BOX, Y_WAVE0, Y_WAVE1, Y_OPEN = 2023.46, 2023.70, 2023.68, 2024.40, 2024.43`: unchanged from round 1.

- `Y_START` to `Y_BOX`: the glazed volume rises (scale in z); hidden before `Y_START`. Interior lights from `Y_BOX`.
- `Y_WAVE0` to `Y_WAVE1`: the wave runs east to west, 0.27 wave-seconds per column: column, fins, mesh, canopy
  segment sliding out from the wall line, then its fixture and its two lights.
- Work front: mobile crane standing on the mapped service road (y 0.4 to 3.0), scaffold tower between fascia and
  columns two bays behind it, three crews that alternate every 3 frames. The crane leads the wave and drives off
  west when it ends.
- `Y_OPEN`: people inside, solar panels.

## Checks made

- `python3 tests/ext_check.py`: triangle count, the clock swept forwards then backwards on every third frame with
  identical states (order-independent), visibility at key frames. Passes.
- Eleven stills, 480 x 270, 3 samples, in `tests/ext2/`: west end at frame 24 (`a_`), front-on at the east part
  (`b_`), east end (`c_`), aerial (`d_`), west end at frames 4300, 4450, 4600 (`e_`), one bay close up (`g_`),
  under the canopy (`h_`), with mod_terminals from above the west end (`i_`), and the full scene with all three
  modules from the west end at frame 24 (`f_`, 508,909 triangles, 14 s). No black shards seen. Stills a to d were
  taken before the last light and arch-curve adjustments (downlights 2,600 W to 1,600 W, arch exponent 1.9 to 2.4).
- Seen in the full-scene still, not mine to fix: mod_airfield puts an 18.5 m lighting pole at about (139, -15)
  from 2024.43. It stands in the middle of the west-end hero view, 17 m from the camera.

## Suggested camera views (new position; "x,y,z,tx,ty,tz,lens")

| view | string | use |
|---|---|---|
| West end, eye level (the old hero shot moved 13 m south) | `156,-18,2.6,91,15,2.9,20` | opening, c09 end |
| Front-on, east part: point, first columns, narrow bay | `24,-24,4.5,24,14,6.2,20` | proportions |
| East end from the north-east: pointed roof, leaning wall | `-21,-7,7,9,24,6.3,22` | the roof point |
| Aerial from the apron side | `60,-62,58,74,26,0,21` | whole front, roof |
| One bay close up: door, stair, truss, recess at left | `30.9,1.5,3.0,30.9,21.7,5.6,26` | detail, buses in foreground |
| Under the canopy looking east from the west end | `149,10.4,1.7,40,14.5,6,18` | fixtures, doors |

`camera.py` still has the round 1 keys near the arcade (for example (156, -31, 2.6) to (91, 2, 2.9) at frames 0
and 4700, and (187, -78, 9), (177, -62, 7) in c09). They now stand 13 m further from the arcade than intended and
aim at the apron in front of it; add 12.9 to their y and target y to restore the framing.

## For the other builders and the director

- Dates other modules use are unchanged: `Y_START` 2023.46, `Y_BOX` 2023.70, `Y_OPEN` 2024.43.
- The module adds its own paving slab under the canopy (x -0.5 to 145.7, y 8.5 to 21.9, top at z = 0.012, apron
  material, shown from `Y_START`). Paint or objects of other modules inside that rectangle must sit above 0.012.
- The downlights light the ground to about y = -3, so buses on the mapped service road stand in their light.
- The crane occupies y -1.9 to 5.3 (outriggers) while the wave runs (2023.68 to about 2024.45): buses should not
  stand on the service road next to it.
- Subtitles: cue "about 18 m towards the runway" keeps the source's round figure; in the model the new volume is
  18 m deep behind the glass plus a 13 m canopy. Nothing in the cues mentions a height or a column count.
- `lib.py` changes: arcade constants block (added `Y_COL`, `X_TIP`, `X_ROOF_W`, `ROOF_E`, `ROOF_W`, `HALL_E`,
  `roof_xe`, `roof_xw`, `LEAN`; `X0`, `X1`, `CX0`, `CX1` now mean the ends of the glass wall and of the canopy);
  materials `steel`, `soffit`, `mesh` (new yellow), `clad`, `fascia` (matt pale grey), `lamp`, `spot` (neutral
  white); new materials `downl`, `recess`, `pv`. `MP`, `Y_FRAME`, `OSM`, `STANDS`, `Batch`, `person`, `jet`,
  `EXT_BACK` and every material used by the other modules are untouched.

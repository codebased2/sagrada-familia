"""No-render sweep of mod_airfield over the whole clock: forwards, backwards and through the cold-open rewind.

  python3 tests_keep/sweep_airfield.py          exit code 0 = every check passed

Checks, by YEAR (ctx.year(f)), not by frame number:
  1. apply() runs on every 5th frame, every frame of the rewind (280..340) and the last frame.
  2. Parking rule (ROUND2.md, director's decision and the owner's rule):
       - stand 23 is never occupied;
       - stands 4, 5, 6 hold aircraft only from 2008.39 and only before 2017.67, three at most, and only A320-size jets;
       - from 2017.67 on (tonight and every forecast year included) the ground in front of the terminals is EMPTY;
       - no aircraft ever on stand 1, 3 or 12; no airliner-size jet on the west apron.
  3. Tonight (2026.95): lit jets exactly on 19, 20, 21, 13, 15, one dark jet on 16, no turboprop.
  4. Buses: never on taxilane C; one waits at the west door (x 120.5) in frames 0..104, and through frames 4694..4900 one waits at the
     west stop of the day: by the arrivals hall (x 190) while the arcade's crane stands on the front road, at the west door from 2024.45.
  5. Light count and the 17 poles; what is never shown.
  6. The clock is a pure function of the frame: the same frames applied backwards, and again in a shuffled order, give the same scene.
"""
import sys, os, math, random as R
_R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path[:0] = [_R, os.path.join(_R, 'modules')]
import lib
from lib import *
import mod_airfield as m
ctx = lib.Ctx(); m.build(ctx); FAIL = []
def bad(*a): FAIL.append(a); print('FAIL', *a)
tri = lambda o: sum(len(p.vertices)-2 for p in o.data.polygons)
meshes = [o for o in S.objects if o.type == 'MESH']; seen = set(); mx = (0, 0)
frames = sorted(set(list(range(0, ctx.N, 5))+list(range(280, 340))+list(range(0, 105))+list(range(4694, 4901))+[ctx.N-1]))
POOLS = ('jets', 'jet_dark', 'jet_s', 'tprop', 'twin', 'bip', 'gol', 'wide')
def on(e): return any(not c.hide_render for c in e.children)
def at(e, ref, tol=3.): return math.dist((e.location.x, e.location.y), m.STAND[ref][1]) < tol
Z456 = lambda x, y: 100 < x < 262 and -130 < y < -15          # stand boxes 4, 5, 6 between lane K and the front road
Z23 = lambda x, y: 30 <= x <= 100 and -130 < y < -15          # stand box 23
NEAR = {k: p for k, p in (('1', (402., -40.)), ('3', (314., -43.)), ('12', (-627., -299.)))}
CLANE = [(-231.0, -262.7), (-234.9, -240.9), (-238.8, -220.8), (-248.5, -171.9), (-257.3, -122.6)]
def dseg(p, a, b):
    vx, vy = b[0]-a[0], b[1]-a[1]; t = max(0., min(1., ((p[0]-a[0])*vx+(p[1]-a[1])*vy)/(vx*vx+vy*vy))); return math.dist(p, (a[0]+vx*t, a[1]+vy*t))
front_max = 0; front_years = [9999., 0.]; west_door = {'open': 0, 'arcade': 0}; nwin = {'open': 0, 'arcade': 0}; tonight_ok = 0
def check(f, y):
    global front_max, tonight_ok
    nfront = 0
    for k in POOLS:
        for e in m.ST[k]:
            if not on(e): continue
            x, yy = e.location.x, e.location.y
            if Z23(x, yy): bad('aircraft on stand 23', k, f, round(y, 2), (round(x), round(yy)))
            if Z456(x, yy):
                nfront += 1
                if k != 'jets': bad('not an A320-size jet on stands 4-6', k, f, round(y, 2))
                if y < 2008.39 or y >= 2017.67: bad('aircraft on stands 4-6 outside 2008.39..2017.67', k, f, round(y, 2), (round(x), round(yy)))
            for r_, p in NEAR.items():
                if math.dist((x, yy), p) < 28: bad('aircraft on stand', r_, k, f, round(y, 2))
            if k in ('jets', 'jet_dark', 'wide') and 250 < x < 430 and -100 < yy < 50: bad('airliner-size jet on the west apron', k, f, round(y, 2))
    if nfront > 3: bad('more than three aircraft on stands 4-6', f, round(y, 2), nfront)
    if nfront: front_max = max(front_max, nfront); front_years[0] = min(front_years[0], y); front_years[1] = max(front_years[1], y)
    if abs(y-2026.95) < 1e-6:
        lit = sorted(r_ for r_ in m.STAND for e in m.ST['jets'] if on(e) and at(e, r_)); dark = [r_ for r_ in m.STAND for e in m.ST['jet_dark'] if on(e) and at(e, r_)]
        if lit != sorted(m.TONIGHT_LIT) or dark != [m.TONIGHT_DARK] or any(on(e) for e in m.ST['tprop']): bad('tonight is not the fixed evening', f, lit, dark)
        else: tonight_ok += 1
    for i, e in enumerate(m.ST['bus']):
        if not on(e): continue
        p = (e.location.x, e.location.y)
        if min(dseg(p, a, b) for a, b in zip(CLANE, CLANE[1:])) < 14.: bad('bus on taxilane C', f, round(y, 2), (round(p[0]), round(p[1])))
    for key, (f0, f1) in (('open', (0, 104)), ('arcade', (4694, 4900))):
        if f0 <= f <= f1:
            wx = 120.5 if y >= m.Y_DOORS else 190.
            nwin[key] += 1; west_door[key] += any(on(e) and abs(e.location.x-wx) < 1. and 0 < e.location.y < 14 for e in m.ST['bus'])
    if m.Y_ARCADE[0]+.2 <= y < m.Y_DOORS and any(on(e) and 100 < e.location.x < 145 and -6 < e.location.y < 9 for e in m.ST['bus']): bad('bus under the arcade crane', f, round(y, 2))
def state():
    out = []
    for o in meshes:
        if o.hide_render: out.append(None); continue
        q = o.parent; out.append((tuple(round(v, 4) for v in o.scale), tuple(round(v, 3) for v in o.location), tuple(round(v, 3) for v in q.location) if q else 0, tuple(round(v, 3) for v in q.rotation_euler) if q else 0))
    return hash(tuple(out)+tuple(round(l.energy) for l in bpy.data.lights))
fwd = {}; maxl = 0
for f in frames:                                               # forwards
    ctx.frame = f; m.apply(ctx, f); y = ctx.year(f); vis = [o for o in meshes if not o.hide_render]; seen |= {o.name for o in vis}
    t = sum(tri(o) for o in vis); mx = max(mx, (t, f)); check(f, y); fwd[f] = state(); maxl = max(maxl, sum(l.energy > 0 for l in bpy.data.lights))
print('frames', len(frames), 'total tris', sum(tri(o) for o in meshes), 'objects', len(S.objects), 'max visible tris', mx)
print('lights', len(bpy.data.lights), 'most lit at once', maxl, '| poles', len(m.POLES))
print('never shown:', sorted(o.name for o in meshes if o.name not in seen))
print('stands 4-6: most at once', front_max, '| first and last year occupied %.2f .. %.2f' % tuple(front_years))
print('tonight frames checked', tonight_ok, '| west door: opening shot %d/%d frames, arcade opening %d/%d frames' % (west_door['open'], nwin['open'], west_door['arcade'], nwin['arcade']))
if len(m.POLES) != 17: bad('not 17 poles')
if not (2008.39 <= front_years[0] and front_years[1] < 2017.67 and front_max >= 2): bad('stands 4-6 are not occupied as decided', front_years, front_max)
if west_door['open'] != nwin['open'] or west_door['arcade'] != nwin['arcade']: bad('no bus at the west door in one of the two shots')
if tonight_ok < 100: bad('tonight frames', tonight_ok)
ok = True
for f in reversed(frames):                                     # backwards over every swept frame, the rewind included
    ctx.frame = f; m.apply(ctx, f); ok &= fwd[f] == state()
print('backwards equals forwards:', ok)
if not ok: bad('order dependence (backwards)')
rs = R.Random(3); sub = rs.sample(frames, 160); ok2 = True
for f in sub:
    ctx.frame = f; m.apply(ctx, f); ok2 &= fwd[f] == state()
print('shuffled equals forwards:', ok2)
if not ok2: bad('order dependence (shuffled)')
print('SWEEP', 'FAILED: %d' % len(FAIL) if FAIL else 'PASSED')
sys.exit(1 if FAIL else 0)

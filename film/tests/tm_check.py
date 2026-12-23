"""No-render check of mod_terminals: triangle count, the clock swept in both directions, what is visible at key years,
phases that must never overlap, the rule about the arcade strip, and nothing lit before electric light."""
import sys, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [HERE, os.path.join(HERE, 'modules')]
import lib; from lib import *
import mod_terminals as m
ctx = lib.Ctx(); m.build(ctx)
tri = lambda o: sum(len(p.vertices)-2 for p in o.data.polygons)
meshes = [o for o in S.objects if o.type == 'MESH']
print('tris', sum(tri(o) for o in meshes), 'mesh objects', len(meshes), 'all objects', len(S.objects), 'lights', len(m.LAMPS))
big = sorted(meshes, key=tri, reverse=True)[:12]; print('largest:', [(o.name, tri(o)) for o in big])
def vis(): return [o for o in meshes if not o.hide_render]
def state(): return tuple((o.name, o.hide_render, None if o.hide_render else tuple(round(v, 5) for v in tuple(o.scale)+tuple(o.location)+tuple(o.rotation_euler))) for o in S.objects)+tuple(round(d.energy, 3) for o, d, *_ in m.LAMPS)   # what a render would see
ref = {}
for f in range(0, ctx.N, 7): ctx.frame = f; m.apply(ctx, f); ref[f] = state()
for f in range(ctx.N-1-(ctx.N-1) % 7, -1, -7*13): ctx.frame = f; m.apply(ctx, f); assert state() == ref[f], ('order dependence at', f)
print('sweep ok: forwards every 7th frame, backwards every 91st, same state')
def frame_of(y):
    for f in range(336, ctx.N):
        if ctx.year(f) >= y: return f
for y in (1917.0, 1918.6, 1920.1, 1932.0, 1936, 1938.5, 1939.5, 1944.69, 1944.75, 1945.2, 1947, 1955, 1965, 1967, 1969.8, 1975, 1990, 2001.6, 2007.8, 2008.5, 2012, 2023.6, 2024, 2026.9):
    f = frame_of(y); ctx.frame = f; m.apply(ctx, f); v = vis()
    print('%.2f f=%d visible %d tris %d lamps %s' % (ctx.year(f), f, len(v), sum(tri(o) for o in v), [o.name for o, d, *_ in m.LAMPS if not o.hide_render and d.energy > 0]))
    if '-v' in sys.argv: print('   ', sorted(o.name for o in v))
ctx.frame = 0; m.apply(ctx, 0); print('frame 0 year', ctx.year(0), 'visible', len(vis()), 'tris', sum(tri(o) for o in vis()))
PAIRS = [('Airport building 1939 shell', 'Airport building 1939 walls'), ('Airport building 1939 walls', 'Ruin walls airport building 1939'), ('Double hangar walls', 'Ruin walls hangar row'),
         ('Ruin walls airport building 1939', 'Old terminal walls'), ('Ruin walls hangar row', 'Timber station walls'), ('Cleared footings hangar row', 'Timber station roofs'),
         ('Timber station walls', 'Service shed a walls'), ('Control cab 1968 frame', 'Control cab 1985 frame'), ('Control cab 1968 light', 'Control cab 1985 light'),
         ('Departures hall 2009 north cladding', 'Departures hall 2009 infill behind extension'), ('Departures hall 2009 skylights', 'Departures hall 2009 skylights unlit'),
         ('Old terminal planting', 'Old terminal bronze glass'), ('Car park earthworks', 'Car park asphalt')]
names = {o.name for o in meshes}
for a, b in PAIRS: assert a in names and b in names, (a, b)
def box(o):
    w = [o.matrix_world @ v.co for v in o.data.vertices]; return min(p.x for p in w), max(p.x for p in w), min(p.y for p in w), max(p.y for p in w)
for f in range(0, ctx.N):
    ctx.frame = f; m.apply(ctx, f); y = ctx.year(f); v = vis(); n = {o.name for o in v}
    for a, b in PAIRS: assert not ({a, b} <= n), (f, y, a, b)
    assert not (y >= m.Y_EXT_BOX and any('Departures hall 2009 north' in k for k in n)), f
    if y < m.Y_ELEC: assert not [k for k in n if any(t in k for t in ('lit ', ' light', 'lamps', 'Embers', 'floodlight'))] and not [o.name for o, d, *_ in m.LAMPS if d.energy > 0 and 'Site lamp' not in o.name], (f, y)
    if y >= m.Y_EXT_A and f % 5 == 0:                               # nothing of this module in the arcade's strip once the extension starts
        S.view_layers[0].update()
        for o in v:
            x0, x1, y0, y1 = box(o)
            if x1 > -4 and x0 < 148 and y0 < EXT_BACK and y1 > Y_EDGE:   # the box touches the strip: look at the vertices
                bad = [tuple(round(c, 1) for c in o.matrix_world @ q.co) for q in o.data.vertices if -4 < (o.matrix_world @ q.co).x < 148 and Y_EDGE < (o.matrix_world @ q.co).y < EXT_BACK]
                assert not bad, (f, y, o.name, bad[:3])
print('phase overlap ok; north facade hidden from Y_BOX; arcade strip clear from %.2f; nothing lit before %.1f' % (m.Y_EXT_A, m.Y_ELEC))
ctx.frame = frame_of(2012); m.apply(ctx, ctx.frame); S.view_layers[0].update()
print('2009 hall north extent', min(box(o)[2] for o in vis() if 'Departures' in o.name), 'YN', m.YN, 'YF', m.YF, 'EXT_BACK', EXT_BACK)
for o in meshes:
    if any(k in o.name for k in ('walls', 'cladding', 'shaft', 'front')) and 'Ruin' not in o.name and 'north' not in o.name:
        xs = [v.co.x+o.location.x for v in o.data.vertices]; ys = [v.co.y+o.location.y for v in o.data.vertices]; zs = [v.co.z for v in o.data.vertices]
        print('%-44s x %7.1f..%7.1f  y %7.1f..%7.1f  top %.1f' % (o.name, min(xs), max(xs), min(ys), max(ys), max(zs)))

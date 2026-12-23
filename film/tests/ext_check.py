"""No-render check of mod_extension: triangle count, the clock swept forwards and backwards, order independence, what is visible at key frames."""
import sys, os
HERE = '/home/claude/film'; sys.path[:0] = [HERE, os.path.join(HERE, 'modules')]
import lib; from lib import *
import mod_extension as m
ctx = lib.Ctx(); m.build(ctx)
tri = lambda o: sum(len(p.vertices)-2 for p in o.data.polygons)
meshes = [o for o in S.objects if o.type == 'MESH']
print('tris', sum(tri(o) for o in meshes), 'mesh objects', len(meshes), 'all objects', len(S.objects), 'lights', len(bpy.data.lights))
big = sorted(meshes, key=tri, reverse=True)[:10]; print('largest:', [(o.name, tri(o)) for o in big])
def state():
    out = []
    for o in meshes:
        if o.hide_render: out.append(None); continue
        q = o.parent; out.append((tuple(round(v, 4) for v in o.scale), tuple(round(v, 3) for v in o.location), tuple(round(v, 3) for v in q.location) if q else 0))
    return tuple(out)+tuple(round(l.energy, 2) for l in bpy.data.lights)
fw = list(range(0, ctx.N, 3)); a = {}
for f in fw: ctx.frame = f; m.apply(ctx, f); a[f] = state()
ok = True
for f in reversed(fw): ctx.frame = f; m.apply(ctx, f); ok &= (a[f] == state())
print('sweep forwards and backwards ok, order-independent:', ok)
for f in (0, 24, 2000, 4200, 4240, 4300, 4450, 4600, 4700, 4790, 5759):
    ctx.frame = f; m.apply(ctx, f); v = [o for o in meshes if not o.hide_render]
    print('f=%d year %.3f visible %d tris %d lights on %d' % (f, ctx.year(f), len(v), sum(tri(o) for o in v), sum(1 for l in bpy.data.lights if l.energy > 0)))
if '-b' in sys.argv:
    for o in meshes:
        xs = [v.co.x+o.location.x for v in o.data.vertices]; ys = [v.co.y+o.location.y for v in o.data.vertices]; zs = [v.co.z for v in o.data.vertices]
        if 'Column' in o.name or 'Arch' in o.name or 'Soffit 1' in o.name or 'Downlight 1' in o.name: continue
        print('%-28s x %7.2f..%7.2f  y %7.2f..%7.2f  z %6.2f..%6.2f' % (o.name, min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)))

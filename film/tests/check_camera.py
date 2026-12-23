"""No-render camera continuity check, after the limits that held for the Cluj city film."""
import sys, math, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import bpy
import camera
from mathutils import Vector as V
N = 5760; worst = dict(move=(0, 0), turn=(0, 0), zoom=(0, 0)); bad = []; prev = None
for f in range(N):
    loc, tgt, lens, sh = camera.pose(None, f); d = (tgt-loc); dist = d.length; fw = d.normalized()
    assert abs(fw.z) < .96, ('camera looks almost straight down or up at frame', f)
    if prev:
        move = (loc-prev[0]).length/min(dist, prev[1]); turn = math.degrees(fw.angle(prev[2])); zoom = abs(math.log(lens/prev[3]))
        for k, v in (('move', move), ('turn', turn), ('zoom', zoom)):
            if v > worst[k][0]: worst[k] = (v, f)
        if move > .051 or turn > .8 or zoom > .038: bad.append((f, round(move, 3), round(turn, 2)))
    prev = (loc, dist, fw, lens)
print('worst move/focus %.3f at %d   turn %.2f deg at %d   zoom %.4f at %d' % (*worst['move'], *worst['turn'], *worst['zoom']))
print('frames over the limits:', len(bad), bad[:12], '...' if len(bad) > 12 else '')
rng = []
for f, m, t in bad:
    if rng and f == rng[-1][1]+1: rng[-1][1] = f; rng[-1][2] = max(rng[-1][2], t); rng[-1][3] = max(rng[-1][3], m)
    else: rng.append([f, f, t, m])
for a, b, t, m in rng: print('  frames %d-%d  max turn %.2f  max move %.3f' % (a, b, t, m))

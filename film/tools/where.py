"""Where are the movable things at given frames (no render)."""
import sys; sys.path[:0]=['/home/claude/film','/home/claude/film/modules']
import lib
from lib import *
import mod_airfield as m
ctx=lib.Ctx(); m.build(ctx)
for f in [int(a) for a in sys.argv[1:]]:
    ctx.frame=f; m.apply(ctx,f); print('frame',f,'year %.2f'%ctx.year(f))
    for o in S.objects:
        if o.type=='EMPTY' and o.children and not any(c.type=='EMPTY' for c in o.children) and any(not c.hide_render for c in o.children):
            print('   %-26s (%.0f, %.0f) rot %.0f deg'%(o.name,o.location.x,o.location.y,math.degrees(o.rotation_euler.z)))

"""Dry run of mod_airfield: build, then apply() on a spread of frames with no render. Prints what is visible."""
import sys, time; sys.path[:0]=['/home/claude/film','/home/claude/film/modules']
import lib
from lib import *
import mod_airfield as m
ctx=lib.Ctx(); t=time.time(); m.build(ctx); print('build %.1fs'%(time.time()-t))
tri=lambda o: sum(len(p.vertices)-2 for p in o.data.polygons)
tot=sum(tri(o) for o in S.objects if o.type=='MESH'); print('tris',tot,'objects',len(S.objects))
big=sorted(((tri(o),o.name) for o in S.objects if o.type=='MESH'),reverse=True)[:14]; print(big)
t=time.time(); n=0; prev=None
frames=list(range(0,5760,40))+[5759]+list(range(288,336,6))
for f in sorted(set(frames)):
    ctx.frame=f; m.apply(ctx,f); n+=1
print('apply %.1f ms/frame'%((time.time()-t)/n*1000))
def vis(f):
    ctx.frame=f; m.apply(ctx,f)
    v=[o.name for o in S.objects if o.type=='MESH' and not o.hide_render]
    return v
for f in [int(a) for a in sys.argv[1:]]:
    v=vis(f); y=ctx.year(f)
    key=[n for n in v if any(k in n for k in ('Runway','runway','Apron','apron','channel','reach','Old bed water','Craters','Jet','Fuselage','Biplane','airliner','Bus body','works','Extension','Oxbow','plug','dam','bridge','Flying','strip'))]
    wat=sum(1 for n in v if n.startswith('Old bed water')); 
    key=[n for n in key if not n.startswith('Old bed water')]
    print('\nframe',f,'year %.2f'%y,'visible',len(v),'old-bed water chunks',wat); print('  '+', '.join(sorted(set(k.rsplit(' ',1)[0] if k[-1].isdigit() else k for k in key))))

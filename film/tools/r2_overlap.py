"""No-render audit: flat faces that lie on the same level and overlap (they would render as black shards). Usage: r2_overlap.py FRAME [FRAME ...]"""
import sys, os; _R='/home/claude/film'; sys.path[:0]=[_R, _R+'/modules']
import lib
from lib import *
import mod_airfield as m, mathutils
from shapely.geometry import Polygon
from shapely.strtree import STRtree
ctx=lib.Ctx(); m.build(ctx)
for f in [int(a) for a in sys.argv[1:]]:
    ctx.frame=f; m.apply(ctx,f); faces=[]
    for o in S.objects:
        if o.type!='MESH' or o.hide_render or o.name.startswith(('Terrain','Far land')): continue
        P=mathutils.Matrix.LocRotScale(o.parent.location,o.parent.rotation_euler,o.parent.scale) if o.parent else mathutils.Matrix.Identity(4)
        M_=P @ mathutils.Matrix.LocRotScale(o.location,o.rotation_euler,o.scale); vs=[M_ @ v.co for v in o.data.vertices]
        for p in o.data.polygons:
            zs=[vs[i].z for i in p.vertices]
            if max(zs)-min(zs)>1e-5 or abs(zs[0])>.5: continue
            pts=[(vs[i].x,vs[i].y) for i in p.vertices]
            try:
                g=Polygon(pts)
                if not g.is_valid: g=g.buffer(0)
                if g.area>.02: faces.append((round(zs[0],4),g,o.name))
            except Exception: pass
    byz={}
    for z,g,n in faces: byz.setdefault(z,[]).append((g,n))
    found={}
    for z,L in byz.items():
        if len(L)<2: continue
        gs=[g for g,n in L]; tree=STRtree(gs)
        for i,g in enumerate(gs):
            for j in tree.query(g):
                if j<=i: continue
                a=g.intersection(gs[j]).area
                if a>.05:
                    k=(z,)+tuple(sorted((L[i][1],L[j][1]))); c=g.intersection(gs[j]).centroid
                    v=found.setdefault(k,[0,0.,None]); v[0]+=1; v[1]+=a; v[2]=(round(c.x),round(c.y)) if v[2] is None or a>1 else v[2]
    print('FRAME',f,'year %.2f'%ctx.year(f),'flat faces',len(faces),'coincident overlapping pairs',sum(v[0] for v in found.values()))
    skip=('Roads','Railway','Old bed','River','Old west bed','New channel','West reach','Neighbours')
    for k,v in [q for q in sorted(found.items(), key=lambda q:-q[1][1]) if not (q[0][1].startswith(skip) and q[0][2].startswith(skip))][:25]: print('  z=%.4f %-44s | %-44s n=%d area=%.1f at %s'%(k[0],k[1][:44],k[2][:44],v[0],v[1],v[2]))

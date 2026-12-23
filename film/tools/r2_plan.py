"""Top-down plan of what mod_airfield shows at a frame, drawn with matplotlib (no render). Usage: r2_plan.py out.png FRAME x0 x1 y0 y1 [FRAME x0 x1 y0 y1 ...]"""
import sys, os; _R='/home/claude/film'; sys.path[:0]=[_R, _R+'/modules']
import lib
from lib import *
import mod_airfield as m
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ctx=lib.Ctx(); m.build(ctx)
def col(mat):
    nt=mat.node_tree.nodes
    for n in nt:
        if n.type=='EMISSION' and n.outputs[0].is_linked:
            c=n.inputs[0].default_value
            if n.inputs[0].is_linked:
                mx=n.inputs[0].links[0].from_node; c=mx.inputs[7].default_value; c2=mx.inputs[6].default_value
                return (min(1,c[0]*.5+c2[0]*.5), min(1,c[1]*.5+c2[1]*.5), min(1,c[2]*.5+c2[2]*.5)), True
            return (min(1,c[0]),min(1,c[1]),min(1,c[2])), True
    b=nt.get('Principled BSDF')
    if b:
        c=b.inputs['Base Color'].default_value; g=lambda v: min(1,(v**.45)*1.1)
        if b.inputs['Base Color'].is_linked: 
            nm=mat.name
            c={'Apron concrete':(.5,.52,.55),'Taxiway asphalt':(.26,.27,.29),'Airfield grass':(.18,.3,.12),'Fields and slopes':(.12,.2,.1)}.get(nm, None)
            if c is None:
                c=b.inputs['Base Color'].default_value
                # noise materials: find the scale vector
                for n in nt:
                    if n.type=='VECT_MATH' and n.operation=='SCALE': c=n.inputs[0].default_value
                return (g(c[0]),g(c[1]),g(c[2])), False
            return c, False
        return (g(c[0]),g(c[1]),g(c[2])), False
    return (.1,.2,.4), False
args=sys.argv[2:]; n=len(args)//5
fig,axs=plt.subplots(1,n,figsize=(9*n,9),squeeze=False)
for k in range(n):
    f,x0,x1,y0,y1=int(args[5*k]),*[float(v) for v in args[5*k+1:5*k+5]]
    ctx.frame=f; m.apply(ctx,f); polys=[]; ax=axs[0][k]
    for o in S.objects:
        if o.type!='MESH' or o.hide_render: continue
        M_=o.matrix_world if o.parent is None else o.parent.matrix_basis @ o.matrix_basis
        if o.parent is None:
            import mathutils
            M_=mathutils.Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
        else:
            import mathutils
            M_=mathutils.Matrix.LocRotScale(o.parent.location, o.parent.rotation_euler, o.parent.scale) @ mathutils.Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
        c,em=col(o.data.materials[0]); vs=[M_ @ v.co for v in o.data.vertices]
        if not vs: continue
        xs=[v.x for v in vs]; ys=[v.y for v in vs]
        if max(xs)<min(x0,x1) or min(xs)>max(x0,x1) or max(ys)<min(y0,y1) or min(ys)>max(y0,y1): continue
        if o.name.startswith(('Terrain','Far land')): continue
        for p in o.data.polygons:
            pts=[(vs[i].x,vs[i].y) for i in p.vertices]; z=max(vs[i].z for i in p.vertices)
            if any(min(x0,x1)<=a<=max(x0,x1) and min(y0,y1)<=b<=max(y0,y1) for a,b in pts) or len(pts)>4: polys.append((z+(50 if em else 0),pts,c))
    polys.sort(key=lambda q:q[0])
    ax.add_collection(PolyCollection([q[1] for q in polys], facecolors=[q[2] for q in polys], edgecolors='none', antialiaseds=False))
    ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_aspect('equal'); ax.set_facecolor((.1,.16,.09)); ax.set_title('frame %d  year %.2f'%(f,ctx.year(f)))
    ax.grid(True,color=(1,1,1,.12),lw=.4)
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=110)
print('saved',sys.argv[1])

"""Inspect clearances in local coordinates at quarter-frame intervals.
Surface intersections with the locator are expected only on final seating."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from manto import *
from viatge import startrip
from mathutils.bvhtree import BVHTree
from pedres import llevant
from ponent import stone
def stage():
    stone();llevant()
    mast(None,1115,1115)
    post=next(o for o in sc.objects if o.name=='Fust • tres braços')
    p=post.data
    tree=BVHTree.FromPolygons([v.co.copy() for v in p.vertices],[tuple(f.vertices) for f in p.polygons])
    g=Geo();star(g,3.75)
    path=startrip()
    def check(x,y,z,ang):
        loc=V((x-P.x,y-P.y,z-LIFT_Z))
        q=Quaternion((0.,.0,1.),ang)
        model=BVHTree.FromPolygons([loc+q@V(v) for v in g.v],g.f)
        hits=tree.overlap(model)
        if 'detail' in args and ang==.0 and z==143.672:
            pairs=set(i for i,j in hits)
            sample={}
            for i in pairs:
                face=p.polygons[i]
                r,z0=round(hypot(face.center.x,face.center.y),1),round(face.center.z,2)
                label=(r,z0,p.materials[face.material_index].name)
                sample[label]=sample.get(label,0)+1
            print('OVERLAPS',len(pairs),len(sample),sorted(sample.items())[:18],flush=True)
        return len(hits),min((p.vertices[p.polygons[i].vertices[0]].co.z for i,j in hits),default=-1.)
    print('Stationary sample',len(p.polygons),len(g.f),CENTRE,LIFT_Z,flush=True)
    for off in ([0] if 'detail' in args else range(-10,11)):
        print('SPIN',off,check(P.x,P.y,143.672,off*pi/30.))
    for t in np.arange(1099.5 if 'detail' in args else 1088.,1101.0001,.05 if 'detail' in args else .25):
        r=[prop(t,[(p[0],p[j]) for p in path]) for j in range(1,5)]
        k,h=check(*r)
        if k or t==int(t):print('MEET',t,k,round(h,3),[round(float(q),3) for q in r],flush=True)
stage()

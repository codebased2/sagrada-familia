"""Polar registration of three brackets to nearest convex edges and load holes."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from manto import *
from mathutils.bvhtree import BVHTree
from pedres import llevant
from ponent import stone
def point(v):
    return (.5*round(2*degrees(atan2(v.y,v.x))), round(hypot(v.x,v.y),3), round(v.z,3))
stone();llevant()
for n,pts in geometry_star():print('R', point(n*3.75),[point(p*1.29) for p in pts] if n.z<-.57 else '')
g=Geo();star(g,3.75)
vis=[k for k,p in enumerate(g.f) if min(g.v[j][2] for j in p)<-.327]
for i in [-13.211,-12.889,-12.5,-12.0,-11.5,-11,-10,-9,-8,-7,-6,7,10,11,11.11,12]:
    angle=i*pi/36.
    S=Quaternion((0.,.0,1.),angle)
    v=[S@V(p)+V((0.,0.,CENTRE)) for p in g.v]
    tree=BVHTree.FromPolygons(v,[g.f[k] for k in vis])
    b=.281
    def lower(r,az):
        u,w,j,d=tree.ray_cast(V((r*cos(az),r*sin(az),130.)),V((0.,0.,1.)))
        if u is None:return 139.
        return round(float(u.z),3)
    print('envelope',i*5,*(min(lower(r,b+q) for q in np.linspace(-.27,.27,51)) for r in np.arange(0.,1.66,.12)))


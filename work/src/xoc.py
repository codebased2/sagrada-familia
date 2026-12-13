"""Collision and clearance between ceremonial lines and the installed wings.
Densely sample the animated polyline at exposure times in the actual scene.
"""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from cingos import *
from mathutils.bvhtree import BVHTree
def analyse():
    S=Geo()
    for s in [-1.,1.]:wing(S,s)
    book(S,'K')
    tree=BVHTree.FromPolygons(S.v,S.f)
    U=Quaternion(Z,-azimuth('K'));base=V((*XY['K'],BASE_EV))
    ob=next(q for q in sc.objects if q.name.startswith('Evangeli • caps de guia'))
    sk=ob.data.shape_keys
    coords=[]
    for k,key in enumerate(sk.key_blocks):
        arr=np.empty((len(key.data),3),'f');key.data.foreach_get('co',arr.ravel())
        pts=arr.reshape((2,-1,3))[:,:352].reshape(2,44,8,3).mean(axis=2)
        coords.append(np.array([[U@(V(q)-base) for q in x] for x in pts]))
    result=[]
    for t in np.arange(.0,len(coords)-.91,.25):
        k=int(t);v=t-k
        row=[]
        for j,c in enumerate(coords[k]*(1.-v)+coords[min(k+1,len(coords)-1)]*v):
            t0=1000;hit=0;pos=None
            for a,b in zip(c,c[1:]):
                d=V(b-a);y,n,i,r=tree.ray_cast(V(a),d.normalized(),d.length)
                if y is not None:hit+=1
                for f in (.0,.217,.413,.618,.81):
                    q=V(a)+f*d
                    y,n,i,r=tree.find_nearest(q)
                    if r<t0:t0=r;pos=q
            row.append((round(t0,3),hit,[round(o,2) for o in pos]))
            result.append((t0,hit))
        if v==0:print('CLEARANCE',1133+t,row)
    print('Rope result',min(x for x,h in result),sum(h for x,h in result),'hits')
if __name__=='__main__':
    from rodar import openfile
    if 'fresh' in args:
        braces()
    else:openfile(option('from','LleoD'))
    analyse()


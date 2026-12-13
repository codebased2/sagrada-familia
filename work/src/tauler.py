"""Set plaster, dust and char on the real wrinkled paper and exposed grain."""
import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
openfile('06_Obrador')
from common import *
from stage import save
from mathutils.bvhtree import BVHTree
from collections import defaultdict
sc.frame_set(543)
sg=bpy.context.evaluated_depsgraph_get()
cast=[]
for key in ['Planta · restes','Portafolis','Banc']:
    ob=sc.objects[key]
    m=ob.matrix_world.copy()
    cast.append((BVHTree.FromObject(ob,sg),m,m.inverted()))
def support(x,y):
    ray=V((x,y,.045))
    p=V((0.,0.,-1.))
    for b,m,inv in cast:
        at,_,_,_=b.ray_cast(inv@ray,p,.065)
        if at:return (m@at).z
    # A board joint is narrower than the large chips that bridge it.
    return -.00186
def parts(me):
    N=len(me.vertices);p=list(range(N))
    def parent(a):
        while p[a]!=a:
            p[a]=p[p[a]];a=p[a]
        return a
    for e in me.edges:
        i,j=e.vertices
        a=parent(i);b=parent(j)
        if a!=b:p[b]=a
    groups=defaultdict(list)
    for j in range(N):groups[parent(j)].append(j)
    return list(groups.values())
for name in ['Granulat i polsim','Guix molt i cendra','Fragments','Encavallades · restes']:
    ob=sc.objects[name]
    me=ob.data
    assert np.abs(np.asarray(ob.matrix_world)-np.eye(4)).max()<1e-5
    V0=np.empty(len(me.vertices)*3,dtype='f4')
    me.vertices.foreach_get('co',V0)
    v=V0.reshape(-1,3)
    sets=parts(me)
    if name.startswith('Encavallades'):
        # Several slender parts of one broken beam share a common rigid pose.
        beams=[];cur=[]
        for b in sets:
            if len(b)==32:
                if cur:beams.append(cur)
                cur=b.copy()
            else:cur+=b
        beams.append(cur);sets=beams
    corrections=[]
    for group in sets:
        q=v[group].astype(np.float64)
        low,hi=q.min(0),q.max(0)
        th=hi[2]-low[2]
        at=q[q[:,2]<=low[2]+th*.388]
        # Sample every bottom vertex for large irregular splinters.
        if len(at)>32:at=at[::2]
        target=np.array([support(x,y)for x,y,z in at])
        sep=target-at[:,2]
        sink=min(.000513,th*.116)
        # On a ragged burnt lip, let a single sharp point enter the wood a
        # fraction of a millimetre, so other points bear some load.
        dh=max(float(np.max(sep))-sink,float(np.percentile(sep,68))-.00005)
        v[group,2]+=dh;corrections.append(dh)
    me.vertices.foreach_set('co',v.ravel());me.update()
    note(name,len(sets),'lowered > 1 mm',sum(v<-.001 for v in corrections),'range',min(corrections),max(corrections))
# Set down the detached, heavy cast and the intact plinth together with
# the lengths of reinforcement that belong to it.
def setpiece(ob,limit):
    ar=np.empty(len(ob.data.vertices)*3,dtype=np.float32);ob.data.vertices.foreach_get('co',ar)
    q=ar.reshape(-1,3).astype(np.float64)
    p=q@np.array(ob.matrix_world)[:3,:3].T+np.array(ob.matrix_world)[:3,3]
    u=p[p[:,2]<p[:,2].min()+.00064];u=u[::max(1,len(u)//1400)]
    return float(np.percentile([support(x,y)-z for x,y,z in u],limit))-.00035
frag=sc.objects['Fragment desprès']
d=setpiece(frag,93.)
note('Cast',d);frag.location.z+=d
holder=sc.objects['Peanya · cassetó']
d=max(-.0033,min(.0015,setpiece(holder,81.)))
for key in ['Peanya · cassetó','Motlle · pòrtic','Perfils de guix · sòcol i mainells','Ferro i canyes de l’ànima']:
    sc.objects[key].location.z+=d
note('Table',d)
save('TaulerG',543)

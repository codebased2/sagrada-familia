"""Seat the small infills on the survey geometry after the receiving ribs.
Remove the crossing girders by bay instead of on the last exposure."""
import sys,os,bmesh
sys.path.insert(0,os.path.dirname(__file__))
from rodar import openfile
import common
openfile(common.option('from','08_Naus'))
from stage import *
def window(ob,a,b):
    for p in ('hide_render','hide_viewport'):
        if ob.animation_data and ob.animation_data.action:
            for c in channels(ob):
                if c.data_path==p:c.keyframe_points.clear()
        anim(ob,p,[(a-1,True),(a,False),(b,True)],'CONSTANT')
def limits(o):
    c=next((c for c in channels(o) if c.data_path=='hide_render'),None)
    if not c:return 0,3000
    start=next((k.co.x for k in c.keyframe_points if k.co.y<.48),1)
    stop=next((k.co.x for k in c.keyframe_points if k.co.x>start and k.co.y>.51),3000)
    return round(start),round(stop)
def split(o,rules):
    # Duplicate per island, keeping calibrated loop UVs, normals and face assignments.
    result=[]
    for i,(start,finish,mask) in enumerate(rules):
        if not mask.any():continue
        if mask.all():
            window(o,start,finish)
            return
        new=o.copy();new.data=o.data.copy()
        new.animation_data_clear()
        o.users_collection[0].objects.link(new)
        bm=bmesh.new()
        bm.from_mesh(new.data);bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if not mask[f.index]],context='FACES')
        bm.to_mesh(new.data);new.data.update();bm.free()
        window(new,start,finish)
        result.append(new)
    if result:D.objects.remove(o,do_unlink=True)
s=sc;s.frame_set(779)
for o in list(sc.objects):
    if o.type!='MESH' or not o.animation_data:continue
    if not o.name.startswith(('Naixement de les voltes','Llum de l’absis','Creuer • cindris metàl·lics')):continue
    a,b=limits(o)
    if 'cindris' in o.name:
        if b!=842:continue
        print('TRUSS',o.name,a,b,len(o.data.polygons))
        if len(o.data.polygons)==180:
            # Individual joists are separate in the source. Strike the
            # platform before drawing them off in alternate pairs.
            x=np.asarray([abs(p.center.x)for p in o.data.polygons])
            full=np.asarray([p.center.z>51.411 for p in o.data.polygons])
            # group actual island vertices so no beam is cut.
            import collections
            members=collections.defaultdict(list)
            for p in o.data.polygons:
                for v in p.vertices:members[v].append(p.index)
            z=np.zeros(len(x),dtype='i')
            for p in o.data.polygons:
                if z[p.index]:continue
                n=836 if full[p.index] else min(839,837+int(x[p.index]/2.17))
                stack=[p.index]
                while stack:
                    k=stack.pop()
                    if z[k]:continue
                    z[k]=n
                    for vid in o.data.polygons[k].vertices:stack.extend(members[vid])
            split(o,[(a,int(t),z==t) for t in np.unique(z)])
        else:
            window(o,a,839 if a==819 else 840 if a==820 else 841)
        continue
    if o.name.startswith('Naixement') and a<=778:
        x,y,z=np.array([tuple(o.matrix_world@p.center)for p in o.data.polygons]).T
        pick=(z>36.65)&(x>-8.158)&(x<-6.981)&(y>-35.2)&(y<-29.06)
        if pick.any():
            print('BANDA',o.name,int(pick.sum()))
            split(o,[(a,b,~pick),(783,b,pick)])
            continue
    if o.name.startswith('Llum') and a<=816:
        x,y,z=np.array([tuple(o.matrix_world@p.center)for p in o.data.polygons]).T
        pick=(z>31.48)&(x>-6.1)&(x<-1.3)&(y>30.593)
        if pick.any():
            print('CLAU',o.name,int(pick.sum()))
            split(o,[(a,b,~pick),(817,b,pick)])
finish(option('take','NausT'),'748,772,815,817,837,839,841,843',841)

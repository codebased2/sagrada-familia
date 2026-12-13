"""First camera test for licensed archviz extras. No autoexecution."""
import os,sys
sys.path.insert(0,os.path.dirname(__file__))
from stage import *
G=BASE/'guests'
def place(name,center,i=0,ang=0,height=1.81):
    sc.frame_set(i)
    meta=json.loads((G/(name+'.json')).read_text())
    objects=set(sc.objects)
    bpy.ops.import_scene.gltf(filepath=str(G/(name+'.glb')))
    new=set(sc.objects)-objects
    pg=empty(name,'Cast • visitors')
    top=[]
    for o in new:
        if o.type not in ('MESH','ARMATURE','EMPTY'):bpy.data.objects.remove(o,do_unlink=True);continue
        if not o.parent:
            p=o.matrix_world.copy()
            o.parent=pg;o.matrix_world=p
            top.append(o)
    bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    v=[]
    for o in new:
        try:
            if o.type!='MESH':continue
        except ReferenceError:continue
        eo=o.evaluated_get(deps)
        p=eo.to_mesh();a=np.empty((len(p.vertices),3),dtype='f')
        p.vertices.foreach_get('co',a.ravel())
        M0=np.array(eo.matrix_world)
        v.append(a@M0[:3,:3].T+M0[:3,3])
        eo.to_mesh_clear()
    xyz=np.vstack(v)
    off=(xyz.min(0)+xyz.max(0))*.5;off[2]=xyz[:,2].min()
    scale=height/np.ptp(xyz[:,2]);pg.scale=(scale,)*3;pg.rotation_euler.z=ang
    pg.location=V(center)-Matrix.Rotation(ang,3,'Z')@(V(off)*scale)
    pg['Author']=meta['user'];pg['Source']=meta['viewerUrl'];pg['Licence']='CC BY';pg['Name']=meta['name']
    note('Call',name,np.round(off,3),np.round(np.ptp(xyz,axis=0),4),len(new),[o.name for o in top][:3])
    return pg
if __name__=='__main__':
    for j,k in enumerate(['country','seam','crewa','crewb','leisure','senior','kana','talk']):
        try:place(k,((j%4-1.5)*1.689,8.*(j//4),0),5,.182)
        except Exception as e:print(k,e)
    g=Geo();g.box((0,0,-.062),(200,200,.118),'988879');g.make('Ground','Context')
    basic_sky(3,-57,28,4.2,'ffe2bb',3.,.515)
    camera('A',5,5,lambda t:((.271,-8.691,1.14),(.0,0,.922),45),stop=9.)
    camera('B',6,6,lambda t:((.271,-.611,1.14),(.0,8,.922),45),stop=9.)
    sc.render.use_motion_blur=False
    finish('Call','5,6',5)

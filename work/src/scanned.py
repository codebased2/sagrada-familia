from common import *
@lru_cache(None)
def prop_group(name):
    path=BASE/'surf'/name/(name+'.gltf')
    if not path.exists():return None
    before=set(D.objects)
    bpy.ops.import_scene.gltf(filepath=str(path),import_pack_images=False)
    made=[o for o in D.objects if o not in before]
    bpy.context.view_layer.update()
    me=[ob for ob in made if ob.type=='MESH']
    if not me:raise ValueError(name)
    bounds=np.array([tuple(o.matrix_world@V(v)) for o in me for v in o.bound_box])
    lower=bounds.min(axis=0);upper=bounds.max(axis=0)
    origin=(lower+upper)*.5;origin[2]=lower[2]
    cat=D.collections.new('Objects • '+name)
    matrices={o:o.matrix_world.copy() for o in me}
    for o in me:
        matx=matrices[o];o.parent=None;o.matrix_world=matx
        o.location=V(o.location)-V(origin)
        for col in list(o.users_collection):col.objects.unlink(o)
        cat.objects.link(o)
    for ob in made:
        if ob.type!='MESH':D.objects.remove(ob,do_unlink=True)
    return cat,upper-lower
def scan(name,cat,loc,a=0,h=None,w=None,f1=1,f2=1441,tilt=0):
    ob=prop_group(name)
    if not ob:return
    cl,ext=ob;s=(w/max(ext[0],ext[1]) if w else h/ext[2] if h else 1)
    o=instance(cl,name.replace('_',' '),cat,loc,a,s,f1,f2)
    if tilt:o.rotation_euler.x=tilt
    return o


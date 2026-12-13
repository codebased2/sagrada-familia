from common import *
C=BASE/'cast/mesh'
@lru_cache(None)
def asset(name):
    k=np.load(C/(name+'.npz'));v=k['v'];fv=k['f'];uv=k['uv']
    me=D.meshes.new('Scan • '+name)
    me.from_pydata(v.tolist(),[],fv.tolist())
    m=image_mat('Textile • '+name,C/(name+'.jpg'),.703 if name.find('car')==-1 else .4,sat=.84,value=.86)
    me.materials.append(m)
    layer=me.uv_layers.new(name='Tailoring')
    layer.data.foreach_set('uv',uv[fv.reshape(-1)].astype('f').ravel())
    me.polygons.foreach_set('use_smooth',np.ones(len(fv),dtype=np.bool_))
    me.update()
    return me,tuple(map(float,np.ptp(v,axis=0))),v
def put(name,cat,p,a=0,height=1.76,start=None,end=None,parent=None,title='',length=None):
    me,d,v=asset(name)
    ob=obj(title or name,me,cat)
    if parent:ob.parent=parent
    ob.location=p;ob.rotation_euler.z=a
    ob.scale=(length/max(d[:2]) if length else height/d[2],)*3
    return show(ob,start,end)
def exists(n):return (C/(n+'.npz')).exists()


"""Reusable vertex transfer for sheltered limestone, marble and ceramic.
The indirect working light remains in Cycles. This second channel is the
directional response for deposition of soot and tool chalk at a stone joint.
"""
from common import *
import hashlib,tempfile,subprocess
def exposure(ob,name,rays=48,length=.161,epsilon=.00013,flip=False):
    mesh=ob.data
    place=BASE/'qa'/'irradiance'
    place.mkdir(exist_ok=True)
    v=np.empty((len(mesh.vertices),3),dtype='f')
    mesh.vertices.foreach_get('co',v.ravel())
    mesh.calc_loop_triangles()
    f=np.empty((len(mesh.loop_triangles),3),dtype='i')
    mesh.loop_triangles.foreach_get('vertices',f.ravel())
    m=hashlib.sha256(v)
    m.update(f);m.update(str((rays,length,epsilon,flip)).encode())
    file=place/('stone-'+name+'-'+m.hexdigest()[:11]+'.npy')
    if not file.exists():
        with tempfile.TemporaryDirectory(dir=place) as td:
            model=Path(td)/'sample.bin';dest=model.with_name('transfer.bin')
            with open(model,'wb') as out:
                np.array([len(v),len(f)],dtype='i').tofile(out)
                v.tofile(out);f.tofile(out)
            subprocess.run([str(BASE/'apps'/'transfer'),str(model),str(dest),str(rays),str(length),str(epsilon),'6',str(int(flip))],check=True)
            h=np.fromfile(dest,'f').reshape(len(v),10)
            assert np.isfinite(h).all()
            np.save(file,h)
    else:h=np.load(file)
    return h
def limestone(ob,tag):
    t=exposure(ob,'bed'+tag,rays=39,length=.057,epsilon=.00016)
    sky=np.clip(t[:,0]/.2820947918,.0,1.)
    # The downward facing inner corner receives less settling dust.
    dust=np.clip(.67*sky+.24*t[:,2]/.4886025119+.21*t[:,9],0.,1.)
    k=np.clip(.738+.142*dust+.126*t[:,9],.751,1.052)
    a=ob.data.attributes.new('Sorra de tall','FLOAT','POINT')
    a.data.foreach_set('value',np.ascontiguousarray(1.-k,dtype='f'))
    ob['transfer']=tag
    note('Bed',tag,np.round(np.percentile(k,[5,50,95]),3).tolist())


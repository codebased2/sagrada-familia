"""Lightweight foliage for the Poblet. Deliberately keep connected leaflets whole and
the source UV layout intact. Branches and stem are downsampled with a quadric simplifier.
Run with env/bin/python src/foliatura.py, outside Blender."""
import numpy as np
from pathlib import Path
from scipy.sparse import coo_matrix,csgraph
from scipy.spatial import cKDTree
import fast_simplification as fs
from urllib.parse import urlparse
import json,hashlib,requests
names=['tree_small_02','jacaranda_tree']
def tree(name,only_stats=False):
    root=Path('surf')/name
    rng=np.random.default_rng(73149)
    alf=json.loads(root.with_suffix('.json').read_bytes())['leaves_alpha']['1k']['jpg']
    target=root/'textures'/Path(urlparse(alf['url']).path).name
    if not target.exists():
        req=requests.get(alf['url'],timeout=61);req.raise_for_status()
        assert hashlib.md5(req.content).hexdigest()==alf['md5']
        target.write_bytes(req.content)
    gltf=json.loads((root/(name+'.gltf')).read_bytes())
    data=(root/gltf['buffers'][0]['uri']).read_bytes()
    def raw(i):
        a=gltf['accessors'][i];v=gltf['bufferViews'][a['bufferView']]
        n={'SCALAR':1,'VEC3':3,'VEC2':2}[a['type']];c={'5125':'<u4','5123':'<u2','5126':'<f4'}[str(a['componentType'])]
        p=np.frombuffer(data,dtype=c,offset=v.get('byteOffset',0)+a.get('byteOffset',0),count=n*a['count'])
        return p.reshape(-1,n).copy()
    layers=[];paths=[]
    for pp in gltf['meshes'][0]['primitives']:
        attr=pp['attributes'];p=raw(attr['POSITION']);V=np.column_stack((p[:,0],-p[:,2],p[:,1]))
        f=raw(pp['indices']).reshape((-1,3)).astype('i')
        ma=gltf['materials'][pp['material']]
        tex=ma['pbrMetallicRoughness']['baseColorTexture']
        path=gltf['images'][gltf['textures'][tex['index']]['source']]['uri']
        uv=raw(attr['TEXCOORD_'+str(tex.get('texCoord',0))])
        aff=tex.get('extensions',{}).get('KHR_texture_transform',{})
        uv*=np.array(aff.get('scale',[1,1]),'f')
        uv+=np.array(aff.get('offset',[0,0]),'f')
        uv[:,1]=1.-uv[:,1]
        print(ma['name'],V.shape,f.shape,path,flush=True)
        leaves='leaves' in path
        if leaves:
            ar=np.vstack((f[:,0:2],f[:,1:3]))
            graph=coo_matrix((np.ones(len(ar),np.uint8),ar.T),shape=(len(V),len(V))).tocsr()
            n,labels=csgraph.connected_components(graph,directed=False)
            counts=np.bincount(labels)
            print('components',n,'sizes',np.percentile(counts,[0,5,50,95,99,100]),flush=True)
            if only_stats:continue
            centres=np.stack([np.bincount(labels,weights=a)/counts for a in V.T],axis=1).astype('f')
            # Keep spatial structure in the canopy by stratifying within height bands.
            take=(.181 if name==names[0] else .217)
            sel=rng.uniform(size=n)<take
            pick=sel[labels]
            q=np.cumsum(pick,dtype=np.int32)-1
            f=q[f[pick[f[:,0]]]];uv=uv[pick]
            c=centres[labels[pick]]
            factors=((.994/np.sqrt(take))*rng.uniform(.821,1.136,n)).astype('f')
            V=c+(V[pick]-c)*factors[labels[pick],None]
        else:
            if only_stats:continue
            limit=78056 if 'branch' in path else 34901
            if len(f)>int(limit*1.1):
                iv,f0=fs.simplify(V,f,target_count=limit,agg=6.)
                nearest=cKDTree(V).query(iv,k=1,workers=2)[1]
                V=iv.astype('f');f=f0.astype('i');uv=uv[nearest]
        layers.append((V,f,uv));paths.append(path)
    if only_stats:return
    hi=max(x[0][:,2].max() for x in layers)
    print('height',hi)
    f=[];m=[];v=[];uv=[];off=0
    for i,(p,fc,u) in enumerate(layers):
        v.append(p/hi);f.append(fc+off);m.append(np.full(len(fc),i,np.uint8));off+=len(p);uv.append(u)
    v=np.vstack(v);f=np.vstack(f);m=np.hstack(m);uv=np.vstack(uv)
    print(name,v.shape,f.shape,flush=True)
    np.savez(root/'arbre.npz',v=v,f=f,m=m,uv=uv,images=paths)
if __name__=='__main__':
    for name in names:tree(name)
